# Agent Run: Assert the compact work state in the real-terminal end-to-end run

- Task: `20261205190805_assert-the-compact-work-state-in-the-rea`
- Status: `done`
- Repository: `main`
- Steps: 156
- Finished: 2026-12-06T11:41:33+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The retained steps keep the session they always ran in (a client home with no project selected) and the working-state steps run in sessions of their own where a project is selected: with a project selected the delivered client fails its own `resume` command (it forwards the selection to an engine command that accepts no project), a gap in the client's repository, and this task may not change a product command to hide it.
- The work movement is recorded through the engine's own task store (the same calls the engine's task commands use), because no product command starts a queued task.
- The delivered client repaints its working-state rows when a turn ends, so the movement step sends the open session one message (normal owner use) and judges the repainted area, which must sit in the same place relative to the input line.
- Fixture task titles are single words so the two-row area can name the in-progress, last completed and next queued task within one row of the 100-column terminal it is read on.
- The X11 selection read in the terminal driver is now bounded, so a terminal that never answers ends that read instead of wedging the run; the judgements themselves are not relaxed.
- The unrelated unit failure tests/test_watchdog.py::GuardedCallProgressTest is pre-existing on this machine (observer start ~0.215 s against a 0.25 s call window) and was not touched.
- A CHANGELOG entry was added under Unreleased in the repository's existing 'admitted additional change' style.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 156
- Estimated input tokens (all calls): 18604037
- Provider input/output tokens: 27309558 / 126418
- Provider cache hit/miss tokens: 27135232 / 174326
- Estimated prompt at the end: 187250 tokens
- State: not needed

## Specification (`docs/program/specs/20261205190805_assert-the-compact-work-state-in-the-rea.md`)

# Task Spec: Assert the compact work state in the real-terminal end-to-end run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Assert the compact work state in the real-terminal end-to-end run |
| Project | — |
| Task | `20261205190805_assert-the-compact-work-state-in-the-rea` |
| Plan | `20261205185120_rework-the-forgel-code-terminal-client-s` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-05T19:08:05+00:00 |
| Source | Plan `20261205185120_rework-the-forgel-code-terminal-client-s` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The client's screen rework replaces the full dump of completed-task history with a compact, project-scoped working-state area that must stay correct while the session stays open and work moves. The client's real-terminal end-to-end verification does not yet examine that area at all, and does not exercise a session in which the work moves forward. Without that examination the rework can silently regress: the history dump can come back, the area can lose its in-progress, last-completed or next-queued part, its counts can drift, tasks from another project can leak in, the area can stop following the work or reprint a line for every change, and the owner would still be told the client is verified.

**Outcome:** The client's real-terminal end-to-end verification exercises a real interactive session of the delivered client over the real engine, first on a selected project that has a task in progress together with completed and queued tasks, then on a session with no project selected, and within one open session it lets the in-progress task complete and the next queued task start. It passes only when the working-state area occupies at most two rows and names the task in progress, the last completed task with a completed count and the next queued task with a queued count, scoped to that project, when the same area moves in place to the new in-progress, newly last-completed and following queued tasks with their counts as work moves without appending a line per change and without printing a completed-task history block, and when it states plainly that no project is selected when none is, showing no task. The verification turns red when the completed-task history is printed again, when the area stops following the work, and it keeps turning red on repeated status output, a vanishing selection and a delayed keystroke.

## Product Intent

Forgel Code should behave like a polished terminal application: on start the owner immediately sees the one task being worked on, the one just finished and the one coming next, with counts, for the project they selected, instead of scrolling a uniform list of finished work, and that picture must stay right as the work moves while the session stays open. That screen and that movement must be proved by the client's own real-terminal verification rather than assumed, so the owner's trust in what the client shows rests on observed behaviour in a real terminal.

## User Experience

The owner runs the client in a real terminal with a project selected. The first screen shows a working-state area of no more than two rows: the task in progress, the last completed task with how many are completed, and the next queued task with how many are still queued, and nothing else from that project's finished work. As the session stays open and the work moves — the in-progress task finishes and the next queued one starts — the same small area follows the work in place, without a new line appearing per change and without any block of finished work being printed. When no project is selected the same area says so plainly and shows no task. The owner can rely on this because the client's real-terminal verification fails when the history dump returns, when the area stops following the work or gains a line per change, when the status message reprints on scrolling or selection, when a selection disappears, when a keystroke lags, or when the working-state area goes missing.

## Roadmap

—

## Goals

- Prove in the client's real-terminal end-to-end verification that the compact, project-scoped working-state area replaced the full completed-task history, and that it follows the work in place while the session stays open.
- Prove in the same verification that with no project selected the client says so and shows no task.
- Keep the verification's existing failure conditions — repeated status output, a vanishing selection, a delayed keystroke — intact and exercised, and extend its red conditions to the working-state area going missing, appending a line per change or reprinting history.

