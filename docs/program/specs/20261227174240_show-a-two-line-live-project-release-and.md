# Task Spec: Show a two-line live project, release and task block below the input window

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show a two-line live project, release and task block below the input window |
| Project | — |
| Task | `20261227174240_show-a-two-line-live-project-release-and` |
| Plan | `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-28T11:50:52+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code's screen shows the work only as a list of tasks and as a state line above the input window; there is no place that says, at a glance and truthfully, which project, release and task are being worked on and what stage each has actually reached. The release's stage, the task's concrete stage and the finished and total task counts are not visible on the screen, so the owner has to ask or read the task list to learn where the work stands.

**Outcome:** Directly below the input window the session shows a separate block of exactly two rows: the first names the current project, the current release with the concrete stage it has reached and how many of the release's tasks are finished out of the total, the second names the current task with the concrete stage it is at. The block follows what the engine reports and changes by itself as the work moves, without disturbing the dialogue already written, the typed text, the caret, the input window or the terminal's scrollback, and it states plainly when no project is selected or nothing is under way instead of showing another project's work or a stale stage. The delivered client proves this on a real terminal, and that proof fails when the block is missing, misplaced or stops following the reported work.

## Product Intent

Forgel Code is a live window into the work: the owner sees where the work really stands without asking anyone and without reading a task list — the current project, the current release with its stage and task counts, and the current task with its concrete stage — right beneath the place where the owner types (D-158, D-159).

## User Experience

The owner works in Forgel Code in a real terminal. Directly under the framed input window two rows stay on screen: the first names the current project, the current release, the stage the release has reached — from planning through audit and finalization — and how many of its tasks are finished out of the total; the second names the current task and the concrete stage it is at, such as coding, quality verification or review. When the work moves — a task finishes, the next one starts, the release enters its next stage, the active project is switched — the two rows change in place by themselves: the typed text, the caret, the output already written and the scrolled-back history stay untouched. When nothing is under way the block says so and keeps no earlier stage; when no project is selected it says that on both rows and names no other project's release, task, stage or count.

## Roadmap

—

## Goals

- The owner sees the current project, the current release with its stage and task counts, and the current task with its concrete stage in two rows directly below the input window.
- The block follows the reported work by itself in real time and never shows a value the engine did not report.
- With no project selected the block says so and never mixes in another project's work.
- The block lives in the terminal without disturbing the dialogue, the typed text, selection, scrolling, resizing or typing latency.
- The delivered client's real-terminal run proves the block and fails when it regresses.

## Non-Goals

- Changing the stages, gates, release policy or process of the work; the task makes the real state visible, it does not change how work runs.
- Changing what the engine reports; the release, its stage, the task, the task's stage and the counts are reported by the engine and the client displays them.
- Merging the block with the working-state section above the input window or with the task list, or moving those.
- The concrete actions, code diffs and release history in the main area of the window, which belong to other work of the same release.
- Adding a repository, a client surface or a messaging channel.
- Re-opening the already delivered typing-latency work; it stays in force but is not the subject of this task.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current project, current release and current task are shown in a separate block of two lines directly below the input window, updating in real time as work on the task and release progresses. | D-158, owner message item 3 |
| — | The task line shows the task's concrete stage — every role and stage it passes through, such as coding and review — updated in real time, not only a coarse state; the release line shows every stage from planning through audit and finalization together with the total and finished task counts. | D-159, owner message item 3 |
| — | Changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | D-162 |
| — | Exactly two project modes: an explicitly set project (by command or from the starting folder), or no project at all; inheriting the project from the engine is dropped. | D-047, D-048, D-052 |
| — | A dedicated screen section of at most two rows shows the current task, the last completed task and the next task in the queue, within the current project only; when no project is selected it says so instead of showing tasks of other projects. | D-032, D-033 |
| — | The screen's regions are made visibly distinct with different colours, and the input window has a border. | D-035 |
| — | The client shows real-time progress of the release and task work as the actual actions and status transitions happen, without the owner asking. | D-066 |
| — | Real-terminal end-to-end verification is mandatory and does not accept stub, fake screen, recorded transcript or simulated input as evidence. | D-019, D-020, D-051, D-071 |
| — | Every end-to-end scenario has a deterministic, reliably verifiable outcome and state is fully reset between scenarios or groups of scenarios, with a reset cost proportionate to the goal. | D-122 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 |

## Functional Requirements

- **FR-1**: Directly below the input window the session shows a separate block of exactly two rows, the first for the current project and the release and the second for the current task; the block keeps its two rows at every window size the session is drawn in and is never merged into the input window, the work area or another region.
- **FR-2**: The block is a screen region of its own: where the terminal shows colour it is drawn in a colour that differs from the colours of the project, task-list, current-work and input-window regions, and where no colour is shown its two rows stay distinguishable from the other regions by their own labels.
- **FR-3**: A block row longer than the window is shortened rather than wrapped, so the block still occupies exactly two rows and no other row of the screen moves.
- **FR-4**: The first row names the current project, the current release, the concrete stage the release has reached — every stage of the work from planning through audit and finalization — and how many of the release's tasks are finished out of the total; the second row names the current task and the concrete stage it is at.
- **FR-5**: The block states only what the engine reports: a release, stage, task or count the engine did not report never appears, and a value the engine stops reporting is not left standing — when no release or no task is under way the block says so plainly and names no earlier stage, task or count.
- **FR-6**: When no project is selected the block states that on its two rows and names no other project's release, task, stage or count; when the active project could not be determined the block states that instead.
- **FR-7**: The block updates by itself as the reported project, release, release stage, task, task stage or counts change, with no action by the owner, both while the session waits at the prompt and while a request is in flight.
- **FR-8**: An update of the block replaces only the block's two rows: the output already written, the text being typed, the caret, the input window and the terminal's scrollback stay as they are, and a report that repeats what the block already says writes nothing.
- **FR-9**: The block shows the work of the active project only; switching the active project shows the block of the newly active project and leaves none of the previous project's release, task, stage or count behind.
- **FR-10**: The delivered client on a real terminal shows the block's two rows directly below the input window with nothing drawn beneath them, and that terminal run fails when the block is missing, is not directly below the input window, or stops following the reported work.
- **FR-11**: With the block present the client's other terminal behaviour stays as delivered: the framed input window, a clean screen after a window resize, scrolling, selection and copying, typing latency within the delivered bound and the bounded startup history.

## User Stories

- As the owner, I want the current project, release and task with their real stages in two rows right under the input window, so that I always know where the work stands without asking.
- As the owner, I want the block to change by itself as the release and the task move, so that I see progress without sending anything.
- As the owner, I want the block to state plainly that nothing is under way or that no project is selected, so that I am never misled by an earlier stage or another project's work.
- As the owner, I want the block to sit in the terminal without disturbing what I type or the history I scroll, so that reading the state costs me nothing.

## Acceptance Criteria

- **AC-1**: On the screen the block takes exactly two rows directly below the input window and nothing is drawn beneath them, at the window sizes the client is drawn in.
- **AC-2**: The block is told apart from the project, task-list, current-work and input-window regions by its own colour, and stays readable where no colour is shown.
- **AC-3**: A block row longer than the window is shortened and never wrapped, and the block still occupies exactly two rows at every window size tried.
- **AC-4**: The first row names the current project, the current release, the concrete stage the release has reached and the finished and total task counts; the second row names the current task and the concrete stage it is at.
- **AC-5**: A release, stage, task or count the engine did not report never appears, and a value the engine stops reporting disappears in favour of a plain statement that nothing is under way.
- **AC-6**: With no project selected the block states that and names no other project's release, task, stage or count, and a project that could not be determined is stated as such.
- **AC-7**: As the reported release or task moves, the block's release stage, task, task stage and counts change on their own, both while the session waits at the prompt and while a request is in flight.
- **AC-8**: A block update replaces only the block's two rows: the output already written, the typed text, the caret, the input window and the terminal's scrollback stay as they were, and a repeated report of the same state writes nothing.
- **AC-9**: Switching the active project shows the newly active project's block and keeps none of the previous project's release, task, stage or count.
- **AC-10**: In the delivered client on a real terminal the two rows appear directly below the input window with nothing drawn beneath them, and their content follows the reported work as it moves.
- **AC-11**: That real-terminal run fails rather than passes when the block is missing, is not directly below the input window, or stops following the reported work.
- **AC-12**: With the block present the client's other terminal behaviour still holds: the framed input window, a clean screen after a window resize, scrolling, selection and copying, typing latency within the delivered bound and the bounded startup history.

## Work Packages

### 1. The block as a region of the screen directly below the input window
- Directly below the input window the session shows a separate block of exactly two rows, the first for the current project and the release and the second for the current task; the block keeps its two rows at every window size the session is drawn in and is never merged into the input window, the work area or another region.
- The block is a screen region of its own: where the terminal shows colour it is drawn in a colour that differs from the colours of the project, task-list, current-work and input-window regions, and where no colour is shown its two rows stay distinguishable from the other regions by their own labels.
- A block row longer than the window is shortened rather than wrapped, so the block still occupies exactly two rows and no other row of the screen moves.
- On the screen the block takes exactly two rows directly below the input window and nothing is drawn beneath them, at the window sizes the client is drawn in.
- The block is told apart from the project, task-list, current-work and input-window regions by its own colour, and stays readable where no colour is shown.
- A block row longer than the window is shortened and never wrapped, and the block still occupies exactly two rows at every window size tried.

### 2. What the block states, and that it states only what is reported
- The first row names the current project, the current release, the concrete stage the release has reached — every stage of the work from planning through audit and finalization — and how many of the release's tasks are finished out of the total; the second row names the current task and the concrete stage it is at.
- The block states only what the engine reports: a release, stage, task or count the engine did not report never appears, and a value the engine stops reporting is not left standing — when no release or no task is under way the block says so plainly and names no earlier stage, task or count.
- When no project is selected the block states that on its two rows and names no other project's release, task, stage or count; when the active project could not be determined the block states that instead.
- The first row names the current project, the current release, the concrete stage the release has reached and the finished and total task counts; the second row names the current task and the concrete stage it is at.
- A release, stage, task or count the engine did not report never appears, and a value the engine stops reporting disappears in favour of a plain statement that nothing is under way.
- With no project selected the block states that and names no other project's release, task, stage or count, and a project that could not be determined is stated as such.

### 3. The block following the work by itself without disturbing the rest of the screen
- The block updates by itself as the reported project, release, release stage, task, task stage or counts change, with no action by the owner, both while the session waits at the prompt and while a request is in flight.
- An update of the block replaces only the block's two rows: the output already written, the text being typed, the caret, the input window and the terminal's scrollback stay as they are, and a report that repeats what the block already says writes nothing.
- The block shows the work of the active project only; switching the active project shows the block of the newly active project and leaves none of the previous project's release, task, stage or count behind.
- As the reported release or task moves, the block's release stage, task, task stage and counts change on their own, both while the session waits at the prompt and while a request is in flight.
- A block update replaces only the block's two rows: the output already written, the typed text, the caret, the input window and the terminal's scrollback stay as they were, and a repeated report of the same state writes nothing.
- Switching the active project shows the newly active project's block and keeps none of the previous project's release, task, stage or count.

### 4. The block proven in the delivered client on a real terminal
- The delivered client on a real terminal shows the block's two rows directly below the input window with nothing drawn beneath them, and that terminal run fails when the block is missing, is not directly below the input window, or stops following the reported work.
- With the block present the client's other terminal behaviour stays as delivered: the framed input window, a clean screen after a window resize, scrolling, selection and copying, typing latency within the delivered bound and the bounded startup history.
- In the delivered client on a real terminal the two rows appear directly below the input window with nothing drawn beneath them, and their content follows the reported work as it moves.
- That real-terminal run fails rather than passes when the block is missing, is not directly below the input window, or stops following the reported work.
- With the block present the client's other terminal behaviour still holds: the framed input window, a clean screen after a window resize, scrolling, selection and copying, typing latency within the delivered bound and the bounded startup history.

## End-to-end Scope

—

## Scope Boundaries

- A separate two-row block directly below the input window, as a screen region of its own with its own colour and its own labels.
- What the block states: the current project, the current release with its concrete stage and the finished and total task counts, and the current task with its concrete stage.
- The block following the reported work by itself in real time, and stating plainly when nothing is under way, when no project is selected or when the active project could not be determined.
- The proof of the block's placement, content and live updates in the delivered client on a real terminal, and the client's own tests of the same behaviour.
- Changing the stages, gates, release policy or process of the work; the task makes the real state visible, it does not change how work runs.
- Changing what the engine reports; the release, its stage, the task, the task's stage and the counts are reported by the engine and the client displays them.
- Merging the block with the working-state section above the input window or with the task list, or moving those.
- The concrete actions, code diffs and release history in the main area of the window, which belong to other work of the same release.
- Adding a repository, a client surface or a messaging channel.
- Re-opening the already delivered typing-latency work; it stays in force but is not the subject of this task.

## Risks

- The block takes two rows at every window size; at small heights it competes with the live area and the input window, so a layout change can drop the block or break the frame.
- A block redrawn in place can bring back the redraw and typing-latency problems that regressed the client before; updates must stay confined to the block's two rows.
- The engine's set of stages can grow; a block that knows only a fixed list would show a reported stage wrongly or not at all, so the block must show what is reported.
- The block's first row opens with the same project wording the project region uses, so reading those rows together can misreport the active project or a region's colour.
- The real-terminal verification recognises the block by the leading words of its rows; rewording the rows later can fail the run although the behaviour is right.
- The block is only as truthful as the engine's report; where the engine reports nothing the block must say so rather than keep an earlier value standing.
- Other declared real-terminal scenarios also read the screen around the block — the coloured regions, the project rows and the movement of the work — and belong to the release's real-terminal verification; a fault found there is not this task's to fix.

## Open Questions

- None.

## Assumptions

- The engine already reports, per project, the current release with its concrete stage, how many of its tasks are finished out of the total, the current task with its concrete stage, and the changes to them while work runs; the client only displays what is reported.
- The block occupies the last two rows of the screen, directly below the framed input window, so nothing is drawn beneath it.
- The stage words shown to the owner are ordinary words for the stage the engine reports, in the language of the session; the exact wording is a presentation choice of the client.
- The existing real-terminal verification already reads the area directly below the input window as the two-line block and treats any text below that block as a fault, so the scenarios covering that area agree with this task and none of them is excluded from this task's declared run.
- Should that reading of the screen below the input window change later, updating those scenarios belongs to the release's own real-terminal verification, not to this task.
- The block is a fifth coloured region; the four regions delivered earlier keep their own colours, so the block's colour never collides with theirs.
- The client's existing wording for the project, release, stage, task and counts, and its existing language handling, carry over into the block rows.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- README.md
- docs/engine-contract.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — Initial specification of the two-line live project, release and task block directly below the input window.
- 1.1.0 — Rewritten for the reported defect: the end-to-end declaration names the affected real-terminal scenarios and the structured end-to-end scope lists them, with no scenario excluded, because their current expectations already require the two-line block directly below the input window.
- 1.2.0 — Requirements and acceptance grouped into cohesive work packages of at most four acceptance criteria each, and every implementation and verification detail removed so the document states functional behaviour only.
- 1.3.0 — Work packages given their own titles; requirements and acceptance unchanged.
