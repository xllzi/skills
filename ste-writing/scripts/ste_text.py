"""Offset-preserving views of English prose in plain text and Markdown."""

from dataclasses import dataclass
import re


OBJECT = "\ufffc"  # One countable literal at its original position.
TOKEN = re.compile(r"\ufffc|\w+(?:[-\u2010\u2011'’]\w+)*")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
LIST = re.compile(r"^\s*(?:(?P<ordered>\d+[.)]|\(\d+\)|[A-Za-z][.)])|[-+*])\s+")
NOTICE = re.compile(r"\s*(?:\*\*)?(?:\[!(NOTE|WARNING|CAUTION|DANGER|NOTICE)\]|"
                    r"(NOTE|WARNING|CAUTION|DANGER|NOTICE)(?:\*\*)?\s*:)(?:\*\*)?\s*", re.I)
SIGNAL_LINE = re.compile(r"(?:#{1,6}\s+)?(?:\*\*|__)?(?:\[!)?"
                         r"(NOTE|WARNING|CAUTION|DANGER|NOTICE)\]?[:.]?(?:\*\*|__)?[:.]?", re.I)
TABLE_SEPARATOR = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)*\|?\s*$")
PIPE = re.compile(r"(?<!\\)\|")


@dataclass
class Block:
    start: int
    text: str
    kind: str = "prose"
    ordered: bool = False


def blank(text):
    return re.sub(r"[^\r\n]", " ", text)


def inline_view(text, profile_pattern, unit_pattern):
    def protect(match):
        return OBJECT + blank(match[0][1:])

    def protect_literal(match):
        value = match[0]
        if match.lastgroup == "path":
            end = len(value.rstrip(".,!?"))
            return OBJECT + blank(value[1:end]) + value[end:]
        return protect(match)

    # The visible link title stays in the prose. The destination is markup.
    text = re.sub(r"(?<=\])\((?:[^()\n]|\([^()\n]*\))*\)", lambda m: blank(m[0]), text)
    text = INLINE_CODE.sub(protect, text)
    text = QUOTED.sub(protect, text)
    text = BARE_LITERAL.sub(protect_literal, text)
    if profile_pattern:
        text = profile_pattern.sub(protect, text)
    text = unit_pattern.sub(protect, text)
    # Markup must not add words or change the offsets reported to the writer.
    return re.sub(r"\*+|(?<!\w)_+|_+(?!\w)|\[|\]", lambda m: blank(m[0]), text)


INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)", re.S)
QUOTED = re.compile(r'"[^"]+"|“[^”]+”|(?<!\w)‘[^’]+’(?!\w)|(?<!\w)\x27[^\x27]+\x27(?!\w)')
BARE_LITERAL = re.compile(
    r"(?P<path>https?://[^\s<>]+|(?<!\w)(?:/|\.{1,2}/|[A-Za-z]:[\\/])[-\w./\\]+)|"
    r"(?<![\w-])(?=[\w-]*[a-zA-Z])(?=[\w-]*\d)[a-zA-Z0-9]+(?:-[a-zA-Z0-9]+)+(?![\w-])|"
    r"(?<!\w)--[A-Za-z][\w-]*|\b[A-Za-z]\w*(?:_\w+)+\b|"
    r"\b[A-Za-z][\w-]*\.(?:md|txt|json|xml|yaml|yml|csv|toml|py|js|log|pdf)\b|"
    r"\b(?:[A-Za-z]\.){2,}(?!\w)|\bNo\.\s*\d+\b",
)
UNITS = (
    "% ° °C °F K A mA V mV kV W kW MW Wh kWh Hz kHz MHz GHz N kN Nm N·m Pa hPa "
    "kPa MPa bar mbar psi rpm mm cm dm m km in ft yd µm μm nm kg g mg lb oz L l mL ml "
    "s ms µs μs ns min h hr d B kB KB MB GB TB bit bits bytes knot knots "
    "inch inches feet meters metres second seconds minute minutes hour hours day days"
).split()


def alternatives(strings):
    return "|".join(re.escape(s).replace(r"\ ", r"\s+") for s in sorted(strings, key=lambda s: (-len(s), s)))


