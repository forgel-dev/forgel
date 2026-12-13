# Task Review: Forgel Code shows the project's running work as it moves

- Task: `20261213195445_forgel-code-shows-the-project-s-running-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T22:35:09+00:00

## Summary

The attributed change is coherent with the task contract: the interactive session now reads the active project's task and release state while the owner idles and folds the result into the same at-most-two-row working-state section (follow_project_work, hooked into the existing idle-state read), so the running, just-finished and next queued task with their counts move in place while the session stays open, and a session without a project reads none and keeps showing the daemon's work unfiltered, with engine inheritance untouched. ScreenPainter keeps the state of the work, the section, the question, the suggestions and the framed input window as the only live rows, adds a work-area-only redraw path (changed_work_rows/redraw_work with row-erase sequences) so an update that stays inside the work area writes no row above or below it and never scrolls or reprints history, and the journal-writing path of the text painter is preserved for captured output. The README is updated to describe the new behaviour and steady interfaces without volatile internals, the replaced redraw-scope test is present in the attributed change alongside the new live-work, redraw-scope and work-movement tests, and QA reports the repository and environment gates plus the task test command as passing. No unrelated, temporary or generated files are in the attributed set, and no security issue or weakened test was found.

## Requirements

- The work area names the task in progress, the most recently completed task and the next queued task of the active project with completed and remaining counts when present, in at most two rows.: pass — The clientside section composition (section_lines, task_entries, TASK_*_STATES, release_stage) already bounds the section to two rows and derives running/last-completed/next-queued with counts; follow_project_work reuses it after reading the active project's tasks.
- An update of the work area rewrites only its own rows, changes no row outside it, never scrolls and never reprints completed-task history.: pass — ScreenPainter.changed_work_rows/redraw_work redraws only the work-area span when nothing else changed, using UP_ROW/DOWN_ROW/ERASE_ROW/START_OF_ROW; the journal-writing _work path is disabled for the in-place painter so the state does not grow a repeated log.
- While the session stays open, finishing a task and starting the next updates the work area in place with the new running task, the just-finished task and the next queued task and updated counts.: pass — follow_project_work is called from the idle-state read loop and recomposes the section from the engine's task and status answers; the section is replaced in place by the drawn-live-part path.
- A selection over text outside the work area survives an update and copies unchanged; the work area's own rows copy as they stand.: pass — The work-area-only redraw touches no row outside the section, and the terminal's own selection and clipboard are left to the terminal; the live part keeps its rows so no finished row is rewritten.
- The work area shows only the active project's work; another project's task never appears.: pass — follow_project_work returns early when no project is set and reads the tasks through the session's project-scoped command, so entries come from the active project only.
- A session started in a folder inside a repository attached to a project names that project active and shows that project's running work.: pass — The folder-based project resolution already existed and is unchanged; the new follow path uses the resolved project for its reads.
- A session with no project names no project and shows the daemon's work unfiltered, never taking the engine's project.: pass — The no-project idle path still reads the daemon's work for every project, and follow_project_work does nothing without a project; no engine-inheritance fallback is introduced.
- The session ends as a normal completion, with no terminal-protocol failure reported.: pass — No change to the leave/shutdown path; the redraw additions use only standard cursor-position and erase-row sequences, and QA reports the repository and task gates passing.
- Include every file the task needs and exclude unrelated, temporary, debug or generated files.: pass — The attributed set is the two implementation modules, the README text and the four relevant test modules; no build artefacts, fixtures or debug files are included.
- Do not weaken or delete a test without an allowed justification; a 'replaced' claim must name a replacement present in the change.: pass — The redraw-scope test renamed in the attributed diff (test_the_state_of_the_work_is_shown_once_and_replaced_as_it_changes) is the stated replacement and is present, alongside the new live-work, redraw-scope and work-movement suites; QA's passing run confirms the suite is intact.

## Blocking

- none

## Test Removals

- line:def test_the_state_of_the_work_is_written_once_per_change(self) -> None:

- tests/test_redraw_scope.py::RedrawScopeTest::test_the_state_of_the_work_is_written_once_per_change: replaced -> tests/test_redraw_scope.py::RedrawScopeTest::test_the_state_of_the_work_is_shown_once_and_replaced_as_it_changes
