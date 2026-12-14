# Task Review: Forgel Code shows the project's running work as it moves

- Task: `20261213195445_forgel-code-shows-the-project-s-running-`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-14T11:07:49+00:00

## Summary

The attributed change looks solid on the movement mechanics: the working-state section is padded to a stable two rows so it never changes size or place (forgel_code/screen.py Composition.section_lines), the painter gained a row-scoped in-place redraw path (changed_work_rows / redraw_work) that rewrites only the section's own rows, clears leftover text, appends no line, never erases below the area and never scrolls, and interactive.py now follows the active project's work on the idle read path (follow_project_work) without any owner input. The real-terminal regression test and the redraw-scope test were updated, and the flagged deleted test has a named replacement present in the attributed change. However, the no-project requirement is not met: the new follow_project_work refuses to read anything when no project is set ('a session on no project reads none'), and the README paragraph this task edited still states that when no project is selected the section 'names no task of any project'. The requirement and acceptance criterion demand the opposite for that mode — that a session with no project set shows the daemon's work unfiltered in the work area and hides none of it. Only the active-project path is wired to the work area, so a no-project session shows none of the daemon's work there.

## Requirements

- FR-1: The work area names the in-progress task, the just-finished task and the next queued task.: pass — The section composes the in-progress, last-completed and next-queued entries from the task entries; follow_project_work refreshes work_entries, running_task and work_outcome from the engine's task read.
- FR-2: Completed and queued counts appear only when non-zero and equal the real numbers.: pass — Counting logic is unchanged from the delivered section composition; the update path only refreshes the underlying entries so the counts follow the project's queue.
- FR-3: The work area stays at most two rows and never becomes a history list.: pass — Composition.section_lines slices to MAX_SECTION_ROWS and pads to two rows with empty cells; no history is kept or rendered.
- FR-4: Movement updates the entries in place, rewrites only the work area's rows, appends nothing, reprints nothing else and does not scroll.: pass — changed_work_rows accepts a span only when every changed row lies inside the section, and redraw_work rewrites just those rows (with ERASE_ROW for shorter text), restores the caret and never emits ERASE_BELOW; the two-row padding keeps the region's length stable so the in-place path is taken for a movement.
- FR-5: Rows outside the work area are untouched, a selection outside survives, and a copy over the work area yields current text.: pass — The redraw path writes no row below or above the changed span and does not erase or scroll, so outside rows and a selection over them are unchanged; the area's own rows hold the new text for a copy.
- FR-6: A session in a folder of a repository attached to a project shows that project's running work and never another project's.: pass — follow_project_work reads tasks and status through the session's command builder for the session's own project and is called from the idle state read; no other project's task read is performed.
- FR-7 / AC-7: A session with no project set shows the daemon's work unfiltered in the work area and names no project of its own, hiding none of it.: fail — follow_project_work returns False immediately when not self.project, with the docstring 'a session on no project reads none, so no other project's task is ever named'; nothing else in the change populates the work area in a no-project session. The README paragraph this task edited still says that with no project selected the section 'says that plainly and names no task of any project'. That is the opposite of showing the daemon's work unfiltered in the work area and hiding none of it.
- FR-8: Another project's movement changes nothing in a project-scoped session's work area.: pass — Only the active project's tasks and status are read, so another project's movement cannot reach the section; no path writes other-project entries into it.
- FR-9: The work area follows movement while the owner sends nothing.: pass — follow_project_work is invoked from the idle state read loop (read_state), which runs while the owner sits at the prompt, so movement appears without owner input.
- FR-10: With no task in progress and nothing queued the work area states that no work is in progress and does not keep the last task as running.: pass — When no working entry is found and there is no pending outcome, running_task is cleared; the section then composes the quiet state rather than a stale running entry.
- FR-11 / AC-11: A session that runs through movement and ends normally ends without a terminal-protocol failure and leaves the terminal usable.: pass — The idle follow is guarded by the stopped flag after the read, so no drawing happens once the session is leaving, and the real-terminal test class covering terminal usability after a session was extended; the task's test command and QA gate pass.
- Constraints: the work area remains a compact two-row area, selection safety comes from rewriting only its rows and never scrolling, and already delivered screen behaviour (colours, borders, identity, resize, paste, questions, slash suggestions, responsiveness, rendering, accept/send-back) and engine scheduling stay as they are.: pass — The change is limited to the section padding and the row-scoped redraw plus the idle follow read; no colour, border, identity, resize, paste, question, suggestion or engine-side behaviour is altered.
- No weakened or deleted test without an allowed justification.: pass — The flagged removal in tests/test_redraw_scope.py is justified as replaced and the named replacement test exists in the attributed change; the live-work terminal test was extended, not weakened.

## Blocking

- FR-7 / AC-7 is not met: in a session with no project set the work area shows none of the daemon's work. forgel_code/interactive.py follow_project_work returns False without reading anything when no project is set ('a session on no project reads none'), and the README paragraph this task edited still documents that the section 'names no task of any project' when no project is selected, contradicting the requirement that a no-project session shows the daemon's work unfiltered in the work area and hides none of it.

## Test Removals

- line:def test_the_state_of_the_work_is_shown_once_and_replaced_as_it_changes(self) -> None:

- tests/test_redraw_scope.py::RedrawScopeTest::test_the_state_of_the_work_is_written_once_per_change: replaced -> tests/test_redraw_scope.py::RedrawScopeTest::test_the_state_of_the_work_is_shown_once_and_replaced_as_it_changes
