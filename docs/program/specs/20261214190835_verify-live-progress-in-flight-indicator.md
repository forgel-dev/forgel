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
| Created | 2026-12-14T19:08:35+00:00 |
| Source | Plan `20261214184801_deliver-live-uninterrupted-visibility-of` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The five fixes this release delivers — continuous live visibility of model and runtime actions plus task status changes and release stage transitions, a persistent in-flight action indicator, a clean redraw on window resize, a bounded history on start, and a structured colour-coded task list with task detail shown only for a selected task — have not been proven on the real product stack. The project's real-terminal verification of the terminal client covers the earlier client behaviours only, so none of these five behaviours is exercised through the real client against the real engine in an interactive terminal session, and any of them can regress unnoticed.

**Outcome:** The real-terminal verification of the terminal client runs the real client against the real engine in a real interactive terminal session, with no stub, fake screen, recorded transcript or simulated input, and covers all five behaviours: live progress and status and stage transitions from submission onwards, the persistent in-flight action indicator, clean redraw across resizes, bounded startup history, and the structured colour-coded task list with detail shown only for a selected task. The verification fails on regression and on missing evidence, and every previously declared real-terminal scenario keeps working unchanged.

## Product Intent

Forgel Code is the owner's real interactive terminal client over the Forgel engine and must feel like Claude Code: from the moment a request is submitted to the end of the release it continuously and visibly narrates what the runtime and the models are doing, keeps the screen clean on any terminal resize, stays uncluttered on start, presents tasks in a readable structured way instead of raw documents, and never looks frozen while a request is in flight.

## User Experience

The owner starts Forgel Code in a real terminal: the screen opens with a limited, readable history rather than the whole history, and with the existing logo, versions and coloured regions. While a request is being handled a persistent indicator names the current action and updates live. The owner runs the task-list command and sees a structured list of the tasks of the current release, coloured by status, showing the active task with the current action; selecting one task opens its detail in an orderly layout with name, status and requirements document. While a release runs, the client keeps showing model and runtime actions, tool calls, task status changes and release stage transitions continuously without the owner asking. Resizing the window mid-session, including while the input area is drawn, leaves no stray frame fragments or duplicated borders.

## Roadmap

—

## Goals

- Prove in a real interactive terminal session, on the full product stack, that the actions of the runtime and the models, task status changes and release stage transitions are shown continuously from request submission onwards without the owner asking.
- Prove that a persistent, live-updating indicator names the current action while a request is processed and clears once the request is handled.
- Prove that repeated window resizes leave no stray frame fragments or duplicated input borders.
- Prove that the startup screen shows a bounded history while keeping the logo, both versions and the visually distinct regions.
- Prove that the task list is a structured colour-coded view of the current release's tasks with the active task marked, and that full task detail appears only for a selected task.
- Make all of the above fail on regression and on missing evidence, without weakening any previously declared real-terminal scenario.

## Non-Goals

- Redesigning, reworking or reimplementing any of the five verified behaviours.
- Changing the terminal client's own implementation in the sibling client repository.
- Adding pagination or search to the task list beyond the structured list and the selected-task detail view.
- Changing the agent question mechanism, project modes, slash-command entry or paste behaviour delivered earlier.
- Changing release policy, publication flow or roadmap mechanics.
- Adding automated checks that read documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-066: The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | Current message, item 1; docs/program/decisions.md |
| — | D-067: Window resize must leave no frame artifacts; the input border must redraw cleanly. | Current message, item 2; docs/program/decisions.md |
| — | D-068: On start the displayed history must be limited and must not fill the terminal. | Current message, item 3; docs/program/decisions.md |
| — | D-069: The task list view must show a structured colour-coded list of the current release's tasks with the active task marked, and detailed information only for a selected task in a structured view. | Current message, item 4; docs/program/decisions.md |
| — | D-070: The client must show a persistent, live-updating indicator of the current action while a request is processed so it never looks frozen. | Current message, item 5; docs/program/decisions.md |
| — | D-071: Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | Earlier decisions D-019, D-020, D-051; docs/program/decisions.md |
| — | D-112: End-to-end verification is the real user experience on the full product stack; an integral part of the product in a sibling repository is not external and runs locally in the verification stack; a missing capability blocks the work and a skipped check is never a pass. | FORGEL.md — End-to-end verification is the real user experience |
| — | D-117: End-to-end tests live in a dedicated folder separate from product code. | FORGEL.md — E2E tests follow the control layout |
| — | D-023 / D-106: Tests that read documentation text are forbidden; documentation is judged by review. | docs/program/decisions.md; AGENTS.md — Documentation Rules |
| — | D-041: The previously delivered screen, colour and real-terminal requirements stay in force alongside the new ones. | docs/program/decisions.md |

