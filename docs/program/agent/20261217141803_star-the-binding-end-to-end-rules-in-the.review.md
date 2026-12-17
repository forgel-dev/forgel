# Task Review: Star the binding end-to-end rules in the native context instructions

- Task: `20261217141803_star-the-binding-end-to-end-rules-in-the`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T14:58:08+00:00

## Summary

The attributed change adds exactly two binding bullets to the Native Rules section of FORGEL.md, immediately after the existing end-to-end verification rule, and touches nothing else. The wording mirrors the canonical end-to-end rule block every role receives in condition, remedy and bound set (deterministic, reliably verifiable outcome with the criterion changed or the scenario removed with a recorded justification; full state reset between scenarios or related groups, with a proportionate cost and a required change of approach when the cost becomes disproportionate), and both bullets name the same bound set: every plan, specification, acceptance criterion, implementation, verification, review and release audit. No existing text was removed, softened or contradicted, the statement stays general with no scenario, incident, provider, tool, credential or environment, it is in English, and no test or automated documentation check was added. Documentation-only change confirmed by reading the text; no extra files or unrelated edits.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `FORGEL.md`

## Requirements

- R1: FORGEL.md requires every end-to-end scenario to have a deterministic, reliably verifiable outcome: pass — The added bullet states 'every scenario exercised end-to-end must have an outcome that is deterministic and can be verified reliably'.
- R2: FORGEL.md states both remedies: change the criterion to a reliably verifiable one, or remove the scenario from the declared end-to-end set with the removal recorded together with its justification: pass — The text gives the criterion change first, then removal from the declared end-to-end set, and requires the removal to be 'always recorded together with its justification so nothing is dropped silently'.
- R3: FORGEL.md requires full state reset between scenarios or related groups so scenario order cannot affect any outcome: pass — The second bullet states 'state must be fully reset between end-to-end scenarios, or between related groups of scenarios, so that the order in which scenarios run cannot affect any outcome'.
- R4: FORGEL.md states the approach must change when reset cost grows out of proportion to the goal: pass — The bullet requires the cost to stay proportionate and, when it would grow out of proportion, 'the approach must change instead of the cost being accepted'.
- R5: Both obligations are presented as binding rules of the same standing as the other end-to-end rules in the document: pass — Both are bullets in the same Native Rules list, in the same bold-lead normative style and 'must' phrasing as the existing D-112 end-to-end rule, and each ends with 'This rule binds ...'.
- R6: The document names the bound roles, stages and gates: pass — Each added bullet ends with 'This rule binds every plan, specification, acceptance criterion, implementation, verification, review and release audit'.
- R7: The pre-existing end-to-end rules remain in force and unchanged in meaning: pass — The diff is purely additive; the D-112 real-user-experience bullet (real UI, no stub/fake screen/recorded transcript/simulated input/bypass, separate verification per user surface, missing capability blocks the work, no skipped e2e) is untouched.
- R8: The two obligations do not contradict the canonical end-to-end rule block and state no differing condition, remedy or bound set: pass — The added text is word-for-word identical to the canonical block in the project instructions (FORGEL.md and AGENTS.md End-to-End Verification Rules), including the bound set.
- R9: The statement stays general: pass — No concrete scenario, incident, failure example, named provider, tool, credential or environment appears in the added text.
- R10: The added text is in English: pass — The added lines are written in English, consistent with the artifact language.
- A1-A3: Both obligations, both remedies, and the reset coverage/order/proportionality are visible on reading the document: pass — Verified by reading the added bullets in FORGEL.md; all elements are present and unambiguous.
- A4-A6: Bound set named, prior rules unchanged, agreement with the canonical rule block: pass — The bound list appears verbatim in both bullets, the diff adds no deletions or edits to existing rules, and the wording matches the canonical block exactly.
- A7: Added text is English and carries no concrete scenario, incident, failure example, named provider, tool, credential or environment: pass — Confirmed by reading the added text.
- A8: Correctness established by reading the text; no automated check of documentation text added: pass — Only FORGEL.md is attributed to this task; QA was skipped for the documentation-only change and no test, guard or assertion reading documentation was added.
- Non-goals and scope: no change to product behaviour, other documents, or tests: pass — The single attributed commit modifies only FORGEL.md with two additive bullets; no other instruction or documentation file and no code or test file is touched.

## Blocking

- none

## Test Removals

- none


