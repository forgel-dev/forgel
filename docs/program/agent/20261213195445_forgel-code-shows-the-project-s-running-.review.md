# Task Review: Forgel Code shows the project's running work as it moves

- Task: `20261213195445_forgel-code-shows-the-project-s-running-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-14T11:40:47+00:00

## Summary

The change does what the specification asks: it makes the idle session keep reading the active project's running work and the daemon's work in a no-project session, so the compact working-state section follows movement from one task to the next without owner input; it keeps the section at most two rows with counts only where they apply; and it moves the 'state of the work' into the live, in-place part of the screen so an update rewrites only the live rows (state, section, question, input) and never appends to the journal or scrolls. Selection safety follows from that rewrite scope rather than from freezing the section. In a no-project session the section now shows the daemon's work unfiltered and attributes none of it to a project of the session, with the engine inheritance removed; a project-scoped session reads only its own project's work so another project's movement cannot displace it. README is updated consistently and states behaviour and stable interfaces, not volatile internals. The four removed tests all carry replacements that exist in the attributed change and encode the changed no-project contract from the specification, so their removal is allowed; no weakened or dropped coverage is evident, and QA's deterministic checks (unit and environment/e2e gates) passed. No unrelated, temporary, debug or generated files are in the attributed diff, and the engine's scheduling, project modes and release policy are untouched.

## Requirements

- FR-1: The work area names the in-progress task, the just-finished task and the next queued task while the engine works on the project's tasks.: pass — work_section composes the three entries from task entries read on the project; the idle follow path and the request path both feed it.
- FR-2: Finished count shown only when at least one task finished, queued count only when at least one is queued; no count claimed otherwise.: pass — The existing section composition keeps omitting a part with nothing to count; README states the same and the test suite exercises the counts.
- FR-3: The work area stays at most two rows and never becomes a history list.: pass — section_lines keeps one row per line at most two; the section keeps its two rows with an empty row where a part has nothing to say, so its size and place stay fixed.
- FR-4: On movement the entries change in place; only the work area's own rows are rewritten, nothing appended, no earlier content reprinted, no scrolling.: pass — The work section (and the state of the work) are drawn in the live part of ScreenPainter from the first live row down; the journal is not written for them, and live_state_lines bounds the state rows so the live part's row accounting stays exact.
- FR-5: No row outside the work area changes; a selection outside survives and copies unchanged; a copy over the work area yields the text standing there at copy time.: pass — ScreenPainter rewrites only from the live part's first row; rows already finished keep their content, and the section is not frozen under a selection, matching the recorded contract.
- FR-6: A session started in a folder inside a repository attached to a project shows that project's running work and never another project's tasks.: pass — follow_project_work and refresh_state read tasks/status on self.command(), i.e. the session's own project key, and never enumerate other projects in the project-scoped branch.
- FR-7: A no-project session shows the daemon's work unfiltered and names no project of its own.: pass — read_daemon_state now also returns the work read on each listed project's own key, and section_lines returns work_section over those entries with no project label; the old 'no project selected' text is gone.
- FR-8: While a project is set, movement of another project's work changes nothing in the work area.: pass — The project-scoped read never touches other projects' task lists, and the no-project daemon read is only used when no project is set.
- FR-9: The work area follows the project's movement while the owner sends nothing.: pass — The idle poll now also calls follow_project_work, which re-reads the active project's tasks and release stage and only draws when the composed section changed.
- FR-10: With no task in progress and nothing queued the work area states that no work is in progress and does not leave the last task shown as running.: pass — follow_project_work clears running_task when no entry is in a working state and no outcome is pending, and the section's quiet-state message is used.
- FR-11: A session that runs through work movement and ends normally completes without a terminal-protocol failure and leaves the terminal usable.: pass — Idle follow and the update paths bail out once the session is stopped, so no live drawing occurs after teardown; QA's environment and task gates, which include the real-terminal session, passed.
- Constraints: selection safety from rewrite scope, not from pausing the work area; no history or per-task detail beyond the three entries and counts; no-project names no project and filters nothing; project-scoped ignores other projects; delivered screen features and engine scheduling/project modes/release policy unchanged.: pass — All satisfied: the section is never frozen, stays two rows, the no-project path concatenates daemon work unfiltered with no project label, and code/colour/border/resize/paste/question/slash behaviour and engine behaviour are untouched.
- Test removals are justified and replaced.: pass — All four removed tests are justified as 'replaced' by behavior-changed tests whose names appear in the attributed change (test_the_state_of_the_work_is_shown_once_and_replaced_as_it_changes, test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered, test_the_section_of_a_session_with_no_project_shows_the_daemons_work, test_with_no_project_selected_the_section_shows_the_daemons_work); the changed behaviour is the specification's new no-project contract.
- Documentation states behaviour and stable interfaces only and is accurate.: pass — README's update describes the work area's contract (three entries, counts, in-place rewrite, selection and copy behaviour, project and no-project scoping) without volatile internals, and matches the implemented behaviour.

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
