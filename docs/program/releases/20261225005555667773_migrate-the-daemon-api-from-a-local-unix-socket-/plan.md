# Release plan 20261225005555667773_migrate-the-daemon-api-from-a-local-unix-socket-

- Project: `forgel-1d2bf685`
- Request: Migrate the daemon API from a local Unix socket to a public HTTP REST API so clients — Forgel Code, future Telegram bot, web interface, SDK and third-party clients — can work with the daemon from another machine over the network, not only on the same machine.

1. Public HTTP REST API of the daemon instead of the Unix socket. The same set of operations and the same contract behaviour is preserved: API versioning, structured errors, ordering of operations, request interruption, owner questions and answers, step-level interruption of background work, and the live work-event stream. Existing local commands and the current Forgel Code work through them must not break.
2. Streaming as a real-time channel: output and progress of a running operation, input requests, the operation result and the daemon's work-event stream are delivered to the client in real time as they appear, without polling.
3. No external dependencies: the engine keeps using only the Python standard library, with no third-party runtime libraries; external frameworks such as FastAPI are not used. The daemon core stays synchronous — no rewrite of the engine to an asynchronous model.
4. Two access types:
   - Trusted access from the same machine works without the user configuring a token: local clients get access automatically, on the same trust boundary as the current local socket (only the current OS user).
   - External remote access works through revocable access tokens the owner explicitly creates (create, view, revoke); by default the daemon listens only on the local interface, network access is enabled explicitly, and token transfer over the network happens only over a protected channel (encrypted transport or through a reverse proxy), never exposed in the clear.
5. Local auto-start of the daemon works as before only for the same machine; for a remote address the client reports a clear error when the address or token is not set.

Not in this release: rewriting Forgel Code, the SDK, the Telegram bot and the web interface — those are later releases after the migration.
- Class: minor
- Status: planned
- Created: 2026-12-25T05:05:38+00:00
- Plan: `20261225005630_migrate-the-daemon-api-from-a-local-unix`

## Release scope

The whole recorded request.

## Request

Migrate the daemon API from a local Unix socket to a public HTTP REST API so clients — Forgel Code, future Telegram bot, web interface, SDK and third-party clients — can work with the daemon from another machine over the network, not only on the same machine.

1. Public HTTP REST API of the daemon instead of the Unix socket. The same set of operations and the same contract behaviour is preserved: API versioning, structured errors, ordering of operations, request interruption, owner questions and answers, step-level interruption of background work, and the live work-event stream. Existing local commands and the current Forgel Code work through them must not break.
2. Streaming as a real-time channel: output and progress of a running operation, input requests, the operation result and the daemon's work-event stream are delivered to the client in real time as they appear, without polling.
3. No external dependencies: the engine keeps using only the Python standard library, with no third-party runtime libraries; external frameworks such as FastAPI are not used. The daemon core stays synchronous — no rewrite of the engine to an asynchronous model.
4. Two access types:
   - Trusted access from the same machine works without the user configuring a token: local clients get access automatically, on the same trust boundary as the current local socket (only the current OS user).
   - External remote access works through revocable access tokens the owner explicitly creates (create, view, revoke); by default the daemon listens only on the local interface, network access is enabled explicitly, and token transfer over the network happens only over a protected channel (encrypted transport or through a reverse proxy), never exposed in the clear.
5. Local auto-start of the daemon works as before only for the same machine; for a remote address the client reports a clear error when the address or token is not set.

Not in this release: rewriting Forgel Code, the SDK, the Telegram bot and the web interface — those are later releases after the migration.

## Repositories

- `main` — pending, preset python, base 0.18.0

## Tasks

- `20261225050538_add-revocable-remote-access-tokens-and-o` — Add revocable remote access tokens and opt-in network exposure behind a TLS-terminating reverse proxy (main, pending)
- `20261225050538_deliver-the-interactive-work-channel-ove` — Deliver the interactive work channel over HTTP in real time (main, pending)
- `20261225050538_document-the-http-rest-daemon-api-contra` — Document the HTTP REST daemon API contract, its access model and remote setup (main, pending)
- `20261225050538_make-clients-connect-to-a-remote-daemon-` — Make clients connect to a remote daemon with an explicit address and token and fail clearly when one is missing (main, pending)
- `20261225050538_prove-the-http-daemon-api-local-remote-a` — Prove the HTTP daemon API local, remote and revoked-token behaviour in a declared end-to-end run (main, pending)
- `20261225050538_serve-daemon-client-operations-over-http` — Serve daemon client operations over HTTP on the loopback interface with automatic local access (main, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
