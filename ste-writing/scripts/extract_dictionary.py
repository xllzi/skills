#!/usr/bin/env python3
"""Rebuild the column-one lookup index from the supplied Issue 9 PDF (Poppler)."""

import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET


FIRST, LAST = 149, 434
ROLE = re.compile(r"\((art|adj|adv|conj|n|prep|pron|v|prefix)\)")
PHRASES_WITHOUT_ROLE = {"FOR EXAMPLE", "such as"}


def first_column(page):
    words = page.findall(".//{*}word")
    # The left and right pages have different margins. Read the column boundary
    # from each page's table header. Help notes have a different font height.
    edge = next(float(w.get("xMin")) for w in words
                if w.text == "Approved" and float(w.get("yMin")) < 90)
    lines = defaultdict(list)
    for word in words:
        x, y = float(word.get("xMin")), float(word.get("yMin"))
        height = float(word.get("yMax")) - y
        if x < edge - 4 and 90 < y < 720 and height < 12:
            lines[round(y, 1)].append((x, word.text))
    cell = []
    previous = 0
    for y, words_on_line in sorted(lines.items()):
        # Wrapped lines use 12 pt leading. A new row has a larger gap.
        if cell and y - previous > 14:
            yield cell
            cell = []
        cell.append(" ".join(w for _, w in sorted(words_on_line)))
        previous = y
    if cell:
        yield cell


def entry(lines, page_number):
    # These column-one wraps split a single word (e.g. ELECTROMAG-/NETIC).
    cell = re.sub(r"(?<=[A-Z])-\n(?=[A-Z])", "", "\n".join(lines))
    role = ROLE.search(cell)
    if role is None:
        cell = cell.replace("\n", " ")
        if cell not in PHRASES_WITHOUT_ROLE:
            raise ValueError(f"Unrecognized cell on page {page_number}: {cell}")
        return [cell, "", page_number, []]
    head = " ".join(cell[:role.start()].split())
    endings = cell[role.end():]
    # Indexed cross-references such as "case (in case of)" apply to the phrase.
    qualifier = re.fullmatch(r"(.+?) \((.+?)\s*\)", head)
    alternatives = []
    if qualifier:
        base, phrase = qualifier.groups()
        if phrase.startswith("or "):
            head, alternatives = base, [phrase[3:]]
        elif phrase in {"that", "from"}:
            head = f"{base} {phrase}"
            # A separate headword governs the base sense of "prevent".
            if phrase == "that":
                alternatives = [base]
        else:
            head = phrase.strip()
    endings = endings.replace("also ", "").translate(str.maketrans("", "", "()"))
    # OCCUR and PROTRUDE use one line per form without printed commas.
    # Multi-word verb forms such as MADE SURE occur on the same line.
    forms = [f.strip() for f in re.split(r"[,\n]", endings) if f.strip()]
    if any(not f.isupper() for f in forms):
        raise ValueError(f"Unexpected form on page {page_number}: {forms}")
    return [head, role[1], page_number,
            list(dict.fromkeys(f for f in alternatives + forms if f != head))]


def extract(pdf):
    result = subprocess.run(
        ["pdftotext", "-bbox", "-f", str(FIRST), "-l", str(LAST), str(pdf.resolve()), "-"],
        check=True, stdout=subprocess.PIPE,
    )
    pages = ET.fromstring(result.stdout).findall(".//{*}page")
    if len(pages) != LAST - FIRST + 1:
        raise ValueError("Expected the alphabetic tables on PDF pages 149 through 434.")
    entries = [entry(lines, number) for number, page in enumerate(pages, FIRST)
               for lines in first_column(page)]
    if entries[0][0] != "A" or entries[-1][0] != "zero":
        raise ValueError("Unexpected table boundaries. Supply ASD-STE100 Issue 9.")
    return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("out", nargs="?", type=Path,
                        default=Path(__file__).with_name("ste_dictionary.json"))
    args = parser.parse_args()
    try:
        entries = extract(args.pdf)
        data = {
            "source": "ASD-STE100 Issue 9 (2025-01-15), Part 2, column 1",
            "sha256": sha256(args.pdf.read_bytes()).hexdigest(),
            "columns": ["headword (original case)", "part of speech", "PDF page", "other forms"],
        }
        # One entry per line keeps the factual index small and its diffs readable.
        header = json.dumps(data, indent=2)[:-2]
        rows = ",\n".join("    " + json.dumps(row, ensure_ascii=False) for row in entries)
        args.out.write_text(header + ',\n  "entries": [\n' + rows + "\n  ]\n}\n", encoding="utf-8")
    except (OSError, ValueError, subprocess.CalledProcessError, StopIteration, ET.ParseError) as exc:
        parser.exit(2, f"Dictionary extraction failed: {exc}\n")
    print(f"Wrote {len(entries)} entries to {args.out}")


if __name__ == "__main__":
    main()
