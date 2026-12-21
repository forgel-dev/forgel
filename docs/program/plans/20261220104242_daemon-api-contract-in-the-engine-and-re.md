# Plan: Daemon API contract in the engine and removal of the legacy Telegram bot

- Plan: `20261220104242_daemon-api-contract-in-the-engine-and-re`
- Project: `forgel-1d2bf685`
- Created: 2026-12-20T11:19:27+00:00
- Tasks: 8
- Release: 1 of 4 — Daemon API contract in the engine and removal of the legacy Telegram bot
- Release scope: The engine exposes the documented daemon API contract that all client operations will use — operations, results, error envelopes, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning — while the daemon's own life cycle (start, stop, status) stays a direct CLI operation and the existing client-visible behaviour is preserved. The built-in legacy Telegram bot (`forgel telegram` and its related logic, configuration, documentation and tests) is removed from the engine.; Replan the current release, keeping every task it already has unchanged and adding the following requirements about the test environment and test progress tracking to it:

1. Internal test-progress tracking format. Every test run at every stage — inside a task, in QA, in the release audit and in end-to-end verification — is executed only through this tracker. The format is a stream of structured events describing test progress in real time: which test started, which test finished, its status, its duration and similar per-test progress facts. The events must be suitable for passing on to the watchdog that judges whether a running command is alive.

2. The test-environment setup rule is fixed at the level of prompts and process. The first step when bringing up a test environment is to create an adapter to this wrapper. Tests run in the same stream with progress-friendly output on standard output or in a file, written in real time as progress happens, never accumulated in a buffer, and converted into the internal format at the same time. No presets are made: when no ready test environment exists, the task is to create one in the shape the product needs.

3. One single wrapper through which any tests are invoked at every stage — inside a task, in QA and in the audit. The wrapper combines the internal structured format with the watchdog, to which the progress-carrying output is handed; inside the wrapper everything necessary is run and, through the adapter, progress is reported in the internal format.

4. Applied to this project itself: after items 1–3 are delivered, an adapter for this project's own test environment is prepared and the project's test environment is reconfigured onto it.

## Notes

Product intent:
Replan of the existing release (binding): the release keeps its previous scope and the owner's added requirements below are part of its scope. Every added requirement must be delivered by this plan's tasks within this one release; no separate plan or release is created for them.
Owner added: Keep every task already in the current release unchanged, and add a task that fixes the watchdog verdict logic. Requirements of the new task: (1) when the model returns an incorrect answer that carries no valid verdict, the runtime asks the model again until it receives a valid verdict — a missing verdict is never counted as an attempt and never stops the process; (2) when the model gives no answer at all (the model is unavailable or hangs, for example for ten minutes on one answer), the existing attempt-counter logic applies: after five calls without any answer the runtime stops the process; (3) the behaviour is identical on the command path and on the model path — both paths re-ask on an invalid answer without a verdict and both stop only after five calls that received no answer at all. No hard limit or retry counter that interrupts the development loop on a missing verdict may be introduced.

Owner decisions on your questions (binding):
{
  "question": "q-f651bc460810",
  "agent": "planner",
  "prompt": "By what signals should the selection agent judge the three ranking criteria — dependency, direct continuation of the previous work, and importance of the affected functionality — when several candidates exist?",
  "multi_select": false,
  "declined": false,
  "choices": [
    {
      "label": "Only what is already recorded (fall back when unrecorded)",
      "description": "The criteria use only the dependencies, continuation and importance information that releases and roadmap entries already carry. A criterion that cannot be evaluated from that recorded information does not decide, and the next criterion in the order decides; if none applies, the existing queue order decides."
    }
  ],
  "text": "",
  "own_text": false
}

For every ambiguity these answers settle, cite the recorded question and the owner's own recorded answer in the plan notes; never present such a resolution as your own assumption. Do not ask these questions again.

