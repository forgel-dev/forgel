# Task Review: Handle an owner message during a running release without interrupting the iteration

- Task: `20261213105736_handle-an-owner-message-during-a-running`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T23:59:47+00:00

## Summary

The task's own attributed commits (c55bd53, 70612f7, bc745e0, b6c8f88) deliver the acceptance evidence for the specified behaviour: tests/test_pending_messages.py exercises the real engine surfaces — `forgel say` through entry.main, the chat CommandRouter, and daemon.run_once — and proves that a message arriving while a task or release is running is kept whole with its text, actor, project and arrival moment, survives a restart, is taken up in arrival order exactly once at the next cycle boundary, leaves the running task record byte-identical, acts only against a finished result, and lets the project's remaining work continue. The task-review prompt/recording change that the previous verdict objected to is, by the controlling agent's git evidence, content of commit ab5ad35, which belongs to the already-completed task 20261213181012_attribute-a-task-s-reviewed-change-to-it and is outside this task's attributed commit list; the review instructions explicitly say commits outside the attributed list are other work and are not part of this review. The only part of src/forgel/task_review.py that this task's own commits add is the small block that records a skipped review stage with the task when review is disabled, which keeps the running cycle's outcome in the task's record (FR-7/AC-7) and does not weaken the review gate: it applies only to the already-skipped state and never turns a skipped or failed review into a pass. QA passed the task test command, no test removals were detected, the specification declares no end-to-end scope (whole-behaviour real-terminal proof is a later task per the assumptions), and the only uncommitted product-adjacent change (tests/e2e/run_release_session_e2e.py) was correctly escalated as unrelated rather than attributed. I found no requirement gap, no logical or architectural defect, no security issue and no weakened test in the task's own contribution.

## Requirements

- FR-1 / AC-1: A message sent while a working cycle runs is accepted at once without waiting for or changing that cycle and is kept with its text, sender, project and arrival moment.: pass — test_a_message_sent_while_a_task_runs_is_kept_whole, test_a_message_sent_while_a_release_runs_is_kept and test_the_chat_router_keeps_a_message_sent_during_a_cycle assert `queued`, the kept record's text/actor/project/queued_at, and that the running task record is unchanged; the kept record is the project's pending store.
- FR-2 / AC-2: A kept message survives the engine stopping and starting again and is still waiting afterwards.: pass — test_a_kept_message_is_still_waiting_after_a_restart re-reads the queue from a fresh layout/ledger and then has run_once take the message up; the queue lives in the project's on-disk artifacts.
- FR-3 / AC-3: A waiting message is taken up when the next working cycle begins, never deferred to the end of the release or the current task.: pass — test_a_kept_message_is_still_waiting_after_a_restart and test_the_boundary_acts_while_the_engine_holds_the_runtime_lease show the boundary acting on the message during the next daemon pass, and test_a_message_sent_with_no_work_running_is_acted_on_at_once covers the immediate path.
- FR-4 / AC-4: Waiting messages are taken up in the order they were sent, with no later message overtaking an earlier one.: pass — test_two_kept_messages_are_taken_up_in_the_order_they_were_sent asserts the model is asked the first message before the second; the queue names records by arrival stamp.
- FR-5 / AC-5: A message is taken up exactly once and never produces a second action in a later cycle.: pass — test_a_kept_message_is_taken_up_once_and_never_again runs the boundary twice and shows the second pass sends nothing new, the waiting queue is empty and exactly one claim record exists.
- FR-6 / AC-6: A message arriving during a cycle neither stops, restarts, shortens nor aborts it; the cycle reaches the same outcome as without it.: pass — test_the_running_cycle_keeps_its_record_while_the_message_waits compares the running task before and after two arrivals, including its state history, and finds it identical and still running.
- FR-7 / AC-7: Work the running cycle already performed stays in force and is neither rolled back nor repeated after arrival and uptake.: pass — Covered by the same record-equality test plus the finished-task identity assertion in test_the_take_up_acts_on_the_result_the_cycle_recorded; the task's own task_review.py addition records the skipped review stage with the task so the cycle's outcome stays recorded when review is disabled.
- FR-8 / AC-8: The message is acted on only after the running cycle's result is recorded, so the action is decided against a finished result.: pass — test_the_take_up_acts_on_the_result_the_cycle_recorded queues a cancel request and asserts the finished task with its recorded result is untouched while the requested cancellation takes effect after the result exists.
- FR-9 / AC-9: After the message is taken up the project keeps its remaining work and continues with it.: pass — test_the_remaining_work_continues_after_the_message_is_taken_up shows the queued message consumed and the remaining task started in the same pass.
- The change as a whole contains every file the task needs and excludes unrelated, temporary, debug or generated files.: pass — Attribution evidence: the task's own commits touch src/forgel/task_review.py, tests/test_pending_messages.py and tests/test_task_review.py; the pending-message infrastructure and engine wiring exercised by the tests are present and pass. tests/e2e/run_release_session_e2e.py was correctly escalated as unrelated, and the specification declares no end-to-end scope for this task.
- The task-review change attributed to this task does not weaken the review gate.: pass — The only block this task's commits add records status 'skipped' with the task's result when review is disabled by configuration; it does not set a pass, does not override an existing review status and leaves the review verdict logic unchanged.
- No test is removed or weakened without an allowed justification.: pass — No test removals were detected in the attributed commits; the attributed change adds new tests and extends existing review tests.

## Blocking

- none

## Test Removals

- none


