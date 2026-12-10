#!/usr/bin/env python3
"""Check English technical prose against a mode, Issue 9 and a project glossary."""

import argparse
from bisect import bisect_right
import json
from pathlib import Path
import re
import sys

from ste_terms import BUILTINS, Dictionary, key, load_profile, lookup
from ste_text import OBJECT, TOKEN, blocks, inline_view, parentheticals, patterns, sentences


STRICT, FAVORED = "ste-strict", "ste-favored"
RULES = {
    "D01": "1.1, 1.5–1.6, 1.12", "D02": "1.1, 1.5, 1.12", "D03": "1.2–1.4",
    "T01": "1.11, 9.4", "T02": "1.7, 1.13", "N01": "2.1–2.2", "W01": "editorial", "W02": "4.2",
    "W03": "editorial", "V01": "3.3, 3.6", "V02": "3.7", "V03": "3.2, 3.4",
    "V04": "3.5", "S01": "5.1, 6.3", "S02": "6.6", "S03": "5.2", "S04": "5.4",
    "S05": "5.3", "S06": "5.5", "S07": "7.2–7.3", "P01": "8.1",
}
SIMPLER = {
    "utilize": "use", "utilizes": "uses", "utilized": "used", "utilizing": "using a direct verb",
    "prior to": "before", "subsequent to": "after", "in the event that": "if",
    "in order to": "to", "commence": "start", "commences": "starts",
    "commenced": "started", "ensure": "make sure", "ensures": "makes sure",
}
PROMOTIONAL = {"seamlessly", "effortlessly", "revolutionary", "world-class", "cutting-edge"}
CONTRACTION = re.compile(
    r"\b(?:[a-z]+n['’]t|[a-z]+['’](?:ll|re|ve|m|d)|(?:it|that|what|who|there|here|let)['’]s)\b", re.I)
CONDITIONS = re.compile(r"^(?:if|when|unless|before|after|while|until)\b", re.I)
AUX = {"can", "could", "must", "will", "should", "may", "would"}
BE = {"is", "are", "was", "were", "be"}
PARTICIPLE = r"(?:[a-z]{2,}(?:ed|en)|built|done|sent|set|put|held|made|read|kept|told|found|cut|left|lost)"
PASSIVE = re.compile(r"\b(?:is|was|were|are|be)\s+(?:not\s+)?(" + PARTICIPLE + r")\b", re.I)
PERFECT = re.compile(r"\b(?:has|have|had)\s+(?:not\s+)?(" + PARTICIPLE + r")\b", re.I)
PROGRESSIVE = re.compile(r"\b(?:is|are|was|were|be)\s+(?:not\s+)?([a-z]+ing)\b", re.I)
VERBAL_ING = re.compile(r"(?:^|\b(?:before|after|by|while)\s+)([a-z]+ing)\s+(?:the|a|an|this|these)\b", re.I)
NOMINAL = re.compile(r"\b(?:perform|conduct|carry out)\s+(?:an?|the)\s+"
                     r"(?:inspection|examination|adjustment|installation|measurement)\b", re.I)
CONDITIONAL_TAIL = re.compile(r"\b(?:if|unless|when|before)\b", re.I)
SIMPLE_STATES = {"closed", "damaged", "permitted", "connected", "disconnected", "locked",
                 "unlocked", "open", "installed", "required", "attached"}


def norm(match):
    word = key(match[0]).replace("’", "'").replace("‐", "-").replace("‑", "-")
    if word.endswith("'s") and not CONTRACTION.fullmatch(word):
        return word[:-2]
    return word


def longest(view, words, i, max_words, names):
    """A phrase can cross a soft wrap, but cannot cross punctuation or a literal."""
    best = "", i
    phrase = ""
    for j in range(i, min(len(words), i + max_words)):
        if j > i and not view[words[j - 1].end():words[j].start()].isspace():
            break
        phrase = (phrase + " " + norm(words[j])).lstrip()
        if phrase in names:
            best = phrase, j + 1
    return best


