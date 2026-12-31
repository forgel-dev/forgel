# Release 20261231113839500964_deploy-is-deleted-everywhere-the-console-deploy-

- Project: `forgel-1d2bf685`
- Request: Remove deploy and clean the obsolete command layer
- Class: minor
- Status: released
- Finalized: 2026-12-31T16:44:01+00:00

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
| `main` | python | 0.25.0 | 0.26.0 | v0.26.0 | 323e6d405a3d4b8e24cd2c7d3d97eecaf10e37bb | https://github.com/forgel-dev/forgel/releases/tag/v0.26.0 | — |

## Release audit

- Verdict: pass
- Summary: The audited release ("Remove deploy and clean the obsolete command layer", scope = owner request §4.2 and §4.3 of the Show HN request: delete deploy everywhere and clean the command layer) is delivered and verified.

What the release record shows and the evidence confirms: four reviewed tasks are done — (0) console command list, help, doctor output and command documentation brought in line with the handled commands, (1) the chat agent's action vocabulary and the controlling agent's operations matched to what the runtime actually carries out, (2) a new declared real-terminal end-to-end scenario `command_surface`, and (3) the deploy capability removed from the engine (CLI subcommand, handler module, deploy-only material, docs and tests). The audit's change set (base 0.26.0-alpha.2 → tip 0.26.0-alpha.4) carries tasks 0 and 2: COMMAND_METHODS extracted in chat.py with usage/unknown-command refusals marked explain=False so they never reach the model, console COMMANDS cleaned (/deploy gone, /start, /list, /run, /sync, /reconcile, /proposals, /approve, /reject, /e2e, /control, /release, /cost added), the editline Tab-completion binding, the rewritten en/ru help text, the README console block and doctor description, new unit tests (test_command_surface.py, test_command_surface_gate.py, extended test_console.py/test_doctor.py), and the `command_surface` scenario declared in environment.yaml and documented in tests/e2e/README.md. Tasks 1 and 3 were committed before this audit base; their files (agent.py, controller.py, coding_agent.py, daemon.py, release_train.py, deploy.py, cli.py, deploy material, docs) do not appear in this diff, and their delivery is evidenced by their QA/review records and by the audit-time suites and end-to-end run.

Verification evidence: unit suites green (metaharness 2840 tests OK, code 1376 tests OK, sdk 146 tests OK); all eight declared e2e commands exit 0, and the declared real-terminal run reports `command_surface` green on every named property — console help/completion/handled 30/30/30 with no missing or extra command, all 30 commands reachable in a real console on a real terminal, `/deploy` and `/accept` refused with state unchanged, `forgel deploy` refused as an unknown choice (exit 2) with no deploy in listing/help/doctor, chat agent offering exactly the executable actions with a removed `accept` refused and not performed, and the controlling agent refusing both an unknown operation and the obsolete `accept` without rework or state change.

No blocking defect was found, nothing contradicts a recorded owner decision (D-169, D-171 both follow directly from the owner's §4 message; no unattributed owner decision), no release approval gate, reconciliation decision, file-proposal decision or acceptance criterion changed, no test was removed or weakened in the audited change set, and the internal alpha version 0.26.0-alpha.4 is the correct pre-publication state. Coverage below corrects the record's stale plan-time task numbering (it labelled the deploy task "0", the console task "2" and the scenario task "3") to the indices of the actual release task list and adds the image/build-input and e2e-proof rows the record folded into other rows.
- Findings:
- none
- Gate decision: agree
- Gate reason: The pass is consistent with the recorded evidence: all three unit suites and all eight declared e2e runs exited 0, all four release tasks are done with QA and review passing, the command_surface scenario confirms the removed deploy/accept operations and the matching console surface, and the result covers every release requirement and stated acceptance with recorded evidence while carrying no findings.
- Gate retained findings:
- none
- Gate rejected findings:
- none
- Gate errors named on a re-ask:
- none

## Final versioning

- Versions finalized: True
- Internal alpha versions replaced by the final version:
- `main:pyproject.toml`: 0.26.0-alpha.4 -> 0.26.0
