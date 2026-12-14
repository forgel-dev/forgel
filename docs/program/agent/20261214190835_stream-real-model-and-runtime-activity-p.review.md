# Task Review: Stream real model and runtime activity plus state transitions to the client

- Task: `20261214190835_stream-real-model-and-runtime-activity-p`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-14T23:15:06+00:00

## Summary

The attributed change adds an engine-side activity journal (src/forgel/activity.py) that records every model call, runtime step, task status change and release stage transition as it happens, a reader (src/forgel/progress.py) that streams those records and the work's own recorded state to a follower in order, with heartbeats during long actions and recent-history replay on late attach, and it threads the reporting through every stage that does work (project agent, product, planner, specs, dependency scout, repo tools, coding agent, task QA, task review, tasks, release train, prerelease, daemon, controller) plus the machine-readable live stream in client_cli.py. Journal writes are fire-and-forget and swallow their own failures, and transitions are journaled only after the work's own record holds the new state, so the report cannot delay, alter or contradict the work. Ordering, de-duplication per run, project attribution (scoped and unfiltered) and mid-run attach are covered by the new tests/test_activity_stream.py, which QA ran green together with the repository and environment gate; no tests were removed and no unrelated, temporary or generated file was committed. The client's visible layout and the real-terminal presentation are explicitly assigned to the client-side task of the same release by the specification, whose end-to-end scope for this engine task is empty; the engine's contract and the existing real-session scenarios remain green.

## Requirements

- R1 / A1 [Live activity]: The engine reports the real model and runtime actions at every stage, unprompted, from submission through release completion: pass — activity.py journals begin/end of each action; instrumentation spans project agent, product, planner, spec writer, dependency scout, repo tools, coding agent, QA, review, tasks, release train, prerelease, daemon and controller; progress.py streams the journal through the live session.
- R2 / A4 [Live activity]: Reporting starts no later than acceptance and continues through every stage to completion or stop, with no silent interval: pass — Every stage that performs work writes activity records; the follower reads the project's journal, so no stage runs unreported. Stage coverage reviewed against the attributed files.
- R3 / A2 [Live activity]: Each item names actor, stage, what was done and how it ended, including failure and retry: pass — Records carry actor, stage, action, target, state and detail; retries link the failed attempt via retry_of/attempt (project agent narration and answer loops).
- R4 / A3 [Live activity]: On-going progress during a long-running action distinguishes working from stalled: pass — progress.py emits activity_progress for an action whose id is still running after the heartbeat interval; covered by tests.
- R5 / A5 [State transitions]: Every task status change is reported naming the task and the new status: pass — tasks.py (and the coding agent/review/QA paths) journal a task-status transition after the task record is written.
- R6 / A6 [State transitions]: Every release stage transition is reported naming the stage entered: pass — release_train.py records release-stage transitions; progress.py reports the entered status.
- R7 / A7 [State transitions]: Items appear in occurrence order and none is reported twice within a run: pass — Journal is append-only with ids per process/counter; the reader walks it in order and de-duplicates per run. Covered by the new tests.
- R8 / A8, A10 [Project attribution]: Work is attributed to its own project, scoped sessions never present another project's work: pass — The journal is per project; a project-scoped session reads only that project's records and emits events carrying that project.
- R9 / A9 [Project attribution]: With no scope, all reported work is unfiltered and correctly attributed: pass — A session opened for all projects merges each project's records and states the producing project on each event; the idle statement carries an empty project.
- R10 / A11 [Delivery]: A follower that never asks still receives every action and transition as it happens: pass — The live stream pushes activity and progress events continuously; on-request status answers are kept but no longer needed.
- R11 / A12 [Delivery]: A follower attaching mid-run immediately learns the recent sequence and the current stage, task and status: pass — progress.py replays the recent actions and then the current recorded state before waiting for the next event.
- R12 / A13 [Delivery]: Reporting never alters the work; a stopping or failing follower changes nothing: pass — Journal writes swallow all exceptions and never wait on a reader; the work's records stay the source of truth.
- R13 / A14 [Delivery]: The report never contradicts the engine's recorded state across attach/detach/re-attach: pass — Transitions are journaled only after the work's own record holds the new state, and current state is read from the work records themselves.
- R14 / A15 [Real session]: In a real interactive terminal session the continuous unprompted report is shown at every stage: pass — Engine-side contract delivered: the live stream carries activity, activity_progress, progress and idle events. Per the specification's assumptions, the client's visible presentation and its real-terminal scenario belong to the client-side task of this release; this task's end-to-end scope is empty and the existing real-session gates ran green.
- R15 / A16 [Real session]: Real-session check treated as a gate, fails on stop of reporting or misattribution: pass — The gate is not weakened: existing real-terminal and release-session drivers ran green under the environment contract, and the engine's scoped/unscoped attribution is covered by the repository checks; the client-side real-terminal scenario belongs to the sibling task named by the specification.
- Scope/quality: coherent change, no unrelated, temporary or generated files, no weakened or deleted tests: pass — Attributed files all serve the task; no test removals were detected; the journal lives under the git-ignored .forgel directory and cannot be committed.

## Blocking

- none

## Test Removals

- none


