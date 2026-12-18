# Release plan 20261218040346283490_split-oversized-audit-diffs-among-reviewer-subag

- Project: `forgel-1d2bf685`
- Request: Harden audit and failure-context handling
- Class: minor
- Status: running
- Created: 2026-12-18T04:11:53+00:00
- Plan: `20261218040405_split-oversized-audit-diffs-among-review`

## Release scope

The whole recorded request.

## Request

Split oversized audit diffs among reviewer subagents with stated chunk scopes, aggregate their findings and re-verify each concrete finding against the full diff; require resolution of request ambiguities through recorded owner questions and answers checked by planning and release audit; and remove tail truncation from QA, test and respec failure contexts so complete text reaches prompts, with long-context tests proving the tail arrives.

## Repositories

- `main` — pending, preset python, base 0.11.0, releases 0.12.0

## Tasks

- `20261218041153_deliver-complete-failure-contexts-withou` — Deliver complete failure contexts without tail truncation (main, done)
- `20261218041153_require-recorded-owner-answers-for-reque` — Require recorded owner answers for request ambiguities (main, done)
- `20261218041153_split-oversized-audit-diffs-among-review` — Split oversized audit diffs among reviewer subagents and re-verify findings (main, done)
- `20261218053703_oversized-audit-change-sets-split-among-` — Oversized audit change sets split among scoped reviewer subagents and their findings re-verified (main, pending)

## Audit

- Rounds: 1
- Verdict: fail
- Report: `docs/program/releases/20261218040346283490_split-oversized-audit-diffs-among-reviewer-subag/audit.md`
