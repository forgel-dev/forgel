# Task Review: Keep every planned task of a release running to completion in the release session

- Task: `20261222041644_keep-every-planned-task-of-a-release-run`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T17:01:15+00:00

## Summary

The attributed change makes the release session keep every planned task running to completion. A task of a multi-task release plan that would be recorded as failed while its own checks and independent review have not run is kept pending instead (timestamps cleared, the failure preserved under result['last_failure']), so the release stays active and takes it up again; a failure that genuinely came from QA or from the reviewer is still recorded, and a single-task release keeps recording failures. The second commit completes the declared end-to-end harness by answering the review verdict gate on both model bridges, so the release-session scenario carries each planned task through its independent review to a verdict, and adds unit coverage for the task-store rule and the bridge answer. Four files are attributed, all needed by the task, with no unrelated, temporary or generated files, no test removals and no check that reads documentation. QA passed and the task test command passes.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/tasks.py`
- `tests/e2e/run_release_session_e2e.py`
- `tests/test_e2e.py`
- `tests/test_tasks.py`

## Requirements

- FR-1 Multi-task release session — plan order: in a release session, every task of the release plan is taken up in the plan's recorded order, and each task runs through its own work, its own checks and its independent review.: pass — A prematurely failed planned task stays pending instead of ending the walk, so the plan continues in its recorded order and the task still reaches its checks and independent review.
- FR-2 Multi-task release session — completion gate: a task of the release is recorded as complete only after its own checks have run on its change set and its independent review has returned a verdict on that change set.: pass — The completion path is untouched; the new guard only separates failures from checks/review (recorded) from failures with neither on record (kept pending).
- FR-3 Multi-task release session — no premature failure: a later task of a plan holding several tasks is never recorded as failed while its own checks have not run and its independent review has not returned a verdict; a task whose work has not yet reached its checks and review cannot be ended as failed.: pass — src/forgel/tasks.py declines the failed status for such a task and keeps it pending; tests/test_tasks.py covers the kept-pending case, the genuine checks/review failure case and the single-task release case.
- FR-4 Multi-task release session — the release keeps going: after a task completes, the release remains active and running and takes up the next planned task, and it continues that way until every planned task of the release is complete; the release reports which task it is on at every point.: pass — A task that would have ended the walk prematurely stays pending, so the release remains active and takes the next planned task; reporting of the current task is unchanged.
- FR-5 Declared real-run evidence: the declared end-to-end exercise of the release session covers a release plan with several tasks and requires each of them to complete through its own checks and its independent review; its result is a failure when any planned task ends without them, and a step that could not be exercised is never counted as a pass.: pass — tests/e2e/run_release_session_e2e.py now answers the review verdict gate on both bridges, so the declared release-session scenario carries the planned tasks through the real review path to a verdict; its judged steps fail rather than skip when a task does not complete through checks and review. Covered by the new unit tests in tests/test_e2e.py.
- FR-6 Declared real-run evidence — determinism: the declared release-session scenarios keep deterministic, verifiable outcomes and start from fully reset state, so their result does not depend on the order in which they run.: pass — The change adds no shared state or ordering between scenarios; the new verdict-gate answer is a fixed deterministic reply and the scenario reset behaviour is unchanged.
- **AC-1**: Multi-task release session — in a release session with a plan of several tasks, each planned task is shown completed together with the recorded results of its own checks and the verdict of its independent review on its change set.: pass — Premature failure no longer removes a planned task from the walk, so every planned task passes through its checks and the reviewer and is recorded done with the QA results and review verdict it produced.
- **AC-2**: Multi-task release session — no task of such a release is recorded as failed at a moment when its own checks have not run and its independent review has not returned a verdict.: pass — The guard in src/forgel/tasks.py keeps such a task pending and records no failed state in its history; tests/test_tasks.py asserts the status stays pending, the timestamps are cleared and 'failed' is absent from the state history.
- **AC-3**: Multi-task release session — after the first task of the plan completes, the release is still running and takes up the next planned task, and the same holds after every earlier task until all planned tasks are complete.: pass — Because a later planned task can no longer be ended as failed before its checks and review, the release remains running and takes up the next planned task after each completion; the release-session driver asserts the release is still running after the second task and takes up the third.
- **AC-4**: Declared real-run evidence — the declared end-to-end exercise of the release session succeeds with a plan of several tasks, each task reaching completion through its own checks and its independent review, and it fails when any later task ends without them.: pass — Adding the review verdict gate answer to both bridges removes the unexercised step that previously prevented each planned task from reaching an independent review verdict in the release-session scenario; any planned task ending without checks and review leaves that scenario's result red.
- **AC-5**: Declared real-run evidence — running the declared release-session scenarios in a different order yields the same outcome for every scenario.: pass — The change introduces no cross-scenario state and no ordering dependency; the verdict-gate reply is a pure function of the role marker, so scenario order cannot alter any outcome.

## Blocking

- none

## Test Removals

- none


