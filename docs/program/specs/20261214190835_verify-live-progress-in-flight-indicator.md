# Task Spec: Verify live progress, in-flight indicator, resize, bounded startup and task list in a real terminal

## Document Information

| Field | Value |
|-------|-------|
| Feature | Verify live progress, in-flight indicator, resize, bounded startup and task list in a real terminal |
| Project | — |
| Task | `20261214190835_verify-live-progress-in-flight-indicator` |
| Plan | `20261214184801_deliver-live-uninterrupted-visibility-of` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-15T14:44:47+00:00 |
| Source | Plan `20261214184801_deliver-live-uninterrupted-visibility-of` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code must give the owner live, uninterrupted visibility of release work in a real terminal, and the release's five fixes must be proven there on the real product. The previous version of this specification was rejected because it assumed that the engine already reported each runtime operation as it ran and reported release stage transitions while a request was in flight, while that engine-side live reporting does not exist; the verification could then only pass if the same change added it, which contradicted the specification's own scope and its non-goal of reimplementing delivered behaviour. This task resolves that by taking the first of the two options offered: the missing engine-side live reporting for runtime operations and release stage transitions is an explicit product deliverable of this task, proven by the real-terminal verification. The client-side rendering being verified comes from the release's client work and is verified here, not reimplemented.

**Outcome:** The engine reports each runtime operation and model action as it runs, with its running and finished state, and reports task status changes and release stage transitions while a request is in flight; while a request is processed the engine reports the current action so the real client shows a persistent, live-updating indicator; and the real-terminal end-to-end verification, running the real installed client against the real engine in a real interactive terminal with no stubs or simulated input, proves continuous live progress from submission to release completion, the persistent in-flight indicator, clean redraw across resizes, bounded startup history, and a structured colour-coded task list of the current release with detail shown only for a selected task — and fails on regression without ever skipping a step.

## Product Intent

Forgel Code is the owner's real interactive terminal client over the Forgel engine and must feel like Claude Code: from the moment a request is submitted to the end of the release it continuously and visibly narrates what the runtime and the models are doing, keeps the screen clean on any terminal resize, stays uncluttered on start, presents tasks in a readable structured way instead of raw documents, and never looks frozen while a request is in flight.

## User Experience

The owner starts Forgel Code in a real terminal: the screen opens with a limited, readable history rather than the whole history, with the existing logo, versions and coloured regions. While a request is being handled a persistent indicator names the current action and updates live. The owner opens the task list and sees a structured list of the current release's tasks, coloured by status, showing the active task; selecting one task opens its detail in an orderly layout with name, status and requirements document. While a release runs, the client keeps showing model and runtime actions, task status changes and release stage transitions continuously without the owner asking. Resizing the window mid-session, including while the input area and live work are drawn, leaves no stray frame fragments or duplicated borders.

## Roadmap

—

## Goals

- Make running release work observable in the real terminal from request submission to release completion: the engine reports each runtime operation and model action, and each task status change and release stage transition, as it happens, and the client shows them without the owner asking.
- Make the client never look frozen while a request is processed: the engine reports the current action so a persistent, live-updating indicator is shown.
- Prove in a real terminal that the screen stays clean across window resizes and that startup history is bounded.
- Prove in a real terminal that the task list is a structured, colour-coded view of the current release with detail shown only for a selected task.
- Keep the real-terminal verification honest: it fails on regression, never skips a step, and never accepts a stub or simulated input as evidence.

## Non-Goals

- Reworking or reimplementing the client-side rendering being verified — live progress display, in-flight indicator, resize redraw, bounded startup history, and the structured colour-coded task list; it is verified through the real terminal in this task, not changed.
- Redesigning the agent question mechanism, project modes, slash-command entry, paste behaviour, the screen regions and colours, or the startup logo and both product versions.
- Changing the release policy, publication flow, roadmap mechanics, or the review-as-last-stage model.
- Adding pagination or search to the task list beyond the structured list and the detail view of a selected task.
- Adding automated checks that read documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | D-066, owner message 2026-12-14, item 1 |
| — | Window resize must leave no frame artifacts; the input border must redraw cleanly. | D-067, owner message 2026-12-14, item 2 |
| — | On start the displayed history must be limited and must not fill the terminal. | D-068, owner message 2026-12-14, item 3 |
| — | The task list view must show a structured colour-coded list of the current release's tasks with the active task marked, and detailed information only for a selected task in a structured view. | D-069, owner message 2026-12-14, item 4 |
| — | The client must show a persistent, live-updating indicator of the current action while a request is processed so it never looks frozen. | D-070, owner message 2026-12-14, item 5 |
| — | Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | D-071, earlier decisions D-019, D-020, D-051 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, and verification on stubs or simulated input does not count. | D-019, D-020, owner message 2026-12-02 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051 |
| — | Changing the engine itself is permitted in this line of work when required to reach the agreed terminal experience, and such changes must be justified in the task report. | D-026 (and D-017/D-022), owner: 'Да можешь менять движок в этом релизе если это требуется' |
| — | The previously delivered screen, colour and real-terminal behaviour stays in force. | D-041, D-035, D-031 |

