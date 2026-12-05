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
