# Release plan 0.14.0

- Repository: `main`
- Project: `forgel-1d2bf685`
- Release train: `20261218141445506607_both-installers-create-their-own-isolated-virtua`
- Request: Self-contained engine and client installers with a dedicated dependency environment
- Class: minor
- Preset: python
- Version files: none
- Created: 2026-12-18T14:37:02+00:00

## What is included

- Add daemon worker status and stop operations to the engine (`20261218143701_add-daemon-worker-status-and-stop-operat`, done)
- Document the daemon command surface and lifecycle operations (`20261218143701_document-the-daemon-command-surface-and-`, done)
- Process every engine command inside the daemon main loop with the CLI forwarding it (`20261218143701_process-every-engine-command-inside-the-`, done)
- Verify the daemon single command surface in a real end-to-end run (`20261218143701_verify-the-daemon-single-command-surface`, done)
- Explain GitHub failures that happen without API credentials (`20261218191549_explain-github-failures-that-happen-with`, done)
- Handle owner messages inside the daemon main loop (`20261218191549_handle-owner-messages-inside-the-daemon-`, done)
- Installers build their own isolated dependency environment and run everything from it (`20261218191549_installers-build-their-own-isolated-depe`, done)

## Artifacts

- Changelog: `CHANGELOG.md`
- Release record: `releases/0.14.0/release.md`
