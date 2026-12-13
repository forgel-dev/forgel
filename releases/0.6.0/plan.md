# Release plan 0.6.0

- Repository: `main`
- Project: `forgel-1d2bf685`
- Release train: `20261210101346434206_make-the-forgel-code-terminal-client-redraw-clea`
- Request: Make the Forgel Code terminal client redraw cleanly after a window resize, paste multi-line text without sending it, let agents that need a decision ask the owner structured single- and multi-select questions rendered like Claude Code, keep exactly two project modes (an explicitly set project or none, with engine inheritance removed), and reach the engine's commands through a slash suggestion list that leaves hand-typing and ordinary arrow and Enter behaviour intact — all proven by real-terminal end-to-end verification that fails on regression.
- Class: minor
- Preset: python
- Version files: none
- Created: 2026-12-10T10:36:31+00:00

## What is included

- Add a structured agent question mechanism to the engine (`20261210103630_add-a-structured-agent-question-mechanis`, done)
- Carry an explicit project scope on the engine message stream (`20261210103630_carry-an-explicit-project-scope-on-the-e`, done)
- Prove all new client behaviours in a real terminal session (`20261210103630_prove-all-new-client-behaviours-in-a-rea`, done)
- Report pending agent questions to an idle session and hand the owner's recorded answer to the asking agent (`20261211103307_report-pending-agent-questions-to-an-idl`, done)
- Report pending agent questions in the engine session state (`20261211134716_report-pending-agent-questions-in-the-en`, done)
- Keep the owner's accept and send-back decisions working from the client (`20261212092853_keep-the-owner-s-accept-and-send-back-de`, done)
- Make the engine's unit suite pass again (`20261212092853_make-the-engine-s-unit-suite-pass-again`, done)
- Restore the green self-hosting and control end-to-end runs (`20261212203809_restore-the-green-self-hosting-and-contr`, done)
- Review the delivered review-is-the-last-stage behaviour (`20261212203809_review-the-delivered-review-is-the-last-`, done)
- Review the delivered unbounded agent context and file writes (`20261212203809_review-the-delivered-unbounded-agent-con`, done)

## Artifacts

- Changelog: `CHANGELOG.md`
- Release record: `releases/0.6.0/release.md`