## Functional Requirements

- **FR-1**: While a request is handled and its release runs, the engine reports each runtime operation and each model action it performs as it happens, with what the action is working on, a running state before the operation ends, and a completed or failed state when it ends, so a live reader learns of an action while it is still running and not only after the work finishes.
- **FR-2**: The engine reports a release stage transition when the release enters a new stage while the owner's request is still in flight, and reports a task status change when a task moves to a new status, in the order the changes happen, so a live reader sees them in real time.
- **FR-3**: Reporting never stops, delays or changes the work: with no reader present or a failing reader, the work completes as it would otherwise, and the task and release records remain the authoritative state.
- **FR-4**: While a submitted request is being processed, the engine reports the current action it is working on and keeps it current as the action changes, from the moment the request is submitted until the answer or completion arrives, so a live client can show a persistent indicator naming the current action.
- **FR-5**: The real-terminal end-to-end verification runs the real installed client against the real engine in a real interactive terminal session with no stub, fake screen, recorded transcript or simulated input, drives it to submit a request and lets the release work proceed, and shows the model and runtime actions at every stage and the task status changes and release stage transitions as they happen, continuously without the owner asking, together with a persistent indicator naming the current action while the request is processed.
- **FR-6**: The real-terminal verification fails when any of these live reports is missing or stale: a model action or runtime operation not shown, its running or finished state not shown, a task status change or release stage transition not shown, or the in-flight indicator not shown or not updating.
- **FR-7**: In the real-terminal session the verification resizes the terminal window repeatedly, including while the input area is shown and while live work is displayed, and shows a clean screen with one correct input border and no stray frame characters, duplicated borders or misplaced text.
- **FR-8**: In the real-terminal session the verification starts the client and shows that the history shown on start is a bounded portion that does not fill the terminal window.
- **FR-9**: The real-terminal verification fails when the clean resize redraw or the bounded startup history regresses.
- **FR-10**: In the real-terminal session the task-list view shows a structured list of the current release's tasks, each task coloured according to its status, with the currently active task clearly marked, and with no whole requirements document dumped for every task.
- **FR-11**: In the real-terminal session selecting one task shows its detail — name, status and requirements document — in a structured, readable view, and the detail is shown only for the selected task.
- **FR-12**: The real-terminal verification fails when the structured task list or the detail-on-selection regresses.
- **FR-13**: A verification step that cannot be exercised makes the run fail; it is never skipped, and any single failing behaviour makes the whole run fail with a non-zero result.
- **FR-14**: The verification drives the real client in the real terminal with real terminal events such as keystrokes, window resizes and interrupts, and judges what the terminal actually shows; no stub, fake screen, recorded transcript or simulated input is used as evidence, and only the external model's answer is supplied from outside the product.
- **FR-15**: Existing verification steps and existing project tests are not removed, weakened or bypassed, and the new checks fail when the behaviour they verify is absent.

## User Stories

- As the owner, I want to watch the models and the runtime work step by step in the real terminal so that I know what is happening without asking for status.
- As the owner, I want a persistent live indicator of the current action so that a request never looks frozen.
- As the owner, I want the screen to stay clean when I resize the terminal so that the input area is always readable.
- As the owner, I want the start screen to show only a bounded history so that the session opens readable.
- As the owner, I want the task list to be a structured colour-coded view of the current release with details on demand so that I can understand the work quickly.
- As the owner, I want the real-terminal verification to fail when any of this regresses so that a broken client never ships silently.

## Acceptance Criteria

