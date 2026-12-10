# Run and interpret the checker

Use Python 3.9+ with its standard library. The bundled factual index works offline. Run the script from any working directory using its path. These examples start in the skill directory.

```sh
python3 scripts/ste_lint.py --mode ste-strict --profile aerospace --type procedure manual.md
python3 scripts/ste_lint.py --mode ste-favored --profile software --format json notes.md
printf '%s\n' 'Utilize the fixture.' | python3 scripts/ste_lint.py --strict --profile manufacturing -
python3 scripts/ste_lint.py --word check
python3 scripts/ste_lint.py --help
```

The input is one or more UTF-8 Markdown/text files or stdin. `--strict` is a shorthand for `--mode ste-strict`. With `--type auto`, ordered items and likely imperatives take the procedural limit. A `NOTE:` takes the descriptive limit even in a procedure. Select `--type procedure` or `--type description` for a known genre or a misclassified excerpt.

## Diagnostics and exit codes

Each finding has a file, 1-based line and column, severity, local rule ID, Issue 9 reference or editorial label, and an action to consider. JSON output is an array, with an empty array for a clean run.

| ID | What triggers it | Resolve it by checking |
| --- | --- | --- |
| D01 / D02 | Strict mode finds a listed non-approved use / a spelling outside the index and profile | Use `--word` with the active profile. Check the spelling and intended role, and whether the project uses it as a technical noun or verb. |
| D03 / T02 | A grammatical cue suggests a conflicting dictionary / project role | The word in its sentence. Use `--word` to see mixed entries such as `check`. |
| T01 | A profile alias occurs | Whether it denotes the configured concept. If so, use the preferred term. |
| N01 | Four or more recognizable noun-group words follow a determiner | Grouping, first mention of an official long name and use of its short form. |
| W01 / W03 | Favored mode finds wordy phrasing / a generic promotional claim | A simpler phrase or a specific fact. These are editorial suggestions. |
| W02 / P01 | A contraction / a semicolon occurs in prose | Expand the contraction or restructure the sentence. |
| V01–V04 | Possible passive, nominalized action, complex tense or verbal `-ing` construction | The agent, a possible state adjective, sequence and valid technical uses. |
| S01 / S02 | Sentence or descriptive paragraph exceeds its budget | The genre, count, topic and possible split. |
| S03–S05 | Possible multiple actions, late condition or indirect command | Simultaneity, what the reader must know first, and the source's degree of obligation. |
| S06 / S07 | An apparent command in a note / a short safety message with no detected consequence | The actual role of the text and the source hazard. Supply only established facts. |

Strict mode assigns errors to unresolved vocabulary, project aliases, contractions, semicolons and length violations. Grammatical and structural heuristics are warnings. Favored mode reports its findings as warnings. The default exit status is 0 after a completed run without errors and 1 for errors. Use `--fail-on warning` to return 1 for any finding. Invalid arguments, a missing input, or malformed profile return 2. `--ignore S03,V01` suppresses the named diagnostics for that invocation. Prefer a narrowly scoped invocation if an exception applies to one excerpt.

`--word` returns the matching entries with their approval status, parts of speech and listed forms. Read the entry for the role the word has in your sentence. For example, `--word check` reports an approved noun and a non-approved verb. When revising a verb, keep the original action and method. With a profile, a matched project term also has a kind and meaning. `possible_plural` identifies a candidate noun plural. An `unknown` spelling needs a terminology decision. A listed non-approved word or project alias returns 1. Other successful lookups return 0, including an unknown.

## Counting and review boundaries

- Soft wraps keep their original positions. Markdown list markers, heading markers, link destinations, front matter and fenced code are markup. Visible link text and prose in pipe-delimited cells are checked. A heading receives lexical checks.
- Quoted text, inline code and exact profile labels count once. So do recognized numbers with units, hyphenated tokens and identifiers. Declare other fixed multi-word names, titles and units in a profile. Only mark a literal when its wording is actually fixed.
- The checker handles plain technical Markdown. Extract prose from source code, HTML or formats with substantial embedded markup. Check special layout, formulas, nonstandard labels and unmarked proper names manually. A heuristic can mistake a descriptive list for steps or a state for an action.
- Review the full document for dictionary meanings, noun eligibility, antecedents, missing steps, paragraph topics, technical accuracy and hazard content. In particular, a reversed comparison can pass every lexical and length check.

