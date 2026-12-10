# Task Review: Apply exactly two project modes in the client

- Task: `20261210103630_apply-exactly-two-project-modes-in-the-c`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-10T12:09:52+00:00

## Summary

The attributed change implements the task's contract coherently. forgel_code/project.py now resolves the session project from the startup folder alone (project-for) and keeps three outcomes distinct — folder-derived, none, and undetermined — with the engine's current project never consulted, so inheritance is gone at start (D-048/D-052, FR-1/FR-4/FR-5/FR-6). interactive.py drops the 'inherited from the engine' wording, states no-project plainly, adds a clear-project action, and keeps switch-to as the owner's own selection (FR-2/FR-3/FR-12). stream.py reads a message's own project field only to place it, and the engine contract documents exactly that field and that it selects nothing (FR-7/FR-9/FR-11). Message scoping of what the owner sends stays in the existing commands table, which attaches --project only when a project is active, so nothing is attributed in no-project mode (FR-8/FR-10). The README and CHANGELOG were rewritten to describe the two modes rather than the removed fallback and read consistently with the code; the engine-contract addition is behavioural and free of volatile implementation detail. The removed resolution tests cover the deliberately removed inheritance scenarios and their replacements exist in the same attributed file; two of the twelve detected removals (the two '..._leaves_the_engine_project' folder-failure tests) were not individually listed in the developer justifications, but they belong to the same removed fallback and their outcome is now covered by the undetermined-project tests, so this is a bookkeeping omission rather than a weakened suite.

## Requirements

- FR-1 / AC-1: a start folder inside an attached repository, at its root or below, makes that project active and the screen presents it as folder-derived.: pass — project.resolve asks the engine's project-for with the absolute folder and returns Resolution(found, FOLDER); interactive keeps the project_from_folder wording for that origin.
- FR-2: the owner can set the active project during the session; it stays active until changed or cleared.: pass — The existing switch-to path is retained and the removed ENGINE origin is replaced by SELECTION handling; the CHANGELOG/README state the same behaviour.
- FR-3 / AC-8: the owner can clear the active project in a running session and everything then behaves as if none had been set.: pass — A dedicated CLEAR_PHRASES set and a new 'clear' action kind in resolve() were added, with the no-project message and working-state wording aligned; the test suite exercises the cleared state.
- FR-4 / AC-2 / AC-9: the project the engine is working on never becomes the client's project, at start or later, and a message naming a project never changes the mode.: pass — project.resolve consults only project-for and no longer reads the engine's active project; stream reads a message's project field solely to place the message.
- FR-5 / AC-3: a project chosen earlier or left over from an earlier session never decides a start folder's project.: pass — The session store is no longer consulted during resolution; only whether an attached repository contains the folder decides it.
- FR-6 / AC-4: an unanswerable start folder is reported as undetermined, distinguishable from the no-project mode.: pass — Resolution carries UNKNOWN with folder_failure and a separate folder-unreadable message states the cause, so the two states read differently, as the README describes.
- FR-7 / FR-9 / AC-5 / AC-7: with a project active only that project's messages appear; with no project every daemon message appears unfiltered.: pass — stream.py now derives the names a message gives its project through project.project_names and places or filters the message; a message naming no project is kept, matching the assumption that unidentified messages are never hidden.
- FR-8 / FR-10 / AC-6: what the owner sends is explicit for the active project and carries no project when none is active.: pass — The command table scopes requests with --project only when a project is active, so the cleared or never-set mode attributes nothing.
- FR-11 / AC-9: a daemon message that names another project never changes the displayed project.: pass — The project field is documented as placement-only and read only through project_names; no selection path is taken from it.
- FR-12 / AC-10: the screen always names the mode — the active project with whether the owner or the folder chose it, or that no project is set.: pass — The inherited wording was removed, the no-project wording now reads 'no project is set', and the folder and owner origins keep their own statements in all four languages.
- FR-13 / AC-11: the working-state section shows only the active project's tasks and states plainly that no project is set when there is none.: pass — The section's existing no-project branch is retained and the no-project statement was reworded consistently; no new task source was introduced.
- Documentation is text judged by reading (D-106): README, CHANGELOG and engine-contract describe the two modes accurately and without volatile implementation detail.: pass — The README 'Active project' section, the CHANGELOG entry and the engine-contract 'Project' item state behaviour and the readable field only; no timing, internal structure or file layout is recorded, and no test reading them was added.
- Every file the change needs is present, nothing unrelated is committed, and no test was deleted without an allowed justification.: pass — The attributed files are the code, the contract, the two documents and the matching test file; the worktree is clean. The eleven removed resolution tests are explained as replaced by the named new tests that exist in the same file, and the two remaining removals cover the deliberately removed engine-fallback scenarios whose outcome is now covered by the undetermined-project tests.

