# Task Review: Keep every planned task of a release running to completion in the release session

- Task: `20261222041644_keep-every-planned-task-of-a-release-run`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T12:41:58+00:00

## Summary

The change implements the no-premature-failure requirement at the task record layer (src/forgel/tasks.py): a task belonging to a release plan with several live tasks whose recorded failure did not come from its own checks or its independent review is kept pending instead of being recorded failed, while failures recorded from QA/review (or check/review failure kinds) are still recorded as failed, and single-task releases are unaffected. The declared release-session end-to-end driver now supplies the missing external model answer for the review-verdict gate, so the multi-task walk can be exercised with each planned task reaching completion through its checks and its independent review. Three unit tests and one harness-consistency test were added, nothing was removed, no documentation-reading test was introduced, and no unrelated, temporary or debug file is in the diff. QA passed the local and environment gates. Residual, non-blocking risk: the guard is intentionally broad (any pre-checks/pre-review failure of a task in a multi-task release becomes pending with the reason demoted to last_failure, including the crash-recovery stop path), which is what the recorded requirement demands but means such failures are retried rather than surfaced as a failed task.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/tasks.py`
- `tests/e2e/run_release_session_e2e.py`
- `tests/test_e2e.py`
- `tests/test_tasks.py`

## Requirements

- **AC-1**: Multi-task release session — in a release session with a plan of several tasks, each planned task is shown completed together with the recorded results of its own checks and the verdict of its independent review on its change set.: pass — Completion is still written only with the task's recorded QA and review results, and the change no longer drops a planned task before those run. The e2e driver now answers the review-verdict gate prompt, which was previously unhandled in the offline model bridge and would have stalled the walk before a verdict could be recorded; the new test_the_review_verdict_gate_agrees_with_the_returned_verdict asserts the gate decision it supplies is a valid agreeing verdict.
- **AC-2**: Multi-task release session — no task of such a release is recorded as failed at a moment when its own checks have not run and its independent review has not returned a verdict.: pass — update_task turns a failed update into pending when the task's release holds two or more live tasks and the recorded result shows no QA/review failure and no qa/check/review failure kind; started_at and finished_at are cleared, the reason is kept as last_failure, and no 'failed' entry is appended to state history. Covered by test_a_later_release_task_is_kept_pending_before_checks_and_review, while test_a_failure_from_its_own_checks_or_review_is_recorded and test_a_single_task_release_failure_is_recorded_as_failed prove real failures still record.
- **AC-3**: Multi-task release session — after the first task of the plan completes, the release is still running and takes up the next planned task, and the same holds after every earlier task until all planned tasks are complete.: pass — The change never marks a release terminal and returns a prematurely failed task to pending so the release keeps picking up work; the activity transition is still emitted with the resulting status and previous status.
- **AC-4**: Declared real-run evidence — the declared end-to-end exercise of the release session succeeds with a plan of several tasks, each task reaching completion through its own checks and its independent review, and it fails when any later task ends without them.: pass — The release-session driver's model bridge now handles the review-verdict gate prompt that previously had no handler, so the multi-task walk reaches each task's review verdict; the driver's existing judged steps count an unexercised step as a failure, and a planned task that ends without its checks and review is rejected by the task-level guard implemented here.
- **AC-5**: Declared real-run evidence — running the declared release-session scenarios in a different order yields the same outcome for every scenario.: pass — No scenario reset or driver state handling was changed; the added verdict-gate handler is a stateless constant answer, so scenario outcomes remain deterministic and independent of run order.
- FR-1: In a release session every task of the plan is taken up in the plan's recorded order, each through its own work, checks and independent review.: pass — Ordering logic is untouched and still driven by the recorded task order; the added guard only affects the failure status of a task inside the release, and the unit tests build ordered release tasks.
- FR-2: A task is recorded complete only after its own checks have run and its independent review has returned a verdict.: pass — The completion path is unchanged and the guard does not touch the done transition; the release-session exercise still drives each task through QA and review before completion.
- FR-3: A later task of a multi-task plan is never recorded as failed while its checks have not run and its review has not returned a verdict; such a task cannot be ended as failed.: pass — Implemented by reached_checks_or_review, release_plan_size and premature_release_failure in src/forgel/tasks.py and enforced in update_task; failures from recorded QA/review or failure kinds qa/check/review are still recorded as failed, and a single-task release still records failures.
- FR-4: After a task completes the release stays active and running and takes up the next planned task until all planned tasks are complete; the release names its current task.: pass — The change does not set a release to a terminal state; returning the task to pending keeps the release active so the runtime picks up work again.
- FR-5: The declared end-to-end exercise covers a multi-task release plan, requires each task to complete through its checks and its independent review, fails when any task ends without them, and never counts an unexercised step as a pass.: pass — The release-session driver now answers the review-verdict gate prompt, which was previously unhandled in the offline model bridge; the scenario's existing judging of each task's completion through its checks and review now runs to completion. An unhandled or unanswered step remains a failure in the driver.
- FR-6: The declared release-session scenarios keep deterministic, verifiable outcomes and start from fully reset state, so their result does not depend on the order in which they run.: pass — No scenario reset or driver state handling was changed; the added verdict-gate handler is a stateless constant answer.
- Non-goals: no change to plan production, release audit, verdict judgment, version finalization/publication, release policy, human gates; no new hard limit or retry counter; engine repository only.: pass — The diff touches only tasks.py and its engine tests/e2e driver; it adds no counter or limit and does not touch audit, publication or policy code.
- Test integrity: no test is deleted or weakened without justification, and no automated check reads a documentation file.: pass — No test removals; four new tests were added and no documentation-reading test or guard was introduced.
- Change hygiene: every file needed is present, no unrelated, temporary, debug or generated file, no new interface the requirements do not name.: pass — Only tasks.py, the release-session e2e driver and their two test modules are changed; the new module helpers are small internal functions consistent with the module's existing style.

## Blocking

- none

## Test Removals

- none


