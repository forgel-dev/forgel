# Release plan 0.19.0

- Repository: `main`
- Project: `forgel-1d2bf685`
- Release train: `20261225005555667773_migrate-the-daemon-api-from-a-local-unix-socket-`
- Request: Daemon API migration from a local Unix socket to a public HTTP REST API
- Class: minor
- Preset: python
- Version files: none
- Created: 2026-12-25T05:05:38+00:00

## What is included

- Add revocable remote access tokens and opt-in network exposure behind a TLS-terminating reverse proxy (`20261225050538_add-revocable-remote-access-tokens-and-o`, done)
- Deliver the interactive work channel over HTTP in real time (`20261225050538_deliver-the-interactive-work-channel-ove`, done)
- Document the HTTP REST daemon API contract, its access model and remote setup (`20261225050538_document-the-http-rest-daemon-api-contra`, done)
- Make clients connect to a remote daemon with an explicit address and token and fail clearly when one is missing (`20261225050538_make-clients-connect-to-a-remote-daemon-`, done)
- Prove the HTTP daemon API local, remote and revoked-token behaviour in a declared end-to-end run (`20261225050538_prove-the-http-daemon-api-local-remote-a`, done)
- Serve daemon client operations over HTTP on the loopback interface with automatic local access (`20261225050538_serve-daemon-client-operations-over-http`, done)
- Repository unit test gate green without external network access (`20261225125904_repository-unit-test-gate-green-without-`, done)

## Artifacts

- Changelog: `CHANGELOG.md`
- Release record: `releases/0.19.0/release.md`
