# Task Review: Show a compact project-scoped work state instead of the task history

- Task: `20261205190805_show-a-compact-project-scoped-work-state`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-06T01:31:56+00:00

## Summary

The task adds a compact, project-scoped working-state section to the Forgel Code interactive screen and removes the startup dump of the completed-task history. The change is coherent: interactive.py classifies task states, builds the section from the selected project's tasks only (with a plain 'no project selected' statement and omitted empty parts), and syncs it through the composition, which draws it as an area bounded to two rows and repaints only the section rows, leaving the journal, scrollback, selection and keystroke path untouched; the non-interactive/scripted path keeps its previous output. The attributed files (CHANGELOG entry, the working-state README passage, forgel_code/interactive.py, forgel_code/screen.py and the two test modules) are all required by the change, no unrelated, temporary or debug file is committed, and no test was removed or weakened. The previously raised blocking finding — an out-of-scope README paragraph about a daemon-ownership/environment behaviour — is gone: the README delta is now a single hunk that documents the working-state section, which matches what the code and CHANGELOG state. QA and the repository test gate pass (exit 0), and the specification explicitly records that the real-terminal milestone verification is separate release work, with this task's evidence a real interactive session, which the section's tests under a terminal-emulating display provide.

## Requirements

- An interactive start shows a dedicated work-state section and prints no block listing completed tasks (FR-1, AC-1).: pass — The terminal path of sync_work now builds only the journal lines plus the section (state_journal), no longer the per-task task_line listing; work_section produces the section instead. The old history block is absent from the interactive screen.
- The section is no taller than two rows in total, however many tasks the project has (FR-2, FR-8, AC-1, AC-3).: pass — work_section returns at most two rows (working row + one row combining completed and queued), and screen.py bounds the section area with MAX_SECTION_ROWS = 2; the height does not depend on task count.
- On the first screen the dialog begins directly after the work-state section, with no block of per-task lines between them (FR-3, AC-2).: pass — The terminal journal carries the project/release lines and the section above the input line; no per-task lines are produced between the section and the dialog.
- The section names the in-progress task, the most recently completed task with the completed count, and the next queued task with the still-queued count (FR-4, FR-5, FR-6, AC-3).: pass — work_section picks the working task, done[-1] with len(done) and queued[0] with len(queued), with dedicated messages for each; the assumption that the engine reports completed in order matches the product's reported ordering.
- A part with nothing to report is omitted rather than shown as a zero or placeholder; with nothing completed and nothing queued the parts are absent (FR-7, AC-4).: pass — The completed and queued fragments are only appended when their lists are non-empty; no zero counts are emitted.
- The section contains only the selected project's tasks, and with no project selected it states that plainly and names no task (FR-9, FR-10, AC-5, AC-6).: pass — The state is read for the session's current project only, so other projects' tasks never feed the section; the no-project path uses the dedicated 'no project selected' message and emits no task name.
- When the selection changes, the section describes the newly selected project's in-progress, last completed and next queued work with its counts (FR-11, AC-7).: pass — Enabling/using another project resets the journal and section and re-reads that project's state, so the section is rebuilt from the newly selected project.
- While the session stays open the section stays correct and updates in place as work moves, never appending a line per change and never reprinting history (FR-12, FR-13, AC-8).: pass — sync_work calls composition.set_section with the re-read section, and screen.py repaints only the bounded section rows above the input line; no new journal line is written per state change.
- Refreshing the section never repeats the status message or prints the same status text twice (FR-14, AC-9).: pass — sync_work retains the unchanged-state short-circuit, and the section repaint is bounded to its own rows; the unchanged screen is not drawn again (covered by the paint/section tests).
- Showing and refreshing the section leaves the terminal usable: typing is immediate, earlier output scrolls, and a mouse selection stays (FR-15, AC-9, AC-10).: pass — The journal is written once and the only repainted area is the section and the input line; the keystroke path is unchanged and the prompt-echo tests assert characters appear at the keystroke while the section is displayed.
- The scripted and parameterised output of the client is unchanged; no command is added or changed (scope boundaries).: pass — The non-tty branch of sync_work keeps producing the previous lines from last_state/project_line, so captured-stream output is unchanged.
- Documentation is accurate text describing the delivered behaviour, and no automated check reads it (D-106).: pass — The README passage and CHANGELOG entry describe the two-row working-state section, the omitted parts, the no-project statement and the in-place update; no test reads these documents. The previously offending daemon-ownership paragraph is no longer in the attributed delta.
- The change set includes every needed file and excludes unrelated, temporary, debug or generated files; no test is removed or weakened.: pass — Attributed files are the feature's code, its tests, the CHANGELOG and the README passage only; worktree is clean, no test removals were detected, and the deliverables form a consistent whole.

## Blocking

- none

## Test Removals

- none


