# Release plan 20261202180122204305_forgel-code-usable-terminal-session-and-real-ter

- Project: `forgel-1d2bf685`
- Request: Forgel Code: usable terminal session and real-terminal end-to-end verification
- Class: minor
- Status: planned
- Created: 2026-12-02T18:01:22+00:00


## Request

The owner reports that the released Forgel Code client cannot be used in practice: almost any terminal action (scrolling, selecting text) makes the status message print again, a mouse selection immediately disappears so text cannot be copied, and typed characters appear with a visible delay of roughly half a second. The owner suspects the interactive behaviour was never exercised in a real terminal and asks for a full end-to-end verification that drives the real client in a real terminal (container-based or equivalent) through the main usage scenarios: typing text, entering commands, scrolling, selecting and copying, and the different answer formats such as diffs and markdown. The request is to make the client behave like a normal terminal application and to prove it with real-terminal end-to-end verification that fails when these basic behaviours regress.

## Repositories

- `code` — pending, preset python, base 0.4.0, planned 0.5.0

## Tasks

- `20261202180122_forgel-code-usable-terminal-session-and-` — Forgel Code: usable terminal session and real-terminal end-to-end verification (code, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
