# Release plan 20261215162341502079_deliver-the-owner-s-new-work-items-fix-forgel-co

- Project: `forgel-1d2bf685`
- Request: Fix immediate Forgel Code and release-audit defects and remove the legacy client
- Class: minor
- Status: planned
- Created: 2026-12-15T16:54:28+00:00
- Plan: `20261215162516_fix-immediate-forgel-code-and-release-au`

## Release scope

Release 1 of 3: Fix immediate Forgel Code and release-audit defects and remove the legacy client — Make Enter send the typed client message; re-invoke the auditor when any unit or end-to-end test exits non-zero despite a PASS verdict; repair the three failing no-project terminal scenarios from the 20261214184720470682 release audit; and remove the old interactive engine client launched with no arguments.
Later releases, in recorded order, out of scope for this release:
- Harden audit and failure-context handling — Split oversized audit diffs among reviewer subagents with stated chunk scopes, aggregate their findings and re-verify each concrete finding against the full diff; remove tail truncation from QA, test and respec failure contexts so complete text reaches prompts and long-context tests prove the tail arrives; and enforce resolution of request ambiguities through recorded owner questions and answers in planning and release audit.
- Move the end-to-end launch contract into the acceptance repository — On control extraction, carry the e2e launch declaration and scenarios into the acceptance repository, run end-to-end commands from there against an installed engine version instead of working-repository sources, and keep QA stage logic in the engine.

## Request

Deliver the owner's new work items: fix Forgel Code so pressing Enter sends the typed message; re-invoke the release auditor when any unit or end-to-end test exited non-zero despite a PASS verdict; repair the three failing no-project terminal end-to-end scenarios from the audit of release 20261214184720470682; remove the old interactive Forgel client started by invoking the engine without a command; and land the four deferred engine follow-ups on control extraction carrying the end-to-end launch declaration into the acceptance repository, audit of oversized diffs through subagents with re-verification against the full diff, resolution of ambiguities through recorded owner questions and answers checked by planning and audit, and removal of tail truncation from failure contexts.

## Repositories

- `main` — pending, preset python, base 0.8.0, planned 0.9.0
- `code` — pending, preset python, base 0.10.0, planned 0.11.0

## Tasks

- `20261215165428_re-invoke-the-auditor-when-a-test-exited` — Re-invoke the auditor when a test exited non-zero behind a PASS verdict (main, pending)
- `20261215165428_remove-the-old-interactive-forgel-client` — Remove the old interactive Forgel client started with no arguments (main, pending)
- `20261215165428_restore-the-no-project-real-terminal-sce` — Restore the no-project real-terminal scenarios in the client (code, pending)
- `20261215165428_send-the-typed-message-when-enter-is-pre` — Send the typed message when Enter is pressed in Forgel Code (code, pending)
- `20261215165428_verify-enter-to-send-and-no-project-beha` — Verify Enter-to-send and no-project behaviour in the real-terminal gate (main, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
