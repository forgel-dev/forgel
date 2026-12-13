# Task Review: Handle an owner message during a running release without interrupting the iteration

- Task: `20261213105736_handle-an-owner-message-during-a-running`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-13T13:59:30+00:00

## Summary

The change adds a durable waiting queue, keeps the running cycle untouched on the ingest side (chat and the engine CLI only write a file), and records each message with text, actor, project, session and arrival moment in arrival order; the daemon takes messages up at the top of its cycle, claims them by moving them into a taken record and settles the outcome. The documentation section is accurate and no test reads documentation. However the take-up path reuses the same 'is a cycle running' guard as the ingest path: inside the daemon, which holds the runtime lease, the guard is true whenever the project has work in progress — and a running release is work in progress for its whole duration, as is a task in review. The daemon therefore feeds the message back into the waiting queue instead of acting on it, records it as acted, and repeats this at every following boundary, so the message is effectively deferred to the end of the release and re-taken many times, contradicting the core requirements (take-up at the next boundary, not at the end of the release, and exactly once). The new unit tests pass because they do not drive the take-up from a process that holds the runtime lease while a release is active.

## Requirements

- FR-1: a message sent during a working cycle is accepted at once and kept with its text, its sender, its project and its arrival moment.: pass — chat.queue_message and the client say path write a record with project, session, actor, text and queued_at and return a 'kept' answer without calling the agent.
- FR-2: a kept message survives an engine restart between arrival and take-up.: pass — waiting messages are files under the project artifact tree and are re-read from disk by pending.waiting.
- FR-3: a waiting message is taken up when the next working cycle begins, never deferred to the end of the release.: fail — In _take_up_message the message is replayed through CommandRouter, whose chat _message branch calls cycle_running again; while a release is in progress (or a task is in review) work_in_progress is true and the daemon executing the take-up holds the runtime lease, so the message is written back into the waiting queue instead of being acted on, and is deferred to the end of the release.
- FR-4: waiting messages are taken up in the order the owner sent them.: fail — A re-queued message gets a fresh arrival stamp and a new file name, so it moves behind later messages in the queue, breaking the arrival order on the next boundary.
- FR-5: a message is taken up exactly once and never produces a second action.: fail — The re-queued copy is taken up again at every following boundary while the release runs, and each take-up is settled as 'acted', so the same owner text is repeatedly re-processed rather than acted on once.
- FR-6/FR-7: the running cycle finishes unchanged, its steps, verification result, record and changes are neither rolled back nor repeated.: pass — The ingest path only writes a queue file and returns a reply; nothing touches the running task, its record or its changes, and the daemon handles the queue at the top of its own cycle.
- FR-8: the action the message asks for takes effect only after the running cycle's result is recorded and is decided against it.: fail — Because the message is fed back into the queue instead of being acted on, no action is decided against the recorded result at the boundary; the defect also marks such a take-up as 'acted' in the taken record, misrepresenting the outcome.
- FR-9: after take-up the release keeps its remaining work and continues.: pass — The release record and train are untouched by this change; the remaining work is preserved.
- Documentation (docs/engine-behaviour.md) states the behaviour accurately and carries no volatile implementation detail.: pass — The added paragraph and acceptance bullet describe only observable behaviour; no file paths, timings or internal structure.
- No test, guard or automated check reads a documentation file.: pass — The only added test, tests/test_pending_messages.py, exercises the engine, not documentation.
- Change set contains only files the task needs; no unrelated, temporary or generated file.: pass — The attributed commit touches pending/daemon/chat/client CLI locales, one behaviour document and one new test file, all needed by the behaviour.

## Blocking

- _take_up_message replays the queued message through CommandRouter, whose _message branch calls cycle_running(ledger, layout) again; inside the daemon, which holds the runtime lease, that guard is true whenever the project has work in progress, and a running release (status running/ready/finalizing) or a task in review counts as work in progress for its whole duration. The message is therefore re-queued at every boundary instead of acted on, settled as 'acted' anyway, deferred to the end of the release and re-taken repeatedly, in violation of FR-3, FR-4, FR-5 and FR-8.

## Test Removals

- none