- **AC-1**: In a real interactive terminal session, after a request is submitted and the release works, the client shows the model and runtime actions at each stage as they happen, without any further request from the owner.
- **AC-2**: A runtime operation appears as running before it ends, and each action shows its running and then its finished state.
- **AC-3**: A release stage transition while the request is in flight and each task status change appear in the order they happen.
- **AC-4**: With no reader present or a failing reader, the work still completes and the task and release state is unchanged.
- **AC-5**: While a request is processed in the real terminal, the terminal shows a persistent indicator naming the current action, updated live from the moment the text is submitted until the answer or progress arrives.
- **AC-6**: The real-terminal run shows continuous live progress from request submission through to release completion, covering model actions, runtime operations, task status changes and release stage transitions, without further prompting.
- **AC-7**: When any of those live reports or the in-flight indicator is missing or stale, the real-terminal verification fails with a non-zero result.
- **AC-8**: Repeated resizes of the terminal window during input and during displayed work leave a clean screen with one correct input border and no stray frame characters, duplicated borders or misplaced text.
- **AC-9**: Starting the client shows only a bounded amount of history that does not fill the terminal.
- **AC-10**: When the clean resize redraw or the bounded startup history regresses, the real-terminal verification fails with a non-zero result.
- **AC-11**: The task-list view shows a structured list of the current release's tasks coloured by status, with the active task clearly marked, and does not dump a whole requirements document for every task.
- **AC-12**: Selecting one task shows its name, status and requirements document in a structured view, and the detail appears only for the selected task.
- **AC-13**: When the structured task list or the detail-on-selection regresses, the real-terminal verification fails with a non-zero result.
- **AC-14**: A verification step that cannot be exercised fails the run; it is never skipped, and one failing behaviour makes the whole run non-zero.
- **AC-15**: The verification drives the real client in the real terminal and judges the terminal's actual contents; no stub, fake screen, recorded transcript or simulated input is used as evidence, and only the model's answer is supplied from outside the product.
- **AC-16**: Existing verification steps and existing project tests remain in force, and no test is removed or weakened.

## Work Packages

### 1. Engine live reporting of runtime and model actions
- While a request is handled and its release runs, the engine reports each runtime operation and each model action it performs as it happens, with what the action is working on, a running state before the operation ends, and a completed or failed state when it ends, so a live reader learns of an action while it is still running and not only after the work finishes.
- The engine reports a release stage transition when the release enters a new stage while the owner's request is still in flight, and reports a task status change when a task moves to a new status, in the order the changes happen, so a live reader sees them in real time.
- Reporting never stops, delays or changes the work: with no reader present or a failing reader, the work completes as it would otherwise, and the task and release records remain the authoritative state.
- In a real interactive terminal session, after a request is submitted and the release works, the client shows the model and runtime actions at each stage as they happen, without any further request from the owner.
- A runtime operation appears as running before it ends, and each action shows its running and then its finished state.
- A release stage transition while the request is in flight and each task status change appear in the order they happen.
- With no reader present or a failing reader, the work still completes and the task and release state is unchanged.

### 2. In-flight current action report
- While a submitted request is being processed, the engine reports the current action it is working on and keeps it current as the action changes, from the moment the request is submitted until the answer or completion arrives, so a live client can show a persistent indicator naming the current action.
- While a request is processed in the real terminal, the terminal shows a persistent indicator naming the current action, updated live from the moment the text is submitted until the answer or progress arrives.

### 3. Real-terminal proof of continuous live progress and the in-flight indicator
- The real-terminal end-to-end verification runs the real installed client against the real engine in a real interactive terminal session with no stub, fake screen, recorded transcript or simulated input, drives it to submit a request and lets the release work proceed, and shows the model and runtime actions at every stage and the task status changes and release stage transitions as they happen, continuously without the owner asking, together with a persistent indicator naming the current action while the request is processed.
- The real-terminal verification fails when any of these live reports is missing or stale: a model action or runtime operation not shown, its running or finished state not shown, a task status change or release stage transition not shown, or the in-flight indicator not shown or not updating.
- The real-terminal run shows continuous live progress from request submission through to release completion, covering model actions, runtime operations, task status changes and release stage transitions, without further prompting.
- When any of those live reports or the in-flight indicator is missing or stale, the real-terminal verification fails with a non-zero result.

### 4. Real-terminal proof of clean resize redraw and bounded startup history
- In the real-terminal session the verification resizes the terminal window repeatedly, including while the input area is shown and while live work is displayed, and shows a clean screen with one correct input border and no stray frame characters, duplicated borders or misplaced text.
- In the real-terminal session the verification starts the client and shows that the history shown on start is a bounded portion that does not fill the terminal window.
- The real-terminal verification fails when the clean resize redraw or the bounded startup history regresses.
- Repeated resizes of the terminal window during input and during displayed work leave a clean screen with one correct input border and no stray frame characters, duplicated borders or misplaced text.
- Starting the client shows only a bounded amount of history that does not fill the terminal.
- When the clean resize redraw or the bounded startup history regresses, the real-terminal verification fails with a non-zero result.

### 5. Real-terminal proof of the structured colour-coded task list and detail on selection
- In the real-terminal session the task-list view shows a structured list of the current release's tasks, each task coloured according to its status, with the currently active task clearly marked, and with no whole requirements document dumped for every task.
- In the real-terminal session selecting one task shows its detail — name, status and requirements document — in a structured, readable view, and the detail is shown only for the selected task.
- The real-terminal verification fails when the structured task list or the detail-on-selection regresses.
- The task-list view shows a structured list of the current release's tasks coloured by status, with the active task clearly marked, and does not dump a whole requirements document for every task.
- Selecting one task shows its name, status and requirements document in a structured view, and the detail appears only for the selected task.
- When the structured task list or the detail-on-selection regresses, the real-terminal verification fails with a non-zero result.

