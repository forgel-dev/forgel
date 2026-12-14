# Task Review: Verify the client's unfiltered no-project mode on a real terminal

- Task: `20261214132816_verify-the-client-s-unfiltered-no-projec`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-14T14:29:31+00:00

## Summary

The change brings the real-terminal verification of the installed client in line with the recorded project modes. The no-project step now prepares live work in both fixture projects, reads the daemon's own project list and states, starts a session where neither the folder nor a command names a project, and judges the terminal screen for: the plain statement that no project is set, no project row naming a project as the session's own or claiming the engine as source, and an unfiltered list in which every project the daemon holds appears with its own identifier, name and state and no entry carries another project's identifier. The previous expectation that a no-project session shows no task is gone. The unfiltered expectations are added inside the already-declared real-terminal observations; no new observation was declared and none was skipped, and the gate still fails if the engine's project is inherited. New unit tests over synthetic screens prove the judgements pass for an unfiltered screen with work and turn red when a project is withheld, misattributed or named as the session's own, and when a project-scoped screen leaks another project's task; none of them reads a documentation file. The README wording is accurate for the new behaviour and carries no volatile implementation detail. The QA verdict, the environment e2e gate and the task test command all pass.

## Requirements

- FR-1: a no-project session on a real terminal shows the work the daemon holds for every project, with nothing filtered out.: pass — The no-project step holds live work in both fixture projects, clears the engine session project, reads the daemon's project list with the states it holds, and requires the newest unfiltered list on the terminal to carry every one of those projects with its own state.
- FR-2: in that session the screen names no project of its own and every item carries its real project's name.: pass — unfiltered_names_no_project requires the plain no-project statement and rejects any project row that names a project as its own or claims the engine as source; unfiltered_attribution_ok requires each project's own name inside its own segment and no other project's identifier in it, with its own state.
- FR-3: no expectation requires a no-project session to show no task, and showing every project's work leaves the verification passing.: pass — The old assertion that a no-project session names no task and that the engine names no project is removed from the no-project step; a unit test feeds a screen carrying running and completed work through the judgement and it passes, and the real gate runs against both projects holding paused work.
- FR-4: a folder-set and a command-set session each show only that project's work.: pass — The new shows_only_project_work judgement is used in the project-scoped steps, requiring the session's own work present and rejecting any other project's work token; the QA verdict and declared e2e pass.
- FR-5: the verification fails when a no-project session withholds or misattributes a project's work, or a scoped session leaks another project's task.: pass — Unit tests over synthetic screens turn unfiltered_attribution_ok, unfiltered_mode_ok and shows_only_project_work red for a withheld project, swapped states, a swapped name, a project named as the session's own, a missing statement, and an injected foreign task.
- FR-6: the verification still fails when a session started outside every attached repository inherits the engine's project.: pass — The inheritance observation and the legacy-unselected observation are retained unchanged; the no-project step also rejects any engine source on a project row, so inheritance keeps turning the gate red.
- FR-7 (constraints): no new declared observations, no client or engine behaviour change, and no unrelated files.: pass — Only judgement logic, the no-project step and its unit tests changed; no new e2e scenario was declared, the client and engine were not touched, and the only files attributed are the e2e driver, its README and the new unit test module.
- Documentation is judged by reading, not by tests.: pass — tests/e2e/README.md is updated to describe the no-project session showing every project's work attributed to its own project; no test reads the documentation, and the new unit tests read only synthetic screens.

## Blocking

- none

## Test Removals

- none