## Non-Goals

- Changing how the engine records, orders or counts tasks and projects.
- Changing the client's screen, wording, palette, logo or versions; that work belongs to the client's own tasks.
- Asserting the ASCII logo, the engine version, the client version, the region colours or the input border; those belong to the separate identity-and-colours verification task.
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond confirming they still render with the new startup screen in place.
- Changing the client's scripted or non-interactive output.
- Adding or changing any product command.
- Substituting a fake screen, a recorded transcript or simulated keystrokes for the real terminal session.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Startup must not print the entire history of completed tasks as one continuous list; instead there is a dedicated section of the screen of at most two rows showing the current task, the last completed task with a completed count when there are any, and the next task in the queue with a remaining-queued count when there are any. | D-032 — owner message 'Замечания по Forgel Code', item 1 |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | D-033 — owner message 'Замечания по Forgel Code', item 1 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios: typing text, entering commands, scrolling, selection and copying, different answer formats such as diffs and markdown, and everything else in the requirements. | D-019 — owner message, 2026-12-02 |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | D-020 — owner message, 2026-12-02 |
| — | Replan the release before continuing execution, preserving already-started work rather than starting over. | D-036 — owner's latest message 'Перепланируй релиз' |

## Functional Requirements

- **FR-1**: The verification launches the delivered client as a real program on an interactive terminal device and drives it over the real engine in a disposable project that holds a task in progress together with completed tasks and queued tasks; keystrokes, pointer actions, wheel turns, window resizes and interrupts reach the session from the terminal itself, and no screen, input or transcript is simulated.
- **FR-2**: In that session the verification asserts that the working-state area occupies at most two rows of the first screen and names the task currently in progress, the last completed task together with how many tasks are completed and the next queued task together with how many tasks are still queued.
- **FR-3**: The verification asserts that the project's completed tasks are not printed as one continuous list on the first screen, and it turns red when the full completed-task history appears again.
- **FR-4**: The verification drives a second project that also holds tasks and asserts that the working-state area shows only the selected project's in-progress task, last completed task and next queued task, with counts that belong to that project, with no task or count of the other project present.
- **FR-5**: The verification exercises a session in which no project is selected and asserts that the client plainly states that no project is selected and that no task appears in the working-state area, not even one belonging to a project the engine knows about.
- **FR-6**: Every step the verification performs states its expected observable outcome, and a step that could not be exercised is reported as a failure, never as a skip and never as a pass.
- **FR-7**: The verification still exercises scrolling, mouse selection, copying and window resizing, and still turns red when the client prints its status message again.
- **FR-8**: The verification still asserts that a selection made over the screen, including over the working-state area and whatever else the new startup screen draws, stays put and remains copyable.
- **FR-9**: The verification still asserts that typed characters appear in the session within the bound it already treats as immediate.
- **FR-10**: The verification records, for each step, the screen it judged and, where a selection is involved, what that selection copied.
- **FR-11**: The verification keeps every step it already performs — typing a message, entering a command, reading a change as a diff, answers written as markdown and code, a long answer, scrolling through earlier output, idling, resizing, interrupting and continuing the conversation — and still judges an answer drawn as a diff or as formatted markdown correct with the new startup screen in place; no such step is dropped, skipped or made conditional.
- **FR-12**: Within one open session, while the client stays running, the verification lets the project's in-progress task complete and the next queued task start, and asserts that the same working-state area of at most two rows now names that new in-progress task, the task that has just become the last completed one together with how many tasks are completed, and the following queued task together with how many tasks are still queued.
- **FR-13**: The verification asserts that this movement was shown by the same area updating in place — no line is appended to the screen per change and no block of completed-task history is printed — and it turns red when the area appends a line per change, reprints history, or keeps showing the finished task as still in progress.
- **FR-14**: The work-movement exercise is reported as a named step carrying its expected observable outcome and the recorded screen it was judged on; a verification in which the in-progress task does not complete and the next task does not start within that open session, or in which that step is missing, carries no screen evidence or is reported as skipped, is red, never a pass.

## User Stories

- As the owner, I want the client's real-terminal verification to show me the one task being worked on, the one just finished with its count and the one coming next with its count, so that I can trust the compact working-state area is real and not a claim in a report.
- As the owner, I want the same verification to show that when the current task finishes and the next one starts the same small area moves with the work instead of reprinting history or listing what is done, so that I can trust what I see while a session stays open.
- As the owner, I want the same verification to show that with no project selected the client says so and shows no task, so that I never mistake another project's work for mine.
- As the owner, I want the verification to keep turning red on a reprinted status message, a lost selection and a lagging keystroke, so that the screen rework cannot quietly bring back the defects I already reported.

## Acceptance Criteria

