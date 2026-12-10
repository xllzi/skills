# Industry and project terminology

Choose the mode for the audience and the document type. Choose the profile for the equipment, product or process. The same software operator can need a strict recovery procedure and a favored release note.

| Profile | Where its sample terminology applies | Example |
| --- | --- | --- |
| `general` | Issue 9 base vocabulary, with project terms supplied separately | A new industry or mixed subject matter |
| [aerospace](../profiles/aerospace.json) | Aircraft maintenance records and named parts | `access panel` is the example parts-list term. `PANEL OPEN` is the exact legend. |
| [manufacturing](../profiles/manufacturing.json) | Work instructions for a fixture and workpiece | `deburr` names a particular process. `burr` names the raised edge. |
| [software](../profiles/software.json) | Operator documentation and software behavior | `queue` names an object. `retry` can describe an operation. `Retry job` is button text. |

Confirm sample terms against the actual source before using them. For another field, pass a JSON file to `--profile`. Use `--terms FILE` to add terms to an existing profile. Each file has a name, a list of terms and optional units. For example, this project operates a railway information display.

```json
{
  "name": "Passenger information system",
  "terms": [
    {"term":"platform display","kind":"noun","meaning":"The screen named in the station asset register.","forms":["platform displays"],"aliases":["station screen"]},
    {"term":"resync","kind":"verb","meaning":"To synchronize the display with the timetable service again.","forms":["resyncs","resynced"]},
    {"term":"Service restored","kind":"literal","meaning":"The exact status label."}
  ],
  "units":["kbit/s"]
}
```

```sh
python3 scripts/ste_lint.py --mode ste-strict --profile rail.json station.md
python3 scripts/ste_lint.py --mode ste-strict --profile software --terms station-product.json station.md
```

Use the dictionary first. Add a term when its technical meaning has a basis in the project, such as a drawing, glossary, screen or existing procedure. State the sense narrowly enough to distinguish it from everyday use. For a noun, list the needed plurals. For a verb, list only the forms the project supports. An alias flags a nonpreferred name for the same concept. An exact `literal` matches case and counts as one word. Keep ordinary multi-word technical nouns in the word count.

Term matches use whole words and prefer the longest applicable phrase. Prose terms ignore case. The profile changes vocabulary decisions in its own scope. Sentence limits, safety content and grammatical review still apply. Two conflicting definitions for the same prose spelling require distinct profile scopes.