def command_info(view, verbs, nouns):
    """Return the likely command's offset and whether it starts with an action verb."""
    start = 0
    if CONDITIONS.match(view) and "," in view:
        start = view.index(",") + 1
    lead = re.match(r"\s*(?:(?:then|always|slowly|carefully)\b[, ]*\s*)?", view[start:], re.I)
    start += lead.end()
    first = TOKEN.match(view, start)
    second = TOKEN.search(view, first.end()) if first else None
    # An unlisted project noun before a direct object can be an attempted verb
    # ("Queue the job"). Let the role check inspect this position too.
    subject_followed_by_verb = second and norm(second) in BE | AUX
    has_object = second and norm(second) in {"the", "a", "an", "this", "these", "that", "those"}
    imperative = bool(first and norm(first) not in AUX and not subject_followed_by_verb
                      and (norm(first) in verbs or (has_object and norm(first) in nouns)))
    return start, imperative


def role_cue(view, words, i, end, command):
    if words[i].start() == command:
        return "v"
    previous = norm(words[i - 1]) if i else ""
    if previous in AUX or (previous == "not" and i >= 2 and norm(words[i - 2]) == "do"):
        return "v"
    following = norm(words[end]) if end < len(words) else ""
    if previous in {"a", "an", "the", "this", "these"} and (
        not following or following in BE | {"on", "in", "of", "from", "for", "with", "to", "and"}
        or re.search(r"[.!?,;:]", view[words[end - 1].end():words[end].start()])
    ):
        return "n"
    return ""