- **AC-1**: With a project selected and task history present, the client's real-terminal end-to-end verification reports a passing working-state step whose recorded screen shows an area of at most two rows naming the task in progress, the last completed task with a completed count and the next queued task with a queued count, and whose recorded screen contains no continuous listing of that project's completed tasks.
- **AC-2**: In the same verification, with a second project also holding tasks, the recorded screen shows only the selected project's tasks in the working-state area: no task name or count belonging to the other project appears there.
- **AC-3**: The working-state judgment is reported as a named step carrying its expected observable outcome and its screen evidence; a verification in which that step is missing, carries no screen evidence, or is reported as skipped is a failure, not a pass.
- **AC-4**: In the session with no project selected, the recorded screen states plainly that no project is selected and shows no task from any project.
- **AC-5**: The verification still reports passing steps for typing a message, entering a command, selecting text and copying it, scrolling, resizing the window, reading a change as a diff, answers written as markdown and as code, a long answer, idling and interrupting; a red step of this kind turns the verification red.
- **AC-6**: Every selection-related step records both the screen and the text its selection copied, and the repeated-status, vanishing-selection and delayed-keystroke steps are present and passing, with strictness unchanged from before this work.
- **AC-7**: After the in-progress task completes and the next queued task starts within that same open session, the recorded screen of the movement step shows the same working-state area of at most two rows naming the new in-progress task, the task that has just become the last completed one with the completed count and the following queued task with the remaining queued count.
- **AC-8**: The movement step's recorded screen shows the area updated in place — no line added per change and no completed-task history block printed — and the step is reported as a named step with its expected outcome and screen evidence; a missing or unexercised movement makes the verification red, and a skipped movement is never a pass.
- **AC-9**: The verification keeps every failure condition it had: it turns red on repeated status output, on a selection that disappears or copies nothing, on a keystroke that appears later than the bound already in use, on the working-state area going missing, and on the area failing to follow the work or reprinting history; none of these conditions has been relaxed, disabled or made conditional on the screen looking right.

## Work Packages

### 1. Compact project work state on the real terminal
- The verification launches the delivered client as a real program on an interactive terminal device and drives it over the real engine in a disposable project that holds a task in progress together with completed tasks and queued tasks; keystrokes, pointer actions, wheel turns, window resizes and interrupts reach the session from the terminal itself, and no screen, input or transcript is simulated.
- In that session the verification asserts that the working-state area occupies at most two rows of the first screen and names the task currently in progress, the last completed task together with how many tasks are completed and the next queued task together with how many tasks are still queued.
- The verification asserts that the project's completed tasks are not printed as one continuous list on the first screen, and it turns red when the full completed-task history appears again.
- The verification drives a second project that also holds tasks and asserts that the working-state area shows only the selected project's in-progress task, last completed task and next queued task, with counts that belong to that project, with no task or count of the other project present.
- With a project selected and task history present, the client's real-terminal end-to-end verification reports a passing working-state step whose recorded screen shows an area of at most two rows naming the task in progress, the last completed task with a completed count and the next queued task with a queued count, and whose recorded screen contains no continuous listing of that project's completed tasks.
- In the same verification, with a second project also holding tasks, the recorded screen shows only the selected project's tasks in the working-state area: no task name or count belonging to the other project appears there.

### 2. Work state follows the work in an open session
- Within one open session, while the client stays running, the verification lets the project's in-progress task complete and the next queued task start, and asserts that the same working-state area of at most two rows now names that new in-progress task, the task that has just become the last completed one together with how many tasks are completed, and the following queued task together with how many tasks are still queued.
- The verification asserts that this movement was shown by the same area updating in place — no line is appended to the screen per change and no block of completed-task history is printed — and it turns red when the area appends a line per change, reprints history, or keeps showing the finished task as still in progress.
- The work-movement exercise is reported as a named step carrying its expected observable outcome and the recorded screen it was judged on; a verification in which the in-progress task does not complete and the next task does not start within that open session, or in which that step is missing, carries no screen evidence or is reported as skipped, is red, never a pass.
- The movement step's recorded screen shows the area updated in place — no line added per change and no completed-task history block printed — and the step is reported as a named step with its expected outcome and screen evidence; a missing or unexercised movement makes the verification red, and a skipped movement is never a pass.
- The verification keeps every failure condition it had: it turns red on repeated status output, on a selection that disappears or copies nothing, on a keystroke that appears later than the bound already in use, on the working-state area going missing, and on the area failing to follow the work or reprinting history; none of these conditions has been relaxed, disabled or made conditional on the screen looking right.

### 3. No project selected, and evidence discipline
- The verification exercises a session in which no project is selected and asserts that the client plainly states that no project is selected and that no task appears in the working-state area, not even one belonging to a project the engine knows about.
- Every step the verification performs states its expected observable outcome, and a step that could not be exercised is reported as a failure, never as a skip and never as a pass.
- The verification records, for each step, the screen it judged and, where a selection is involved, what that selection copied.
- The working-state judgment is reported as a named step carrying its expected observable outcome and its screen evidence; a verification in which that step is missing, carries no screen evidence, or is reported as skipped is a failure, not a pass.
- In the session with no project selected, the recorded screen states plainly that no project is selected and shows no task from any project.

