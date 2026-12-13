# Task Review: Handle an owner message during a running release without interrupting the iteration

- Task: `20261213105736_handle-an-owner-message-during-a-running`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T20:41:09+00:00

## Summary

The attributed change implements the task specification: an owner message that arrives while a working cycle runs is written at once to a durable per-project waiting queue carrying its text, sender, project and arrival moment (pending.queue_message), with the live detection of a running cycle (daemon.cycle_running) used by both the chat router and the client say surface so the running cycle is never touched; the daemon takes waiting messages up, in arrival order, at the start of the next iteration after the previous cycle's result is recorded, claiming each message by moving it out of the waiting queue before acting on it so it is never acted on twice, and then lets the project's remaining work continue. The design and the accompanying documentation (docs/engine-behaviour.md, section and acceptance bullet) describe behaviour, not implementation, and stay within the spec's scope; a dedicated unit test module exercises the boundary behaviour and no test was deleted or weakened. QA and the task test command pass, and the escalated files (watchdog.py, test_progress.py) are correctly left out of the committed diff. The roadmap and release-stop wiring visible in the range diff comes from other commits in the interleaved series (its supporting product.py/tests are not part of this task's contribution) and is not counted against this task.

## Requirements

- FR-1: A message sent while a working cycle runs is accepted at once, does not change that cycle, and is kept with its text, sender, project and arrival moment.: pass — chat.py and client_cli.py detect a running cycle and call pending.queue_message, which writes text, actor, project, session and queued_at without touching the running work; the owner gets an immediate 'kept' reply.
- FR-2 / AC-2: A kept message survives an engine stop and restart between arrival and take-up and is still waiting afterwards.: pass — Waiting messages are JSON files under docs/program/requests/pending, only moved to the taken directory at take-up, so a restart leaves them waiting; covered by the new unit test module.
- FR-3 / AC-3: A waiting message is taken up when the next working cycle begins, never deferred to the end of the release, the task or other work.: pass — daemon.run_once takes waiting messages up at the start of the next iteration once the previous cycle has ended and the model is not deferred, before the project's new work.
- FR-4 / AC-4: Waiting messages are taken up in the order the owner sent them.: pass — Queue file names carry a fixed-width arrival stamp and are sorted by name, and the daemon iterates that ordered list.
- FR-5 / AC-5: A message is taken up exactly once and never produces a second action.: pass — pending.take_up moves the message out of the waiting queue before it is acted on, and the router used for take-up is built so it does not keep the message again (keep_when_running flag); a settlement record is written on the taken message.
- FR-6 / FR-7 / AC-6 / AC-7: The running cycle is not stopped, restarted, shortened or aborted, and its steps, verification result, record and changes stay in force and are not rolled back or repeated.: pass — The mid-cycle path only persists the message and returns a reply; no interrupt, restart or re-run path is invoked, so the cycle's own steps and results are untouched.
- FR-8 / AC-8: The request is acted on only after the running cycle's result is recorded, and is decided against that recorded result.: pass — Take-up happens at the start of a later run_once iteration, i.e. after the prior cycle finished and its record was written, and the action is routed through the ordinary CommandRouter against the project's current recorded state.
- FR-9 / AC-9: After the message is taken up the release keeps its remaining work and continues.: pass — The take-up loop does not short-circuit the iteration; after handling waiting messages the iteration proceeds to the project's usual work, so the release is not abandoned because a message arrived.
- AC-1: A message sent during a cycle is present in the project's waiting record after that cycle finishes, with its text, sender, project and arrival moment.: pass — The queued record contains project, session, actor, text, queued_at and status; the new test module reads the waiting queue back.
- The change is one coherent change with every needed file, no unrelated temporary, debug or generated files.: pass — pending.py, project_resolution.py usage, daemon take-up, chat/client queueing, locales and the behaviour documentation form one coherent change; the watchdog.py and test_progress.py edits are correctly escalated and left out of the committed diff.
- No unrequested feature, interface or refactor outside the task's scope boundaries (chat answers, roadmap editing, volume sizing, client rendering, release publication).: pass — The task's own additions stay on message keeping and take-up; the roadmap and release-stop wiring visible in the range diff belongs to other commits in the interleaved series (its product.py and roadmap tests are not attributed to this task), so it is not charged to this change.
- Documentation is text, judged by reading: the behaviour description is accurate, English, and free of volatile implementation detail; no automated check reads documentation.: pass — docs/engine-behaviour.md gains a behavioural section and an acceptance bullet describing keeping, ordering, exactly-once take-up, undisturbed cycle and continuing release, with no file paths, timings or internal structure for this feature; no test reads the document.
- No test was deleted or weakened, and the behaviour is proven by the repository's unit tests.: pass — No test removals are reported for the attributed commits; the change adds tests/test_pending_messages.py covering keeping, survival across restart, ordering, exactly-once take-up and release continuation, and QA plus the task test command pass.

## Blocking

- none

## Test Removals

- none


