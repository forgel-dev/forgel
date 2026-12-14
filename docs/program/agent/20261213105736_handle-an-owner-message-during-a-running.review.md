# Task Review: Handle an owner message during a running release without interrupting the iteration

- Task: `20261213105736_handle-an-owner-message-during-a-running`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-14T00:05:46+00:00

## Summary

The current repository already contains the working behaviour this specification describes (a durable per-project queue of waiting owner messages, a chat router that keeps a user message instead of invoking the agent while a cycle holds the runtime lease, and a daemon that takes kept messages up at the next cycle boundary before the project's remaining work continues). The task's attributed change adds a real unit suite (tests/test_pending_messages.py) that drives the actual engine entry point, the real chat router, the real daemon loop and the real ledger on disk — covering arrival records, restart survival, ordering, exactly-once take-up, an undisturbed running cycle, acting against the recorded result, and continuation of remaining work — plus tests in tests/test_task_review.py and a scope fix in src/forgel/task_review.py that makes the reviewed change derive from the task's own commits and files only. The change is internally consistent, removes no test, adds no documentation check, and the specification declares no end-to-end scope for this engine-internal behaviour (its assumptions defer real-session proof to a later task), so unit evidence is the correct proof here. The only escalated file is the unrelated e2e fixture change, correctly left out of the commit.

## Requirements

- FR-1: an owner message sent during a working cycle is accepted at once, without waiting for or changing that cycle, and is kept with its text, sender, project and arrival moment.: pass — pending.queue_message writes project, session, actor, text and queued_at on arrival; chat keeps the message instead of invoking the agent while the runtime lease is held. Verified by test_a_message_sent_while_a_task_runs_is_kept_whole and test_the_chat_router_keeps_a_message_sent_during_a_cycle.
- FR-2: a kept message survives the engine stopping and starting again and is still waiting afterwards.: pass — Waiting messages are files under the project artifacts, read back from disk by a fresh ledger/layout. Verified by test_a_kept_message_is_still_waiting_after_a_restart.
- FR-3: a waiting message is taken up when the next working cycle begins and never later — not deferred to the end of the release or of the current task.: pass — The daemon loop takes waiting messages up at the start of a cycle even while the runtime lease is held; verified by test_two_kept_messages_are_taken_up_in_the_order_they_were_sent, test_the_boundary_acts_while_the_engine_holds_the_runtime_lease and test_the_remaining_work_continues_after_the_message_is_taken_up.
- FR-4: waiting messages are taken up in the order they were sent and a later message never overtakes an earlier one.: pass — Arrival-time file names order the queue; the test asserts the model is asked the first message before the second.
- FR-5: a message is taken up exactly once and never produces a second action.: pass — take_up moves the record out of the waiting queue before acting and settles it as taken. Verified by test_a_kept_message_is_taken_up_once_and_never_again (second cycle asks the model nothing new, one taken record).
- FR-6: a message arriving during a cycle neither stops, restarts, shortens nor aborts that cycle; the cycle reaches the same outcome.: pass — Keeping the message is a file write plus a reply; the running task record is compared before and after two messages and is unchanged (test_the_running_cycle_keeps_its_record_while_the_message_waits).
- FR-7: work already performed by the running cycle — steps, verification result, record and changes — stays in force and is neither rolled back nor repeated.: pass — The kept message touches only the waiting queue; the finished task's recorded result is preserved across the take-up (test_the_take_up_acts_on_the_result_the_cycle_recorded).
- FR-8: the message is acted on only after the running cycle has finished and its result is recorded, decided against that result.: pass — Take-up happens in the daemon cycle boundary, not inside the running cycle; the acted-on task is changed while the already-recorded finished task stays identical.
- FR-9: after the message is taken up the release continues with its remaining work instead of stopping.: pass — After the queue is drained the daemon runs the project's pending task (test_the_remaining_work_continues_after_the_message_is_taken_up asserts the task starts and the queue is empty).
- AC-1..AC-4: arrival record with text/sender/project/moment, restart survival, next-cycle take-up, and send order.: pass — Covered by the queue, restart, ordering and boundary tests in tests/test_pending_messages.py.
- AC-5..AC-8: exactly-once take-up, unchanged outcome of the running cycle, nothing repeated or undone, action decided against the recorded result.: pass — Covered by the once-only, undisturbed-cycle and recorded-result tests.
- AC-9: after a mid-release message is taken up the release still holds its remaining work and continues.: pass — Covered by the continuation test; the take-up happens inside the release work loop, before the remaining task is started.
- Scope constraint: no interrupting or aborting of a running cycle, no client, roadmap, answer-content or release-versioning work.: pass — Nothing in the change stops or restarts running work, and no client, roadmap, prompt-content or release-version behaviour is touched.
- Change scope and commit hygiene: one coherent change, needed files present, no unrelated, temporary, debug or generated file committed.: pass — The committed change is the own-change review scope (src/forgel/task_review.py) with its tests (tests/test_task_review.py) plus the pending-message suite (tests/test_pending_messages.py); these belong together as the task's proof and review attribution. The unrelated e2e fixture edit (tests/e2e/run_release_session_e2e.py) was correctly left escalated and uncommitted.
- No weakened or deleted tests; no test or guard added for documentation text.: pass — No test removal was detected in the attributed commits and no documentation-reading check is added; the new tests exercise real engine paths (entry, chat router, daemon loop, ledger).
- End-to-end scope: the specification declares none for this engine-internal behaviour, so unit tests are the correct proof.: pass — The spec's End-to-end Scope is empty and its assumptions defer real-session verification to the milestone's later proof task; the task therefore needs no e2e run, and the escalated e2e change is not part of it.
- Documentation accuracy (review-only): no stale or volatile implementation detail introduced.: pass — Only docstrings and reviewer-prompt prose changed; they state behaviour and attribution rules, not volatile internals or timing.

## Blocking

- none

## Test Removals

- none


