# Task Review: Release audit: The engine's task-store, watchdog, release-train, task-review, controller and mo

- Task: `20261206133321_release-audit-the-engine-s-task-store-wa`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-06T20:05:27+00:00

## Summary

The attributed change closes the audit's differences in favour of the stated behaviour and adds the missing attribution work: the task record now keeps the states a task passed through, a paused task holds its project, the project state names the reason work was held back, model answers served by a driver outside the engine and empty streamed answers are asked for again, the review interruption is recorded as infrastructure rather than a defect of the change, publication refuses a missing, unfinished or foreign audit verdict and an already published version, and the console session's error path and activity line are corrected. Source, tests, CHANGELOG and the behaviour documentation move together: docs/engine-behaviour.md states the behaviours with their acceptance, docs/engine-behaviour-audit.md records each delivered behaviour as confirmed or as a closed difference with the check that exercises it, and the attributed test files cover the new and corrected behaviour. No test was removed or skipped, no documentation-reading test was introduced, and the QA and environment gates pass, so the review-only criteria (behaviour documentation and intact verification) are met by reading the diff.

## Requirements

- AC1/R1: one current task state, accepted/failed/cancelled final, pause non-final, passed states readable: pass — The record now keeps the ordered state history with entry moments; documented and exercised by the state-history and project-state checks.
- AC2/R2: interrupting a task stops it, removes it from the working list, marks and refuses its requirements, keeps produced work for the audit: pass — Cancellation, marked-document refusal and kept commit range are documented in the audit and covered by the task/cancellation checks.
- AC3/R3: retry/restart from a task's own requirements in any state with a visible resulting state; finished tasks do not delay the queue: pass — Any-status retry, restart and interrupted-run recovery checks are named in the audit evidence; the cancelled document refusal is consistent with R2.
- AC4/R4: one task at a time per project; a finished or interrupted task frees the next waiting task: pass — Ordering, cancellation and queue-draining checks are named and the audit states the next waiting task is offered immediately.
- AC5/R5: unattended queue drained to empty, then the project is not picked up until new work arrives: pass — Daemon queue-draining and wait behaviour is stated and exercised by the daemon checks.
- AC6/R6: failed tasks retried with strictly increasing waits and the next attempt time readable: pass — Backoff ladder recorded per task and reported by the project state; covered by increasing-wait and delayed-retry checks.
- AC7/R7: a paused task is never started, holds its project and its release stays unaudited or is handed to the controller; unplaceable work held with a stated reason: pass — Pause hold on the queue and the reason in the project state were closed as differences and are exercised by the paused-queue, paused-lifecycle, release-hold and blocked-state checks.
- AC8/R9: publication refused for a change set whose audit verdict is missing, unfinished or foreign: pass — Release-train checks and the audit record confirm the refusal.
- AC9/R10: an already published version is refused without touching its record, and the published version agrees with the reported outcome: pass — Closed as a difference and covered by the release-train version checks.
- AC10/R11: critical or major finding sends the change set back, a non-blocking failed audit publishes with findings in the report: pass — Release-train behaviour and its checks are recorded in the audit evidence.
- AC11/R12: completion follows checks, independent acceptable review and acceptance; automatic vs parked acceptance; failing check/review never completes: pass — QA, review, acceptance-order, automatic-acceptance and parked-acceptance checks are named.
- AC12/R13: an unusable model answer after asking again is an infrastructure interruption handed to the controller, not blamed on the change, with a record of where the run stopped: pass — The reviewer-interruption record was corrected to infrastructure and the reviewer-interruption check exercises it.
- AC13/R14: one answer per request worked from as text without requiring tool calls; unavailable answers asked for again: pass — Model checks cover the single-answer text path and the retry of unusable answers, including driver-served answers.
- AC14/R15: an unreadable answer ends the request with cause and next step while the open session answers the next message: pass — Closed for both the engine and its console; console checks compare each failure kind with the message and next step that follow.
- AC15/R16: cost recorded with the run — model calls and tokens reported, including cached share: pass — Stated in the behaviour documentation and exercised by the model checks.
- AC16/R17: every stated behaviour is exercised by the project's own verification and that verification passes: pass — Each stated behaviour maps to a named check; the QA and environment gates pass.
- AC17/R18: no existing verification removed, skipped or weakened, and no verification reads a documentation file (review-only): pass — No test removal was detected, the attributed tests are additive or behaviour-following, and none of the attributed verification reads a documentation file; documentation correctness is judged by reading, as required.
- AC18/R19: the stated behaviours, each with acceptance, are described as behaviour and outcome in the project's behaviour documentation (review-only): pass — docs/engine-behaviour.md states the behaviours with the acceptance by which each is judged in behavioural terms, and the audit document records each area as confirmed or as a closed difference with its evidence.

## Blocking

- none

## Test Removals

- none


