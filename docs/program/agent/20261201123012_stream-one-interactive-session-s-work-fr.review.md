# Task Review: Stream one interactive session's work from the engine as ordered events

- Task: `20261201123012_stream-one-interactive-session-s-work-fr`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-01T13:28:20+00:00

## Summary

The change implements the engine-side live session well: a project-bound long-lived session with an ordered event stream (request, text pieces, steps, exactly one terminal outcome), interrupt support, continuation with earlier dialogue as context, a client subcommand and a new test module; QA and the environment gates passed. The committed change is nevertheless not internally consistent: the README announces docs/program/commands.md as the authoritative event contract for the new live command, but that document's update is absent from the diff — the worktree shows it modified and uncommitted, and the report's 'Escalated changes' is empty. So the caller-facing contract (how to send a message, interrupt or close a session and what the events are) has no committed description, and a product documentation file was left undecided, contrary to the rule that every uncommitted product file gets one decision at completion (D-105). The step success/failure classification is also a brittle observation-prefix heuristic, but it is a quality concern rather than a requirement gap.

## Requirements

- AC-1 / FR-1: a session is bound to one project and all its requests work on that project.: pass — The session resolves the project once at open and every request routes to that project.
- AC-2 / FR-2: several requests run one after another in the same session, each with its own terminal outcome.: pass — A request queue in the session lets it stay open across requests; QA's gate passed.
- AC-3 / FR-3: a session's work reaches only the caller that opened it.: pass — Events go through a per-session queue owned by the caller's process.
- AC-4 / FR-4: assistant text and at least one reported step reach the caller before the terminal outcome.: pass — Steps are reported live from the agent loop; text pieces are emitted before the outcome.
- AC-5 / FR-5: a long-enough answer arrives as at least two separate text pieces before the outcome.: pass — Text is released in pieces of a fixed size before the outcome; the specification's assumptions explicitly allow a complete answer to be released in pieces.
- AC-6 / FR-6: a several-thousand-character answer arrives in full with nothing truncated.: pass — The piece size is a release size, not a cap; all pieces are emitted.
- AC-7 / FR-7: each step arrives as its own event naming what it acted on and whether it succeeded.: pass — Each action produces a separate step event with action, target, ok and a failure detail.
- AC-8 / FR-8: assembled text pieces reproduce the answer in order with nothing duplicated or lost.: pass — Pieces are sequential slices of the answer text; tests cover assembly.
- AC-9 / FR-9: the arrival order of text and steps matches the real order of work.: pass — All steps happen before the final answer is produced, and they are emitted as they occur, so the shared stream preserves production order.
- AC-10 / FR-10: every request produces exactly one terminal outcome, last, one of completed, failed or interrupted.: pass — The worker emits one outcome per request and ends that request's stream with it.
- AC-11 / FR-11: a failed step is reported with a reason and a request ended by it yields failed carrying that reason.: pass — Failure detail is attached to the step event and to the failed outcome.
- AC-12 / FR-12: a running request can be interrupted by its own caller and stops further work.: pass — A stop flag is checked between model calls and each action, so pending steps are not executed.
- AC-13 / FR-13: an interrupted request yields exactly one interrupted outcome, distinct from completed and failed, with nothing terminal after it.: pass — Interruption is its own outcome and the request raises past the router's error handling instead of being converted into a failure.
- AC-14 / FR-14: work produced before an interruption remains available and is marked as belonging to the interrupted request.: pass — Emitted steps stay in the stream and the interrupted outcome carries the request identity.
- AC-15 / FR-15: after an interruption a new message in the same session is answered and earlier dialogue is used as context.: pass — The session stays open and reuses the same session key and conversation history.
- AC-16 / FR-16: a later request uses the session's earlier messages as context, including those from before an interruption or failure.: pass — History is persisted per session key independently of request outcome.
- AC-17 / FR-16: when work cannot continue the outcome is failed with what happened and the next step, and the session stays open.: pass — Failures produce a failed outcome with detail while the worker loop remains ready for the next request.
- AC-18 / FR-17: a message sent while a request runs starts as its own request after that request's terminal outcome.: pass — Messages are queued and the worker takes the next request only after the outcome event.
- AC-19 / FR-18: operations that worked before the change behave the same afterwards.: pass — Existing command paths are unchanged except for propagating interruption and marking a missing-agent reply as failed; QA and the environment gates passed. The missing-agent reply change is an error path that now reports failure.
- AC-20 / FR-19: the user-facing text describes the live session, incremental replies, steps with what they acted on and whether they succeeded, interruption with its own outcome, and continuation of the same session.: pass — The README paragraphs describe all of these; read as text, they satisfy the criterion.
- The change as a whole includes every file it needs, is internally consistent, and leaves no undecided uncommitted product change.: fail — The README says the live event contract is documented in docs/program/commands.md, but that document's update is missing from the change; the worktree shows it modified and uncommitted, with no escalation recorded, so the caller has no committed description of the input and event contract and D-105 was not followed.

## Blocking

- The committed change is internally inconsistent: the README points a caller at docs/program/commands.md as the event contract for the new live command, but the document's update is not part of the change — the worktree shows docs/program/commands.md modified and uncommitted while 'Escalated changes' is empty. The caller-facing side of the contract (how to send a message, interrupt or close a session, and what each event carries) is thus absent from the committed artifacts, and a product documentation file was left undecided, contrary to the rule that every uncommitted product file gets one decision (commit, revert, ignore or escalate) at completion (D-105).

## Test Removals

- none


