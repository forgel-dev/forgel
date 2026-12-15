# Feature: Live end-to-end progress, clean resize redraw, bounded startup history, structured task list and in-flight request indicator in Forgel Code

## Document Information

| Field | Value |
|-------|-------|
| Feature | Live end-to-end progress, clean resize redraw, bounded startup history, structured task list and in-flight request indicator in Forgel Code |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-14T18:47:20+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The owner reports five remaining defects in the Forgel/Forgel Code experience. First, the client does not show real-time progress of the work: from the moment the owner submits a request until the release finishes it must continuously display the actions of the model and the runtime at every stage plus messages about task status changes and release stage transitions, without the owner asking. Second, resizing the terminal window still leaves stray frame fragments and duplicated input-box borders on screen. Third, on start the visible history fills the whole terminal instead of being limited. Fourth, the task-list command dumps the full detail of every task, including whole requirements documents; it must instead show a structured, colour-coded list of the tasks of the current release with the active task marked, and show the detail of one task in a structured form only when that task is selected. Fifth, the UI does not signal that a request is being handled: the typed text disappears and nothing indicates work until the model answers, so a persistent, real-time updated indicator of the current action is required.

## Product Intent

Forgel Code is the owner's real interactive terminal client over the Forgel engine and must feel like Claude Code: from the moment a request is submitted to the end of the release it continuously and visibly narrates what the runtime and the models are doing, keeps the screen clean on any terminal resize, stays uncluttered on start, presents tasks in a readable structured way instead of raw documents, and never looks frozen while a request is in flight.

## User Experience

The owner starts Forgel Code in a real terminal: the screen opens with a limited, readable history rather than the whole history, and with the existing logo, versions and coloured regions. While a request is being handled a persistent indicator names the current action and updates live. The owner runs the task-list command and sees a structured list of the tasks of the current release, coloured by status, showing the active task with the current action; selecting one task opens its detail in an orderly layout with name, status and requirements document. While a release runs, the client keeps showing model and runtime actions, tool calls, task status changes and release stage transitions continuously without the owner asking. Resizing the window mid-session, including while the input area is drawn, leaves no stray frame fragments or duplicated borders.

## Roadmap

- None stated.

## Goals

- Make the running work observable in Forgel Code from request to published release without extra prompting.
- Keep the terminal screen clean at any window size and on start.
- Turn the task list into a readable structured view with per-task detail on demand.
- Remove the feeling of a frozen UI while requests are in flight.

## Non-Goals

- Redesigning the agent question mechanism, project modes, slash-command entry or paste behaviour delivered earlier.
- Changing the release policy, publication flow or roadmap mechanics.
- Adding pagination or search to the task list beyond the structured list and detail view described.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-066 | The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | Current message, item 1 |
| D-067 | Window resize must leave no frame artifacts; the input border must redraw cleanly. | Current message, item 2 |
| D-068 | On start the displayed history must be limited and must not fill the terminal. | Current message, item 3 |
| D-069 | The task list view must show a structured colour-coded list of the current release's tasks with the active task marked, and detailed information only for a selected task in a structured view. | Current message, item 4 |
| D-070 | The client must show a persistent, live-updating indicator of the current action while a request is processed so it never looks frozen. | Current message, item 5 |
| D-071 | Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | Earlier decisions D-019, D-020, D-051 |

## Functional Requirements

- **FR-1**: From the moment the owner submits a request until the release completes, the client continuously and without any further request from the owner displays every step taken by the runtime and the models, including the actions of the model at each stage, and the key transition points such as task status changes and release stage transitions.
- **FR-2**: Resizing the terminal window leaves no leftover frame fragments, duplicated borders or misplaced characters; the input area is redrawn cleanly at any window size.
- **FR-3**: On start the visible history is bounded so it does not occupy the whole terminal window.
- **FR-4**: Listing tasks shows a structured list of the tasks of the current release, with each task coloured according to its status and the currently active task clearly marked.
- **FR-5**: Detailed task information — name, status and the requirements document — is shown in a structured, clearly formatted view only when a specific task is selected, not for every task at once.
- **FR-6**: The client shows a persistent indicator of the current action while a user request is being processed, updated in real time, so the interface never appears frozen between sending a request and receiving the answer.

## User Stories

- As the owner, I want to watch the models and runtime work step by step in the client so that I know what is happening without asking for status.
- As the owner, I want the screen to stay clean when I resize the terminal so that the input area is always readable.
- As the owner, I want the start screen to show only a bounded history so that the session opens readable.
- As the owner, I want the task list to be a structured colour-coded view and details on demand so that I can understand the current release quickly.
- As the owner, I want a live indicator of the current action so that I know my request is being processed.

## Acceptance Criteria

- **AC-1**: Submitting a request and letting the release progress shows, in the client, the model and runtime actions at every stage and messages for task status changes and release stage transitions, without the owner issuing any extra request.
- **AC-2**: Resizing the window repeatedly during input and while work is shown produces a clean screen with a single correct input border and no stray frame characters.
- **AC-3**: Starting the client shows a limited amount of history that does not fill the terminal.
- **AC-4**: The task list view shows a structured list of the current release's tasks coloured by status with the active task marked, and selecting a task shows its name, status and requirements document in a structured view.
- **AC-5**: While a request is being processed the client displays a live-updating indicator naming the current action, from the moment the text is submitted until the answer or progress arrives.
- **AC-6**: All of the above is verified in a real interactive terminal session on the full product stack and the verification fails on regression.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- Redesigning the agent question mechanism, project modes, slash-command entry or paste behaviour delivered earlier.
- Changing the release policy, publication flow or roadmap mechanics.
- Adding pagination or search to the task list beyond the structured list and detail view described.
- Real-terminal end-to-end verification remains mandatory and must fail on a regression; stubs or simulated input never count as evidence.
- The engine may be changed when required to deliver the agreed terminal experience, with the reason recorded in the task report.
- Previously delivered screen, colour, project-mode, question, paste and slash-command behaviour stays in force.
- Documentation is verified by review only; tests that read documentation text are forbidden.
- Product artifacts are written in English; chat replies follow the owner's language.

## Risks

- Live progress spans engine and client; engine changes are permitted but must be justified.
- Terminal redraw correctness at arbitrary sizes is easy to regress; real-terminal verification must cover resize during active drawing.
- Structured task detail must stay readable without dumping whole documents into the list view.

## Open Questions

- None.

## Assumptions

- All five reported problems form one release rather than a split; the planner decides the task count and assigns engine and client repositories.
- The task list view replaces the current behaviour of the existing task-list command in the client; the underlying engine responses may be extended when the structured view needs more data.
- Live progress builds on the existing progress stream delivered earlier and extends it to cover every runtime and model step, not only task and release stage changes.
- The startup history limit is a bounded visible portion of the screen; the exact size is left to the implementation and reversible.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-14 — Initial request recorded.
