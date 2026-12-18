# Release plan 20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the

- Project: `forgel-1d2bf685`
- Request: Daemon API contract in the engine and removal of the legacy Telegram bot
- Class: minor
- Status: planned
- Created: 2026-12-18T20:01:55+00:00
- Plan: `20261218194220_daemon-api-contract-in-the-engine-and-re`

## Release scope

Release 1 of 4: Daemon API contract in the engine and removal of the legacy Telegram bot — The engine exposes the documented daemon API contract that all client operations will use — operations, results, error envelopes, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning — while the daemon's own life cycle (start, stop, status) stays a direct CLI operation and the existing client-visible behaviour is preserved. The built-in legacy Telegram bot (`forgel telegram` and its related logic, configuration, documentation and tests) is removed from the engine.
Later releases, in recorded order, out of scope for this release:
- SDK for the daemon API in its own new repository — A new public project repository holds the Python SDK over the daemon API: connecting to the daemon, invoking every operation and reading results and errors, subscribing to the real-time event stream, answering agent questions, interrupting requests and handling protocol versions, with packaging, installer, documentation and tests covering each capability without depending on the engine's internals.
- Forgel Code rewritten on the SDK — Forgel Code in its existing repository stops calling the engine command line and parsing its output, and performs all operations through the SDK while keeping its current behaviour unchanged: messages, streaming replies, questions and answers, interruption, project handling, slash commands and terminal UI; its installer ships the SDK, and its unit and real-terminal end-to-end tests are updated to prove the same behaviour on the new path.
- New Telegram bot in its own new repository over the SDK — A new project repository delivers the replacement Telegram bot as a simple explicitly started Python process that polls the Telegram API, forwards user messages and commands to the daemon through the SDK, streams replies back to the chat, handles agent questions, interruption and project/command routing, with packaging, documentation and tests against a stubbed Telegram API.

## Request

Remove the legacy built-in Telegram bot from the engine, deliver a documented daemon API contract that all client operations use (with the daemon's own start/stop/status remaining direct command-line operations), deliver an SDK for that API in its own new repository, rewrite Forgel Code on the SDK with unchanged user-facing behaviour, and add a new Telegram bot in its own new repository that talks to the daemon through the SDK.

## Repositories

- `main` — pending, preset python, base 0.13.0

## Tasks

- `20261218200154_define-the-versioned-daemon-api-contract` — Define the versioned daemon API contract and publish its documentation (main, pending)
- `20261218200154_deliver-agent-questions-and-answers-thro` — Deliver agent questions and answers through the daemon API (main, pending)
- `20261218200154_expose-the-real-time-event-stream-over-t` — Expose the real-time event stream over the daemon API (main, pending)
- `20261218200154_remove-the-legacy-built-in-telegram-bot-` — Remove the legacy built-in Telegram bot from the engine (main, pending)
- `20261218200154_serve-every-client-operation-as-a-struct` — Serve every client operation as a structured daemon API request (main, pending)
- `20261218200154_support-interrupting-an-in-flight-reques` — Support interrupting an in-flight request over the daemon API (main, pending)
- `20261218200154_verify-the-daemon-api-contract-in-a-real` — Verify the daemon API contract in a real end-to-end run (main, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