Release description (binding): this existing release is re-planned in place; it keeps its previous scope and covers every requirement added during the replan:
Remove the legacy built-in Telegram bot from the engine, deliver a documented daemon API contract that all client operations use (with the daemon's own start/stop/status remaining direct command-line operations), deliver an SDK for that API in its own new repository, rewrite Forgel Code on the SDK with unchanged user-facing behaviour, and add a new Telegram bot in its own new repository that talks to the daemon through the SDK.

Requirements added to this release during the replan:
Replan the current release, keeping every task it already has unchanged and adding the following requirements about the test environment and test progress tracking to it:

1. Internal test-progress tracking format. Every test run at every stage — inside a task, in QA, in the release audit and in end-to-end verification — is executed only through this tracker. The format is a stream of structured events describing test progress in real time: which test started, which test finished, its status, its duration and similar per-test progress facts. The events must be suitable for passing on to the watchdog that judges whether a running command is alive.

2. The test-environment setup rule is fixed at the level of prompts and process. The first step when bringing up a test environment is to create an adapter to this wrapper. Tests run in the same stream with progress-friendly output on standard output or in a file, written in real time as progress happens, never accumulated in a buffer, and converted into the internal format at the same time. No presets are made: when no ready test environment exists, the task is to create one in the shape the product needs.

3. One single wrapper through which any tests are invoked at every stage — inside a task, in QA and in the audit. The wrapper combines the internal structured format with the watchdog, to which the progress-carrying output is handed; inside the wrapper everything necessary is run and, through the adapter, progress is reported in the internal format.

4. Applied to this project itself: after items 1–3 are delivered, an adapter for this project's own test environment is prepared and the project's test environment is reconfigured onto it.

Requirements added to this release during the replan:
Keep every task already in the current release unchanged, and add a task that fixes the watchdog verdict logic. Requirements of the new task: (1) when the model returns an incorrect answer that carries no valid verdict, the runtime asks the model again until it receives a valid verdict — a missing verdict is never counted as an attempt and never stops the process; (2) when the model gives no answer at all (the model is unavailable or hangs, for example for ten minutes on one answer), the existing attempt-counter logic applies: after five calls without any answer the runtime stops the process; (3) the behaviour is identical on the command path and on the model path — both paths re-ask on an invalid answer without a verdict and both stop only after five calls that received no answer at all. No hard limit or retry counter that interrupts the development loop on a missing verdict may be introduced.

This is an in-place replan of the existing release 20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the: every task it already carries is kept unchanged in the same order (test-progress stream and single test wrapper; the project's own test environment on the adapter; the documented versioned daemon API contract serving all client operations; real-time work events over the API; user questions, answers and interruption; removal of the built-in Telegram bot; the real end-to-end verification of the contract and progress reporting), and one new task for the watchdog verdict logic is appended. Both existing repositories are used as context and no new repository is created: the SDK repository, the Forgel Code rewrite on the SDK and the new Telegram bot are later releases recorded on the roadmap and are out of scope here, and the client repository code is not changed by this plan. The watchdog task follows recorded decisions D-133..D-135 (re-ask on an answer without a valid verdict, never counting it as an attempt; stop only after five calls that received no answer at all; identical behaviour on the command and the model path), and refines the five-without-verdict wording exactly as the owner stated, with no hard limit on missing verdicts. The daemon API task keeps the recorded owner answer q-8399274988fb: a client operation invoked with no daemon running starts a daemon first and completes through it, while start, stop and status stay direct CLI operations. The recorded answer q-f651bc460810 concerns next-release selection and is not touched here. End-to-end work stays in the tests/e2e folder of the engine and no task adds a documentation-reading test.

## Release review findings

task 2 [defect]: The specification for the daemon API contract has no requirement or acceptance text at all: its Requirements section reads only "- 16 / - 17" and its Acceptance section only "- 10 / - 11", with Scope "none", Constraints "none", User decisions "none", Work packages "All requirements: requirements=[0, 1]; acceptance=[0, 1]" and empty Problem/Outcome/Product intent. Nothing states what the documented contract must contain (operations, results, error envelopes, protocol compatibility versioning), nor the binding owner answer q-8399274988fb that a client operation invoked with no daemon running starts a daemon first and completes through it while start, stop and status stay direct command-line operations. As written the task can pass on an unspecified contract, so the milestone's central outcome — a documented daemon API contract serving all client operations — has no verifiable requirement or acceptance.; task 6 [completeness]: This is the release's real end-to-end verification task, yet its "End-to-end scope" declares "none: proven by unit tests only", while its own requirements state "The verification belongs to the engine's declared end-to-end scenario set, so the release audit runs it together with the rest of that set" and its acceptance "The scenario set is part of the engine's declared end-to-end set and is executed by the release audit together with the rest of that set". No task in the set names the end-to-end command or the scenarios it adds, so the release audit's full declared run will not execute this verification and the task can pass on unit tests alone while the milestone's real end-to-end outcome (contract and test-progress reporting on the full local stack) is unmet.; task 1 [contradiction]: The task reroutes the project's own declared end-to-end runs onto the wrapper and its acceptance requires "Each declared end-to-end run emits per-scenario start and finish events with outcome and duration, and a scenario that takes a long time has its start event observable before it finishes", i.e. an observation that can only be made by running those declared end-to-end scenarios; yet its End-to-end scope declares "none: proven by unit tests only". The declared end-to-end commands and the scenarios it affects are therefore never named, contradicting both its own acceptance and the rule that a task changing a surface a declared scenario covers must name that command and only the scenarios it affects.

## Release review findings

task 2 [contradiction]: The specification's acceptance requires real end-to-end verification evidence — "The product's real end-to-end verification passes against a real running daemon that serves every client operation and reports an incompatible protocol version clearly" and requirement 9 "The client operations served by the daemon and the protocol version handling are exercised against a real running daemon in the product's real end-to-end verification" — while its End-to-end scope declares "none: proven by unit tests only" and no end-to-end command or scenario is named. In addition, the scenario that reports a protocol version the daemon does not support is only created by task 6 (scenario daemon_api_protocol_version), which runs after this task, so this task's acceptance criterion cannot be satisfied when the task is verified. Either the task must declare the declared end-to-end command and the scenarios it affects (client operations served by the daemon, protocol mismatch) or the end-to-end wording in its requirement and acceptance must be corrected so the criterion matches what this task can actually produce.

## Release review

The release review found the set sufficient. Covered requirements: 12.

## Repositories

- none

## Backlog

1. `20261220111927_add-the-structured-test-progress-stream-` Add the structured test-progress stream, the single test wrapper and the adapter-first rule
   - repo: main
   - spec: `docs/program/specs/20261220111927_add-the-structured-test-progress-stream-.md`
   - summary: Every test run at every stage reports a real-time stream of structured per-test progress events (start, finish, status, duration) that the watchdog can consume, all tests are invoked through one wrapper that hands that progress to the watchdog, and the rule that a test environment is first given an adapter to the wrapper is carried by the process model and the prompts of every role that plans, writes requirements, implements, verifies or audits; no ready-made per-environment adapters are offered.

2. `20261220111927_move-this-project-s-own-test-environment` Move this project's own test environment onto the wrapper adapter
   - repo: main
   - spec: `docs/program/specs/20261220111927_move-this-project-s-own-test-environment.md`
   - summary: The project's own unit and end-to-end test environment reports through an adapter for the single wrapper, so its tests stream progress as it happens instead of a buffered summary and their progress reaches the watchdog.

3. `20261220111927_deliver-the-documented-versioned-daemon-` Deliver the documented, versioned daemon API contract and serve all client operations through it
   - repo: main
   - spec: `docs/program/specs/20261220111927_deliver-the-documented-versioned-daemon-.md`
   - summary: The engine exposes one documented, versioned daemon API — operations, results, structured errors, protocol compatibility — and serves every client operation through it, starting a daemon when none is running and completing through it, while the daemon's own start, stop and status stay direct command-line operations and the existing client-visible behaviour is preserved.

4. `20261220111927_stream-real-time-work-events-over-the-da` Stream real-time work events over the daemon API
   - repo: main
   - spec: `docs/program/specs/20261220111927_stream-real-time-work-events-over-the-da.md`
   - summary: The daemon API carries a live work-event stream so clients see model, runtime and state-transition activity as it happens instead of polling for it, with the event kinds, ordering and reconnection behaviour documented and tested.

5. `20261220111927_carry-user-questions-answers-and-request` Carry user questions, answers and request interruption over the daemon API
   - repo: main
   - spec: `docs/program/specs/20261220111927_carry-user-questions-answers-and-request.md`
   - summary: Agent questions, the user's answers (including multi-select and free text) and interruption of an in-flight request are first-class daemon API operations with the documented result and error envelopes, so a client can drive them without relying on any other channel.

6. `20261220111927_remove-the-legacy-built-in-telegram-bot-` Remove the legacy built-in Telegram bot from the engine
   - repo: main
   - spec: `docs/program/specs/20261220111927_remove-the-legacy-built-in-telegram-bot-.md`
   - summary: The built-in Telegram bot and everything only it needed — its command entry, configuration, documentation and tests — are removed from the engine, leaving the daemon and its API as the only way a client reaches work; no behaviour of the remaining engine changes.

7. `20261220111927_verify-the-daemon-api-contract-and-test-` Verify the daemon API contract and test-progress reporting in a real end-to-end run
   - repo: main
   - spec: `docs/program/specs/20261220111927_verify-the-daemon-api-contract-and-test-.md`
   - summary: A declared real end-to-end scenario in the tests/e2e folder of the engine drives the real daemon and a real client session through the documented API operations, the live event stream, a question and its answer, an interruption, and the structured test-progress stream reaching the watchdog, and fails on regression; scenarios have deterministic outcomes and reset their state between them.

8. `20261220111927_fix-the-watchdog-verdict-logic-so-a-miss` Fix the watchdog verdict logic so a missing verdict is re-asked and only a missing answer stops the process
   - repo: main
   - spec: `docs/program/specs/20261220111927_fix-the-watchdog-verdict-logic-so-a-miss.md`
   - summary: When the model returns an answer that carries no valid verdict, the runtime asks again until a valid verdict arrives, never counting that answer as an attempt and never stopping the development loop because of it; when there is no answer from the model at all — unavailable or hanging — the existing attempt counter applies and the process stops only after five calls that received no answer; both the command path and the model path behave identically, so on either path an invalid answer without a verdict is asked again and a stop happens only after five calls with no answer at all. No hard limit or retry counter that interrupts the development loop on a missing verdict is introduced.

