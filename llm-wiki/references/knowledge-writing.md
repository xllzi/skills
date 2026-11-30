# Knowledge writing and review

## Write the knowledge

Identify the reader's question and what they should be able to explain or do after reading. Organize the page around that question, not the order or filenames of the sources. Define the objects and notation, connect the mechanism or argument step by step, and supply the example, derivation, procedure or comparison needed to make it usable. Link prerequisites to explanatory wiki pages; a broad topic label is not an explanation.

For a concrete case, separate the particular values and circumstances from the relationship they illustrate. Explain why the relationship follows and what changes would invalidate it. A case can yield a useful conditional lesson without supporting a universal rule. Preserve case-specific knowledge when that is the useful contribution; do not force every note into a general theory.

Keep editorial work in the right place:

| Content | Location |
| --- | --- |
| Definitions, mechanisms, causal or logical steps, worked cases, usable methods | Concept, entity or synthesis body |
| Conditions, uncertainty or competing accounts that change the answer | Beside the relevant knowledge claim |
| What a source contains, capture gaps, author/version provenance, rejected passages | Source page |
| What was processed, corrected, deferred or checked | Log and ingestion working record |

For example, replace “The note discusses why a large stride hurts cache performance; see its graph” with an explanation such as: “Assume four adjacent elements fit in one cache line. Sequential access uses all four after one line load. A stride of four reaches a new line on each access, reducing reuse in this access pattern.” Show the address trace or diagram if it is needed. Label constructed numbers as an illustration; do not present them as measured speedups. Retain conditions that matter, such as layout and cache mapping, without filling the page with disclaimers about unperformed experiments.

Summaries can introduce a page, but its body must deliver the explanation. Avoid repeatedly saying “the material states” or “this page accepts”; state the supported knowledge directly and attach provenance. Never remove attribution when it is needed to distinguish an author's judgment from an established fact.

## Preserve explanatory context

- **Code:** Include the smallest coherent code or pseudocode needed to follow the method, with input/output meaning, relevant data definitions and an example trace. Preserve the steps responsible for the claimed behavior. Explain omitted setup and distinguish executable code from a schematic fragment. If code is the only explanation, write the reasoning around it. Check that prose, code and claimed results agree; do not replace an implementation lesson with a list of function names. Execute a small check when it resolves a material uncertainty and can be done safely; never claim unperformed validation.
- **Images and diagrams:** Actually inspect a figure used as evidence, including labels, arrows, legend and relevant values. Embed a useful source figure as a wiki-owned copy under `wiki/assets/`, with attribution and explanatory text, or reconstruct its relevant relationships as an accurate table, diagram(for example, mermaid flowchart). Do not depend on an image link into `raw/` for ordinary reading. Do not copy a figure without explaining what the reader should learn from it. Preserve original captures separately. When image access is unavailable, identify the exact missing visual and affected explanation instead of guessing or silently omitting it.
- **Formulas and tables:** Define symbols, assumptions and units; retain the intermediate steps or worked values needed to follow the result. Check table entries against the argument. Do not compress a derivation into its final formula when the derivation is the contribution.
- **Inferences:** Distinguish source statements, deductions and illustrative examples. State premises and check the inference with a concrete case and a boundary case where useful. Qualify or drop an inference that conflicts with the supplied evidence. Label supplementary model background explanation; do not silently introduce a new factual premise as sourced knowledge. Seek external sources only when requested. A fluent explanation or a source citation does not validate a newly invented numerical claim.

## Reader test

Apply this to every new or substantively changed knowledge page, allowing wiki-to-wiki prerequisite links. Use a small number of questions suited to its purpose, not a fixed quiz or word-count threshold:

1. With source links closed, answer a concrete “how or why?” question about the page's central claim. Point to the actual definitions and steps that support the answer.
2. Where the page promises use, work through an example, prediction, decision or boundary case using only the page and its wiki prerequisites. Look for missing inputs, unexplained names, missing code, invisible figures or leaps in reasoning. When no procedural use is promised, test a distinction or implication instead.
3. Compare with the accepted source contributions. Verify that necessary context and useful substance survived reconstruction, and that deduced relationships do not overstate the evidence. Review semantic differences as well as omissions.

Repair the page if the test requires opening raw or inventing facts to understand its core content. Record a representative question, answer location, outcome and any unresolved gap for the batch. Do not equate a declaration of self-review, intact citations, longer prose or extra headings with a passed test. Narrow an unsupported promise explicitly, while keeping omitted accepted contributions marked partial for later work.

## Synthesis test

Ask what the reader learns from combining the sources that separate summaries would not explain. State each source's contribution and the reasoning that connects them. A useful result might be a shared mechanism, a comparison with decision conditions, a resolution of an apparent conflict, or an explanation of why the same method behaves differently in two cases. Explain differences as well as similarities. Test the conclusion against the original examples and a relevant limit; do not infer equivalence merely because the terminology matches.

Cross-source integration can strengthen a concept page without creating another page. A synthesis page should answer a distinct question, with evidence and reasoning substantial enough to stand on its own. Keep unsupported candidates as questions with the missing evidence identified. Review candidates again when later sources supply that evidence.
