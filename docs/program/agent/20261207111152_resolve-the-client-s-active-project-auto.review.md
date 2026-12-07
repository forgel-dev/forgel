# Task Review: Resolve the client's active project automatically at startup

- Task: `20261207111152_resolve-the-client-s-active-project-auto`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-07T14:48:38+00:00

## Summary

The diff adds a real resolution layer and screen wording, but it resolves both sources through the wrong engine interface and documents behaviour the code does not have. `forgel_code/project.py` asks `session --session <absolute path>` for the startup folder and `session` (no name) for the engine fallback. The recorded engine contract added in this same diff states that a session reports only `the project selected in that session` and that `a session the engine has not seen before selects no project` — so the 'folder' answer is a remembered selection keyed by the place, which is exactly the earlier-selection mechanism the task forbids, and the 'engine' answer is the default session's selection, not the project the engine is currently working on. The engine's real interfaces for these two questions are `project-for <folder>` and `active` (`src/forgel/client.py`, `src/forgel/project_resolution.py`), the latter documented as the project holding the engine's active work. The test stand-in was written to give `session --session <path>` repository-ownership semantics, so the suite proves an interface the engine does not have. Consequently AC-1..AC-4 and AC-6 are not delivered: a freshly encountered attached repository resolves to nothing, and the engine fallback names a selection rather than the running work. The README and CHANGELOG additionally assert that the folder answer 'comes from the repositories attached to projects' and 'never depends on anything selected before', and the README says an explicit selection inside a working place is recorded for that place so a later session there finds it — both statements are contradicted by the code and by the requirement that a switch never decides a later session.

## Requirements

- FR-1: a startup folder at the root of a repository attached to a project, or below it, shows that project as active with no manual step.: fail — Resolution asks `session --session <abs path>`; the recorded contract (docs/engine-contract.md §7) says that reports a project selected in that session, and an unseen session selects nothing. Repository ownership is exposed by `project-for`, which the client never calls.
- FR-2 / AC-3: the folder rule holds for a place the client was never used in and is never inferred from an earlier selection.: fail — The folder answer is literally the project selected in a session named after the place, so a freshly encountered attached repository yields nothing and a place used before yields whatever was selected there.
- FR-3 / AC-4: when the startup folder is in no attached repository, the project the engine is currently working on is shown.: fail — The fallback issues `session` with no name, which the recorded contract says reports the selection of the default session, not the engine's active work. The engine's own answer to that question is `forgel active` (`project_resolution.active_project`).
- FR-4 / AC-5: when neither source names a project the client states plainly that no project is active and shows no other project's work.: pass — `project_none` wording and the empty working-state path state this plainly; covered by tests.
- FR-5 / AC-6: a project selected in an earlier session never decides a new session.: fail — Because the folder answer is a per-place session selection, an earlier selection for that place is exactly what a new session in it will show.
- FR-6 / AC-7: the top of the screen names the active project when the session opens.: pass — `project_line` is drawn from the startup composition and names the project.
- FR-7: the same part of the screen makes plain how the project was determined (folder, engine, owner's selection, none).: pass — Distinct wordings exist for folder, engine, owner selection and none; the origin label is correct even though the folder/engine sources themselves resolve incorrectly.
- FR-8 / AC-8: every operation that acts on a project acts on the resolved project; installation operations act on none.: pass — `commands.PROJECT_SCOPED` remains the single scoping table and the session passes its project through it; installation commands still carry no project key.
- FR-9: operations that act on the installation act on no project.: pass — resume/pause/history/projects carry no `--project`, unchanged by this diff.
- FR-10 / AC-9: an explicit switch overrides the resolved project for the rest of the session and is shown as the owner's own selection.: pass — The session keeps its own project and origin for the remainder of the run; the wording for the owner's selection exists.
- FR-11 / AC-10: an explicit switch never becomes the startup project of a later session and never changes another session's project.: fail — README states that selecting a project inside a working place 'records that project for the place in the engine, so the next session started in that folder, or in a folder below it, finds it as the folder's project' — the opposite of the requirement, and consistent with the per-place selection mechanism the code relies on.
- FR-12 / AC-11: when the startup folder cannot be read, the engine's project is used and the client reports that the folder could not be consulted.: pass — `readable()` and the folder_failure report exist and are surfaced; the project used then is still the (wrong) default-session selection, but the reporting behaviour itself is present.
- FR-13 / AC-12: when the engine's project cannot be established, the client states that the project could not be determined.: pass — An engine error yields UNKNOWN with `project_unknown` wording instead of a guessed project.
- Dependency contract: a direct engine interface must be the real one, and a stub must match the recorded evidence.: fail — The client uses `session --session <path>` / `session` where the engine exposes `project-for` and `active`; the test stand-in (tests/test_project.py) was written to give `session --session <path>` repository-ownership semantics, so it contradicts the recorded engine behaviour.
- Documentation is text and must be accurate about behaviour; no documentation test.: fail — README and CHANGELOG claim the folder answer comes from repositories attached to projects and never depends on an earlier selection, which the code does not implement; the README also documents recording a session switch for the place, contradicting FR-11.
- Replacements for removed tests are present in the attributed change.: pass — The replacement tests named in the justifications (folder-of-the-place, earlier-selection-not-shown, switch-records-no-place) exist in the changed test files.

## Blocking

- Folder resolution uses the engine's per-session selection (`session --session <absolute path>`) instead of the project that owns the folder (`project-for`): a freshly encountered attached repository resolves to nothing, an earlier selection for that place decides it, so FR-1, FR-2, FR-5 and AC-1, AC-2, AC-3, AC-6 are not met.
- Engine fallback uses `session` with no name (the default session's selected project) instead of the project the engine is currently working on (`active`), so FR-3 and AC-4 are not met.
- tests/test_project.py's stand-in engine gives `session --session <path>` repository-ownership semantics that contradict the recorded engine behaviour (src/forgel/session.py; docs/engine-contract.md §7), so the tests pass without exercising the required behaviour.
- README and CHANGELOG describe the folder answer as derived from repositories attached to projects and independent of earlier selection, and the README documents recording an explicit selection for the working place so a later session finds it — both are contradicted by the code and by FR-11/AC-10.

## Test Removals

- none

- tests/test_project.py::ScreenTest::test_a_switch_is_remembered_for_the_working_place: replaced -> tests/test_project.py::ScreenTest::test_a_switch_records_no_working_place
- tests/test_project.py::ScreenTest::test_the_working_place_of_a_previous_switch_is_found_again: replaced -> tests/test_project.py::ScreenTest::test_a_switch_does_not_decide_a_later_session_in_the_same_place
- tests/test_project.py::ResolutionTest::test_an_explicit_selection_wins_over_both_sources: replaced -> tests/test_project.py::ResolutionTest::test_a_project_selected_earlier_does_not_decide_the_place
- tests/test_interactive.py::SessionFlowTest::test_the_selected_project_is_shown: replaced -> tests/test_interactive.py::SessionFlowTest::test_the_project_of_the_place_is_shown and test_a_project_selected_by_an_earlier_session_is_not_shown