## Functional Requirements

- **FR-1**: The verification drives the real terminal client against the real engine in a real interactive terminal session and exercises the product only through the client's own terminal interface; no stub, fake screen, recorded transcript or simulated input stands in for that interface.
- **FR-2**: While a request is being handled and the release progresses, the client displays without the owner asking again the actions the runtime and the models take at each stage, including the concrete work actions — reading, searching, editing and running checks — together with their results.
- **FR-3**: The same continuous display includes a message whenever a task status changes and whenever the release moves to a new stage, from the submission of the request onwards.
- **FR-4**: The live display keeps updating while the work runs: several distinct successive actions arrive over time rather than one block of content at the end.
- **FR-5**: After a request is submitted and before any answer content appears, the terminal shows a persistent indicator naming the action currently in progress.
- **FR-6**: The indicator changes as the current action changes and disappears again once the request has been handled and the client is back in its idle state.
- **FR-7**: Repeated window resizes while the input area is drawn and while work content is on screen leave exactly one correctly drawn input border, with no stray frame fragments, duplicated borders or misplaced characters.
- **FR-8**: On start the visible history is bounded and does not fill the terminal window, while the existing logo, both versions and the visually distinct screen regions are still present.
- **FR-9**: Listing tasks shows a structured list of the current release's tasks, each coloured according to its status, with the active task and the action it is on marked, and without expanding the requirements document of every task inside the list.
- **FR-10**: Selecting one task shows its detail in an orderly layout containing the task name, its status and its requirements document, and that detail is shown only for the task the owner selected.
- **FR-11**: The verification fails, rather than passing on missing evidence, when any of the five behaviours is absent or has regressed, and repeated runs against an unchanged product give the same verdict.
- **FR-12**: The new real-terminal scenarios belong to the project's declared real-terminal gate for the terminal client and are exercised whenever that gate runs.
- **FR-13**: Every previously declared real-terminal scenario of the terminal client keeps its behaviour; none is removed, skipped or weakened by this change.

## User Stories

- As the owner, I want the real-terminal verification to watch the real client while a release runs so that I know the live progress, status and stage transitions actually reach my terminal.
- As the owner, I want the verification to show the in-flight indicator appearing the moment I submit a request so that I am sure the client never looks frozen.
- As the owner, I want the verification to resize the terminal while drawing is happening so that stray frame fragments and duplicated borders cannot come back unnoticed.
- As the owner, I want the verification to confirm the startup screen keeps a bounded history together with the logo, both versions and the distinct regions so that the session opens readable.
- As the owner, I want the verification to confirm the structured colour-coded task list and the detail of a selected task so that the task view cannot fall back to dumping whole documents.
- As the owner, I want this verification to fail when any of these behaviours breaks so that regressions are caught before a release is published.

## Acceptance Criteria

