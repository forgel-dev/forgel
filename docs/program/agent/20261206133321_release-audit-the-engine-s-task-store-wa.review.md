# Task Review: Release audit: The engine's task-store, watchdog, release-train, task-review, controller and mo

- Task: `20261206133321_release-audit-the-engine-s-task-store-wa`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-06T17:04:12+00:00

## Summary

The attributed change is a coherent release-audit contribution: it adds the missing engine behaviours and the documentation that states them. `src/forgel/tasks.py` now records a `state_history` alongside the single current status, initialized at creation and capped defensively; `src/forgel/daemon.py` gains a hold-reason helper so the project state conveys why work is held back and reports a paused task; `docs/engine-behaviour.md` and `docs/engine-behaviour-audit.md` state the paused/blocked/history behaviours as outcome and record the differences closed; `CHANGELOG.md` matches the new wording. New verification was added in `tests/test_tasks.py` (state history, paused-queue) and `tests/test_task_review.py`, no existing verification was removed, skipped or weakened, and no test reads a documentation file. Documentation is text and is consistent with the stated behaviour. The QA verdict passed and the environment gate passed, so the repository test command exercising these behaviours is green.

## Requirements

- R1 — one current state per task record, accepted/failed/cancelled final, pause non-final, passed states readable afterwards: pass — create_task initializes state_history and update_task appends entries; documented in engine-behaviour.md.
- R2 — interrupting stops the task, leaves the working list, marks and refuses requirements, keeps produced work: pass — Existing cancellation/refusal/commit-range behaviour retained; audit doc records it and named checks cover it.
- R3 — retry/restart from requirements in any state, with visible resulting state: pass — retry_task/restart accept any status; documented and exercised by any-status, paused and restart checks.
- R4 — one task at a time, finished/interrupted never delays next waiting task: pass — Queue ordering retained; audit doc cites cancellation-leaves-next-free and queue-draining checks.
- R5 — unattended queue advances to empty then waits, project not repicked until new work: pass — Daemon iteration behaviour retained; documented and covered.
- R6 — failed task retried on increasing-wait schedule, next attempt time readable: pass — Backoff ladder and retry moment retained, surfaced via project_state and task record.
- R7 — paused task never started, project does not advance past it, release held, only retry/rework/restart lifts: pass — daemon project_state reports 'task paused'; audit doc records the pause-queue difference closed with a paused-queue check.
- R8 — work the engine cannot place is held back with stated reason in project state: pass — daemon _hold_reason/_held_back_state produce 'task blocked: <reason>' for both shown task and queue-stopping hold.
- R9 — release advances only after all tasks accepted and change set audited; refuse missing/unfinished/foreign audit verdict: pass — Release-train publication guard retained; audit doc records it delivered.
- R10 — already published version refused before record/history touched; published version matches reported outcome: pass — Audit doc records the immutability refusal and version/outcome agreement.
- R11 — critical/major finding returns change set to work; failing audit without blocking finding publishes with findings: pass — AUDIT_PROMPT and release-train handling reflect this; documented as behaviour.
- R12 — completion order checks, independent review, acceptance; auto/manual/parked and failing check/review never completes: pass — task_review pipeline retained; audit doc cites QA, review, acceptance-order, auto- and parked-acceptance checks.
- R13 — no usable model answer after retry ends as infrastructure interruption handed to controller, record says where stopped: pass — Documented and covered by interrupted-run recovery checks.
- R14 — one answer per request, worked as text without tool calls, deployment chooses endpoint/credentials: pass — Model client behaviour retained; documented in engine-behaviour and CHANGELOG.
- R15 — unavailable/unusable answer asked again; unreadable answer ends request with cause/next step, session stays open: pass — Documented; audit doc records the unreadable-answer difference closed with console checks.
- R16 — cost recorded per run: model calls and tokens including cache share: pass — Documented in behaviour doc and CHANGELOG.
- R17 — every stated behaviour exercised by project verification so a regression turns it red, and it passes: pass — New state-history, paused-queue, hold-reason and retry checks added; QA and environment gate pass.
- R18 / AC17 — no existing verification removed, skipped or weakened, and none reads documentation: pass — Test-removal report shows none; added tests (test_tasks.py, test_task_review.py) do not read documentation.
- R19 / AC18 — stated behaviours described with acceptance as behaviour/outcome in behaviour documentation: pass — engine-behaviour.md lists paused state, history readability, pause hold, hold reason; engine-behaviour-audit.md records closed differences against named checks; read only, no test required.

## Blocking

- none

## Test Removals

- none


