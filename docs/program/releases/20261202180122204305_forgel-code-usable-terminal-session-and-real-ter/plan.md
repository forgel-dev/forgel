# Release plan 20261202180122204305_forgel-code-usable-terminal-session-and-real-ter

- Project: `forgel-1d2bf685`
- Request: The owner reports that the released Forgel Code client cannot be used in practice: almost any terminal action (scrolling, selecting text) makes the status message print again, a mouse selection immediately disappears so text cannot be copied, and typed characters appear with a visible delay of roughly half a second. The owner suspects the interactive behaviour was never exercised in a real terminal and asks for a full end-to-end verification that drives the real client in a real terminal (container-based or equivalent) through the main usage scenarios: typing text, entering commands, scrolling, selecting and copying, and the different answer formats such as diffs and markdown. The request is to make the client behave like a normal terminal application and to prove it with real-terminal end-to-end verification that fails when these basic behaviours regress.
- Class: minor
- Status: planned
- Created: 2026-12-03T11:17:50+00:00
- Plan: `20261203105546_the-owner-reports-that-the-released-forg`

## Request

The owner reports that the released Forgel Code client cannot be used in practice: almost any terminal action (scrolling, selecting text) makes the status message print again, a mouse selection immediately disappears so text cannot be copied, and typed characters appear with a visible delay of roughly half a second. The owner suspects the interactive behaviour was never exercised in a real terminal and asks for a full end-to-end verification that drives the real client in a real terminal (container-based or equivalent) through the main usage scenarios: typing text, entering commands, scrolling, selecting and copying, and the different answer formats such as diffs and markdown. The request is to make the client behave like a normal terminal application and to prove it with real-terminal end-to-end verification that fails when these basic behaviours regress.

## Repositories

- `code` — pending, preset python, base 0.4.0, planned 0.5.0
- `main` — pending, preset python, base 0.2.0, planned 0.3.0

## Tasks

- `20261202180122_forgel-code-usable-terminal-session-and-` — Forgel Code: usable terminal session and real-terminal end-to-end verification (code, cancelled)
- `20261203111750_keep-diffs-and-the-in-session-decision-r` — Keep diffs and the in-session decision readable in the terminal (code, pending)
- `20261203111750_leave-already-written-output-untouched-s` — Leave already written output untouched so selection and copy work (code, pending)
- `20261203111750_make-typed-characters-appear-promptly-in` — Make typed characters appear promptly in the session (code, pending)
- `20261203111750_render-markdown-code-and-long-answers-co` — Render markdown, code and long answers correctly in the terminal (code, pending)
- `20261203111750_stop-re-printing-the-status-message-on-s` — Stop re-printing the status message on scroll, selection and idle time (code, pending)
- `20261203111750_verify-the-client-in-a-real-terminal-end` — Verify the client in a real terminal end to end (main, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
