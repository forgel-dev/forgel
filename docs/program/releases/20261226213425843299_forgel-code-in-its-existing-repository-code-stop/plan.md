# Release plan 20261226213425843299_forgel-code-in-its-existing-repository-code-stop

- Project: `forgel-1d2bf685`
- Request: Forgel Code in its existing repository `code` stops calling the engine CLI as a subprocess and parsing its output, and performs all client operations through the Python SDK over the daemon HTTP REST API while keeping the user-visible behaviour unchanged: messages, streaming replies, agent questions and answers, request interruption, project handling, slash commands with suggestions, and the terminal interface. Forgel Code can additionally connect to a remote daemon by an explicit address and access token. The Forgel Code installer ships the SDK. The SDK does not pull in the engine, and the engine CLI remains the engine's own interface. Unit tests and the real-terminal end-to-end verification are updated to prove the same behaviour on the new path.
- Class: minor
- Status: planned
- Created: 2026-12-26T22:37:42+00:00
- Plan: `20261226213635_forgel-code-in-its-existing-repository-c`

## Release scope

The whole recorded request.

## Request

Forgel Code in its existing repository `code` stops calling the engine CLI as a subprocess and parsing its output, and performs all client operations through the Python SDK over the daemon HTTP REST API while keeping the user-visible behaviour unchanged: messages, streaming replies, agent questions and answers, request interruption, project handling, slash commands with suggestions, and the terminal interface. Forgel Code can additionally connect to a remote daemon by an explicit address and access token. The Forgel Code installer ships the SDK. The SDK does not pull in the engine, and the engine CLI remains the engine's own interface. Unit tests and the real-terminal end-to-end verification are updated to prove the same behaviour on the new path.

## Repositories

- `code` — pending, preset python, base 0.13.0
- `main` — pending, preset python, base 0.21.0

## Tasks

- `20261226223742_connect-the-client-to-a-remote-daemon-by` — Connect the client to a remote daemon by explicit address and access token (code, pending)
- `20261226223742_describe-the-sdk-based-client-in-its-doc` — Describe the SDK-based client in its documentation (code, pending)
- `20261226223742_perform-every-client-operation-over-the-` — Perform every client operation over the daemon HTTP API through the SDK (code, pending)
- `20261226223742_prove-remote-daemon-connection-from-the-` — Prove remote-daemon connection from the real terminal client end-to-end (main, pending)
- `20261226223742_prove-the-installed-client-on-the-sdk-pa` — Prove the installed client on the SDK path in the real-terminal end-to-end run (main, pending)
- `20261226223742_ship-the-sdk-with-the-forgel-code-instal` — Ship the SDK with the Forgel Code installer (code, pending)
- `20261226223742_stream-replies-agent-questions-interrupt` — Stream replies, agent questions, interruption and live progress through the SDK (code, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
