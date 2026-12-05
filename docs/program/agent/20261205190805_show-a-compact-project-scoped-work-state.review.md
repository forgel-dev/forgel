# Task Review: Show a compact project-scoped work state instead of the task history

- Task: `20261205190805_show-a-compact-project-scoped-work-state`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-05T22:58:09+00:00

## Summary

The core of the change matches the specification: `work_section` renders at most two rows naming the in-progress task, the last completed task with its completed count and the next queued task with its still-queued count, drops the completed-history block, states plainly when no project is selected, and the terminal path redraws only the section rows in place while the captured/scripted path keeps its previous output; the new tests in `tests/test_work_section.py` and the assertions in `tests/test_prompt_echo.py` cover the section content, project scoping, in-place updates and keystroke echo, and the README/CHANGELOG entries describe the new behaviour. However, the attributed commits also add an unrelated README paragraph about a client started by an environment that owns its runtime starting no daemon of its own — a different capability that no requirement of this task names, that this task's code does not touch, that the task's CHANGELOG entry does not mention, and that describes an environment-owned-runtime detail unrelated to the working-state section. That out-of-scope change makes the committed change set inconsistent with the task's contract.

## Requirements

- FR-1 / AC-1: An interactive start shows a dedicated work-state section and prints no block listing the completed tasks.: pass — The terminal path draws only the state journal plus the compact section; the completed-task list is no longer appended, and `tests/test_work_section.py` asserts no history block on the first screen.
- FR-2 / FR-8: The section is no taller than two rows however many tasks the project has.: pass — `work_section` returns at most one row for the in-progress task and one row for the completed/queued parts, and `MAX_SECTION_ROWS = 2` bounds the region.
- FR-3 / AC-2: The dialog begins directly after the work-state section with no per-task lines between them.: pass — The state journal carries project and release lines only; task lines go into the section, so nothing sits between the section and the dialog.
- FR-4 / FR-5 / FR-6 / AC-3: The section names the in-progress task, and when applicable the last completed task with its completed count and the next queued task with its still-queued count.: pass — `work_section` derives the working task, uses the last completed entry with `len(done)` and the first queued entry with `len(queued)`, joined by the separator within the row budget; covered by the new tests.
- FR-7 / AC-4: A part with nothing to report is omitted rather than shown as a zero or placeholder.: pass — The completed and queued parts are appended only when their lists are non-empty; the empty-state wording applies only when the section would otherwise have no row at all.
- FR-9 / AC-5: Only tasks of the selected project appear in the section.: pass — The state read asks the engine for the session's project, so the entries the section classifies come from that project only; the two-project case is exercised by the stub-engine tests.
- FR-10 / AC-6: When no project is selected the section states that plainly and names no task.: pass — `section_no_project` is used on the no-selection path and the section stays free of task names.
- FR-11 / AC-7: After the selection changes, the section describes the newly selected project's work.: pass — The session re-reads work after a selection change and recomputes the section from the new project's entries.
- FR-12 / FR-13 / AC-8: While the session stays open the section keeps the correct facts and updates in place without appending lines or reprinting history.: pass — `sync_work` feeds the section through `Composition.set_section`, which replaces the section rows in place and reports whether they changed; `tests/test_work_section.py` checks that a moved work state changes only the section's own rows.
- FR-14 / AC-9: Showing and refreshing the section never repeats the status message and never prints the same status text twice, and scrolling/selection keep working.: pass — The section is only redrawn when its content changes, the status line stays in the written journal, and the redraw-scope tests confirm finished rows are not rewritten.
- FR-15 / AC-10: Typed characters appear without a visible delay while the section is displayed and refreshed.: pass — The keystroke path redraws the composer only and performs no engine read; the assertions in `tests/test_prompt_echo.py` exercise the echoed character at the keystroke.
- The change set contains only the task's own work; unrelated or unrequested changes are excluded.: fail — The attributed diff also adds, and the README now carries, a paragraph saying that a client started by an environment that owns its runtime starts no daemon of its own — outside the requirements and non-goals of this task.

## Blocking

- README.md gains an unrelated paragraph stating that a client started by an environment that owns its runtime starts no daemon of its own. No requirement or acceptance criterion of this task asks for daemon-ownership documentation, the attributed code does not change that behaviour, the task's CHANGELOG entry does not mention it, and it records an environment-owned-runtime detail unrelated to the compact working-state section; the committed change set therefore carries work outside the task.

## Test Removals

- none


