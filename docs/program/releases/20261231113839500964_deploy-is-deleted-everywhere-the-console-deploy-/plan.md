# Release plan 20261231113839500964_deploy-is-deleted-everywhere-the-console-deploy-

- Project: `forgel-1d2bf685`
- Request: Deploy is deleted everywhere: the console deploy command, the engine command-line deploy capability, handlers, documentation and tests. The command layer is cleaned so nothing advertises or accepts what does not exist: chat actions and prompt instructions no longer list missing actions; a declared reject action is either removed or actually handled; task acceptance actions are gone; the controlling agent does not accept an obsolete accept operation and an unknown operation never silently becomes rework; dead unused rejection helper code is removed; the engine console command list, command help, doctor output and command documentation match the commands that actually exist; dead console commands are removed and live commands appear in help and in the console's suggestion/completion list. Release approval gates, reconciliation decisions, file-proposal decisions and acceptance criteria are unchanged.
- Class: minor
- Status: planned
- Created: 2026-12-31T12:28:26+00:00
- Plan: `20261231114501_deploy-is-deleted-everywhere-the-console`

## Release scope

The whole recorded request.

## Request

Deploy is deleted everywhere: the console deploy command, the engine command-line deploy capability, handlers, documentation and tests. The command layer is cleaned so nothing advertises or accepts what does not exist: chat actions and prompt instructions no longer list missing actions; a declared reject action is either removed or actually handled; task acceptance actions are gone; the controlling agent does not accept an obsolete accept operation and an unknown operation never silently becomes rework; dead unused rejection helper code is removed; the engine console command list, command help, doctor output and command documentation match the commands that actually exist; dead console commands are removed and live commands appear in help and in the console's suggestion/completion list. Release approval gates, reconciliation decisions, file-proposal decisions and acceptance criteria are unchanged.

## Repositories

- `main` — pending, preset python, base 0.25.0

## Tasks

- `20261231122826_bring-the-engine-console-command-help-do` — Bring the engine console, command help, doctor output and command documentation in line with the commands that exist (main, pending)
- `20261231122826_make-the-agent-action-vocabulary-and-the` — Make the agent action vocabulary and the controlling agent's operations match what is handled (main, pending)
- `20261231122826_prove-the-cleaned-engine-command-surface` — Prove the cleaned engine command surface in a declared real-terminal end-to-end scenario (main, pending)
- `20261231122826_remove-the-deploy-capability-from-the-en` — Remove the deploy capability from the engine (main, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