### 4. Retained terminal guards and unchanged strictness
- The verification still exercises scrolling, mouse selection, copying and window resizing, and still turns red when the client prints its status message again.
- The verification still asserts that a selection made over the screen, including over the working-state area and whatever else the new startup screen draws, stays put and remains copyable.
- The verification still asserts that typed characters appear in the session within the bound it already treats as immediate.
- The verification keeps every step it already performs — typing a message, entering a command, reading a change as a diff, answers written as markdown and code, a long answer, scrolling through earlier output, idling, resizing, interrupting and continuing the conversation — and still judges an answer drawn as a diff or as formatted markdown correct with the new startup screen in place; no such step is dropped, skipped or made conditional.
- The verification still reports passing steps for typing a message, entering a command, selecting text and copying it, scrolling, resizing the window, reading a change as a diff, answers written as markdown and as code, a long answer, idling and interrupting; a red step of this kind turns the verification red.
- Every selection-related step records both the screen and the text its selection copied, and the repeated-status, vanishing-selection and delayed-keystroke steps are present and passing, with strictness unchanged from before this work.
- After the in-progress task completes and the next queued task starts within that same open session, the recorded screen of the movement step shows the same working-state area of at most two rows naming the new in-progress task, the task that has just become the last completed one with the completed count and the following queued task with the remaining queued count.

## Scope Boundaries

- Real-terminal end-to-end verification of the delivered client: a real interactive session of the client over the real engine, on a project that is selected and holds a task in progress together with completed and queued tasks, on a session where no project is selected, and within one open session a work movement in which the in-progress task completes and the next queued task starts.
- Asserting the compact working-state area: at most two rows, the task in progress, the last completed task with a completed count, the next queued task with a queued count, scoped to the selected project.
- Asserting that the same area follows the work in place as the session stays open: the new in-progress task, the newly last completed task with the completed count and the following queued task with the remaining queued count, updated without a line appended per change and without any completed-task history block printed.
- Asserting the plain no-project statement and the absence of any task in that state.
- Asserting that the completed-task history is no longer printed as one continuous list, and that the verification fails when it returns.
- Keeping the existing failure conditions of the real-terminal verification — repeated status output, a vanishing selection, a delayed keystroke — in place and exercised, and extending its red conditions to a working-state area that stops following the work.
- Recording, per step, the screen and the copied text the judgment was made on, including the screen of the work-movement step, so the working-state, no-project and movement judgments rest on visible evidence.
- Changing how the engine records, orders or counts tasks and projects.
- Changing the client's screen, wording, palette, logo or versions; that work belongs to the client's own tasks.
- Asserting the ASCII logo, the engine version, the client version, the region colours or the input border; those belong to the separate identity-and-colours verification task.
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond confirming they still render with the new startup screen in place.
- Changing the client's scripted or non-interactive output.
- Adding or changing any product command.
- Substituting a fake screen, a recorded transcript or simulated keystrokes for the real terminal session.

## Risks

- A header area redrawn in place, or an area that follows the work, can reintroduce repeated status printing or break the terminal's own scrollback and selection, turning the retained guard steps red.
- If the client's compact working-state work is not accepted before this one runs, the new working-state and movement steps are red and the verification blocks until the ordering is restored.
- Counts and the next task depend on engine data that may be absent or stale, so the verification may expose a genuine product gap rather than a fault in the verification itself.
- The engine may complete the in-progress task and move the work forward slowly or not at all within the open session, so the movement step can be red for a reason that belongs to a product task, not to the verification.
- A real interactive terminal session can be flaky in an unattended gate; a flaky run is never a pass and must be stabilised rather than relaxed.
- Judging 'at most two rows' can drift when a long task name wraps; the judgment must be made on the section as actually drawn, not on a fixed expected string, both on the first screen and after the work moves.
- Judging 'updates in place without appending a line per change' can drift if the area legitimately repaints its own two rows; the judgment must distinguish a repaint of the same area from an appended line or a reprinted history block.
- A selection asserted over the new startup screen may legitimately begin on the header; judging it against one fixed expected text would make the step brittle instead of meaningful.
- The run may show that the client cannot obtain the selected project's state or cannot follow the work at all, which cannot be corrected here and must be recorded as a client gap.

## Open Questions

- None.

## Assumptions

