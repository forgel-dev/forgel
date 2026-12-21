# Release plan 20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the

- Project: `forgel-1d2bf685`
- Request: Daemon API contract in the engine and removal of the legacy Telegram bot
- Class: minor
- Status: running
- Created: 2026-12-18T20:01:55+00:00
- Plan: `20261220104242_daemon-api-contract-in-the-engine-and-re`

## Release scope

Release 1 of 4: Daemon API contract in the engine and removal of the legacy Telegram bot — The engine exposes the documented daemon API contract that all client operations will use — operations, results, error envelopes, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning — while the daemon's own life cycle (start, stop, status) stays a direct CLI operation and the existing client-visible behaviour is preserved. The built-in legacy Telegram bot (`forgel telegram` and its related logic, configuration, documentation and tests) is removed from the engine.; Replan the current release, keeping every task it already has unchanged and adding the following requirements about the test environment and test progress tracking to it:

1. Internal test-progress tracking format. Every test run at every stage — inside a task, in QA, in the release audit and in end-to-end verification — is executed only through this tracker. The format is a stream of structured events describing test progress in real time: which test started, which test finished, its status, its duration and similar per-test progress facts. The events must be suitable for passing on to the watchdog that judges whether a running command is alive.

2. The test-environment setup rule is fixed at the level of prompts and process. The first step when bringing up a test environment is to create an adapter to this wrapper. Tests run in the same stream with progress-friendly output on standard output or in a file, written in real time as progress happens, never accumulated in a buffer, and converted into the internal format at the same time. No presets are made: when no ready test environment exists, the task is to create one in the shape the product needs.

3. One single wrapper through which any tests are invoked at every stage — inside a task, in QA and in the audit. The wrapper combines the internal structured format with the watchdog, to which the progress-carrying output is handed; inside the wrapper everything necessary is run and, through the adapter, progress is reported in the internal format.

4. Applied to this project itself: after items 1–3 are delivered, an adapter for this project's own test environment is prepared and the project's test environment is reconfigured onto it.; Keep every task already in the current release unchanged, and add a task that fixes the watchdog verdict logic. Requirements of the new task: (1) when the model returns an incorrect answer that carries no valid verdict, the runtime asks the model again until it receives a valid verdict — a missing verdict is never counted as an attempt and never stops the process; (2) when the model gives no answer at all (the model is unavailable or hangs, for example for ten minutes on one answer), the existing attempt-counter logic applies: after five calls without any answer the runtime stops the process; (3) the behaviour is identical on the command path and on the model path — both paths re-ask on an invalid answer without a verdict and both stop only after five calls that received no answer at all. No hard limit or retry counter that interrupts the development loop on a missing verdict may be introduced.
Later releases, in recorded order, out of scope for this release:
- SDK for the daemon API in its own new repository — A new public project repository holds the Python SDK over the daemon API: connecting to the daemon, invoking every operation and reading results and errors, subscribing to the real-time event stream, answering agent questions, interrupting requests and handling protocol versions, with packaging, installer, documentation and tests covering each capability without depending on the engine's internals.
- Forgel Code rewritten on the SDK — Forgel Code in its existing repository stops calling the engine command line and parsing its output, and performs all operations through the SDK while keeping its current behaviour unchanged: messages, streaming replies, questions and answers, interruption, project handling, slash commands and terminal UI; its installer ships the SDK, and its unit and real-terminal end-to-end tests are updated to prove the same behaviour on the new path.
- New Telegram bot in its own new repository over the SDK — A new project repository delivers the replacement Telegram bot as a simple explicitly started Python process that polls the Telegram API, forwards user messages and commands to the daemon through the SDK, streams replies back to the chat, handles agent questions, interruption and project/command routing, with packaging, documentation and tests against a stubbed Telegram API.

## Request

