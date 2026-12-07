# Task Review: Resolve the client's active project automatically at startup

- Task: `20261207111152_resolve-the-client-s-active-project-auto`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-07T15:42:01+00:00

## Summary

The attributed change implements automatic active-project resolution for the client session: a new fogel_code/project.py asks the engine which project owns the startup folder (`project-for`) and, failing that, which project the engine currently advances (`active`), returning the project together with its origin and any source failure; the interactive session uses the resolved project as the single project of the session, states how it was determined in the header, and keeps an in-session switch as the owner's own selection without recording it for later sessions. The session store no longer decides the interactive session's project (its docstring is corrected and the README states that `forgel-code use` only scopes one-shot commands). The engine contract documents the two new read-only project questions and the folder-containment rule, and the README/CHANGELOG describe the behaviour without volatile detail. The removed tests are accounted for: each is either replaced by a named test present in the change or, in the enclosing-directory walk case, replaced by three named tests that cover containment, innermost-folder precedence and inherited folders, which matches the documented contract that the engine answers containment for the folder itself. No unrelated, temporary or generated file is included, and no secret or weakened test is present. QA reports the environment and repository test gates passing, so the deterministic checks are satisfied.

## Requirements

- FR-1 Startup folder at or below the root of an attached repository is the active project with no manual step: pass — project.resolve asks `project-for` for the absolute startup folder first and returns the folder origin when a project is named; the engine answer is documented as covering the folder itself or any folder below it.
- FR-2 The folder rule holds for a freshly encountered folder and never depends on an earlier selection: pass — Folder ownership is asked from the engine and the contract records that the answer depends only on attached repositories, never on a selection; the store is no longer read for the interactive session.
- FR-3 When the folder is in no attached repository, the engine's current project is shown: pass — resolve falls back to `active` when `project-for` names no project, returning the engine origin.
- FR-4 When neither names a project, the screen states plainly that no project is active: pass — resolve returns UNKNOWN with no project and the session wording (project_none) states that neither the folder nor the engine names a project.
- FR-5 A project selected in an earlier session never decides a new session: pass — session.py documents that the interactive session does not read the store; README states `forgel-code use` never decides which project a session opens on, and the replacement test test_a_project_selected_by_an_earlier_session_is_not_shown covers it.
- FR-6 The top of the screen names the active project when the session opens: pass — The project line is part of the session header and is drawn from the resolved project on the first paint.
- FR-7 The same part of the screen makes plain how the project was determined: pass — Distinct wordings exist for folder-derived, engine-inherited, plain owner selection, none active and not determined, so the four origins are told apart (spec allows free wording).
- FR-8 Every project operation of the session acts on the resolved project: pass — The resolved project is used as the session's project key for the project-scoped engine commands; the origin is displayed beside it.
- FR-9 Installation operations act on no project: pass — resume, pause, history, projects and the two project questions send no `--project`; the contract records that these commands take none.
- FR-10 An explicit switch overrides for the rest of the session and is shown as the owner's selection: pass — A switch sets the session origin to SELECTION and the header then shows the switched project with the plain selection wording.
- FR-11 An explicit switch does not become a later session's startup project: pass — The switch is not recorded for the working place; the README says so and the replacement test test_a_switch_does_not_decide_a_later_session_in_the_same_place covers it.
- FR-12 An unreadable startup folder uses the engine's project and reports the folder could not be consulted: pass — resolve keeps the project-for failure in folder_failure, returns the engine project with the ENGINE origin, and the session surfaces the reported failure rather than presenting the result as folder-derived.
- FR-13 An unestablishable engine project is stated as not determined instead of guessed: pass — When both questions fail or name nothing, resolve returns UNKNOWN and the session uses the project_unknown wording carrying the failure detail.
- AC-1 Starting at the root of an attached repository shows that project as active: pass — Covered by the folder-first resolution and the ScreenTest/ResolutionTest cases named in the change.
- AC-2 Starting in a folder nested below such a root shows the same project: pass — Covered by test_a_folder_below_an_attached_place_inherits_that_place and the containment rule documented in the engine contract.
- AC-3 A freshly encountered attached repository resolves from its folders: pass — The answer comes from `project-for` over attached repositories, not from any remembered place.
- AC-4 A folder in no attached repository shows the engine's current project: pass — The `active` fallback returns the engine origin.
- AC-5 Neither source naming a project states plainly that none is active: pass — project_none wording, origin UNKNOWN, no project key sent.
- AC-6 With a different project selected earlier, a folder of an attached project still wins: pass — The store selection is not consulted for session resolution; the folder answer is used.
- AC-7 The top of the screen states the project and whether it came from folder or engine: pass — Distinct folder and engine wordings are added to the message table and used by the project line.
- AC-8 Project operations act on the active project; installation operations on none: pass — The resolved key is attached to project-scoped commands and omitted for installation commands.
- AC-9 A switch changes subsequent operations and is shown as the owner's selection: pass — Switch sets the session origin to SELECTION and the session's project key used by later commands.
- AC-10 A switch leaves a later session's startup project decided by the folder: pass — The switch is not persisted for the working place; a later session resolves from the folder again.
- AC-11 Unreadable folder with an available engine project shows that project and reports the folder problem: pass — folder_failure is carried into the Resolution and reported while the engine project is used.
- AC-12 An unestablishable engine project states that the project could not be determined: pass — project_unknown wording with the failure detail; no project is shown.
- Removed tests are removed or replaced with the named replacement present in the change: pass — Each justified removal names a replacement test present in the attributed diff, and the enclosing-directory walk removal is covered by the three named resolution/screen tests, matching the documented containment contract.
- Documentation is accurate text and carries no volatile implementation detail: pass — README, CHANGELOG and engine contract describe behaviour and the stable request/response contract of the two project questions without internal structure, timings or local environment.
- No unrelated, temporary, debug or generated file is committed and no test is weakened: pass — All attributed files are the code, tests and documentation this task needs; no secret, debug artifact or unexplained test change is present.

## Blocking

- none

## Test Removals

- line:def test_the_startup_place_and_every_folder_above_it_are_asked_about(self) -> None:

- tests/test_project.py::ScreenTest::test_a_switch_is_remembered_for_the_working_place: replaced -> tests/test_project.py::ScreenTest::test_a_switch_records_no_working_place
- tests/test_project.py::ScreenTest::test_the_working_place_of_a_previous_switch_is_found_again: replaced -> tests/test_project.py::ScreenTest::test_a_switch_does_not_decide_a_later_session_in_the_same_place
- tests/test_project.py::ResolutionTest::test_an_explicit_selection_wins_over_both_sources: replaced -> tests/test_project.py::ResolutionTest::test_a_project_selected_earlier_does_not_decide_the_place
- tests/test_interactive.py::SessionFlowTest::test_the_selected_project_is_shown: replaced -> tests/test_interactive.py::SessionFlowTest::test_the_project_of_the_place_is_shown and test_a_project_selected_by_an_earlier_session_is_not_shown
- tests.test_project.ResolutionTest.test_the_startup_place_and_every_folder_above_it_are_asked_about: replaced -> The client no longer walks enclosing directories because `project-for` answers containment for the folder itself; the rule is covered by tests.test_project.ResolutionTest.test_an_enclosing_folder_attaches_the_project_it_carries, tests.test_project.ResolutionTest.test_the_closest_attached_folder_decides and tests.test_project.ScreenTest.test_a_folder_below_an_attached_place_inherits_that_place.