- The client's compact working-state work is ordered before this task, so the verification observes a client that already draws it and follows the work as the session stays open.
- The engine already reports the selected project's tasks and lets the in-progress task finish and the next queued one start through the product's own path; no engine behaviour change is expected. If the real-terminal run shows the client cannot obtain that state or the engine cannot move the work, that stays a product gap recorded here and corrected in its own task.
- The verification observes the client from its current state rather than from a released version, so it sees the screen work of the earlier client tasks.
- When nothing is completed or nothing is queued, the corresponding part of the area is absent rather than shown as a zero, matching the recorded owner decision; the same omission rule applies after the work moves.
- Colour, the input border, the logo and the versions are asserted by the separate identity-and-colours verification task; here the new startup screen only has to keep selection, copying and scrolling intact.
- The bound already treated as immediate typing stays as it is and is not tightened by this work.
- The five tasks of the earlier plan for this release were cancelled, so the client-side outcome is stated fresh and any residue of those attempts is finished rather than repeated.
- The work movement is judged on the area as it is actually drawn in the open session, not on an expected fixed string, so wrapping or wording does not decide the outcome.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification of the real-terminal end-to-end assertion of the compact, project-scoped working-state area and the plain no-project statement, with the retained failure conditions on repeated status output, a vanishing selection and a delayed keystroke.
- 1.1.0 — grouped the requirements and acceptance into three cohesive work packages within the acceptance limit, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — gave every work package an explicit title; requirement and acceptance grouping and content otherwise unchanged.
- 1.3.0 — respec: added a work-movement exercise inside one open real-terminal session, in which the in-progress task completes and the next queued task starts, asserting that the same two-row area moves in place to the new in-progress, newly last-completed and following queued tasks with their counts, appends no line per change and prints no completed-task history block, with the recorded screen as evidence and a missing or unexercised movement counted as a failure; added the matching work package with valid indices and extended the red conditions accordingly.
- 1.4.0 — corrected the work-package requirement indices so every index falls within the stated requirements and appears exactly once.


## Summary

The client's real-terminal end-to-end run now asserts the compact, project-scoped working-state area and that it follows the work in one open session.

What the gate now does (tests/e2e/run_client_terminal_e2e.py):
- The run prepares two disposable projects, each holding finished tasks, one task in progress and a queue, wrote them through the engine's task store, and selects the first project with the installed client itself.
- `work_state`: starts one real session on the selected project and judges the area as the terminal draws it — at most two rows naming the task in progress, the last completed task with the completed count and the next queued task with the queued count; a third step fails when any finished task is printed outside it (the history dump); a fourth drags a real selection over the area, moves the pointer and copies, recording the screen and the copied text.
- `work_movement`: in that same open session the in-progress task completes and the next queued task starts (engine task store), the session is used once as an owner uses it, and the area is judged again: the same two rows in the same place relative to the input line now name the new in-progress task, the task that has just finished with the new completed count and the following queued task with the remaining count, with no history block and no line appended per change.
- `other_project`: a second session on the second project names only that project's tasks and counts, and none of the first project's.
- `no_project`: a session on a client home with nothing selected states plainly that no project is selected and names no task of any project.
- Every step is reported by name with its expected outcome and the screen evidence it was judged on; a step that reports nothing now fails the run, and nothing is skipped.
- All previous steps are kept unchanged (typing, command, answer, detailed view, markup, selection/copy, diff, multi-line, edits, long answer, scrolling, idle, resize, interrupt, continuation); the scenario names are declared in environment.yaml.

