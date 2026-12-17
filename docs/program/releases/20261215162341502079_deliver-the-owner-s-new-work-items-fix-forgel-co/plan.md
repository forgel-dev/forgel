# Release plan 20261215162341502079_deliver-the-owner-s-new-work-items-fix-forgel-co

- Project: `forgel-1d2bf685`
- Request: Fix immediate Forgel Code and release-audit defects and remove the legacy client
- Class: minor
- Status: running
- Created: 2026-12-16T11:58:14+00:00
- Plan: `20261216102138_fix-immediate-forgel-code-and-release-au`

## Release scope

Release 1 of 3: Fix immediate Forgel Code and release-audit defects and remove the legacy client — Fix Enter-to-send in Forgel Code; re-invoke the release auditor when any unit or end-to-end test exits non-zero despite a PASS verdict; repair the three failing no-project terminal end-to-end scenarios from the audit of release 20261214184720470682; and remove the old interactive Forgel client started by invoking the engine without a command.
Later releases, in recorded order, out of scope for this release:
- Harden audit and failure-context handling — Split oversized audit diffs among reviewer subagents with stated chunk scopes, aggregate their findings and re-verify each concrete finding against the full diff; require resolution of request ambiguities through recorded owner questions and answers checked by planning and release audit; and remove tail truncation from QA, test and respec failure contexts so complete text reaches prompts, with long-context tests proving the tail arrives.
- Move the end-to-end launch contract into the acceptance repository — On control extraction, carry the e2e launch declaration and scenarios into the acceptance repository, run end-to-end commands from there against an installed engine version rather than working-repository sources, and keep QA stage logic in the engine.

## Request

Deliver the owner's new work items: fix Forgel Code so pressing Enter sends the typed message; re-invoke the release auditor when any unit or end-to-end test exited non-zero despite a PASS verdict; repair the three failing no-project terminal end-to-end scenarios from the audit of release 20261214184720470682; remove the old interactive Forgel client started by invoking the engine without a command; and land the four deferred engine follow-ups on control extraction carrying the end-to-end launch declaration into the acceptance repository, audit of oversized diffs through subagents with re-verification against the full diff, resolution of ambiguities through recorded owner questions and answers checked by planning and audit, and removal of tail truncation from failure contexts.

## Repositories

- `main` — pending, preset python, base 0.8.0, planned 0.9.0
- `code` — pending, preset python, base 0.10.0, planned 0.11.0

## Tasks

- `20261215165428_re-invoke-the-auditor-when-a-test-exited` — Re-invoke the auditor when a test exited non-zero behind a PASS verdict (main, done)
- `20261215165428_remove-the-old-interactive-forgel-client` — Remove the old interactive Forgel client started with no arguments (main, cancelled)
- `20261215165428_restore-the-no-project-real-terminal-sce` — Restore the no-project real-terminal scenarios in the client (code, done)
- `20261215165428_send-the-typed-message-when-enter-is-pre` — Send the typed message when Enter is pressed in Forgel Code (code, done)
- `20261215165428_verify-enter-to-send-and-no-project-beha` — Verify Enter-to-send and no-project behaviour in the real-terminal gate (main, cancelled)
- `20261216115814_declare-deterministic-outcome-and-state-` — Declare deterministic-outcome and state-isolation rules for end-to-end work (main, done)
- `20261216115814_re-invoke-the-auditor-when-a-test-failed` — Re-invoke the auditor when a test failed despite a PASS verdict (main, done)
- `20261216115814_remove-local-ordinary-text-interception-` — Remove local ordinary-text interception in Forgel Code (code, done)
- `20261216115814_remove-the-old-interactive-forgel-client` — Remove the old interactive Forgel client started without a command (main, done)
- `20261216115814_remove-the-unstable-no-project-scenarios` — Remove the unstable no_project scenarios from the declared end-to-end set (main, done)
- `20261216115814_restart-a-running-daemon-after-the-combi` — Restart a running daemon after the combined client install or update (code, done)
- `20261216115814_restart-a-running-daemon-after-the-engin` — Restart a running daemon after the engine is installed or updated (main, pending)
- `20261216115814_verify-the-release-s-client-behaviour-in` — Verify the release's client behaviour in the real-terminal gate (main, done)
- `20261217141803_make-the-empty-streamed-answer-re-ask-de` — Make the empty-streamed-answer re-ask deterministic and the unit suite green (main, pending)
- `20261217141803_star-the-binding-end-to-end-rules-in-the` — Star the binding end-to-end rules in the native context instructions (main, pending)

## Audit

- Rounds: 1
- Verdict: fail
- Report: `docs/program/releases/20261215162341502079_deliver-the-owner-s-new-work-items-fix-forgel-co/audit.md`
