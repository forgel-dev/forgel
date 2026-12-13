# Task Review: Review the delivered review-is-the-last-stage behaviour

- Task: `20261212203809_review-the-delivered-review-is-the-last-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T00:26:52+00:00

## Summary

The attributed change implements D-120 end to end in the engine. A green review now finishes the task directly: the acceptance stage (`accept_task`, `_set_acceptance`, `await_acceptance`), the controller accept/reject gate in the daemon and the acceptance-pending resume branch are removed, the console and planner stop keying progress on acceptance, and a task parked in the old waiting state is swept to finished by the new `accept_parked_green_tasks` and by mapping a legacy `acceptance` resume stage onto `review`. Routing of leftover changes stays separate from completion (escalation_routing finishes the source task and resumes the owning task; an unowned path reaches the controller with no task created), the owner's confirmation is documented and implemented as a record rather than a gate, no acceptance-related configuration remains in the settings or project config, and the removed tests are each replaced by a named test that is present in the change and asserts the new behaviour. QA and the repository test command pass on the full tree. Documentation updates in README.md and PLAN.md accurately describe review as the last stage and add no volatile implementation detail.

## Requirements

- A task whose checks and independent review pass reaches finished directly from review, with no acceptance stage, owner sign-off or acceptance gate.: pass — The acceptance code path (`_set_acceptance`, `accept_task`, `await_acceptance`, the daemon's `accept` gate) is deleted; review completion writes the finished state directly.
- A task whose review already passed but which is still held in a waiting acceptance state becomes finished rather than staying in that wait.: pass — `accept_parked_green_tasks` converts parked green tasks, and `_run_task` maps a legacy `acceptance` resume stage onto `review` instead of returning a waiting state.
- The owner's confirmation of a finished task is recorded as its own record and never changes the finished state, change set or delivered result.: pass — `confirm_complete` remains the record path; console's `_task_has_acceptance` is retained as a look-up of that recorded confirmation rather than a gate.
- No acceptance policy or acceptance-related configuration for task completion exists, and no configuration can reintroduce a waiting acceptance step.: pass — `config.py` and `project_config.py` carry no acceptance setting; the removed code was the only reader of a human-acceptance gate, so no value can bring it back.
- A failing check or failing independent review leaves the task unfinished and returned to work, independently of any acceptance-related configuration.: pass — `reject_task` now records the rejection and returns the work to implementation; the failure/park paths no longer consult an acceptance setting.
- A leftover change outside a reviewed task's change set is routed to the owning task, which continues, while the reviewed task stays finished and never returns to a wait.: pass — `escalation_routing` routes by recorded change set, marks the source finished and resumes the owner at implementation; exercised by tests in `tests/test_escalation_routing.py`.
- A change no task owns stays in the escalation and reaches the controlling agent; routing never creates a task.: pass — The router leaves unowned paths in the escalation and only reports them; no creation path exists in `escalation_routing.py`.
- Acceptance checks AC-1 to AC-4 judged by the repository test gate.: pass — QA and the task test command pass; the named replacements (`test_a_green_review_finishes_the_task_without_a_wait`, `test_a_stale_escalation_does_not_keep_a_green_task_waiting`, `test_a_green_review_pushes_the_finished_task`, `test_a_finished_release_task_is_reported`, `test_a_retry_of_a_green_review_never_leaves_it_waiting`) are present in the attributed change, so no test was weakened by removal without a replacement.
- Documentation updates describe the new behaviour and add no volatile implementation detail.: pass — README.md, PLAN.md, console and runtime-op docstrings state that review is the last stage; no timings, file layout or internal structure details were introduced.
- No unrelated, temporary, debug or generated file is part of the change.: pass — The attributed set covers only engine modules, their tests and the two documents; the uncommitted control artifacts are left outside the task's change set.

## Blocking

- none

## Test Removals

- line:def test_a_stale_escalation_does_not_block_acceptance(self) -> None:

- tests/test_tasks.py::TasksTest::test_retry_leaves_an_acceptance_pending_task_alone: replaced -> tests/test_tasks.py::TasksTest::test_a_retry_of_a_green_review_never_leaves_it_waiting
- tests/test_task_review.py::TaskReviewTest::test_process_requires_acceptance_after_a_green_review: replaced -> tests/test_task_review.py::TaskReviewTest::test_a_green_review_finishes_the_task_without_a_wait
- tests/test_task_review.py::TaskReviewTest::test_a_stale_escalation_does_not_block_acceptance: replaced -> tests/test_task_review.py::TaskReviewTest::test_a_stale_escalation_does_not_keep_a_green_task_waiting
- tests/test_task_review.py::TaskReviewTest::test_acceptance_pushes_the_commit_to_the_remote: replaced -> tests/test_task_review.py::TaskReviewTest::test_a_green_review_pushes_the_finished_task
- tests/test_console.py::ConsoleTest::test_a_release_task_is_reported_only_when_accepted: wrong -> tests/test_console.py::ConsoleTest::test_a_finished_release_task_is_reported