def patterns(profile):
    labels = alternatives(profile.literals)
    label_pattern = re.compile(r"(?<!\w)(?:" + labels + r")(?!\w)") if labels else None
    units = alternatives(set(UNITS) | profile.units | {"degrees Celsius", "degrees Fahrenheit"})
    number = r"[+−-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)*"
    unit_pattern = re.compile(r"(?<![\w.])" + number +
                              r"(?:\s*(?:" + units + r")(?:/(?:" + units + r"))?)?(?![\w-])")
    return label_pattern, unit_pattern


def blocks(document):
    """Group soft wraps. List items, headings, notices and table cells have boundaries."""
    document = re.sub(r"<!--.*?-->", lambda m: blank(m[0]), document, flags=re.S)
    lines = document.splitlines(keepends=True)
    front_end = -1
    if lines and lines[0].strip() == "---":
        front_end = next((i for i, line in enumerate(lines[1:], 1)
                          if line.strip() in {"---", "..."}), -1)
    current = None
    pending_notice = None
    fence = None
    offset = 0
    for i, raw in enumerate(lines):
        start, offset = offset, offset + len(raw)
        line = re.sub(r"^(?: {0,3}>[ \t]?)+", lambda m: blank(m[0]), raw)
        marker = FENCE.match(line.rstrip("\r\n").lstrip() if fence else line.rstrip("\r\n"))
        if i <= front_end:
            continue
        if fence is not None:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
            continue
        if marker:
            fence = marker[1]
        stripped = line.strip()
        standalone = SIGNAL_LINE.fullmatch(stripped)
        if standalone:
            if current:
                yield current
                current = None
            pending_notice = standalone[1].lower()
            continue
        heading = re.match(r"^\s*#{1,6}\s+", line)
        bullet = LIST.match(line)
        if bullet:
            line = blank(line[:bullet.end()]) + line[bullet.end():]
        notice = NOTICE.match(line)
        is_table = stripped.startswith("|") or stripped.endswith("|")
        boundary = (marker or not stripped or heading or bullet or notice or is_table or
                    re.fullmatch(r"[-=*]{3,}", stripped) or re.match(r"^\s*\[[^\]]+\]:\s", line))
        if boundary and current:
            yield current
            current = None
        if pending_notice and stripped and not (marker or notice or heading or is_table):
            current = Block(start, line, pending_notice, bool(bullet and bullet["ordered"]))
            pending_notice = None
        elif heading:
            pending_notice = None
            yield Block(start + heading.end(), line[heading.end():], "heading")
        elif is_table and not marker:
            if not TABLE_SEPARATOR.fullmatch(stripped):
                # A code span can contain a literal pipe.
                separators = INLINE_CODE.sub(lambda m: blank(m[0]), line)
                end = 0
                for pipe in PIPE.finditer(separators):
                    if line[end:pipe.start()].strip():
                        yield Block(start + end, line[end:pipe.start()], "cell")
                    end = pipe.end()
                if line[end:].strip():
                    yield Block(start + end, line[end:], "cell")
        elif notice:
            pending_notice = None
            kind = (notice[1] or notice[2]).lower()
            current = Block(start, blank(line[:notice.end()]) + line[notice.end():], kind)
        elif bullet:
            current = Block(start, line, "prose", bool(bullet["ordered"]))
        elif not boundary:
            if current is None:
                current = Block(start, line)
            else:
                current.text += line
    if current:
        yield current


def parentheticals(text):
    depth = 0
    start = 0
    for i, ch in enumerate(text):
        if ch == "(":
            if not depth:
                start = i
            depth += 1
        elif ch == ")" and depth:
            depth -= 1
            if not depth:
                yield start, i + 1


def sentences(text):
    """Yield original offset, visible sentence and its outer word count."""
    parts = list(text)
    for start, end in parentheticals(text):
        parts[start:end] = OBJECT + blank(text[start + 1:end])
    view = "".join(parts)
    start = 0
    for boundary in re.finditer(r"[.!?]+(?=\s|$)|\Z", view):
        end = boundary.end()
        first = TOKEN.search(view, start, end)
        if first:
            yield first.start(), text[first.start():end], len(TOKEN.findall(view[start:end]))
        start = end