- **AC-1**: The declared real-terminal gate for the terminal client completes successfully, and its captured session shows the real client driven through its own terminal interface in an interactive terminal against the real engine, with no stub, fake screen, recorded transcript or simulated input involved.
- **AC-2**: The captured session shows the actions the runtime and the models take at each stage, including the concrete work actions and their results, plus a message for each task status change and for each release stage transition, all appearing without any further request from the owner.
- **AC-3**: The captured session shows several distinct successive actions arriving while the work runs rather than one block at the end.
- **AC-4**: The captured session shows a persistent indicator naming the current action, visible after the request is submitted and before any answer content appears, and naming a different action as the work moves on.
- **AC-5**: The indicator is no longer shown once the request has been handled and the client has returned to its idle state.
- **AC-6**: After repeated window resizes during input drawing and while work content is on screen, the captured session shows a single correctly drawn input border and no stray frame characters, duplicated borders or misplaced text.
- **AC-7**: The startup screen in the captured session shows a bounded history that does not fill the terminal window, with the logo, both versions and the visually distinct coloured regions still present.
- **AC-8**: The task list in the captured session shows the current release's tasks as a structured list coloured by status, with the active task and its current action marked and no requirements document expanded inside the list.
- **AC-9**: Selecting a task in the same session opens that task's detail with its name, status and requirements document in an orderly layout, and no other task's detail is shown.
- **AC-10**: Breaking or removing any of the five behaviours, or running with the evidence absent, makes the real-terminal verification fail rather than pass; repeated runs against an unchanged product give the same verdict.
- **AC-11**: No previously declared real-terminal scenario is removed, skipped or weakened, and the terminal client's visible behaviour is otherwise unchanged by this change.
- **AC-12**: The repository's own test suite passes and the scenarios this task declares pass, and the new scenarios are included in the project's declared real-terminal gate for the terminal client.

## Work Packages

### 1. Real-terminal verification of the terminal client on the full product stack
- The verification drives the real terminal client against the real engine in a real interactive terminal session and exercises the product only through the client's own terminal interface; no stub, fake screen, recorded transcript or simulated input stands in for that interface.
- The verification fails, rather than passing on missing evidence, when any of the five behaviours is absent or has regressed, and repeated runs against an unchanged product give the same verdict.
- The new real-terminal scenarios belong to the project's declared real-terminal gate for the terminal client and are exercised whenever that gate runs.
- Every previously declared real-terminal scenario of the terminal client keeps its behaviour; none is removed, skipped or weakened by this change.
- The declared real-terminal gate for the terminal client completes successfully, and its captured session shows the real client driven through its own terminal interface in an interactive terminal against the real engine, with no stub, fake screen, recorded transcript or simulated input involved.
- Breaking or removing any of the five behaviours, or running with the evidence absent, makes the real-terminal verification fail rather than pass; repeated runs against an unchanged product give the same verdict.
- No previously declared real-terminal scenario is removed, skipped or weakened, and the terminal client's visible behaviour is otherwise unchanged by this change.
- The repository's own test suite passes and the scenarios this task declares pass, and the new scenarios are included in the project's declared real-terminal gate for the terminal client.

### 2. Continuous live visibility of runtime and model work and the in-flight action indicator
- While a request is being handled and the release progresses, the client displays without the owner asking again the actions the runtime and the models take at each stage, including the concrete work actions — reading, searching, editing and running checks — together with their results.
- The same continuous display includes a message whenever a task status changes and whenever the release moves to a new stage, from the submission of the request onwards.
- The live display keeps updating while the work runs: several distinct successive actions arrive over time rather than one block of content at the end.
- After a request is submitted and before any answer content appears, the terminal shows a persistent indicator naming the action currently in progress.
- The indicator changes as the current action changes and disappears again once the request has been handled and the client is back in its idle state.
- The captured session shows the actions the runtime and the models take at each stage, including the concrete work actions and their results, plus a message for each task status change and for each release stage transition, all appearing without any further request from the owner.
- The captured session shows several distinct successive actions arriving while the work runs rather than one block at the end.
- The captured session shows a persistent indicator naming the current action, visible after the request is submitted and before any answer content appears, and naming a different action as the work moves on.
- The indicator is no longer shown once the request has been handled and the client has returned to its idle state.

