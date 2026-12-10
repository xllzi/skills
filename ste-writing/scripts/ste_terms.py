"""Issue 9 word forms and scoped, editable project terminology."""

from collections import defaultdict
from dataclasses import dataclass, field
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
PROFILES = HERE.parent / "profiles"
BUILTINS = ("general", "aerospace", "manufacturing", "software")


def key(text):
    return " ".join(text.casefold().split())


@dataclass(frozen=True)
class Entry:
    head: str
    role: str
    page: int
    forms: tuple

    @property
    def approved(self):
        return self.head.isupper()

    def record(self):
        return {"headword": self.head, "pos": self.role or "phrase", "page": self.page,
                "status": "approved" if self.approved else "not_approved", "forms": self.forms}


class Dictionary:
    def __init__(self):
        data = json.loads((HERE / "ste_dictionary.json").read_text(encoding="utf-8"))
        self.forms = defaultdict(list)
        self.verb_heads = set()
        for head, role, page, forms in data["entries"]:
            entry = Entry(head, role, page, tuple(forms))
            for spelling in (head, *forms):
                self.forms[key(spelling)].append(entry)
            if role == "v":
                self.verb_heads.add(key(head))
        self.max_words = max(len(s.split()) for s in self.forms)

    def plural_entries(self, spelling):
        # A countable noun can have a plural even though Part 2 lists the singular.
        # Surface guesses are candidates for review, never approved verb forms.
        irregular = {"children": "child", "feet": "foot", "teeth": "tooth",
                     "men": "man", "women": "woman", "people": "person"}
        bases = [irregular[spelling]] if spelling in irregular else []
        if spelling.endswith("ies"):
            bases.append(spelling[:-3] + "y")
        if re.search(r"(?:s|x|z|ch|sh)es$", spelling):
            bases.append(spelling[:-2])
        if spelling.endswith("s") and not spelling.endswith("ss"):
            bases.append(spelling[:-1])
        return [entry for base in bases for entry in self.forms.get(base, ())
                if entry.approved and entry.role == "n"]


@dataclass(frozen=True)
class Term:
    name: str
    kind: str
    meaning: str
    alias: bool = False


@dataclass
class Profile:
    terms: dict = field(default_factory=dict)
    literals: set = field(default_factory=set)
    units: set = field(default_factory=set)

    @property
    def max_words(self):
        return max((len(name.split()) for name in self.terms), default=1)

    def add_file(self, path):
        obj = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(obj, dict) or set(obj) - {"name", "terms", "units"}:
            raise ValueError(f"{path}: use an object with name, terms and optional units")
        if not isinstance(obj.get("name"), str) or not obj["name"].strip():
            raise ValueError(f"{path}: expected a profile name")
        if not isinstance(obj.get("terms"), list):
            raise ValueError(f"{path}: terms must be an array")
        self.units.update(string_list(obj, "units", path))
        for row in obj["terms"]:
            if not isinstance(row, dict) or set(row) - {"term", "kind", "meaning", "forms", "aliases"}:
                raise ValueError(f"{path}: invalid term fields")
            name, kind, meaning = (row.get(k) for k in ("term", "kind", "meaning"))
            if not all(isinstance(s, str) and s.strip() for s in (name, kind, meaning)):
                raise ValueError(f"{path}: each term needs a term, kind and meaning")
            if kind not in {"noun", "verb", "literal"}:
                raise ValueError(f"{path}: invalid kind for {name!r}")
            forms = string_list(row, "forms", path)
            aliases = string_list(row, "aliases", path)
            if kind == "literal":
                if forms or aliases:
                    raise ValueError(f"{path}: give each exact literal its own entry")
                self.literals.add(name)
                continue
            for spelling in [name, *forms, *aliases]:
                if not re.fullmatch(r"[\w-]+(?: [\w-]+)*", spelling):
                    raise ValueError(f"{path}: invalid prose term {spelling!r}, use a literal for labels")
                term = Term(name, kind, meaning, spelling in aliases)
                existing = self.terms.get(key(spelling))
                if existing and existing != term:
                    raise ValueError(f"{path}: conflicting term {spelling!r}")
                self.terms[key(spelling)] = term


def string_list(obj, name, path):
    values = obj.get(name, [])
    if not isinstance(values, list) or not all(isinstance(v, str) and v.strip() for v in values):
        raise ValueError(f"{path}: {name} must be an array of nonempty strings")
    return values


def load_profile(name, extra):
    profile = Profile()
    if name != "general":
        path = PROFILES / f"{name}.json" if name in BUILTINS else Path(name)
        profile.add_file(path)
    for path in extra:
        profile.add_file(Path(path))
    return profile


def lookup(dictionary, profile, word):
    spelling = key(word)
    entries = dictionary.forms.get(spelling, ())
    local = profile.terms.get(spelling)
    approved = [e for e in entries if e.approved]
    if word in profile.literals:
        status = "literal"
    elif local:
        status = "project_alias" if local.alias else "project_term"
    elif approved:
        status = "approved"
    elif entries:
        status = "not_approved"
    elif plurals := dictionary.plural_entries(spelling):
        status, entries = "possible_plural", plurals
    else:
        status = "unknown"
    result = {"word": word, "status": status, "pos": sorted({e.role for e in approved if e.role}),
              "entries": [e.record() for e in entries]}
    if approved and any(not e.approved for e in entries):
        result["mixed"] = {"not_approved_as": sorted({e.role for e in entries if not e.approved})}
    if local:
        result["project"] = {"term": local.name, "kind": local.kind, "meaning": local.meaning}
    if status == "possible_plural":
        result["note"] = "Confirm that the noun is countable in this sense and the entry permits its plural."
    return result
