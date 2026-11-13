# Cross-session state

Use `.study-guide/STATE.md` in the study project for a compact teaching-decision snapshot. Create persistent records for sustained learning, not every isolated question. Material sequence and completion belong in [PROGRESS.md](progress-schema.md). When PLAN.md exists, link to its stage; the Goal here is the capability currently being developed.

Use the core structure below, adapting fields to the current teaching need. Preserve useful existing evidence rather than rewriting records merely to match a template.

```markdown
# Study state

## Goal
- Current capability and purpose:
- Plan stage: if applicable

## Current loop
- Material entry: link to PROGRESS.md
- Next learner action: reading, following an explanation, or a focused attempt
- Teaching decision and reason:
- Check and latest result: only when needed; distinguish planned from observed

## Evidence
- Independent performance: what was demonstrated and in which context
- Assisted performance: what was demonstrated and with what help
- Relevant uncertainty: only what affects future teaching
```

Add these sections only when they contain information that changes a future decision:

- `## Starting understanding`: usable ideas or examples, distinguishing evidence, learner reports, and working assumptions.
- `## Misconceptions and gaps`: observed difficulty and supporting evidence; label weak inferences as hypotheses and remove resolved gaps.
- `## Scaffolding`: useful passage or example, instructional preparation or help on an attempt, and when to adapt or withdraw it.
- `## Review and transfer`: a teaching reason and useful trigger, task, or learner-raised question.
- `## Artifact status`: verified project facts and known failures.
- `## Durable synthesis`: a cross-cutting insight that affects instruction; distinguish the learner's demonstrated understanding from a proposed synthesis.

## Evidence and updates

- Record an explanation, attempt, test result, or attributed learner report. Bound ability claims to what it supports: independent execution of a supplied procedure differs from choosing a method or designing a check. Claim transfer only when observed, without requiring an extra test just to fill a field.
- Receiving an explanation, agreeing with it, or skipping a question does not demonstrate independent performance. Apply the advancement and pace rules in SKILL.md: retire skipped questions and remove obligations created merely because they were unanswered, while preserving genuine prior evidence.
- Keep the current action aligned with PROGRESS.md. After route changes, preserve relevant attempts and support evidence, then replace an invalid action. A plan revision does not upgrade capability claims.
- Consolidate in place rather than appending a turn log. Omit unused fields; move material checklists or positions to PROGRESS.md. Keep only details that can change future teaching.

## Planning review

Use this optional section when evidence or changed circumstances may require a route-level decision, following the planning handoff linked from SKILL.md:

```markdown
## Planning review
- Affected stage or material:
- Observed evidence: links or attributed learner reports
- Planning implication: why local adaptation may be insufficient
- Decision needed: including whether it blocks the current entry
```

This is a signal, not a second learner task or automatic pause. Remove it after resolution, retaining the plan decision in PLAN.md.
