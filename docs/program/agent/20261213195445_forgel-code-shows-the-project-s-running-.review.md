# Task Review: Forgel Code shows the project's running work as it moves

- Task: `20261213195445_forgel-code-shows-the-project-s-running-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-14T16:35:29+00:00

## Summary

The attributed change makes the compact working-state section show the project's in-progress, just-finished and next-queued task with their counts, keeps it at two reserved rows so it never changes size or place, and moves the work state into the live part of the screen so updates rewrite only the live rows in place (no journal line, no reprint of earlier content, no scroll). An idle session now follows the active project's work without owner input, a project-scoped session only reads and shows its own project, and a session with no project shows the daemon's reported work unfiltered without naming a session project, matching the recorded two-mode decision. Tests were updated for the changed no-project and state-placement behavior with named replacements present, the README wording matches the implementation and carries no volatile internals, and the real pseudo-terminal session tests exercise the real client's terminal handling (including session end) against a contract stand-in engine. Deterministic gates (QA and the task test command) pass.

## Requirements

- FR-1 work area names in-progress, just-finished and next-queued task: pass — Task entries read from the project's tasks feed work_section, which renders the three named entries; the idle follow path re-reads and recomposes the section.
- FR-2 counts shown only when non-zero and equal to the actual numbers: pass — work_section omits a part with nothing to count; counts come from the tasks list read at the moment of update.
- FR-3 section stays at most two rows and is never a history list: pass — MAX_SECTION_ROWS is 2 and the section keeps exactly two reserved rows; only the last completed task is named.
- FR-4 in-place movement: only the section's rows rewritten, nothing appended, no reprint, no scroll: pass — The state and section are drawn in the live part of ScreenPainter; LogPainter no longer writes the work state into the journal for in-place screens, so no line is appended and the earlier content is untouched.
- FR-5 no row outside the work area changes; selection outside survives and copies unchanged; copy over the area yields current text: pass — Follows from rewriting only the live rows and never scrolling; covered by the redraw-scope and moving-work tests that assert which rows are written and erased.
- FR-6 folder-detected project shows that project's work and never another project's: pass — With a project set the session reads tasks/status only on that project's key; the daemon-wide path is not taken.
- FR-7 no-project session shows daemon work unfiltered and names no project: pass — read_daemon_state now returns the work of every project the daemon holds and feeds it to the section without a project label; the old 'no project selected' section wording was removed.
- FR-8 another project's movement changes nothing in a project-scoped work area: pass — The project-scoped read never consumes the daemon-wide work, so other projects' movement cannot displace the set project's entries.
- FR-9 work area follows movement with no owner input: pass — The idle refresh now calls follow_project_work for the active project (and already read daemon work with none set), redrawing only when the composed section differs.
- FR-10 quiet state stated when nothing runs or queues: pass — With no working, done or queued entry the section renders the no-work-in-progress wording rather than keeping the last task.
- FR-11 session ending normally leaves the terminal usable, no protocol failure: pass — Session end path was adjusted (interrupt no longer invalidates the end) and is exercised by the real pseudo-terminal session tests; QA and the task test command pass.
- Documentation describes behavior accurately without volatile internals (D-109): pass — README wording on following idle work, two reserved rows, no-project daemon work and untouched surrounding rows matches the implementation and states behavior, not internal structure or timings.
- Removed tests have an allowed justification with the named replacement present: pass — The four flagged lines are renames of tests covering the changed no-project and state-placement behavior; the replacements named in the justifications exist in the attributed files.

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
