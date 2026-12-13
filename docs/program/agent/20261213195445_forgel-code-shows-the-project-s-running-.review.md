# Task Review: Forgel Code shows the project's running work as it moves

- Task: `20261213195445_forgel-code-shows-the-project-s-running-`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-13T22:01:27+00:00

## Summary

The diff makes the working-state section follow the active project's work while the owner is idle (a new idle read composes the section again for the project's tasks) and moves the work state area into the redrawn live part of the screen; the remaining behavior is covered by unit tests that paint a simulated terminal (tests/display.Display). That satisfies the movement/counts/project-filter part of the requirements, but it breaks the explicit selection acceptance: the section and the state area are now rewritten in place, and updates now arrive without any owner action, so the text under a selection over the work area changes as the work moves or the idle poll fires. Nothing detects a held selection to suspend updates, contrary to the specification's assumption that the visible text of the work area does not change under a selection until it is released. The acceptance criterion that requires a real interactive terminal session (selection held, text copied unchanged) is also unverified: the specification declares no end-to-end scope, no real-terminal scenario exists, and the tests that exercise the area are stand-in screens, which the project rules reject as acceptance evidence for this requirement.

## Requirements

- FR-1: The work area names the task in progress, the most recently completed task and the next queued task of the active project, with completed and remaining counts when there are any.: pass — The section is composed from the project's task entries on open, during a request and now on the idle read; completed/queued counts come from the existing section composition.
- FR-2: The work area occupies no more than two rows and replaces its content in place as the work moves, never appending a growing list.: pass — MAX_SECTION_ROWS caps the section at two rows and the section is part of the redrawn live part, not the journal.
- FR-3: When a task finishes and the next begins while the session stays open, the same rows show the new running, just-finished and next queued task with updated counts.: pass — follow_project_work is called from the idle read, reads the active project's tasks and recomposes the section, so an open, idle session follows the movement.
- FR-4 / AC-2: A selection the owner makes over the work area stays in place while the work moves, and the selected text can be copied as selected (verified in a real interactive terminal session).: fail — The diff keeps the section in the redrawn live region and adds idle-time rewrites (and moves the state area into the same redrawn region); when an update arrives the text under a held selection changes, and no mechanism suspends updates while a selection exists, which the specification's assumption requires. No real-terminal scenario exercises or proves the selection; the movement tests paint the simulated Display.
- FR-5: The task information in the work area covers only the active project's work.: pass — follow_project_work returns early without a project and reads tasks only for the active project.
- FR-6 / AC-3: A session started inside a folder belonging to a project names that project active and shows its running work.: pass — Project resolution from the folder is unchanged and the new idle follow reads that project's tasks and status.
- FR-7 / AC-4: A session started where neither the folder nor a command names a project names no active project and shows everything the daemon sends.: pass — The idle follow is a no-op without a project, so the daemon's unfiltered path is untouched.
- FR-8: Updates to the work area never reprint earlier output, never scroll the screen and never change text outside the area.: pass — The screen painter writes only the live part from its first row; the redraw-scope test asserts no finished row is rewritten (by unit test, not a real terminal).
- FR-9 / AC-5: The session ends as a normal completion with no terminal failure and no output reprinted outside the work area.: pass — Nothing in the diff changes the leave/session-end path; the existing behavior stands.
- AC-1: A task finishing and the next starting while the session stays open updates the work area in place with the updated counts.: pass — exercised by tests/test_work_as_it_moves.py against the stub engine with the simulated display.
- Test removal justification: tests/test_redraw_scope.py::test_the_state_of_the_work_is_written_once_per_change.: pass — Replaced, and the named replacement test_the_state_of_the_work_is_shown_once_and_replaced_as_it_changes is present in the attributed change.
- Documentation is accurate and free of volatile implementation detail.: pass — README wording matches the new idle-follow and in-place redraw behavior; it carries no implementation or timing detail.

## Blocking

- Selection over the work area is not preserved while the work moves: the section (and now the state of the work) is rewritten in place, and the new idle-time follow updates it without any owner action, so text under a held selection changes; nothing suspends updates while a selection exists, as the specification's assumption requires.
- The real-interactive-terminal acceptance for selection and copy is unverified: the specification declares no end-to-end scope, no real-terminal scenario exercises the work area, and the movement/redraw evidence is produced with the simulated terminal in tests/display.py, which the project's end-to-end rules reject as acceptance evidence.

## Test Removals

- line:def test_the_state_of_the_work_is_written_once_per_change(self) -> None:

- tests/test_redraw_scope.py::RedrawScopeTest::test_the_state_of_the_work_is_written_once_per_change: replaced -> tests/test_redraw_scope.py::RedrawScopeTest::test_the_state_of_the_work_is_shown_once_and_replaced_as_it_changes
