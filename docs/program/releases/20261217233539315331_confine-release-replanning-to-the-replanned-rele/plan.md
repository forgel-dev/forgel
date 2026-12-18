# Release plan 20261217233539315331_confine-release-replanning-to-the-replanned-rele

- Project: `forgel-1d2bf685`
- Request: Confine release replanning to the replanned release
- Class: minor
- Status: finalizing
- Created: 2026-12-17T23:48:28+00:00
- Plan: `20261217233745_confine-release-replanning-to-the-replan`

## Release scope

Release 1 of 4: Confine release replanning to the replanned release — Make `release_replan` local to one release only: no sizing run and no recalculation or change of the product description, the roadmap, other requests' sizing or any other release; requirements the owner adds during a replan belong to the replanned release and enter its new plan; roadmap entries and other sizings stay untouched, with tests proving the surrounding state is unchanged after a replan.
Later releases, in recorded order, out of scope for this release:
- Self-contained engine and client installers with a dedicated dependency environment — Both installers create their own isolated virtual environment, install every runtime dependency there (including the GitHub integration and token counting) and switch all installed executables and launchers — engine, client and daemon — to it, so nothing relies on system Python or globally installed packages; install and update are one self-contained action with no manual pip/venv steps that works immediately after install, including from a newly started terminal, and a running daemon is restarted on the newly installed copy.
- Native tool calling for the roles that turn an owner request into work — Product agent, planner, requirements writer, the planner gates that filter review findings and judge specification deviations, and the question-and-answer handling they use declare their stage-allowed actions through the provider's native tool-calling API and execute structured tool calls instead of text markup or guessed JSON, keeping the JSON/text path as a fallback for services without tools; each role covered by its own tests, with no hard limit or retry counter that interrupts the development loop.
- Native tool calling for the remaining model-using roles with a real-run regression check — Release auditor, task reviewer, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent, quality check and completeness decision get the same native tool declarations and structured execution with JSON/text fallback; each role declares only actions valid at its stage, existing native paths of coding agent, controller and chat agent stay in force, and a real run plus an end-to-end check proves no role falls back to tool markup or fixed JSON when native tools are available and fails on regression.

## Request

Confine release replanning to the replanned release alone, complete native tool calling for every remaining model-using role with a text fallback and a real-run regression check, and make engine and client installation self-contained in a dedicated dependency environment.

## Repositories

- `main` — pending, preset python, base 0.10.0, releases 0.11.0

## Tasks

- `20261217234827_add-a-confined-replanning-mode-to-the-pl` — Add a confined replanning mode to the planner (main, done)
- `20261217234827_confine-the-release-replan-operation-to-` — Confine the release replan operation to its release (main, done)
- `20261217234827_keep-the-replanned-release-s-own-record-` — Keep the replanned release's own record intact (main, done)
- `20261217234827_verify-confined-replanning-in-a-declared` — Verify confined replanning in a declared real-run scenario (main, done)

## Audit

- Rounds: 1
- Verdict: pass
- Report: `docs/program/releases/20261217233539315331_confine-release-replanning-to-the-replanned-rele/audit.md`
