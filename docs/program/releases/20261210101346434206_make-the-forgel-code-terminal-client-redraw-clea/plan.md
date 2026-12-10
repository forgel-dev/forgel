# Release plan 20261210101346434206_make-the-forgel-code-terminal-client-redraw-clea

- Project: `forgel-1d2bf685`
- Request: Make the Forgel Code terminal client redraw cleanly after a window resize, paste multi-line text without sending it, let agents that need a decision ask the owner structured single- and multi-select questions rendered like Claude Code, keep exactly two project modes (an explicitly set project or none, with engine inheritance removed), and reach the engine's commands through a slash suggestion list that leaves hand-typing and ordinary arrow and Enter behaviour intact — all proven by real-terminal end-to-end verification that fails on regression.
- Class: minor
- Status: planned
- Created: 2026-12-10T10:36:31+00:00
- Plan: `20261210101435_make-the-forgel-code-terminal-client-red`

## Request

Make the Forgel Code terminal client redraw cleanly after a window resize, paste multi-line text without sending it, let agents that need a decision ask the owner structured single- and multi-select questions rendered like Claude Code, keep exactly two project modes (an explicitly set project or none, with engine inheritance removed), and reach the engine's commands through a slash suggestion list that leaves hand-typing and ordinary arrow and Enter behaviour intact — all proven by real-terminal end-to-end verification that fails on regression.

## Repositories

- `main` — pending, preset python, base 0.5.0, planned 0.6.0
- `code` — pending, preset python, base 0.7.0, planned 0.8.0

## Tasks

- `20261210103630_add-a-structured-agent-question-mechanis` — Add a structured agent question mechanism to the engine (main, pending)
- `20261210103630_apply-exactly-two-project-modes-in-the-c` — Apply exactly two project modes in the client (code, pending)
- `20261210103630_carry-an-explicit-project-scope-on-the-e` — Carry an explicit project scope on the engine message stream (main, pending)
- `20261210103630_insert-pasted-multi-line-text-without-se` — Insert pasted multi-line text without sending it (code, pending)
- `20261210103630_offer-slash-command-suggestions-in-the-c` — Offer slash-command suggestions in the client (code, pending)
- `20261210103630_prove-all-new-client-behaviours-in-a-rea` — Prove all new client behaviours in a real terminal session (main, pending)
- `20261210103630_redraw-the-client-screen-cleanly-after-a` — Redraw the client screen cleanly after a terminal resize (code, pending)
- `20261210103630_render-agent-questions-and-return-the-ow` — Render agent questions and return the owner's answer in the client (code, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
