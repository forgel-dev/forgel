# Release plan 0.3.0

- Repository: `main`
- Project: `forgel-1d2bf685`
- Release train: `20261202180122204305_forgel-code-usable-terminal-session-and-real-ter`
- Request: The owner reports that the released Forgel Code client cannot be used in practice: almost any terminal action (scrolling, selecting text) makes the status message print again, a mouse selection immediately disappears so text cannot be copied, and typed characters appear with a visible delay of roughly half a second. The owner suspects the interactive behaviour was never exercised in a real terminal and asks for a full end-to-end verification that drives the real client in a real terminal (container-based or equivalent) through the main usage scenarios: typing text, entering commands, scrolling, selecting and copying, and the different answer formats such as diffs and markdown. The request is to make the client behave like a normal terminal application and to prove it with real-terminal end-to-end verification that fails when these basic behaviours regress.
- Class: minor
- Preset: python
- Version files: none
- Created: 2026-12-03T12:03:19+00:00

## What is included

- Verify the client in a real terminal end to end (`20261203111750_verify-the-client-in-a-real-terminal-end`, cancelled)
- Gate the client on a real-terminal end-to-end run (`20261203120319_gate-the-client-on-a-real-terminal-end-t`, done)
- Release audit: A user who opens the detailed view of tool activity or edits input in a real ter (`20261204170825_release-audit-a-user-who-opens-the-detai`, done)

## Artifacts

- Changelog: `CHANGELOG.md`
- Release record: `releases/0.3.0/release.md`