### 6. Verification integrity and evidence
- A verification step that cannot be exercised makes the run fail; it is never skipped, and any single failing behaviour makes the whole run fail with a non-zero result.
- The verification drives the real client in the real terminal with real terminal events such as keystrokes, window resizes and interrupts, and judges what the terminal actually shows; no stub, fake screen, recorded transcript or simulated input is used as evidence, and only the external model's answer is supplied from outside the product.
- Existing verification steps and existing project tests are not removed, weakened or bypassed, and the new checks fail when the behaviour they verify is absent.
- A verification step that cannot be exercised fails the run; it is never skipped, and one failing behaviour makes the whole run non-zero.
- The verification drives the real client in the real terminal and judges the terminal's actual contents; no stub, fake screen, recorded transcript or simulated input is used as evidence, and only the model's answer is supplied from outside the product.
- Existing verification steps and existing project tests remain in force, and no test is removed or weakened.

## End-to-end Scope

—

## Scope Boundaries

- Delivering the engine-side live reporting of each runtime operation and model action as it happens, with what it works on and its running and finished state, together with task status changes and release stage transitions while a request is in flight.
- Delivering the engine-side report of the current in-flight action, so a live client can show a persistent, live-updating indicator while a request is processed.
- Extending the real-terminal end-to-end verification so the real installed client runs against the real engine in a real interactive terminal session, with no stubs or simulated input, and covers continuous live progress, the persistent in-flight indicator, clean redraw across resizes, bounded startup history, and the structured colour-coded task list with detail only for a selected task.
- Making the real-terminal verification fail on regression, judge the real terminal's actual contents, and never skip a step.
- Keeping existing verification steps and project tests in force.
- Reworking or reimplementing the client-side rendering being verified — live progress display, in-flight indicator, resize redraw, bounded startup history, and the structured colour-coded task list; it is verified through the real terminal in this task, not changed.
- Redesigning the agent question mechanism, project modes, slash-command entry, paste behaviour, the screen regions and colours, or the startup logo and both product versions.
- Changing the release policy, publication flow, roadmap mechanics, or the review-as-last-stage model.
- Adding pagination or search to the task list beyond the structured list and the detail view of a selected task.
- Adding automated checks that read documentation text.

## Risks

- Reporting live actions on the work path could slow or alter the work if coupled to its completion; it must stay independent of the result.
- Terminal redraw correctness at arbitrary window sizes is easy to regress; the verification must resize during active drawing to catch it.
- The client-side rendering verified here is delivered by the client side of the same product; a client-side regression surfaces as a red verification here, not as a fix inside this task.
- The real-terminal verification needs a working terminal environment to run; without that capability the verification cannot run and the work is blocked rather than passed.
- Judging structure, colour and content from terminal output can be brittle if the layout changes; the verification must judge the observable structure and colours the owner sees, not incidental wording.
- Adding the engine-side reporting touches shared release paths; a regression in the release loop would be caught by the existing project tests and verification steps.
- The verification must not become self-fulfilling: each check must fail when the reporting or the client behaviour it verifies is absent.

## Open Questions

- None.

## Assumptions

- This task is the first of the two options stated in the respec issue: the engine-side live reporting for runtime operations and release stage transitions is an explicit product deliverable of this task, proven by the real-terminal verification; it is not taken to exist already.
- The client-side behaviour being verified (live progress display, in-flight indicator, clean resize redraw, bounded startup history, structured colour-coded task list with detail on selection) is provided by the release's client work; this task launches and verifies it and does not modify it.
- The engine's report of the current in-flight action may partly exist already; the requirement is that it is available to a live client for the duration of a request and stays current, whether by the existing or the new reporting.
- The exact size of the bounded startup history is left to the client; the verification only checks that the shown history is bounded and does not fill the terminal.
- The real-terminal verification runs in an isolated, disposable environment with its own temporary project and a real terminal, and only the external model's answer is supplied from outside the product, offline.
- Colour coding of task status is judged from the terminal's real colour output; the exact palette and symbols are the client's choice and are not fixed here.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md
- docs/engine-behaviour.md
- tests/e2e/README.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-12-14 — Task specification written.
- 1.1.0 — Rewritten after the respec issue: the engine-side live reporting for runtime operations and release stage transitions is an explicit product deliverable of this task, proven by the real-terminal verification; the claim that it already existed and the contradicting non-goal were removed.
- 1.2.0 — Grouped requirements and acceptance criteria into cohesive work packages of at most four acceptance criteria, and removed implementation detail from requirement-bearing fields.
- 1.3.0 — Gave every work package a title.
- 1.4.0 — Removed remaining implementation wording from constraints, risks and acceptance.
