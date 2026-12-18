# Plan: On control extraction, carry the e2e launch declaration and scenarios into the acceptance repository, run end-to-end commands from there against an installed engine version rather than working-repository sources, and keep QA stage logic in the engine.

- Plan: `20261218100338_on-control-extraction-carry-the-e2e-laun`
- Project: `forgel-1d2bf685`
- Created: 2026-12-18T10:26:32+00:00
- Tasks: 2

## Notes

Correction of the release requirements review on the recorded owner decision D-077 release. The set no longer splits one cohesive change into runtime and test tasks: the writer of the end-to-end launch declaration stays task 0, and the reader of that declaration is merged with the declared real-run scenario that proves it into task 1, so the new declared end-to-end scenario sits in the task that changes the behaviour it covers. The layout qualifier is now stated explicitly: the acceptance-repository declaration is read only for projects whose end-to-end scenarios live in a separate acceptance repository (control separated); for a project whose control is combined with the code repository — including Forgel itself — the declaration continues to be read from the repository that owns the scenarios, so D-117 stays in force and this release's own declared run keeps working. Task 0 still owns the sole writing of the declaration and is the only place the working repository's settings stop declaring end-to-end commands; task 1 only reads and runs, and never writes. Ordering, repositories and the recorded owner decision are unchanged.

## Release review findings (addressed)

task -1 [completeness]: decomposition kept cohesive — the declared real-run scenario is folded into the reader/runner task it verifies; no task is test-only. task 1 [contradiction]: acceptance-repository reading and the fail-fast rule are confined to the separate-acceptance-repository layout, and the combined layout keeps reading the declaration of the repository that owns the scenarios, matching D-117 and this release's own declared run. Earlier findings remain fixed: writer owned by task 0 only, tasks 1 declares only the affected scenario of the declared command, and task 0's constraints no longer contradict its own requirements about the working repository's settings.

## Release review findings

task 0 [contradiction]: The specification's own end-to-end scope statement says "the declared end-to-end command that extracts project control, only the scenario(s) that assert this declaration and change with it; no other declared command and no other named scenario is named", yet the end-to-end scope list declares "env PYTHONPATH=src python tests/e2e/run_control_e2e.py (whole command)". The command declares named scenarios, so naming the whole command contradicts the spec's own scoping statement and the rule that a task names only the scenarios of a declared command that it affects.; task 1 [contradiction]: R11 and AC7 confine the change to the declared control-extraction scenario set and the new separated-layout scenario, and the summary states "only the scenario(s) this task adds or affects together with that control-extraction scenario; the other declared commands and named scenario sets stay declared and unchanged", but the end-to-end scope list declares "env PYTHONPATH=src python tests/e2e/run_control_e2e.py (whole command)". The whole declared command may not be claimed when it declares scenarios; only the affected scenarios of that command may be listed.

## Release review

The release review found defects in the set:
- task 0 [contradiction]: The specification's own end-to-end scope statement says "the declared end-to-end command that extracts project control, only the scenario(s) that assert this declaration and change with it; no other declared command and no other named scenario is named", yet the end-to-end scope list declares "env PYTHONPATH=src python tests/e2e/run_control_e2e.py (whole command)". The command declares named scenarios, so naming the whole command contradicts the spec's own scoping statement and the rule that a task names only the scenarios of a declared command that it affects.
- task 1 [contradiction]: R11 and AC7 confine the change to the declared control-extraction scenario set and the new separated-layout scenario, and the summary states "only the scenario(s) this task adds or affects together with that control-extraction scenario; the other declared commands and named scenario sets stay declared and unchanged", but the end-to-end scope list declares "env PYTHONPATH=src python tests/e2e/run_control_e2e.py (whole command)". The whole declared command may not be claimed when it declares scenarios; only the affected scenarios of that command may be listed.

## Repositories

- none

## Backlog

1. `20261218102632_carry-the-end-to-end-launch-declaration-` Carry the end-to-end launch declaration into the acceptance repository
   - repo: main
   - spec: `docs/program/specs/20261218102632_carry-the-end-to-end-launch-declaration-.md`
   - summary: This task owns the sole place the end-to-end launch declaration is written. When a project's end-to-end scenarios live in their own acceptance repository — both when that location is created and when the control layer is separated out — the declaration that launches them is written there: the declared end-to-end commands, the named scenarios each command exposes, the stated requirements, and the setup that installs the engine as an installed version rather than from the working repository's sources. The project's own settings left in the working repository declare no end-to-end commands afterwards, so there is exactly one place that launches the scenarios and nothing is left behind in a repository the acceptance repository does not contain. Nothing else in those settings is removed or narrowed: their other declarations and gates stay intact, and only the end-to-end runs stop being declared in the working repository. End-to-end scope: the declared end-to-end command that extracts project control, only the scenario(s) that assert this declaration and change with it; no other declared command and no other named scenario is named.

   - blocked: the release review correction returned no respec changes
2. `20261218102632_run-the-declared-end-to-end-commands-fro` Run the declared end-to-end commands from the acceptance repository
   - repo: main
   - spec: `docs/program/specs/20261218102632_run-the-declared-end-to-end-commands-fro.md`
   - summary: One cohesive change: read the launch declaration from the repository that owns the scenarios and run the commands it declares there. For a project whose end-to-end scenarios live in a separate acceptance repository (control separated), the engine reads the launch declaration from that acceptance repository and runs its commands with that repository as their working directory, against the installed engine version the declaration names and not against engine sources of any working repository; for a project whose control is combined with the code repository the declaration continues to be read from the repository that owns the scenarios, as the layout rule requires. The same reading applies wherever the engine runs the declared end-to-end set — a task's affected end-to-end verification and the release-level run of the whole set alike. The engine keeps owning the verification stage; the commands themselves come only from the declaration. When a separated acceptance repository does not hold a readable declaration the work fails naming what must be provided, instead of running nothing or falling back to an earlier location. This change does not place, move, rewrite or remove the declaration in the acceptance repository; it only consumes what that repository declares. Included in the same change is the declared real-run scenario that proves the behaviour in a real run: a project whose control has been separated runs its declared end-to-end commands from the acceptance repository against the installed engine version the declaration names, with no engine sources of a working repository present, passes, and fails on regression; it follows the deterministic-outcome and state-reset rules. End-to-end scope: the declared end-to-end command that runs the control-extraction scenario, only the scenario(s) this task adds or affects together with that control-extraction scenario; the other declared commands and named scenario sets stay declared and unchanged.

   - blocked: the release review correction returned no respec changes