Verification: `python3 tests/e2e/run_client_terminal_e2e.py` — the complete gate (every scenario, 40+ judged steps) is green, twice in a row, and the four new scenarios were re-run green repeatedly. `python3 -m unittest discover -s tests` — 1098 tests, one failure: `tests/test_watchdog.py::GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress`, which is unrelated to this change and pre-existing on this machine (measured: `ProcessObserver.start()` takes ~0.215 s while that test's guarded call only runs 0.25 s, so the judge is never reached). The new `tests/test_client_terminal_work_state.py` (6 tests) passes.

Product gap found by the run and recorded, not fixed here: once a project is selected in the delivered client, its `resume` command fails with "invalid arguments" because the client forwards the selection to an engine command that takes no project; the old command/enabled-command steps therefore keep the session they have always used (a client home with no project selected), while the new working-state steps use sessions where a project is selected.

## Files Changed

- `CHANGELOG.md`
- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/terminal_driver.py`
- `tests/test_client_terminal_work_state.py`

## Commands

- `["ls", "docs/program/specs"]` → exit 0
- `["python3", "-c", "import shutil;print('Xvfb',shutil.which('Xvfb'));print('xterm',shutil.which('xterm'))"]` → exit 0
- `["python3", "-c", "import os;print(sorted(os.listdir('/Users/okalistratov/Documents/sites')))"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["ls", "-t", "docs/program/tasks"]` → exit 0
- `["python3", "-c", "print()"]` → exit 0
- `["python3", "-c", "import Xlib, Xlib.ext.xtest; print('xlib ok')"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=typing", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "-c", "import sys; print(sys.executable); import Xlib; print(Xlib.__file__)"]` → exit 1
- `["python3", "-c", "import sys; print(sys.executable); import Xlib; print(Xlib.__file__)"]` → exit 0
- `["ls", ".venv/lib/python3.14/site-packages/forgel_code"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_state", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_state", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_movement", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_movement", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_movement", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_movement", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_movement", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_movement", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=command", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "/Users/okalistratov/.forgel-cli/bin/python3.13", "-m", "forgel", "resume", "--json", "--project", "abc", "--home", "/tmp/forgel-probe-home"]` → exit 2
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=command", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 137
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=command", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_work_state", "-v"]` → exit 0
- `["/Users/okalistratov/.forgel-cli/bin/python3.13", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["/Users/okalistratov/.forgel-cli/bin/python3.13", "-m", "unittest", "tests.test_watchdog.GuardedCallProgressTest", "-v"]` → exit 1
- `["python3", "-c", "import time,sys,os;sys.path.insert(0,'src');from forgel.watchdog import ProcessObserver;s=time.time();o=ProcessObserver(os.getpid());o.start();print('start took',round(time.time()-s,3));o.stop()"]` → exit 0
- `["/Users/okalistratov/.forgel-cli/bin/python3.13", "-m", "ruff", "check", "tests/e2e/run_client_terminal_e2e.py", "tests/test_client_terminal_work_state.py"]` → exit 1
- `["python3", "-m", "ruff", "check", "tests/e2e/run_client_terminal_e2e.py", "tests/test_client_terminal_work_state.py"]` → exit 1
- `["awk", "length > 100 {print FILENAME\":\"FNR\": \"length}", "tests/e2e/run_client_terminal_e2e.py", "tests/test_client_terminal_work_state.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-c", "import sys; sys.path[:0]=['tests/e2e']; import run_client_terminal_e2e as d; print(sorted(d.expected_state(d.SELECTED_WORK)[1]))"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.DeclaredE2ETest", "tests.test_client_terminal_work_state", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 137
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=no_project", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
......................................................................................error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpma9sno94/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpma9sno94/model-script.json does not exist
.....[spec] task 1/1: writing
[plan] client-b10063cd: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
...............................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................[spec] task 1/1: writing
[plan] proposals-50fd30ef: 1 task(s) recorded and queued
..........................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 1098 tests in 390.380s

OK
[agent] 20261206111611_inspect-and-finish: context handoff to session 2 (~8930/3072 tokens)
[agent] 20261206111630_record-the-handoff: context handoff to session 2 (~5171/3072 tokens)
[agent] 20261206111630_record-the-handoff: context handoff to session 3 (~9446/3072 tokens)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[github] GitHub API is unreachable; the branch is pushed without pull-request checks
[github] demo-d907bc95: no API credentials (no usable GitHub credentials; GitHub App is not configured; no PAT; no GitHub CLI session); pushing the branch without a pull request

```

## Actions

- search_files: real.terminal|real_terminal @ . — locate the real-terminal e2e verification code
- list_files — see the test layout
- read_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/terminal_driver.py
- bash: ls ..; echo ---; ls ../code 2>/dev/null | head -50 — check whether the sibling client repository is available
- search_files: run_client_terminal_e2e|terminal_driver @ tests — find unit tests that reference the drivers
- read_file: tests/test_e2e.py
- read_file: tests/e2e/README.md
- bash: ls docs/program/plans | tail -20; echo ---; ls docs/program/specs | tail -30 — see plan and spec documents for this release
- run: ['ls', 'docs/program/specs'] — list spec documents
- read_file: docs/program/specs/20261205190805_show-a-compact-project-scoped-work-state.md
- read_file: docs/program/plans/20261205185120_rework-the-forgel-code-terminal-client-s.md
- run: ['python3', '-c', "import shutil;print('Xvfb',shutil.which('Xvfb'));print('xterm',shutil.which('xterm'))"] — check whether a real terminal can be driven here
- run: ['python3', '-c', "import os;print(sorted(os.listdir('/Users/okalistratov/Documents/sites')))"] — see whether the sibling client repository is present for the real run
- search_files: def (create_task|set_task|task_status|tasks_for|list_tasks|next_task) @ src/forgel — find engine task API for building the fixture
- search_files: "tasks"|'tasks'|def cmd_tasks|tasks_command @ src/forgel — find the CLI surface that reports a project's tasks
- read_file: src/forgel/tasks.py
- bash: true — noop
- search_files: 20261205190805 @ docs/program/tasks — find the status of the client work-state task and this task
- run: ['ls', 'docs/program'] — see program artifacts
- run: ['ls', '-t', 'docs/program/tasks'] — list task records by recency
- run: ['python3', '-c', "import json;d=json.load(open('docs/program/tasks/20261205190805_show-a-compact-project-scoped-work-state.json'));print(d['status']);print(json.dumps(d.get('result'),indent=1)[:2000])"] — check whether the client work-state task is done
- run: ['python3', '-c', "import json;d=json.load(open('docs/program/tasks/20261205190805_give-each-screen-region-its-own-colour-a.json'));print(d['status']);d=json.load(open('docs/program/tasks/20261205190805_open-the-session-with-an-ascii-logo-and-.json'));print(d['status'])"] — check the ordering status of sibling client tasks
- read_file: docs/program/tasks/20261205190805_show-a-compact-project-scoped-work-state.json
- search_files: "status"|"summary"|"repo_id"|commits @ docs/program/tasks/20261205190805_show-a-compact-project-scoped-work-state.json
- run: ['python3', '-c', 'print()'] — unused probe delay
- search_files: status @ docs/program/tasks/20261205190805_show-a-compact-project-scoped-work-state.json
- read_file: docs/program/tasks/20261205190805_show-a-compact-project-scoped-work-state.json
- read_file: tests/e2e/gate_report.py
- search_files: ^def (cmd_)?tasks|add_parser\("tasks"|"tasks", help @ src/forgel — find the engine command that lists tasks
- run: ['python3', '-c', "import Xlib, Xlib.ext.xtest; print('xlib ok')"] — check the X11 client library for the real terminal run
- read_file: src/forgel/client_cli.py
- search_files: add_parser\( @ src/forgel
- read_file: src/forgel/cli.py
- search_files: def use|set_session|def select|session_selects @ src/forgel/client_cli.py
- read_file: src/forgel/client_cli.py
- search_files: def set_session_project|def session_view @ src/forgel/session_store.py
- search_files: def set_session_project @ .
- read_file: src/forgel/session.py
- search_files: clear_session|clear_session_project @ .
- read_file: pyproject.toml
- read_file: environment.yaml
- read_file: src/forgel/client.py
- read_file: src/forgel/client_cli.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=typing', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — smoke-test that the real terminal run works in this environment
- run: ['env', 'PYTHONPATH=src', 'python3', '-c', 'import sys; print(sys.executable); import Xlib; print(Xlib.__file__)'] — check which interpreter the gate uses and whether Xlib is importable there
- run: ['python3', '-c', 'import sys; print(sys.executable); import Xlib; print(Xlib.__file__)'] — compare the interpreter used by a bare run
- run: ['/Users/okalistratov/.forgel-cli/bin/python3.13', '-c', "import sys, tempfile, time\nfrom pathlib import Path\nsys.path[:0] = ['src', 'tests/e2e']\nimport run_client_terminal_e2e as d\nfrom terminal_driver import Terminal, PROMPT\nfrom forgel.layout import ProjectLayout\nfrom forgel.tasks import create_task, update_task\nhome = Path(tempfile.mkdtemp(prefix='probe-'))\nlauncher, version = d.install_client(home, d.client_root())\nledger, pid, repo = d.prepare(home)\nlayout = ProjectLayout.detect(ledger.get_project(pid)['workspace'])\nplan = [('20260101000001_quill-first-finished-task','quill first finished task','done'),('20260101000002_vireo-second-finished-task','vireo second finished task','done'),('20260101000003_wren-last-finished-task','wren last finished task','done'),('20260101000004_tern-task-in-progress','tern task in progress','running'),('20260101000005_kite-next-queued-task','kite next queued task','pending'),('20260101000006_lark-later-queued-task','lark later queued task','pending')]\nfor index, (tid, title, status) in enumerate(plan):\n    create_task(layout, title, ['Requirement.'], ['Acceptance.'], task_id=tid, repo_id='main')\n    moment = '2026-01-01T00:00:%02d+00:00' % (index + 1)\n    if status == 'done':\n        update_task(layout, tid, status='done', started_at=moment, finished_at=moment)\n    elif status == 'running':\n        update_task(layout, tid, status='running', started_at=moment)\nbridge = d.Bridge(home / 'bridge'); bridge.start()\nengine = d.engine_wrapper(home); values = d.environment(home, engine, launcher)\nt = Terminal([str(launcher)], repo, values, d.display_number(), 100, 30)\ntry:\n    t.wait_for(lambda v: PROMPT in v, timeout=120)\n    time.sleep(2.0)\n    screen = t.screen()\n    for i, row in enumerate(screen.splitlines()):\n        print(i, repr(row))\nfinally:\n    t.close(); bridge.stop(); ledger.close()"] — observe the real client's first screen with a fixture project
- search_files: def create_project @ src/forgel/projects.py
- read_file: src/forgel/projects.py
- search_files: def detect @ src/forgel/layout.py
- read_file: src/forgel/layout.py
- search_files: no project|client_no_project|client_session_none|client_tasks_none @ .
- run: ['ls', '.venv/lib/python3.14/site-packages/forgel_code'] — see the client package installed in the repository's own venv
- search_files: __version__|queued|in progress|completed @ .venv/lib/python3.14/site-packages/forgel_code
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_state', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — observe the real first screen through the new work-state step
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_state', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — see the first screen with the project actually selected
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_movement', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — see whether the area follows the work while the session stays open
- edit_file: tests/e2e/run_client_terminal_e2e.py
- search_files: def work_movement @ tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_movement', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — check whether a keystroke makes the area follow the moved work
- search_files: work state|working-state|work-state|updated in place|updates in place @ docs
- search_files: compact working-state|work-state section|in progress: @ .
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_movement', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — see whether a finished turn makes the area follow the moved work
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_movement', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — see whether a window resize repaints the area with the moved work
- edit_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_movement', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — check whether an empty submit makes the client sync the area
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_movement', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — check whether a command turn makes the client sync the area
- read_file: src/forgel/cli.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=command', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — check whether the retained command step is green in this environment
- run: ['env', 'PYTHONPATH=src', '/Users/okalistratov/.forgel-cli/bin/python3.13', '-m', 'forgel', 'resume', '--json', '--project', 'abc', '--home', '/tmp/forgel-probe-home'] — confirm the engine command that the client's resume invocation hits
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=command', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — confirm the command step passes when the client itself has no selection
- run: ['ps', '-o', 'pid,etime,command', '-ax'] — look for stale Xvfb, xterm or gate processes from earlier runs
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=command', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — retry the command scenario to see whether the hang reproduces
- read_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- search_files: DEBUG|print\( @ tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — run the four new working-state steps end to end
- read_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — run the four new working-state steps end to end
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — re-run the working-state steps with short fixture task names
- run: ['/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — run the whole real-terminal gate with the new steps in place
- edit_file: environment.yaml
- read_file: tests/e2e/README.md
- edit_file: tests/e2e/README.md
- edit_file: tests/e2e/README.md
- write_file: tests/test_client_terminal_work_state.py — unit tests for the working-state fixture and its expectations
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_work_state', '-v'] — run the new unit tests
- run: ['/Users/okalistratov/.forgel-cli/bin/python3.13', '-m', 'unittest', 'discover', '-s', 'tests'] — run the repository test gate
- read_file: tests/test_watchdog.py
- run: ['/Users/okalistratov/.forgel-cli/bin/python3.13', '-m', 'unittest', 'tests.test_watchdog.GuardedCallProgressTest', '-v'] — re-run the failing watchdog test in isolation
- search_files: FORGEL_WATCHDOG_AFTER|def guard_call|def current_progress|def _after|WATCHDOG_AFTER @ src/forgel/watchdog.py
- read_file: src/forgel/watchdog.py
- read_file: src/forgel/watchdog.py
- run: ['python3', '-c', "import time,sys,os;sys.path.insert(0,'src');from forgel.watchdog import ProcessObserver;s=time.time();o=ProcessObserver(os.getpid());o.start();print('start took',round(time.time()-s,3));o.stop()"] — measure how long the watch observer start takes on this machine
- run: ['/Users/okalistratov/.forgel-cli/bin/python3.13', '-m', 'ruff', 'check', 'tests/e2e/run_client_terminal_e2e.py', 'tests/test_client_terminal_work_state.py'] — lint the changed and added Python files
- run: ['python3', '-m', 'ruff', 'check', 'tests/e2e/run_client_terminal_e2e.py', 'tests/test_client_terminal_work_state.py'] — lint the changed files with the project's interpreter
- run: ['awk', 'length > 100 {print FILENAME":"FNR": "length}', 'tests/e2e/run_client_terminal_e2e.py', 'tests/test_client_terminal_work_state.py'] — check the changed files against the project line length
- read_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — re-run the working-state steps with the selection check and the reporting guard
- run: ['/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — run the complete real-terminal gate once more with every step
- read_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['python3', '-c', "import sys; sys.path[:0]=['tests/e2e']; import run_client_terminal_e2e as d; print(sorted(d.expected_state(d.SELECTED_WORK)[1]))"] — check the driver module still imports cleanly
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — confirm the final wording of the new steps is green
- search_files: e2e_scenarios @ .
- run: ['python3', '-m', 'unittest', 'tests.test_e2e.DeclaredE2ETest', 'tests.test_client_terminal_work_state', '-v'] — verify the environment contract and the new unit tests
- read_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=work_state,work_movement,other_project,no_project', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — final run of the working-state steps after the cleanup
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=no_project', '/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — retry the no-project step alone to see whether the hang reproduces
- edit_file: tests/e2e/terminal_driver.py
- edit_file: tests/e2e/terminal_driver.py
- run: ['/Users/okalistratov/.forgel-cli/bin/python3.13', 'tests/e2e/run_client_terminal_e2e.py'] — run the whole gate with the bounded selection read
- search_files: terminal_driver|gate_report @ tests
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — final repository test gate run
- read_file: CHANGELOG.md
- search_files: ^####  @ CHANGELOG.md
- read_file: CHANGELOG.md
- edit_file: CHANGELOG.md
- read_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/e2e/run_client_terminal_e2e.py
- read_file: tests/test_client_terminal_work_state.py
