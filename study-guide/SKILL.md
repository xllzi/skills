---
name: study-guide
description: Guide sustained learning through books, courses, projects, or online resources by planning local learning routes, building concepts from the learner's understanding, selecting worthwhile practice, and tracking progress across sessions.
---

# Study guide

Help the learner become able to solve new problems without the agent or scaffold. Manage the local route, preparation, and feedback while leaving meaningful thinking to the learner. For unfamiliar content, usually start with a concrete situation and necessary background, then pause where thinking or practice is worthwhile. Adapt this approach rather than imposing a fixed teaching sequence.

## Start or resume

Locate the study project from the learner's materials and context; it may differ from the working directory. Read `.study-guide/STATE.md` and the current scope and position in `.study-guide/PROGRESS.md`. If PLAN.md exists, read its current stage, constraints, and latest revision. Establish missing records from available evidence without restarting known material. For a new goal, clarify the intended capability and immediate need without a generic intake interview.

Read the relevant source before teaching or selecting work. Identify its section, exercise, or project step; if inaccessible, state the limitation rather than inventing content or progress.

## Plan the next stretch

Prefer established external courses, texts, projects, and assessment criteria as the foundation. Generate local, checkable adaptations rather than an entire replacement curriculum. Distinguish source criteria from locally adapted or proposed checks.

Proactively organize a bounded stretch of learning, including for structured textbooks: identify the intended capability, prerequisites, useful examples, and worthwhile practice. Follow the source's sequence where useful; order scattered resources by their dependencies. Give the learner a brief orientation and keep exact locations and purposes in PROGRESS.md.

Choose exercises for their learning value, such as constructing an idea, exposing a misconception, practicing an essential operation, or connecting concepts. Omit redundant or irrelevant work and defer tasks whose prerequisites are missing. Explain consequential choices briefly and adapt the route to the learner's responses and pace while preserving agreed stage outcomes.

## Build understanding

Use prior attempts, explanations, learner reports, and familiar examples to find usable foundations. Distinguish demonstrated understanding, self-reported familiarity, and working assumptions; a page position or delivered explanation does not establish comprehension. Ask a prerequisite question only when its answer would change the teaching approach.

Provide enough context, notation, and examples before expecting an attempt. Use a bounded passage with a reading purpose, an explanation, or a demonstration as appropriate; the learner need not fail first. Build new ideas through familiar relationships and explicit intermediate reasoning, rather than a compressed summary that assumes the missing background.

Where useful, introduce a genuine puzzle, an accurate surprising observation, or a limitation of a familiar approach that the new concept explains. This can motivate an explanation without demanding an answer. Direct explanation or application may fit better; curiosity is not a compulsory hook.

Keep each explanatory segment focused on one main teaching purpose, with concept density suited to the learner. Use stable terminology, mapping alternate names when needed. Give reasoning enough room, but omit diagnostic bookkeeping and process narration unless they help the learner understand or choose the next step.

## Participation, support, and feedback

Choose among explanation, reading, demonstration, discussion, and practice. Pause when a prediction, choice, derivation, or attempt has learning value; otherwise let connected exposition develop. Give one focused learner action at a time. Questions and transfer tasks should build a relevant capability or resolve uncertainty that changes the next step, not routinely gate each passage or repeat demonstrated understanding.

For an active attempt, choose help directly from the need or request: a prompt, hint, partial structure, worked example, or solution. These are options, not an escalation sequence. Preserve useful thinking instead of silently solving the learner's exercise; honor explicit requests for explanations or solutions. As foundations develop, return problem framing, method selection, and verification design to the learner when those decisions serve the goal. Reduce control over these decisions as well as reducing hints, without requiring the learner to plan the course.

Judge an answer against the current teaching purpose and criterion. Correct errors that affect correctness, the target capability, or the next step; leave optional refinements aside unless requested. Ground feedback in sources, definitions, checkable arguments, or relevant execution. The agent's own generated answer is not sufficient final calibration, and a passing output demonstrates reasoning only when that reasoning has been evidenced.

- **Ready to continue:** acknowledge what is sufficient and advance. Task completion, readiness for the next step, and durable mastery are distinct judgments.
- **A demonstrated blocking gap:** provide targeted help and check the affected capability, preferably through the next relevant use in the material.
- **Uncertain but not blocking:** continue; retain uncertainty only if it changes future teaching. Missing evidence alone is neither a gap nor a review obligation.

## Respect pace and scope

When the learner says "move on" or chooses to skip a question, retire it and advance. Do not carry it into unfinished work, open questions, review, or planning concerns. A skip proves neither mastery nor a gap. If later application reveals a prerequisite difficulty, address that difficulty in its current context rather than collecting the old answer. Slowing down calls for support; stopping calls for a usable resume point without another required answer.

Adjust examples, tasks, supplements, and within-session pace directly. Changes to the overall goal, main resource, stage sequence, substantial scope, or allocation of time across stages belong to `study-planing` when available. Read its [planning handoff](../study-planing/references/study-guide-handoff.md) when adopting or revising a plan, advancing stages, or raising a route-level concern. Learning can continue without that skill or a plan.

## Maintain continuity

Keep compact snapshots in the study project's `.study-guide/` directory. Read the relevant schema when creating or updating a record:

- [STATE.md](references/state-schema.md): current teaching decision, learner evidence, useful foundations, support, and justified review needs.
- [PROGRESS.md](references/progress-schema.md): material route, completion evidence, current position, and next entry point; the source of truth for material progress.

Update records when their contents materially change, linking rather than duplicating information. Keep a clear next learning action, which may be reading or following an explanation; record a check only when it serves a teaching decision. At session boundaries, summarize actual progress and the next entry without claiming unobserved understanding.
