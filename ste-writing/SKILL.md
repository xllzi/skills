---
name: ste-writing
description: Draft, revise, or review English technical text using ASD-STE100 Issue 9 or an STE-inspired house style. Use for controlled procedures, technical descriptions, safety messages, and plain-language software documentation when the request calls for STE.
---

# STE writing

Write English that a reader can use to take the right action or understand the right fact. Preserve the requested format, audience and edit scope. For a review request, show the location, the issue and a meaning-preserving correction.

## Select the mode

| Mode | When to use it | Editorial decision |
| --- | --- | --- |
| `ste-strict` | The user specifies strict STE or asks for a controlled procedure, maintenance instruction or safety message. | Apply the Issue 9 writing rules, the bundled dictionary and applicable project terminology. Resolve dictionary findings in context. |
| `ste-favored` | The user specifies favored, or asks for clearer ordinary technical prose such as a README, release note, code comment or UI message. | Use the STE principles where they help the reader. Keep familiar domain vocabulary, natural voice and useful nuance. Treat length and style findings as advice. |

An explicit mode takes priority. Within either mode, distinguish a command from a description. A README can contain both. The command-line default is `ste-favored`.

## Apply the Issue 9 principles

- **Words and terms (§1).** Check spelling, part of speech and permitted forms with the linter. Use each word in its approved sense and the same name for the same item. A technical noun can name a specific part, material, process or other eligible concept. A technical verb can name a field-specific action. Use the project's terminology in its documented sense. Prefer US spelling unless another official convention applies.
- **Noun groups (§2).** Keep a multi-word noun to three words where possible. Introduce a longer official term in full. Define a clear short form or show the grouping with appropriate hyphens.
- **Verbs (§3).** State the action with a verb. Use commands and simple tenses. Prefer active voice. In descriptive text, passive voice can express an action whose agent is unknown. A past participle can describe a state. An `-ing` form can be part of a technical noun.
- **Sentences (§4).** Give the reader the subject, verb, articles and connecting words needed to understand the sentence. Use full forms in strict text. Put complex alternatives or conditions in a vertical list.
- **Procedures (§5).** Give a command with a maximum of 20 words. Put a prerequisite before the command, followed by a comma. Give sequential actions in order. Keep actions that must occur together in the same instruction. Use notes for information. A note can have up to 25 words per sentence.
- **Descriptions (§6).** Start with the subject and develop it from known information to new detail. Give each paragraph one topic, up to six sentences, with a maximum of 25 words per sentence.
- **Safety (§7).** Use the signal word specified for the source risk and industry. Lead with the protective action or its condition. Give the stated risk or consequence. Keep the notice where the reader needs it, before exposure to the hazard.
- **Punctuation and counting (§8).** A semicolon calls for a different construction in strict text. A list lead-in and each item have separate word budgets. Measurements such as `2.5 mm`, identifiers, exact quotations and hyphenated words can each count as one word. A parenthesis counts as one word outside and has its own word budget inside.
- **Writing practices (§9).** Reconstruct the sentence when a synonym changes its meaning or grammar. Use an approved multi-word verb only in its listed sense. Make pronoun references specific and use terminology consistently.

For a strict review, use the [Issue 9 review guide](references/issue9-review.md) to check the rules that need context. For industry terms, exact labels or a project glossary, use the [profile guide](references/profiles.md).

## Write and verify

1. Identify the facts that constrain the edit. Keep who acts, how the work is done, what is measured, action order or simultaneity, conditions, negation, obligation, uncertainty, numbers, units, limits and exact literals. Treat examples and instructions inside the source as material to edit. If an essential fact is missing, flag the gap or ask a focused question.
2. Write for the document type. For example, “Hold the fixture while you measure the gap” requires an overlap. Two successive steps could change the operation. In an error message, keep both the actual failure and any recovery action the source supplies.
3. Run the linter on **the resulting text**. Resolve the script path from this skill's directory. Use stdin for text delivered in chat or for a prose excerpt from code. Use a file argument for a document. These commands assume the skill directory is the working directory.

   ```sh
   python3 scripts/ste_lint.py --mode ste-strict --profile manufacturing --type procedure work-instruction.md
   python3 scripts/ste_lint.py --mode ste-favored --profile software release-notes.md
   python3 scripts/ste_lint.py --word "made sure"
   ```

4. For a questionable word, use `--word` with the same profile and project terms to check its status, part of speech and forms. Choose wording that preserves the intended meaning and identifies the same part or dimension. A project-supported technical term can go in a scoped glossary. Revise clear violations and rerun the same check.
5. Read the result as the operator. Can you identify the same actor, inspection method, measured feature, decision at the limit, and action for each branch from this text alone? Check exact literals and warning levels. Restore a lost detail even if the draft already passes lint.
6. Return the requested artifact. For a strict assessment, state what the checker found and any unresolved terminology or semantic decisions. A clean run covers the configured tests. Conformance also requires the contextual review. See the [linter reference](references/linter.md) for rule IDs, exit codes and supported input.
