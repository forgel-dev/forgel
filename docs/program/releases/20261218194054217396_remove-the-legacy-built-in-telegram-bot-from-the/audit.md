# Release audit 20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the

- Round: 1
- Verdict: fail
- At: 2026-12-20T15:54:40+00:00

## Release scope

The whole recorded request.

## Summary

The engine-side work is delivered and verified: the legacy built-in Telegram bot is removed from the engine (telegram.py deleted, Telegram config/secrets/deploy entries and docs dropped), a documented daemon API contract exists (docs/daemon-api.md, src/forgel/daemon_api.py, api_questions.py, api_requests.py, event_stream.py, forwarding.py rewritten), the daemon start/stop/status stay direct CLI operations with client operations going through the API, the single test-progress wrapper and the project's own adapter are in place (src/forgel/test_wrapper.py, tests/test_test_progress.py, tests/test_project_test_environment.py), and the watchdog re-ask/no-answer behaviour is corrected with tests (tests/test_watchdog.py); the unit suites and program e2e runs all exit 0. However, the release record holds no bounded scope and its Roadmap section records no later release, so the whole recorded request is the audited scope. Three named deliverables of that request are absent from the delivered change set: the SDK repository, the rewrite of Forgel Code on the SDK, and the new separate Telegram bot repository. The release therefore cannot pass.

## Findings

- [critical] [requirement_gap] main: The SDK for the daemon API, named as its own deliverable in its own new repository, is not present anywhere in the change set. — Deliver the SDK as a library in its own repository that speaks only the documented contract, with a test for each supported operation against a running daemon.
- [critical] [requirement_gap] main: Forgel Code was not rewritten on the SDK in its own repository; the client still has its previous behaviour and was not exercised against the daemon in a real terminal. — Switch the interactive terminal client onto the SDK over the daemon API and verify it end to end in a real terminal against a real running daemon.
- [critical] [requirement_gap] main: The new Telegram bot in its own new repository, which replaces the removed built-in bot, is not present anywhere in the change set. — Deliver the new bot in its own repository as an explicitly started process that speaks only to the SDK, and verify it end to end against a real locally running daemon with only Telegram stubbed.
