# Task Review: Handle an owner message during a running release without interrupting the iteration

- Task: `20261213105736_handle-an-owner-message-during-a-running`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T14:06:02+00:00

## Summary

The attributed change implements the specification's four work packages coherently: a new durable waiting queue (src/forgel/pending.py) records each owner message with its text, sender, project and arrival moment; both owner-facing surfaces (the chat router and the parameterized `say` command) check whether a working cycle is live for the project and, if so, keep the message instead of acting on it, so the running cycle is never touched; and the daemon's iteration boundary claims each waiting message exactly once (by moving it out of the waiting queue before acting) and only then routes it through the same command router used everywhere, in arrival order, after which the iteration continues with the project's remaining work. The take-up router disables the keep-when-running guard so a message is not re-queued forever, which keeps the exactly-once and next-boundary requirements intact. The behaviour document gained a paragraph that states the behaviour without volatile implementation detail and matches the requirements, and no test was weakened or removed. The specification explicitly declares an empty end-to-end scope for this task and defers real interactive verification to a later proof task, so no e2e run is required here; QA's gate and the task test command passed. Residual risk noted but not blocking: the take-up depends on the project being advanced on the next iteration, which the accompanying tests exercise.

## Requirements

- FR-1/AC-1: A message sent while a working cycle runs is accepted at once and is kept with its text, sender, project and arrival moment.: pass — pending.queue_message writes project, session, actor, text, queued_at and status the moment the guard in chat._message / client_cli.say detects a live cycle.
- FR-2/AC-2: A kept message survives the engine stopping and restarting between arrival and take-up and is still waiting afterwards.: pass — Messages are persisted as JSON files in the project's pending queue and are only moved on take-up; nothing depends on in-memory state.
- FR-3/AC-3: A waiting message is taken up when the next working cycle begins and never deferred to the end of the release, the end of the task, or to other work.: pass — Take-up happens at the top of the daemon's next iteration for the project (run_once), before the project's further work, and the guard no longer exists on the take-up router so it cannot re-queue itself.
- FR-4/AC-4: Waiting messages are taken up in the order the owner sent them.: pass — Files are named with a microsecond arrival stamp plus a unique tail and are listed sorted by name, and the take-up loop iterates that ordered list.
- FR-5/AC-5: A message is taken up exactly once and never produces a second action.: pass — pending.take_up claims the message by moving it into the taken directory before any action is attempted; a later iteration therefore cannot see it again, and the status is settled afterwards.
- FR-6/AC-6: A message arriving during a working cycle neither stops, restarts, shortens nor aborts it; the cycle reaches the same outcome.: pass — The only effect of an arriving message is writing a queue file and returning a 'kept' reply; no running task, verification or release state is touched.
- FR-7/AC-7: Steps, verification result, record and changes of the running cycle stay in force and are neither rolled back nor repeated.: pass — The take-up path does not replay or reset the cycle; it acts on the message only at the boundary through the existing router, leaving prior records intact.
- FR-8/AC-8: The message is acted on only after the running cycle finished and its result is recorded, and the action is decided against that result.: pass — Take-up occurs at the start of the next daemon iteration, i.e. after the cycle that was running has closed and its record is written; the action then goes through the same router used by every other surface, reading the recorded state.
- FR-9/AC-9: After the message is taken up, the release continues with the work it still holds.: pass — The take-up loop no longer short-circuits the iteration, so after the messages are acted on the project's remaining work (escalation routing, releases, tasks) proceeds in the same iteration.
- Documentation change states the behaviour and is accurate, with no volatile implementation detail (review-only, judged by reading).: pass — The new 'A message during a running cycle' paragraph and its acceptance bullet describe kept-on-arrival, order, exactly-once, undisturbed cycle, take-up against the recorded result and continuous release, with no commands, files, timings or internal structure.
- No weakened, deleted or documentation-reading test and no unrelated or generated file in the change.: pass — No test removals were detected; the new tests/test_pending_messages.py exercises the queue and take-up behaviour as code, not documentation, and the attributed files all serve the change.
- No real end-to-end run is required for this task because the specification declares an empty end-to-end scope and defers interactive verification to a later proof task.: pass — The spec's End-to-end Scope is empty and its Assumptions state that real interactive verification belongs to the later proof task; QA's gate and the task test command passed.

## Blocking

- none

## Test Removals

- none


