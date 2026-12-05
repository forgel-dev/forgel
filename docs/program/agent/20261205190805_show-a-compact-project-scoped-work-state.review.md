# Task Review: Show a compact project-scoped work state instead of the task history

- Task: `20261205190805_show-a-compact-project-scoped-work-state`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-05T22:07:32+00:00

## Summary

The change implements the requested behaviour in a coherent way: `work_section` builds a bound of at most two rows naming the in-progress task, the last completed task with the completed count and the next queued task with the still-queued count, omits parts with nothing to report, scopes everything to the entries of the selected project, and states plainly when no project is selected; the interactive session draws that section in place through the composition instead of dumping the completed-task history on a terminal, keeps the captured-stream text path untouched, and the added unit tests plus the adjusted prompt-echo test cover the new section and the no-repetition rule. The documentation entries in CHANGELOG and README describe the section accurately. However, the README diff also adds a paragraph documenting a test-only daemon switch (`FORGEL_CODE_NO_DAEMON`) that is unrelated to this task's requirements and that describes a local test environment rather than product behaviour; that is an unrequested change committed into this task and a forbidden implementation/local-environment detail, so the change set is not clean against the repository rules.

## Requirements

- FR-1/AC-1: An interactive start shows a dedicated work-state section and prints no block listing the completed tasks.: pass — On a terminal, `sync_work` builds the screen from the state journal plus the status line and sets the section separately instead of emitting the read text with one line per finished task; the read text stays on the captured-stream path only.
- FR-2/FR-8/AC-3: The section is no taller than two rows and fits in-progress, last completed with count and next queued with count together.: pass — `work_section` emits at most one row for the in-progress task and one row joining the completed and queued parts, and returns exactly those at most two rows; the companion tests assert the bound.
- FR-3/AC-2: The dialog begins directly after the work-state section, with no per-task block in between.: pass — The terminal path no longer places the per-task lines between the section and the input; the section is a separate region of the composition.
- FR-4/FR-5/FR-6/AC-3: The section names the in-progress task, the most recently completed task with the completed count and the next queued task with the still-queued count.: pass — `work_section` selects the first working-state entry, the last done entry with `len(done)` and the first queued entry with `len(queued)`, rendered through localised messages.
- FR-7/AC-4: A part with nothing to report is omitted rather than shown as a zero or an empty placeholder.: pass — Completed and queued parts are appended only when their lists are non-empty; no zero counts are rendered.
- FR-9/FR-11/AC-5/AC-7: Only the selected project's tasks and counts appear, and a selection change describes the newly selected project.: pass — The section is built from the entries returned for the session's current project, so tasks of other projects cannot appear and a new selection produces a new section.
- FR-10/AC-6: With no project selected the section says so plainly and names no task of any project.: pass — `section_no_project` is used for that state and carries no task name.
- FR-12/FR-13/AC-8: The section stays correct and updates in place while the session stays open, without appending lines or reprinting history.: pass — The section is kept on the session and handed to the composition with `set_section`, so a change replaces the same rows rather than appending; a section that already says what it says is not set again.
- FR-14/AC-9: Showing and refreshing the section never repeats the status message.: pass — Only one status line is composed per redraw and an unchanged composition state is not redrawn; `tests/test_prompt_echo.py` guards the single-status behaviour.
- FR-15/AC-10: The terminal stays usable while the section refreshes: no delayed keystroke, scrollback intact, selection kept.: pass — The refresh writes only the composed section region and leaves the scrollback and the input line alone; the real-terminal proof of this is declared separate work in the spec's risks.
- Documentation states behaviour, never volatile implementation or local-environment detail, and the change set contains nothing unrelated to the task.: fail — The README adds a paragraph stating that a test environment sets `FORGEL_CODE_NO_DAEMON` and owns the runtime itself. It is unrelated to the work-state section, adds an interface the requirements do not name, and documents a local test environment rather than product behaviour.
- No weakened, deleted or documentation-reading tests.: pass — No test removal is recorded; the added `tests/test_work_section.py` and the adjustment to `tests/test_prompt_echo.py` assert behaviour, not documentation.

## Blocking

- README.md records-tasks diff adds an unrelated paragraph documenting the test-only switch `FORGEL_CODE_NO_DAEMON` ('An environment that drives the client as a test sets FORGEL_CODE_NO_DAEMON and owns the runtime itself'): it is not requested by the specification, introduces an interface the requirements do not name, and documents a local test environment instead of product behaviour (D-109), so the committed change set contains an unrelated change.

## Test Removals

- none