### 3. Clean screen: resize redraw and bounded startup history
- Repeated window resizes while the input area is drawn and while work content is on screen leave exactly one correctly drawn input border, with no stray frame fragments, duplicated borders or misplaced characters.
- On start the visible history is bounded and does not fill the terminal window, while the existing logo, both versions and the visually distinct screen regions are still present.
- After repeated window resizes during input drawing and while work content is on screen, the captured session shows a single correctly drawn input border and no stray frame characters, duplicated borders or misplaced text.
- The startup screen in the captured session shows a bounded history that does not fill the terminal window, with the logo, both versions and the visually distinct coloured regions still present.

### 4. Structured task list and detail for the selected task
- Listing tasks shows a structured list of the current release's tasks, each coloured according to its status, with the active task and the action it is on marked, and without expanding the requirements document of every task inside the list.
- Selecting one task shows its detail in an orderly layout containing the task name, its status and its requirements document, and that detail is shown only for the task the owner selected.
- The task list in the captured session shows the current release's tasks as a structured list coloured by status, with the active task and its current action marked and no requirements document expanded inside the list.
- Selecting a task in the same session opens that task's detail with its name, status and requirements document in an orderly layout, and no other task's detail is shown.

## End-to-end Scope

—

## Scope Boundaries

- Real-terminal verification in this repository that drives the real terminal client against the real engine in an interactive terminal session.
- Coverage of the continuous live progress display: the actions the runtime and the models take at each stage, the concrete work actions and their results, task status changes and release stage transitions.
- Coverage of the persistent, live-updating in-flight action indicator.
- Coverage of clean redraw across repeated window resizes, including while the input area is drawn.
- Coverage of the bounded startup history together with the existing logo, both versions and the visually distinct screen regions.
- Coverage of the structured colour-coded task list of the current release and of the detail view for a selected task.
- Regression failure: the verification fails when any of these behaviours is missing or broken and never passes on missing evidence.
- Inclusion of the new real-terminal scenarios in the project's declared real-terminal gate for the terminal client.
- Redesigning, reworking or reimplementing any of the five verified behaviours.
- Changing the terminal client's own implementation in the sibling client repository.
- Adding pagination or search to the task list beyond the structured list and the selected-task detail view.
- Changing the agent question mechanism, project modes, slash-command entry or paste behaviour delivered earlier.
- Changing release policy, publication flow or roadmap mechanics.
- Adding automated checks that read documentation text.

## Risks

- If the execution environment cannot provide a real interactive terminal session, the work is blocked rather than skippable; a simulated or stubbed terminal must never be accepted as a substitute.
- The verification depends on the terminal client being present in the local verification stack at the version that carries the five fixes; if that side is incomplete, no evidence can be produced here.
- The work run used by the verification may emit its actions in one burst, which would weaken the evidence that live actions arrive successively while the work is in flight.
- Live-progress and indicator scenarios are timing sensitive: observing too briefly misses live updates, observing too long makes the run slow or flaky.
- Terminal redraw correctness at arbitrary sizes is easy to regress; a resize check performed only on an idle screen would not catch duplicated input borders.
- A scenario that only asserts the run ended without error would pass on missing evidence, so the verification's failure behaviour has to be explicitly preserved.

## Open Questions

- None.

## Assumptions

- The real-terminal verification harness in this repository already launches the real terminal client against the real engine inside a real terminal session for the previously declared scenarios; this task extends that harness rather than creating a new verification surface.
- The engine-side activity stream and the client-side rendering of live progress, the in-flight indicator, the bounded startup screen and the structured task list were delivered by the earlier work of this release, so this task only has to exercise and prove them, and the new scenarios they add become part of the same declared gate.
- Because the new scenarios are named by the client work rather than by this specification, the whole declared real-terminal gate for the terminal client is affected by this task rather than a named subset.
- The bound applied to the startup history is an implementation choice as long as the visible history is limited and does not fill the terminal window.
- Colouring by status is observed from the terminal output as the client renders it; no specific colour table is fixed by this specification.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — Initial specification for the real-terminal verification task covering live progress, the in-flight indicator, resize redraw, bounded startup history and the structured task list with selected-task detail.
- 1.1.0 — Requirements and acceptance regrouped into four cohesive work packages, and implementation details removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — Each work package given a title.