class Checker:
    def __init__(self, dictionary, profile, mode, text_type, ignored):
        self.dictionary, self.profile = dictionary, profile
        self.strict = mode == STRICT
        self.text_type, self.ignored = text_type, ignored
        self.patterns = patterns(profile)
        self.local_max = profile.max_words
        self.verbs = dictionary.verb_heads | {name for name, term in profile.terms.items()
                                              if term.kind == "verb"}
        self.verbs |= {s.split()[0] for s in self.verbs if " " in s}
        self.nouns = {name for name, entries in dictionary.forms.items() if any(e.role == "n" for e in entries)}
        self.nouns.update(name for name, term in profile.terms.items() if term.kind == "noun")

    def check(self, text, filename):
        findings = []
        starts = [0] + [m.end() for m in re.finditer("\n", text)]

        def report(rule, at, message, *, firm=False, reference=None):
            if rule in self.ignored:
                return
            row = bisect_right(starts, at)
            findings.append({"file": filename, "line": row, "col": at - starts[row - 1] + 1,
                             "severity": "error" if firm and self.strict else "warning",
                             "rule": rule, "reference": reference or RULES[rule], "message": message})

        for block in blocks(text):
            view = inline_view(block.text, *self.patterns)
            units = list(sentences(view))
            descriptive = False
            for offset, sentence, count in units:
                at = block.start + offset
                command, imperative = command_info(sentence, self.verbs, self.nouns)
                procedure = self.procedural(block, imperative)
                descriptive |= not procedure
                headings = block.kind == "heading"
                if not headings:
                    self.length(count, procedure, at, report)
                    pending = [(sentence, at)]
                    while pending:
                        segment, base = pending.pop()
                        for left, right in parentheticals(segment):
                            inner = segment[left + 1:right - 1]
                            for sub, clause, words in sentences(inner):
                                where = base + left + 1 + sub
                                self.length(words, procedure, where, report)
                                pending.append((clause, where))
                cue = command if imperative and not headings else -1
                self.vocabulary(sentence, at, cue, report)
                if not headings:
                    self.noun_groups(sentence, at, report)
                self.grammar(sentence, at, procedure, cue, block.kind, report)
            if len(units) > 6 and descriptive and block.kind != "heading":
                report("S02", block.start + units[6][0],
                       f"Paragraph has {len(units)} sentences. Split it at a topic boundary (maximum 6).", firm=True)
            if block.kind in {"warning", "caution", "danger", "notice"} and len(units) == 1:
                if not re.search(r"\b(?:because|cause[sd]?|risk|prevent[s]?|otherwise|injur\w*|damage\w*)\b", view, re.I):
                    report("S07", block.start + units[0][0],
                           "Check the protective action and its stated consequence against the source.")
        return sorted(findings, key=lambda f: (f["line"], f["col"], f["rule"]))

    def procedural(self, block, imperative):
        if block.kind == "note":
            return False
        if self.text_type != "auto":
            return self.text_type == "procedure"
        return block.ordered or imperative

    @staticmethod
    def length(count, procedure, at, report):
        limit, rule = (20, "5.1") if procedure else (25, "6.3")
        if count > limit:
            report("S01", at, f"Sentence has {count} words (maximum {limit}). Split it without losing its conditions.",
                   firm=True, reference=rule)

    def vocabulary(self, view, at, command, report):
        words = list(TOKEN.finditer(view))
        i = 0
        while i < len(words):
            token = words[i]
            word = norm(token)
            where = at + token.start()
            if word == OBJECT or any(ch.isdigit() for ch in word) or CONTRACTION.fullmatch(word):
                i += 1
                continue
            local, local_end = longest(view, words, i, self.local_max, self.profile.terms)
            surface, end = longest(view, words, i, self.dictionary.max_words, self.dictionary.forms)
            if local and local_end >= end:
                term = self.profile.terms[local]
                if term.alias:
                    report("T01", where, f"For {term.meaning!r}, use the project term {term.name!r}.", firm=True)
                elif self.strict:
                    cue = role_cue(view, words, i, local_end, command)
                    # The same spelling can also have an approved dictionary role.
                    if cue and cue != {"noun": "n", "verb": "v"}[term.kind] and not any(
                        e.approved and e.role == cue for e in self.dictionary.forms.get(local, ())
                    ):
                        report("T02", where, f"The project lists {term.name!r} as a {term.kind}. Verify its role here.")
                i = local_end
                continue
            style, style_end = longest(view, words, i, 4, SIMPLER)
            if self.strict:
                self.strict_word(surface or word, where, role_cue(view, words, i, end if surface else i + 1, command),
                                 report, SIMPLER.get(style))
            elif style:
                report("W01", where, f"Consider {SIMPLER[style]!r} for {style!r} if it preserves the meaning.")
                i = style_end
                continue
            elif word in PROMOTIONAL:
                report("W03", where, f"Replace {token[0]!r} with the specific behavior if the claim is unsupported.")
            i = end if surface else i + 1

    def strict_word(self, word, at, cue, report, suggestion):
        entries = self.dictionary.forms.get(word, ())
        allowed = {e.role for e in entries if e.approved}
        if entries and not allowed:
            hint = f" Consider {suggestion!r} if it fits." if suggestion else ""
            report("D01", at, f"{word!r} has no approved dictionary use here."
                   f" Verify any technical term in this context.{hint}", firm=True)
        elif not entries and not self.dictionary.plural_entries(word):
            report("D02", at, f"No indexed form or project term for {word!r}. Check its form or document its technical use.",
                   firm=True)
        elif entries and cue and cue not in allowed:
            report("D03", at, f"Check {word!r} used as {'a verb' if cue == 'v' else 'a noun'}. "
                   f"Listed role(s): {', '.join(sorted(allowed)) or 'phrase'}. "
                   "Verify a technical use in its project context.")

    def noun_groups(self, view, at, report):
        # Limit the heuristic to a noun phrase after a determiner. Punctuation,
        # unknown words and literal placeholders all end the candidate group.
        words = list(TOKEN.finditer(view))
        for i, determiner in enumerate(words):
            if norm(determiner) not in {"the", "a", "an", "this", "these"}:
                continue
            j = i + 1
            last_noun = j
            while j < len(words) and view[words[j - 1].end():words[j].start()].isspace():
                surface, end = longest(view, words, j, self.local_max, self.profile.terms)
                if surface and self.profile.terms[surface].kind == "noun":
                    j = last_noun = end
                    continue
                word = norm(words[j])
                roles = {e.role for e in self.dictionary.forms.get(word, ()) if e.approved}
                if "n" in roles or self.dictionary.plural_entries(word):
                    last_noun = j + 1
                elif "adj" not in roles:
                    break
                j += 1
            if last_noun - i - 1 > 3:
                report("N01", at + words[i + 1].start(),
                       "Check this long noun group. For an official name, introduce and clarify its short form or grouping.")

    def grammar(self, view, at, procedure, command, kind, report):
        for m in re.finditer(";", view):
            report("P01", at + m.start(), "Split the clauses or use a suitable connecting word.", firm=True)
        for m in CONTRACTION.finditer(view):
            report("W02", at + m.start(), f"Write the full form of {m[0]!r}.", firm=True)
        for m in PROGRESSIVE.finditer(view):
            if m[1].lower() != "missing":
                report("V04", at + m.start(), "Check this -ing construction. Use a simple tense for an action.")
        for m in VERBAL_ING.finditer(view):
            report("V04", at + m.start(1), "This -ing form appears to take an object. Express the action with a verb.")
        for m in PERFECT.finditer(view):
            report("V03", at + m.start(), "Check the verb tense. Preserve the time relationship when you rewrite it.")
        for m in PASSIVE.finditer(view):
            by_agent = re.match(r"\s+by\b", view[m.end():], re.I)
            if by_agent or (procedure and m[1].lower() not in SIMPLE_STATES):
                report("V01", at + m.start(), "Check for a passive action. Keep a valid state adjective. "
                       "In a description the agent can be unknown.")
        for m in NOMINAL.finditer(view):
            report("V02", at + m.start(), "Use a verb to state the action if the technical meaning stays the same.")
        if kind == "note" and command >= 0:
            report("S06", at + command, "This note appears to give an instruction. Put the action in the procedure.")
        if not procedure or kind == "heading":
            return
        if re.match(r"you\s+(?:should|must|need to|are to)\b", view, re.I):
            report("S05", at, "Check the intended obligation. Give a procedural command in the imperative when applicable.")
        if command < 0:
            return
        tail = CONDITIONAL_TAIL.search(view, command + 1)
        if tail:
            report("S04", at + tail.start(), "If this is a prerequisite, put it before the command and add a comma.")
        for m in re.finditer(r"\band\s+(?:then\s+)?([a-z][a-z-]+)\b", view[command:], re.I):
            if m[1].lower() in self.verbs:
                report("S03", at + command + m.start(), "Separate sequential actions. Keep actions together if they coincide.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", help="UTF-8 text or Markdown files. Use - for stdin (default).")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--mode", choices=[STRICT, FAVORED], default=FAVORED)
    modes.add_argument("--strict", action="store_true", help="alias for --mode ste-strict")
    parser.add_argument("--type", choices=["auto", "procedure", "description"], default="auto",
                        help="sentence type used for word limits and instruction checks")
    parser.add_argument("--profile", default="general",
                        help=f"one of {', '.join(BUILTINS)}, or a project profile JSON path")
    parser.add_argument("--terms", action="append", default=[], metavar="FILE",
                        help="add project terminology using the same profile schema (repeatable)")
    parser.add_argument("--word", help="look up a word or phrase, its approval status, parts of speech and forms")
    parser.add_argument("--format", choices=["text", "json"], default="text")
    parser.add_argument("--ignore", default="", help="comma-separated diagnostic IDs to omit")
    parser.add_argument("--fail-on", choices=["warning", "error"], default="error")
    args = parser.parse_args()
    ignored = set(filter(None, (r.strip() for r in args.ignore.split(","))))
    if unknown := ignored - RULES.keys():
        parser.error(f"unknown diagnostic: {', '.join(sorted(unknown))}")
    if args.files.count("-") > 1 or (args.word is not None and args.files):
        parser.error("use stdin once and use --word separately from document inputs")
    try:
        profile = load_profile(args.profile, args.terms)
        dictionary = Dictionary()
        if args.word is not None:
            result = lookup(dictionary, profile, args.word)
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return int(result["status"] in {"not_approved", "project_alias"})
        checker = Checker(dictionary, profile, STRICT if args.strict else args.mode, args.type, ignored)
        findings = []
        for filename in args.files or ["-"]:
            if filename == "-":
                findings.extend(checker.check(sys.stdin.read(), "<stdin>"))
            else:
                findings.extend(checker.check(Path(filename).read_text(encoding="utf-8"), filename))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"ste_lint: {exc}\n")
    if args.format == "json":
        print(json.dumps(findings, indent=2, ensure_ascii=False))
    elif findings:
        for f in findings:
            print("{file}:{line}:{col}: {severity} {rule} [{reference}] {message}".format(**f))
    else:
        print("No findings in the configured checks.")
    return int(any(f["severity"] == "error" or args.fail_on == "warning" for f in findings))


if __name__ == "__main__":
    sys.exit(main())