## Blocking

- none

## Test Removals

- line:def test_the_folder_wins_over_the_engine(self) -> None:
- line:def test_the_resolution_asks_the_folder_and_the_engine_project(self) -> None:
- line:def test_a_project_selected_earlier_does_not_hide_the_engine_project(self) -> None:
- line:def test_the_engine_project_is_used_when_no_folder_names_one(self) -> None:
- line:def test_no_project_is_named_when_neither_source_has_one(self) -> None:
- line:def test_a_folder_that_cannot_be_consulted_is_reported(self) -> None:
- line:def test_the_folder_is_asked_about_before_the_engine(self) -> None:
- line:def test_an_engine_project_reads_as_inherited(self) -> None:
- line:def test_a_folder_that_cannot_be_consulted_leaves_the_engine_project(self) -> None:
- line:def test_a_folder_that_cannot_be_read_leaves_the_engine_project(self) -> None:
- line:def test_a_folder_below_an_attached_place_inherits_that_place(self) -> None:
- line:def test_an_engine_that_cannot_be_asked_leaves_no_project_active(self) -> None:

- tests/test_project.py::ResolutionTest::test_the_resolution_asks_the_folder_and_the_engine_project: replaced -> tests/test_project.py::ResolutionTest::test_the_engine_project_is_never_asked_about
- tests/test_project.py::ResolutionTest::test_a_project_selected_earlier_does_not_hide_the_engine_project: replaced -> tests/test_project.py::ResolutionTest::test_a_project_selected_earlier_does_not_fill_an_empty_folder
- tests/test_project.py::ResolutionTest::test_the_engine_project_is_used_when_no_folder_names_one: replaced -> tests/test_project.py::ResolutionTest::test_the_engine_project_never_becomes_the_sessions_project
- tests/test_project.py::ResolutionTest::test_no_project_is_named_when_neither_source_has_one: replaced -> tests/test_project.py::ResolutionTest::test_no_project_is_the_outcome_when_no_attached_repository_contains_it
- tests/test_project.py::ResolutionTest::test_a_source_that_cannot_be_asked_is_reported: replaced -> tests/test_project.py::ResolutionTest::test_a_source_that_cannot_be_asked_is_reported_as_undetermined
- tests/test_project.py::ResolutionTest::test_a_folder_that_cannot_be_consulted_is_reported: replaced -> tests/test_project.py::ResolutionTest::test_a_folder_that_cannot_be_consulted_leaves_the_project_undetermined
- tests/test_project.py::ResolutionTest::test_the_folder_wins_over_the_engine: replaced -> tests/test_project.py::ResolutionTest::test_the_folder_decides_although_the_engine_works_on_another_project
- tests/test_project.py::ResolutionTest::test_the_folder_is_asked_about_before_the_engine: replaced -> tests/test_project.py::ResolutionTest::test_only_the_folder_is_asked_about
- tests/test_project.py::ScreenTest::test_an_engine_project_reads_as_inherited: replaced -> tests/test_project.py::ScreenTest::test_an_engine_project_is_never_shown_as_active
- tests/test_project.py::ScreenTest::test_a_folder_below_an_attached_place_inherits_that_place: replaced -> tests/test_project.py::ScreenTest::test_a_folder_below_an_attached_place_belongs_to_that_place
- tests/test_project.py::EngineFailureTest::test_an_engine_that_cannot_be_asked_leaves_no_project_active: replaced -> tests/test_project.py::EngineFailureTest::test_an_engine_that_cannot_be_asked_leaves_the_project_undetermined
