# Release plan 20261202180122204305_forgel-code-usable-terminal-session-and-real-ter

- Project: `forgel-1d2bf685`
- Request: The owner reports that the released Forgel Code client cannot be used in practice: almost any terminal action (scrolling, selecting text) makes the status message print again, a mouse selection immediately disappears so text cannot be copied, and typed characters appear with a visible delay of roughly half a second. The owner suspects the interactive behaviour was never exercised in a real terminal and asks for a full end-to-end verification that drives the real client in a real terminal (container-based or equivalent) through the main usage scenarios: typing text, entering commands, scrolling, selecting and copying, and the different answer formats such as diffs and markdown. The request is to make the client behave like a normal terminal application and to prove it with real-terminal end-to-end verification that fails when these basic behaviours regress.
- Class: minor
- Status: released
- Created: 2026-12-03T12:03:19+00:00
- Plan: `20261203114106_the-owner-reports-that-the-released-forg`

## Request

The owner reports that the released Forgel Code client cannot be used in practice: almost any terminal action (scrolling, selecting text) makes the status message print again, a mouse selection immediately disappears so text cannot be copied, and typed characters appear with a visible delay of roughly half a second. The owner suspects the interactive behaviour was never exercised in a real terminal and asks for a full end-to-end verification that drives the real client in a real terminal (container-based or equivalent) through the main usage scenarios: typing text, entering commands, scrolling, selecting and copying, and the different answer formats such as diffs and markdown. The request is to make the client behave like a normal terminal application and to prove it with real-terminal end-to-end verification that fails when these basic behaviours regress.

## Repositories

- `code` — released, preset python, base 0.4.0, releases 0.5.0
- `main` — released, preset python, base 0.2.0, releases 0.3.0

## Tasks

- `20261202180122_forgel-code-usable-terminal-session-and-` — Forgel Code: usable terminal session and real-terminal end-to-end verification (code, cancelled)
- `20261203111750_keep-diffs-and-the-in-session-decision-r` — Keep diffs and the in-session decision readable in the terminal (code, cancelled)
- `20261203111750_leave-already-written-output-untouched-s` — Leave already written output untouched so selection and copy work (code, cancelled)
- `20261203111750_make-typed-characters-appear-promptly-in` — Make typed characters appear promptly in the session (code, cancelled)
- `20261203111750_render-markdown-code-and-long-answers-co` — Render markdown, code and long answers correctly in the terminal (code, cancelled)
- `20261203111750_stop-re-printing-the-status-message-on-s` — Stop re-printing the status message on scroll, selection and idle time (code, cancelled)
- `20261203111750_verify-the-client-in-a-real-terminal-end` — Verify the client in a real terminal end to end (main, cancelled)
- `20261203120319_confine-in-place-redrawing-to-the-line-b` — Confine in-place redrawing to the line being edited (code, done)
- `20261203120319_draw-answers-as-the-constructs-they-are-` — Draw answers as the constructs they are written with (code, done)
- `20261203120319_echo-typed-characters-immediately` — Echo typed characters immediately (code, done)
- `20261203120319_gate-the-client-on-a-real-terminal-end-t` — Gate the client on a real-terminal end-to-end run (main, done)
- `20261203120319_write-nothing-while-the-owner-is-not-typ` — Write nothing while the owner is not typing (code, done)
- `20261204170825_release-audit-a-user-who-opens-the-detai` — Release audit: A user who opens the detailed view of tool activity or edits input in a real ter (main, done)

## Audit

- Rounds: 2
- Verdict: pass
- Report: `docs/program/releases/20261202180122204305_forgel-code-usable-terminal-session-and-real-ter/audit.md`
