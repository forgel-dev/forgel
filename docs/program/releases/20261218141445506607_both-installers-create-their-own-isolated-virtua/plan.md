# Release plan 20261218141445506607_both-installers-create-their-own-isolated-virtua

- Project: `forgel-1d2bf685`
- Request: Self-contained engine and client installers with a dedicated dependency environment
- Class: minor
- Status: released
- Created: 2026-12-18T14:37:02+00:00
- Plan: `20261218141512_both-installers-create-their-own-isolate`

## Release scope

The whole recorded request.

## Request

Both installers create their own isolated virtual environment, install every runtime dependency there (including the GitHub integration and token counting) and switch all installed executables and launchers — engine, client and daemon — to it, so nothing relies on system Python or globally installed packages; install and update are one self-contained action with no manual pip/venv steps that works immediately after install, including from a newly started terminal, and a running daemon is restarted on the newly installed copy.

## Repositories

- `main` — released, preset python, base 0.13.0, releases 0.14.0
- `code` — released, preset python, base 0.12.0, releases 0.13.0

## Tasks

- `20261218143701_add-daemon-worker-status-and-stop-operat` — Add daemon worker status and stop operations to the engine (main, done)
- `20261218143701_document-the-daemon-command-surface-and-` — Document the daemon command surface and lifecycle operations (main, done)
- `20261218143701_process-every-engine-command-inside-the-` — Process every engine command inside the daemon main loop with the CLI forwarding it (main, done)
- `20261218143701_verify-the-daemon-single-command-surface` — Verify the daemon single command surface in a real end-to-end run (main, done)
- `20261218191549_explain-github-failures-that-happen-with` — Explain GitHub failures that happen without API credentials (main, done)
- `20261218191549_handle-owner-messages-inside-the-daemon-` — Handle owner messages inside the daemon main loop (main, done)
- `20261218191549_installers-build-their-own-isolated-depe` — Installers build their own isolated dependency environment and run everything from it (main, done)
- `20261219140531_client-installer-creates-and-uses-its-ow` — Client installer creates and uses its own isolated dependency environment (code, done)
- `20261219230839_make-the-client-s-question-state-wait-de` — Make the client's question-state wait deterministic when the state file is empty or not yet written (code, done)

## Audit

- Rounds: 6
- Verdict: pass
- Report: `docs/program/releases/20261218141445506607_both-installers-create-their-own-isolated-virtua/audit.md`
