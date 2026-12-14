# Task Review: Forgel Code shows the project's running work as it moves

- Task: `20261213195445_forgel-code-shows-the-project-s-running-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-14T14:19:31+00:00

## Summary

The change delivers the requested in-place work area for Forgel Code: the working-state section still composes at most two rows naming the task in progress, the just-completed task and the next queued task with their counts only when non-zero, and the state area is now drawn as part of the live region so work movement replaces those rows in place instead of appending to the journal, scrolling the screen or rewriting rows above them. Idle following is added so the section advances while the owner sends nothing, a no-project session now shows the daemon's aggregated project work unfiltered without naming a project (the old 'no project selected' wording and its tests were replaced), and a project-scoped session keeps reading only its own project while ignoring other projects' movement. README.md describes the new behavior in behavioral terms with no volatile implementation detail and no test reads it. The attributed tests exercise the real client on a real pseudo-terminal (including session end and terminal restoration) against a stand-in engine, which is the established pattern of this repository's suite; the specification declares no affected end-to-end scenarios in the engine repository, and QA's deterministic verdict is pass. Test removals are replacements whose successor tests are present in the change, so no scenario was dropped without justification.

## Requirements

- FR-1: While the engine works the project's tasks, the work area names the in-progress task, the task just finished and the next task waiting in the queue.: pass — work_section composition and the live section rendering name all three entries; the README and the work-section/redraw tests describe and check the three entries.
- FR-2: Completed and queued counts appear only when non-zero and equal the true counts.: pass — section_lines/work_section keep the existing conditional count composition; the no-project aggregation counts across the daemon's projects without listing history.
- FR-3: The work area stays at most two rows and never becomes a history list.: pass — MAX_SECTION_ROWS = 2 is retained and the live drawing keeps the section at that bound; no past task list is introduced.
- FR-4: Movement rewrites only the work area's rows, appends no line, reprints no earlier content and does not scroll.: pass — The section and (moved out of the journal) the state area are drawn from the live part's first changed row downwards; the redraw-scope and movement tests assert that finished rows keep their content and that no row above the section is erased.
- FR-5: No row outside the work area changes, so a selection outside stays and copies unchanged while a copy over the area yields current text.: pass — Only rows at and below the live part's first changed row are written; the selection contract is met structurally by never scrolling and never rewriting finished rows, which is what the specification's assumptions state.
- FR-6: A session started in a folder of an attached repository shows that project's running work and never another project's.: pass — Project-scoped reads use the session's project key only; the folder-detected session path is covered by the movement/other-project tests.
- FR-7: A session with no project shows the daemon's work unfiltered and names no project of its own.: pass — read_daemon_state now returns the per-project work for the no-project case, sync_work stores it unfiltered, and the 'no project selected' section wording was removed along with its tests and README text.
- FR-8: Another project's movement changes nothing in a project-scoped work area.: pass — The idle read and idle follow read only the session project's tasks/status; other projects' entries never reach work_entries while a project is set.
- FR-9: The work area follows movement while the owner sends nothing.: pass — follow_project_work is called from the idle read loop and re-composes the section only when its text changed, so an idle session with unchanged work writes nothing.
- FR-10: With no task in progress and nothing queued the work area states that no work is in progress.: pass — The quiet-state message is preserved and the idle follow clears the previous running task unless a settled outcome of the session's own request is being shown.
- FR-11: A session running through movement and ending normally finishes without a terminal-protocol failure and leaves the terminal usable.: pass — The session-lifecycle behaviour is exercised in the pseudo-terminal tests in the attributed suite; QA's task test command passed.
- AC-1..AC-11 acceptance criteria of the specification.: pass — Each criterion is covered by the attributed tests (compaction and counts, in-place movement, untouched rows outside the area, project scoping versus other-project movement, no-project unfiltered work, quiet state, normal session end on a real pty). The spec declares no engine-repository e2e scenarios, so the repository suite is the declared proof.
- Documentation describes behavior only and no test reads documentation.: pass — README.md changes restate the work area, the state area and the two project modes in behavioral terms; no added test reads a documentation file.
- No unrelated, temporary, debug or generated file is committed; existing behavior stays as recorded.: pass — The change set is limited to README.md, forgel_code/interactive.py, forgel_code/screen.py and the affected test modules; colours, borders, identity block, resize, paste, questions, slash suggestions and task accept/send-back are untouched.
- Removed tests are justified and their replacements exist in the change.: pass — The four detected removals are behaviour-changed replacements (no-project wording and the state area drawn in the live part); the named successor tests live in the attributed test modules and pass in QA's run.

## Blocking

- none

## Test Removals

- line:def test_the_state_of_the_work_is_shown_once_and_replaced_as_it_changes(self) -> None:
- line:def test_the_section_of_a_session_with_no_project_names_no_task(self) -> None:
- line:def test_the_work_area_of_no_project_names_no_task_and_reads_no_project(self) -> None:
- line:def test_with_no_project_selected_the_section_names_no_task(self) -> None:

- tests/test_redraw_scope.py::RedrawScopeTest::test_the_state_of_the_work_is_written_once_per_change: replaced -> tests/test_redraw_scope.py::RedrawScopeTest::test_the_state_of_the_work_is_shown_once_and_replaced_as_it_changes
- tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_names_no_task_and_reads_no_project: replaced -> test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered
- tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_names_no_task: replaced -> test_the_section_of_a_session_with_no_project_shows_the_daemons_work
- tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_names_no_task: replaced -> test_with_no_project_selected_the_section_shows_the_daemons_work