Remove the legacy built-in Telegram bot from the engine, deliver a documented daemon API contract that all client operations use (with the daemon's own start/stop/status remaining direct command-line operations), deliver an SDK for that API in its own new repository, rewrite Forgel Code on the SDK with unchanged user-facing behaviour, and add a new Telegram bot in its own new repository that talks to the daemon through the SDK.

Requirements added to this release during the replan:
Replan the current release, keeping every task it already has unchanged and adding the following requirements about the test environment and test progress tracking to it:

1. Internal test-progress tracking format. Every test run at every stage — inside a task, in QA, in the release audit and in end-to-end verification — is executed only through this tracker. The format is a stream of structured events describing test progress in real time: which test started, which test finished, its status, its duration and similar per-test progress facts. The events must be suitable for passing on to the watchdog that judges whether a running command is alive.

2. The test-environment setup rule is fixed at the level of prompts and process. The first step when bringing up a test environment is to create an adapter to this wrapper. Tests run in the same stream with progress-friendly output on standard output or in a file, written in real time as progress happens, never accumulated in a buffer, and converted into the internal format at the same time. No presets are made: when no ready test environment exists, the task is to create one in the shape the product needs.

3. One single wrapper through which any tests are invoked at every stage — inside a task, in QA and in the audit. The wrapper combines the internal structured format with the watchdog, to which the progress-carrying output is handed; inside the wrapper everything necessary is run and, through the adapter, progress is reported in the internal format.

4. Applied to this project itself: after items 1–3 are delivered, an adapter for this project's own test environment is prepared and the project's test environment is reconfigured onto it.

Requirements added to this release during the replan:
Keep every task already in the current release unchanged, and add a task that fixes the watchdog verdict logic. Requirements of the new task: (1) when the model returns an incorrect answer that carries no valid verdict, the runtime asks the model again until it receives a valid verdict — a missing verdict is never counted as an attempt and never stops the process; (2) when the model gives no answer at all (the model is unavailable or hangs, for example for ten minutes on one answer), the existing attempt-counter logic applies: after five calls without any answer the runtime stops the process; (3) the behaviour is identical on the command path and on the model path — both paths re-ask on an invalid answer without a verdict and both stop only after five calls that received no answer at all. No hard limit or retry counter that interrupts the development loop on a missing verdict may be introduced.

## Repositories

- `main` — pending, preset python, base 0.14.0, releases 0.15.0

## Tasks

- `20261218200154_define-the-versioned-daemon-api-contract` — Define the versioned daemon API contract and publish its documentation (main, cancelled)
- `20261218200154_deliver-agent-questions-and-answers-thro` — Deliver agent questions and answers through the daemon API (main, cancelled)
- `20261218200154_expose-the-real-time-event-stream-over-t` — Expose the real-time event stream over the daemon API (main, cancelled)
- `20261218200154_remove-the-legacy-built-in-telegram-bot-` — Remove the legacy built-in Telegram bot from the engine (main, cancelled)
- `20261218200154_serve-every-client-operation-as-a-struct` — Serve every client operation as a structured daemon API request (main, cancelled)
- `20261218200154_support-interrupting-an-in-flight-reques` — Support interrupting an in-flight request over the daemon API (main, cancelled)
- `20261218200154_verify-the-daemon-api-contract-in-a-real` — Verify the daemon API contract in a real end-to-end run (main, cancelled)
- `20261219004119_add-a-structured-test-progress-stream-on` — Add a structured test-progress stream, one test wrapper and the adapter-first process rule (main, done)
- `20261219004119_carry-user-questions-answers-and-in-flig` — Carry user questions, answers and in-flight interruption over the daemon API (main, cancelled)
- `20261219004119_deliver-the-documented-versioned-daemon-` — Deliver the documented versioned daemon API contract and serve every client operation through it (main, pending)
- `20261219004119_move-this-project-s-own-test-environment` — Move this project's own test environment onto the wrapper adapter (main, done)
- `20261219004119_remove-the-legacy-built-in-telegram-bot-` — Remove the legacy built-in Telegram bot from the engine (main, cancelled)
- `20261219004119_stream-real-time-work-events-over-the-da` — Stream real-time work events over the daemon API (main, done)
- `20261219004119_verify-the-daemon-api-contract-and-test-` — Verify the daemon API contract and test-progress reporting in a real end-to-end run (main, cancelled)
- `20261220102209_attribute-only-a-task-s-own-commits-and-` — Attribute only a task's own commits and review its final net change (main, cancelled)
- `20261220111927_add-the-structured-test-progress-stream-` — Add the structured test-progress stream, the single test wrapper and the adapter-first rule (main, done)
- `20261220111927_carry-user-questions-answers-and-request` — Carry user questions, answers and request interruption over the daemon API (main, done)
- `20261220111927_deliver-the-documented-versioned-daemon-` — Deliver the documented, versioned daemon API contract and serve all client operations through it (main, done)
- `20261220111927_fix-the-watchdog-verdict-logic-so-a-miss` — Fix the watchdog verdict logic so a missing verdict is re-asked and only a missing answer stops the process (main, done)
- `20261220111927_move-this-project-s-own-test-environment` — Move this project's own test environment onto the wrapper adapter (main, done)
- `20261220111927_remove-the-legacy-built-in-telegram-bot-` — Remove the legacy built-in Telegram bot from the engine (main, done)
- `20261220111927_stream-real-time-work-events-over-the-da` — Stream real-time work events over the daemon API (main, done)
- `20261220111927_verify-the-daemon-api-contract-and-test-` — Verify the daemon API contract and test-progress reporting in a real end-to-end run (main, done)
- `20261220155441_forgel-code-rewritten-on-the-sdk` — Forgel Code rewritten on the SDK (main, cancelled)
- `20261220155441_new-telegram-bot-in-its-own-new-reposito` — New Telegram bot in its own new repository (main, cancelled)
- `20261220155441_sdk-for-the-documented-daemon-api-in-its` — SDK for the documented daemon API in its own new repository (main, cancelled)
- `20261220173107_sdk-repository-for-the-daemon-api` — SDK repository for the daemon API (main, cancelled)
- `20261220173108_forgel-code-on-the-daemon-api-sdk` — Forgel Code on the daemon API SDK (main, cancelled)
- `20261220173108_telegram-bot-on-the-daemon-api-sdk` — Telegram bot on the daemon API SDK (main, cancelled)
- `20261221100204_attribute-and-review-the-delivered-relea` — Attribute and review the delivered release-audit gate and reviewer flow (main, done)
- `20261221100204_report-the-release-audit-and-finalizer-s` — Report the release audit and finalizer steps in the live activity stream again (main, done)
- `20261221100204_restore-release-finalization-final-versi` — Restore release finalization: final version in product files and a clean, pushed control repository (main, done)
- `20261221160935_make-the-engine-unit-suite-pass-again` — Make the engine unit suite pass again (main, pending)

## Audit

- Rounds: 6
- Verdict: fail
- Report: `docs/program/releases/20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the/audit.md`
