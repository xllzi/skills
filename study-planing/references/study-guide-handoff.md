# Planning and learning handoff

Use the study project's `.study-guide/` files across chats. In one chat, read the receiving skill and perform its work directly. No separate agent or user invocation is needed. Keep the learner's current request in force across the handoff.

## Ownership

| File | Responsibility |
| --- | --- |
| PLAN.md | study-planing maintains goals, strategy, resources, stage definitions, pacing and review conditions. study-guide may advance the current stage along the agreed route and mark a replacement entry applied. |
| PROGRESS.md | study-guide maintains exact material locations, dated progress, completion evidence and the resume point. |
| STATE.md | study-guide maintains current capability, feedback, support and the next teaching action. Use Planning review for an unresolved decision. |

Use the [plan schema](plan-schema.md), [material progress](../../study-guide/references/progress-schema.md) and [study state](../../study-guide/references/state-schema.md) in their respective roles.

## From learning to review

1. Run the checks in [study-guide](../../study-guide/SKILL.md). Handle local changes to examples, exercises, supplements, depth or today's workload directly while the agreed outcome and commitments remain feasible. At a stage boundary, check its criterion against progress and capability evidence. Advance through the agreed sequence if it still fits.
2. When a finding calls the route into question, tell the learner what changed and which outcome or commitment is affected. Enter [study-planing](../SKILL.md) **Review** now with the relevant stage, observations, uncertainty and decision needed. Reuse current evidence, including work from this session. A review can end with keeping the route.
3. If a decision remains open across sessions, record only that question in STATE.md under Planning review. Include the evidence, implication and whether it blocks the current entry. Keep the adopted plan active while a proposal is pending. Continue unaffected learning when requested. If the learner stops, leave a usable entry without demanding an answer.
4. On resume, act on a new answer or changed evidence. Do not reopen a settled review or repeat an unchanged proposal at every checkpoint. If study-planing is unavailable, surface the issue, preserve it for review and continue viable local work.

## From planning to learning

1. Leave a current stage, scope, criterion, review conditions and an initial source entry or link to the existing resume point. Preserve completed work, partial attempts, skips, uncertainties and assistance levels. Remove resolved Planning review items. Keep the reason for any revision in PLAN.md.
2. If a revision invalidates the current entry, mark Entry reconciliation as `pending` with the affected stage or unit in PLAN.md. The old action is no longer executable. For a planning-only request, leave a suitable proposed entry and stop. When continuing or closing an active study session, return to study-guide and reconcile immediately. Otherwise reconcile before teaching resumes.
3. In study-guide, replace an invalid resume point in PROGRESS.md and align the next action in STATE.md. Mark reconciliation `applied` in PLAN.md with a link to that entry. Reuse a still-valid entry. If learning is active, teach from the valid entry. If the learner is stopping, summarize progress and leave that entry for next time.
4. Expand only the near-term stage into units, linking stable stage IDs where the mapping is known. For a bounded trial, teach the selected passage or task and report what the attempt reveals about resource fit. Preserve the evidence even without a full plan. Learning can proceed without PLAN.md. If study-guide is unavailable, leave a usable entry and criteria without inventing progress.
