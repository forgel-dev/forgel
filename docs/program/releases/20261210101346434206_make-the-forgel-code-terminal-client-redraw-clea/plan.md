# Release plan 20261210101346434206_make-the-forgel-code-terminal-client-redraw-clea

- Project: `forgel-1d2bf685`
- Request: Make the Forgel Code terminal client redraw cleanly after a window resize, paste multi-line text without sending it, let agents that need a decision ask the owner structured single- and multi-select questions rendered like Claude Code, keep exactly two project modes (an explicitly set project or none, with engine inheritance removed), and reach the engine's commands through a slash suggestion list that leaves hand-typing and ordinary arrow and Enter behaviour intact — all proven by real-terminal end-to-end verification that fails on regression.
- Class: minor
- Status: running
- Created: 2026-12-10T10:36:31+00:00
- Plan: `20261210101435_make-the-forgel-code-terminal-client-red`

## Request

Make the Forgel Code terminal client redraw cleanly after a window resize, paste multi-line text without sending it, let agents that need a decision ask the owner structured single- and multi-select questions rendered like Claude Code, keep exactly two project modes (an explicitly set project or none, with engine inheritance removed), and reach the engine's commands through a slash suggestion list that leaves hand-typing and ordinary arrow and Enter behaviour intact — all proven by real-terminal end-to-end verification that fails on regression.

## Repositories

- `main` — pending, preset python, base 0.5.0, planned 0.6.0
- `code` — pending, preset python, base 0.7.0, planned 0.8.0

## Tasks

- `20261210103630_add-a-structured-agent-question-mechanis` — Add a structured agent question mechanism to the engine (main, done)
- `20261210103630_apply-exactly-two-project-modes-in-the-c` — Apply exactly two project modes in the client (code, done)
- `20261210103630_carry-an-explicit-project-scope-on-the-e` — Carry an explicit project scope on the engine message stream (main, done)
- `20261210103630_insert-pasted-multi-line-text-without-se` — Insert pasted multi-line text without sending it (code, done)
- `20261210103630_offer-slash-command-suggestions-in-the-c` — Offer slash-command suggestions in the client (code, done)
- `20261210103630_prove-all-new-client-behaviours-in-a-rea` — Prove all new client behaviours in a real terminal session (main, done)
- `20261210103630_redraw-the-client-screen-cleanly-after-a` — Redraw the client screen cleanly after a terminal resize (code, done)
- `20261210103630_render-agent-questions-and-return-the-ow` — Render agent questions and return the owner's answer in the client (code, done)
- `20261210193348_show-and-answer-agent-questions-and-show` — Show and answer agent questions, and show every daemon message when no project is set (code, done)
- `20261210193515_deliver-the-agent-question-surface-and-t` — Deliver the agent question surface and the unfiltered no-project mode in the client (code, done)
- `20261211103307_report-pending-agent-questions-to-an-idl` — Report pending agent questions to an idle session and hand the owner's recorded answer to the asking agent (main, done)
- `20261211134716_report-pending-agent-questions-in-the-en` — Report pending agent questions in the engine session state (main, done)
- `20261212092853_keep-the-owner-s-accept-and-send-back-de` — Keep the owner's accept and send-back decisions working from the client (main, done)
- `20261212092853_make-the-engine-s-unit-suite-pass-again` — Make the engine's unit suite pass again (main, done)
- `20261212203809_make-the-installed-client-s-bounded-stop` — Make the installed client's bounded stop reliable (code, done)
- `20261212203809_restore-the-green-self-hosting-and-contr` — Restore the green self-hosting and control end-to-end runs (main, pending)
- `20261212203809_review-the-delivered-review-is-the-last-` — Review the delivered review-is-the-last-stage behaviour (main, pending)
- `20261212203809_review-the-delivered-unbounded-agent-con` — Review the delivered unbounded agent context and file writes (main, pending)
- `20261213000211_land-the-escalated-test-harness-edits-fr` — Land the escalated test-harness edits from the bounded-stop and client work (code, pending)

## Audit

- Rounds: 1
- Verdict: fail
- Report: `docs/program/releases/20261210101346434206_make-the-forgel-code-terminal-client-redraw-clea/audit.md`
