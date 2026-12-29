# Task Spec: Show concrete work actions, one-page diffs with a truncation marker and release history in the main area

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show concrete work actions, one-page diffs with a truncation marker and release history in the main area |
| Project | — |
| Task | `20261227174240_show-concrete-work-actions-one-page-diff` |
| Plan | `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-29T04:36:56+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The main area of the Forgel Code window is not a trustworthy live account of the work: it shows mostly the change from one task to the next instead of the concrete actions the work performs, it does not show code changes as diffs bounded to one page with a clear marker, and it does not show the history of work on the release. Earlier attempts also left the relationship between a running action entry, its settled entry and the already-shown history undefined, so the real-terminal checks for this behaviour kept failing: running entries were missing or late, task state changes were never shown, entries appeared after the owner had scrolled, and the live-work condition never held an action row.

**Outcome:** In Forgel Code the main area shows the concrete actions the work reports as they happen — every model step, every tool or command call the model makes and every runtime operation — together with release stage and task state transitions and code changes shown as diffs. A running action is shown in a live area at the bottom of the main area, directly above the input window and below the settled history, and is not part of that history; each progress report changes that same entry and adds no other; on settling, exactly one settled row is appended to the history once in the order the work reported it and the live entry disappears; the history already shown keeps its exact text. A diff larger than one visible page is shown as at most one page with a marker that it is shortened, and the rest is reachable on request without the work being run again.

## Product Intent

The owner wants the terminal window to be a live, truthful account of the work: what the agents and the runtime actually do, what changes in the code, and how the release moves from planning onward, so the owner can follow and trust the work instead of seeing only a list of tasks.

## User Experience

The owner watches the main area of the Forgel Code window while work is under way. Each model step, tool or command call and runtime operation appears as an entry naming the action and its target; while the action runs it sits in a live area directly above the input window, changing in place as progress arrives, and when it settles one settled row for it is added to the history above, in the order the work reported it, with the outcome word last on its first row and the result and reporting stage beneath. Entries already shown above never move, change or get re-ordered while the owner reads, types or resizes the window. Release stage and task state transitions appear as their own entries naming the task or release and showing the previous and the new state with an arrow between them. Code changes appear as diffs per file; a diff larger than one page is cut to one page with a visible marker that it is shortened and how much is not shown, and the rest is one request away without re-running the work. The startup identity block with both versions, the bounded restored history, the four coloured regions, the bordered input window and selection and copy of the settled history all continue to work.

## Roadmap

—

## Goals

- The main area shows each concrete action the work reports — model steps, tool and command calls, runtime operations — as it happens, not only task-to-task transitions.
- A running action is shown in a live area at the bottom of the main area directly above the input window and below the settled history; progress updates that same entry; on settling one settled row is appended once and the live entry disappears.
- Settled entries appear in the order the work reported them, each once, and never alter rows already shown.
- A settled action entry ends its first row with the outcome word and carries its result or failure reason and its reporting stage beneath.
- Release stage and task state transitions are shown as entries naming the task or release and showing the previous and the new state with an arrow.
- Code changes appear as diffs, bounded to one visible page with a truncation marker, with the rest reachable on request without re-running the work.
- The already delivered screen behaviour — clean redraw on resize with work content on screen, identity block with both versions, bounded restored history, coloured regions, bordered input window, selection and copy — remains intact.

## Non-Goals

- Changing the stages, gates or release policy of the work itself; this task displays the work, it does not change how work is done.
- Making the engine report actions, diffs or history it does not already report; this task presents what the work reports.
- Adding a new repository, a new client surface or a new messaging channel.
- Re-opening the typing-latency requirement for the input window; it stays in force but is not the subject of this task.
- Redefining the existing coloured regions, the identity block or the bounded startup history.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-160: The main area shows concrete actions (model steps, runtime operations), code diffs limited to at most one page with a truncation marker, and the history of work on the release, not only transitions between tasks. | Owner message, remark 4, recorded as user decision D-160 |
| — | D-066: The client shows real-time progress of release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously, without the owner asking. | Recorded user decision D-066 |
| — | D-019, D-020, D-051, D-071: End-to-end verification is a full run in a real terminal covering the main usage scenarios, and stubs or simulated input are never acceptance evidence. | Recorded user decisions D-019, D-020, D-051, D-071 |
| — | D-122, D-142: Every end-to-end scenario has a deterministic, reliably verifiable outcome and state is fully reset between scenarios or related groups with a proportionate reset cost. | Recorded user decisions D-122, D-142 |
| — | D-119, D-121, D-162: The engine may be changed where that is required, while the changes concern Forgel Code mainly. | Recorded user decisions D-119, D-121, D-162 |
| — | D-018, D-041, D-042, D-067: The screen must behave correctly in a real terminal — no artefacts on resize, selection that can be copied, immediate input response — and the previously delivered screen, colour and real-terminal requirements stay in force. | Recorded user decisions D-018, D-041, D-042, D-067 |

## Functional Requirements

- **FR-1**: R1: The main area shows the concrete actions the work reports as they happen — each model step, each tool or command call the model makes, and each runtime operation — and not only the change from one task to the next.
- **FR-2**: R2: Each reported action appears as an entry naming the action and what it acted on, together with what the work reported about it: who or at which stage reported it, the release or task it belongs to, its progress while it runs, a retry naming the action it repeats, and the result it gave.
- **FR-3**: R3: A running action is shown in a live area at the bottom of the main area, directly above the input window and below the settled history; that live area is not part of the settled history.
- **FR-4**: R4: A progress report for a running action updates that same live entry and adds no other entry anywhere on the screen.
- **FR-5**: R5: When an action settles, exactly one settled row for it is appended to the settled history once, and its live entry disappears from the live area; no entry is shown twice.
- **FR-6**: R6: A long-running action stays visible in the live area for as long as the work reports it running and is never shown as already ended while it still runs.
- **FR-7**: R7: Settled entries appear in the order the work reported the actions, and a settled row is appended only at a point where it can be appended in that order without altering the entries already shown.
- **FR-8**: R8: An action entry reported after a running action is not held back by that running action: it is shown as soon as it can be appended in the reported order.
- **FR-9**: R9: The settled history above the live area keeps its exact text and is never rewritten, inserted into or re-ordered by later entries, by the owner typing, or by a window resize.
- **FR-10**: R10: The row of a settled action entry that names the action and its target ends with the state word for the action's outcome, with nothing else on that row after it.
- **FR-11**: R11: The state words are the ones the window already uses for an action's outcome: running while the action runs, done when it finishes, failed when it fails, and not completed for an action whose work ended without a final state.
- **FR-12**: R12: The result, or the failure reason, and who or at which stage reported the action appear on rows of that same entry beneath the row that names the action.
- **FR-13**: R13: An action whose work ended without a final state carries the reason the work gave, when the work gave one.
- **FR-14**: R14: The main area shows the history of work on the release, so the owner follows the release and not only its tasks.
- **FR-15**: R15: A transition entry names the task by the identifier and title the task list shows, or names the release it belongs to, and shows the previous and the new state or stage in the window's own words for them with an arrow between them.
- **FR-16**: R16: A task's state change is shown the same way as its stage change, and a change the work reports is not omitted because a task listing still shows the earlier state.
- **FR-17**: R17: When the work changes code, the main area shows the change as a diff that states per file what is added and what is removed.
- **FR-18**: R18: A diff larger than one visible page of the main area is shown as at most one page together with a clear marker that it has been shortened and how much of it is not shown.
- **FR-19**: R19: The rest of a shortened diff, and the whole target and the whole result of a shortened action entry, are reachable on request without the work being run again.
- **FR-20**: R20: While work content is on screen, repeated window resizes redraw the screen cleanly with no leftover frame or border artefacts.
- **FR-21**: R21: The startup screen keeps the identity block with the engine version and the client version, and the restored history does not fill the window.
- **FR-22**: R22: The screen keeps its four visually distinct coloured regions and the single bordered input window, and the settled history can be selected and copied.

## User Stories

- As the owner, I want to see each concrete action the agents and the runtime take, so that the main area tells me what is actually being done rather than only which task is current.
- As the owner, I want a running action to sit right above my input window and change in place until it settles, so that I can watch it progress without the screen shifting under me.
- As the owner, I want the outcome of an action on the last word of its row and its result beneath, so that I can scan many actions and still read the detail of any one.
- As the owner, I want release stage and task state transitions shown with the previous and the new state and an arrow, so that I can follow the release from planning onward and know exactly when a task changed state.
- As the owner, I want code changes shown as diffs cut to one page with a clear marker and the rest one request away, so that I see what changed in the code without the screen being flooded.
- As the owner, I want the history already shown to stay exactly as it is while I read, type or resize, so that I can trust what is on screen.

## Acceptance Criteria

- **AC-1**: A1: In a real-terminal end-to-end run, while work is under way the main area shows an entry for each action the work reports — model steps, tool or command calls and runtime operations — and not only transitions between tasks.
- **AC-2**: A2: In that run, an action reported as running appears in a live area directly above the input window and below the settled history; successive progress reports for it change that same entry without adding another; on settling, exactly one settled row appears in the history and the live entry is gone.
- **AC-3**: A3: In that run, a long-running action stays shown as running for as long as the work reports it running, and an entry reported after it becomes visible without waiting for that action to end.
- **AC-4**: A4: In that run, the row of a settled action entry that names the action and its target ends with its state word — running, done, failed, or not completed — with nothing after it on that row, and the result or failure reason and the reporting stage appear on rows beneath that row; an action that ended without a final state carries the reason the work gave when there was one.
- **AC-5**: A5: In that run, settled entries appear in the order the work reported the actions, each entry exactly once, and no entry already shown is altered to make room for a later one.
- **AC-6**: A6: In that run, entries already shown above the live area keep their exact text when later entries arrive, while the owner types in the input window, and after the window is resized.
- **AC-7**: A7: A reported action that settles after a later-reported action has already settled is not appended in an order that would alter the rows already shown, and the entries appear in the order the work reported them.
- **AC-8**: A8: In a real-terminal run, a transition entry names the task by the same identifier and title the task list shows, or names the release it belongs to, and shows the previous and the new state or stage in the window's own words joined by an arrow.
- **AC-9**: A9: In that run, a task's state change is shown the same way as its stage change, and a state or stage change reported by the work appears on screen even when a task listing queried at the same moment still returns the earlier state.
- **AC-10**: A10: In a real-terminal run, the main area shows entries about the history of work on the release — its stage transitions — alongside the entries about tasks, so the release can be followed from planning onward.
- **AC-11**: A11: In that run, when the work changes code, the main area shows a diff stating per file what is added and what is removed.
- **AC-12**: A12: In that run, a diff larger than one visible page of the main area is shown as at most one page with a visible marker that it is shortened and how much is not shown, and the remainder is obtained on request without the work being run again.
- **AC-13**: A13: The whole target and result of a shortened action entry are reachable on request without the work being run again.
- **AC-14**: A14: In a real-terminal run with work content on screen, repeated window resizes leave no leftover frame or border artefacts and the screen reads cleanly.
- **AC-15**: A15: In that run, the startup screen shows the identity block with the engine version and the client version, and the restored history stays bounded instead of filling the window.
- **AC-16**: A16: In that run, the four regions of the screen are visually distinct by colour and the input window is drawn with a border.
- **AC-17**: A17: In that run, settled history on screen can be selected and copied, and the selection does not disappear on its own.

## Work Packages

### 1. Concrete action entries in the main area
- R1: The main area shows the concrete actions the work reports as they happen — each model step, each tool or command call the model makes, and each runtime operation — and not only the change from one task to the next.
- R2: Each reported action appears as an entry naming the action and what it acted on, together with what the work reported about it: who or at which stage reported it, the release or task it belongs to, its progress while it runs, a retry naming the action it repeats, and the result it gave.
- A1: In a real-terminal end-to-end run, while work is under way the main area shows an entry for each action the work reports — model steps, tool or command calls and runtime operations — and not only transitions between tasks.

### 2. Running action entry, its progress and its settling
- R3: A running action is shown in a live area at the bottom of the main area, directly above the input window and below the settled history; that live area is not part of the settled history.
- R4: A progress report for a running action updates that same live entry and adds no other entry anywhere on the screen.
- R5: When an action settles, exactly one settled row for it is appended to the settled history once, and its live entry disappears from the live area; no entry is shown twice.
- R6: A long-running action stays visible in the live area for as long as the work reports it running and is never shown as already ended while it still runs.
- R7: Settled entries appear in the order the work reported the actions, and a settled row is appended only at a point where it can be appended in that order without altering the entries already shown.
- R8: An action entry reported after a running action is not held back by that running action: it is shown as soon as it can be appended in the reported order.
- A2: In that run, an action reported as running appears in a live area directly above the input window and below the settled history; successive progress reports for it change that same entry without adding another; on settling, exactly one settled row appears in the history and the live entry is gone.
- A3: In that run, a long-running action stays shown as running for as long as the work reports it running, and an entry reported after it becomes visible without waiting for that action to end.
- A5: In that run, settled entries appear in the order the work reported the actions, each entry exactly once, and no entry already shown is altered to make room for a later one.
- A7: A reported action that settles after a later-reported action has already settled is not appended in an order that would alter the rows already shown, and the entries appear in the order the work reported them.

### 3. Settled history that never changes once shown
- R9: The settled history above the live area keeps its exact text and is never rewritten, inserted into or re-ordered by later entries, by the owner typing, or by a window resize.
- A6: In that run, entries already shown above the live area keep their exact text when later entries arrive, while the owner types in the input window, and after the window is resized.

### 4. Observable form of a settled action entry
- R10: The row of a settled action entry that names the action and its target ends with the state word for the action's outcome, with nothing else on that row after it.
- R11: The state words are the ones the window already uses for an action's outcome: running while the action runs, done when it finishes, failed when it fails, and not completed for an action whose work ended without a final state.
- R12: The result, or the failure reason, and who or at which stage reported the action appear on rows of that same entry beneath the row that names the action.
- R13: An action whose work ended without a final state carries the reason the work gave, when the work gave one.
- A4: In that run, the row of a settled action entry that names the action and its target ends with its state word — running, done, failed, or not completed — with nothing after it on that row, and the result or failure reason and the reporting stage appear on rows beneath that row; an action that ended without a final state carries the reason the work gave when there was one.

### 5. Release history and transition entries
- R14: The main area shows the history of work on the release, so the owner follows the release and not only its tasks.
- R15: A transition entry names the task by the identifier and title the task list shows, or names the release it belongs to, and shows the previous and the new state or stage in the window's own words for them with an arrow between them.
- R16: A task's state change is shown the same way as its stage change, and a change the work reports is not omitted because a task listing still shows the earlier state.
- A8: In a real-terminal run, a transition entry names the task by the same identifier and title the task list shows, or names the release it belongs to, and shows the previous and the new state or stage in the window's own words joined by an arrow.
- A9: In that run, a task's state change is shown the same way as its stage change, and a state or stage change reported by the work appears on screen even when a task listing queried at the same moment still returns the earlier state.
- A10: In a real-terminal run, the main area shows entries about the history of work on the release — its stage transitions — alongside the entries about tasks, so the release can be followed from planning onward.

### 6. Code diffs bounded to one page with reachable detail
- R17: When the work changes code, the main area shows the change as a diff that states per file what is added and what is removed.
- R18: A diff larger than one visible page of the main area is shown as at most one page together with a clear marker that it has been shortened and how much of it is not shown.
- R19: The rest of a shortened diff, and the whole target and the whole result of a shortened action entry, are reachable on request without the work being run again.
- A11: In that run, when the work changes code, the main area shows a diff stating per file what is added and what is removed.
- A12: In that run, a diff larger than one visible page of the main area is shown as at most one page with a visible marker that it is shortened and how much is not shown, and the remainder is obtained on request without the work being run again.
- A13: The whole target and result of a shortened action entry are reachable on request without the work being run again.

### 7. Already delivered screen behaviour preserved
- R20: While work content is on screen, repeated window resizes redraw the screen cleanly with no leftover frame or border artefacts.
- R21: The startup screen keeps the identity block with the engine version and the client version, and the restored history does not fill the window.
- R22: The screen keeps its four visually distinct coloured regions and the single bordered input window, and the settled history can be selected and copied.
- A14: In a real-terminal run with work content on screen, repeated window resizes leave no leftover frame or border artefacts and the screen reads cleanly.
- A15: In that run, the startup screen shows the identity block with the engine version and the client version, and the restored history stays bounded instead of filling the window.
- A16: In that run, the four regions of the screen are visually distinct by colour and the input window is drawn with a border.
- A17: In that run, settled history on screen can be selected and copied, and the selection does not disappear on its own.

## End-to-end Scope

—

## Scope Boundaries

- Showing the concrete actions the work reports in the main area of Forgel Code, including model steps, model tool and command calls, and runtime operations.
- The location and behaviour of the live entry for a running action and the rule for appending its single settled entry to the settled history.
- The observable form of a settled action entry and of a state or stage transition entry.
- Showing the history of work on the release in the main area.
- Showing code changes in the main area as diffs, bounded to one visible page with a truncation marker and with the rest reachable on request.
- Preserving the already delivered screen behaviour of the client: clean redraw on resize with work content on screen, startup identity block with both versions, bounded restored history, coloured distinct regions, bordered input window, selection and copy of settled history.
- Changing the stages, gates or release policy of the work itself; this task displays the work, it does not change how work is done.
- Making the engine report actions, diffs or history it does not already report; this task presents what the work reports.
- Adding a new repository, a new client surface or a new messaging channel.
- Re-opening the typing-latency requirement for the input window; it stays in force but is not the subject of this task.
- Redefining the existing coloured regions, the identity block or the bounded startup history.

## Risks

- Where the work does not report a concrete action or a stage or state transition, the screen cannot show it; the real-terminal run exposes the gap rather than hiding it.
- Keeping the settled history immutable while the live area redraws can conflict with the already delivered clean-redraw-on-resize and typing-latency requirements; those real-terminal checks stay failing if the regions overlap.
- Showing every reported action can outgrow the visible area; any handling of long action lists must not hide entries that are already settled.
- This behaviour has failed the real-terminal checks through many rework rounds because the relation between the running entry, the settled entry and the shown history was under-specified; any wording that leaves the location of the running entry or the append order open reproduces the same failures.
- The accuracy and wording of these screen entries are partly judged by review and can drift back in later changes without the real-terminal checks.

## Open Questions

- None.

## Assumptions

- One page means one visible page of the main area at the current window height.
- The state words the window already uses for an action's outcome are running, done, failed and not completed.
- Action entries cover the concrete actions the work reports — model steps, model tool and command calls, and runtime operations — not only runtime operations.
- The live area occupies the bottom of the main area, directly above the input window and below the settled history, and is not part of the settled history.
- A transition entry shows the previous and the new state or stage in the window's own words for them, with an arrow between them, and names the task by the same identifier and title the task list shows.
- The already delivered screen behaviour that currently fails the real-terminal checks is treated as a regression to restore, not as a change of requirement.

## Related Documents

- docs/engine-contract.md
- README.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial request recorded.
- 1.1.0 — rewritten specification: the relation between a running entry, its settled entry and the already-shown history is stated explicitly (live area at the bottom of the main area directly above the input window and below the settled history; the live entry changes in place and is not part of that history; on settling exactly one row is appended once and the live entry disappears; the settled history keeps its exact text through later entries, typing and resize); the append order rule is stated without ambiguity and a long-running action is never shown as ended; the observable form of a settled action entry and of a transition entry is stated; action entries are stated to cover model steps, tool and command calls and runtime operations; everything else, including the already delivered screen behaviour currently failing as a regression, is unchanged.
- 1.2.0 — requirements and acceptance criteria grouped into seven cohesive work packages, each covering at most four acceptance criteria; every implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
- 1.3.0 — work packages stated with explicit titles; content otherwise unchanged.
