# Task Spec: Present the release task list as a structured colour-coded view with a structured detail view

## Document Information

| Field | Value |
|-------|-------|
| Feature | Present the release task list as a structured colour-coded view with a structured detail view |
| Project | — |
| Task | `20261214190835_present-the-release-task-list-as-a-struc` |
| Plan | `20261214184801_deliver-live-uninterrupted-visibility-of` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-14T19:08:35+00:00 |
| Source | Plan `20261214184801_deliver-live-uninterrupted-visibility-of` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Forgel Code task list currently dumps the full record of every task, including complete requirements documents, into one raw view. The owner cannot quickly see the tasks of the current release, their statuses or which task is active, and detailed information is not reserved for a chosen task.

**Outcome:** Opening the task list shows a compact, structured, colour-coded list of the current release's tasks with the active task clearly marked; detailed information appears only after the owner selects one task, in an orderly, readable and scrollable view showing its name, status and requirements document.

## Product Intent

Forgel Code is the owner's real interactive terminal client over the Forgel engine and should feel like Claude Code: information is presented in readable structured views rather than raw records, and the owner can move from a quick overview to detail on demand without flooding the screen.

## User Experience

The owner opens the task list and sees the tasks of the current release as a compact list, each with a distinct status colour and status label, with the active task visibly marked. Selecting a task opens its detail in a clear layout with labelled sections for its name, status and requirements document; long lists and long documents remain navigable, closing the detail returns to the list, and empty releases are stated plainly.

## Roadmap

—

## Goals

- Replace the raw task dump with a compact structured list of the current release's tasks.
- Make task status and the active task immediately readable through colour, wording and a non-colour marker.
- Show task detail only on selection, in an orderly labelled view with the requirements document.
- Keep long task lists and long requirements documents navigable and readable.
- Verify the result in a real interactive terminal so any return to the old full-detail dump is caught.

## Non-Goals

- Redesigning or changing the live progress stream, the in-flight action indicator, window resize redraw, startup history limit, agent questions, project modes, slash-command entry or paste behaviour delivered by other parts of this release.
- Changing engine-side task data, release planning, task ordering or task status semantics.
- Adding search, sorting, filtering controls or pagination beyond a navigable structured list.
- Editing a task's requirements or changing a task's status from this view.
- Replacing the client's existing logo, version block, screen regions or work-state section.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The task list view must show a structured colour-coded list of the current release's tasks with the active task marked, and detailed information only for a selected task in a structured view. | D-069, owner message item 4 |
| — | Forgel Code is a thin UI over the engine's parameterized commands and does not call the model, read project files or carry out checks itself. | D-002 |
| — | Exactly two project modes: an explicitly set project restricts the view to that project, or no project means everything is shown unfiltered; inheriting the project from the engine is removed. | D-047 and D-052 |
| — | Previously delivered screen, colour and real-terminal requirements stay in force. | D-041 |
| — | Real-terminal end-to-end verification is mandatory and does not accept stand-in or simulated input as evidence. | D-071, from D-019, D-020 and D-051 |

## Functional Requirements

- **FR-1**: Opening the task list through the client's existing task-list entry point shows a structured list of the tasks of the current release; each task appears as a compact entry carrying its task name and its status, and no entry contains requirements document content or a raw complete task record.
- **FR-2**: Every task status is displayed with a colour that consistently identifies that status and is visually distinguishable from the colours of other statuses; the status wording is also visible so meaning never depends on colour alone.
- **FR-3**: The task currently being worked on is clearly marked in the list with a visible indicator that is not solely a colour difference; no active marker appears when no task is active.
- **FR-4**: When the task list is longer than the available screen area, every task remains reachable by moving through the list, the list scrolls so the current entry stays visible, and entries keep their compact single-entry form.
- **FR-5**: Detailed task information is never expanded inside the list; it is shown only after the owner selects a specific task, and only one task detail is open at a time.
- **FR-6**: The detail view presents the selected task's name, status and requirements document in clearly labelled, separate sections; the document is displayed as readable formatted text wrapped to the available width, and when no requirements document is available the view states that explicitly.
- **FR-7**: When the selected task's requirements document is longer than the available screen, the owner can scroll to read the whole document; closing the detail returns to the structured list, and opening the list again does not bring back the previous detail.
- **FR-8**: The list contains only tasks of the current release; when a project is set for the session only tasks of that project are shown, and when no project is set the client adds no project restriction of its own; when there is no current release or no matching task, the view states that explicitly instead of showing unrelated releases or tasks.

## User Stories

- As the owner, I want the tasks of the current release shown as a compact colour-coded list so that I can understand the release state at a glance.
- As the owner, I want to see one task's detail only when I select it so that the screen is not flooded with full requirements documents.
- As the owner, I want long task lists and long requirements documents to remain navigable so that I can reach any task and read its document completely.

## Acceptance Criteria

- **AC-1**: Opening the task list for a release with several tasks shows one compact entry per task containing the task name and status; no entry contains a requirements document, and the output is no longer a full-record dump.
- **AC-2**: Tasks in different statuses appear in different, consistent colours, every entry also carries its status wording, and the active task carries a visible marker distinct from its status colour; no active marker appears when no task is active.
- **AC-3**: For a task list longer than the available screen, moving through the list reaches every task and the list scrolls while keeping the current entry visible, with entries still shown as compact single entries.
- **AC-4**: The list opens with no task detail expanded; selecting one task shows exactly one detail view containing its name, status and full requirements document in labelled sections with readable formatting and wrapping, or an explicit statement that no document is available.
- **AC-5**: In a detail view whose requirements document exceeds the screen, scrolling reaches the end of the document, and closing the detail returns to the structured list without an expanded detail when the list is opened again.
- **AC-6**: When the active project has no current release or the current release has no tasks, the client shows an explicit empty state and does not list unrelated releases or projects; when no project is set, the client imposes no unrequested project restriction.
- **AC-7**: In a real interactive terminal session on the full product stack, the current release's task list is observed as a compact colour-coded list with the active task marked, and selecting a task opens its detail view; a return to printing full requirements documents for every task is treated as a regression.

## Work Packages

### 1. Structured list with status colours and active marker
- Opening the task list through the client's existing task-list entry point shows a structured list of the tasks of the current release; each task appears as a compact entry carrying its task name and its status, and no entry contains requirements document content or a raw complete task record.
- Every task status is displayed with a colour that consistently identifies that status and is visually distinguishable from the colours of other statuses; the status wording is also visible so meaning never depends on colour alone.
- The task currently being worked on is clearly marked in the list with a visible indicator that is not solely a colour difference; no active marker appears when no task is active.
- Opening the task list for a release with several tasks shows one compact entry per task containing the task name and status; no entry contains a requirements document, and the output is no longer a full-record dump.
- Tasks in different statuses appear in different, consistent colours, every entry also carries its status wording, and the active task carries a visible marker distinct from its status colour; no active marker appears when no task is active.

### 2. Navigating a long task list
- When the task list is longer than the available screen area, every task remains reachable by moving through the list, the list scrolls so the current entry stays visible, and entries keep their compact single-entry form.
- For a task list longer than the available screen, moving through the list reaches every task and the list scrolls while keeping the current entry visible, with entries still shown as compact single entries.

### 3. On-demand structured task detail
- Detailed task information is never expanded inside the list; it is shown only after the owner selects a specific task, and only one task detail is open at a time.
- The detail view presents the selected task's name, status and requirements document in clearly labelled, separate sections; the document is displayed as readable formatted text wrapped to the available width, and when no requirements document is available the view states that explicitly.
- When the selected task's requirements document is longer than the available screen, the owner can scroll to read the whole document; closing the detail returns to the structured list, and opening the list again does not bring back the previous detail.
- The list opens with no task detail expanded; selecting one task shows exactly one detail view containing its name, status and full requirements document in labelled sections with readable formatting and wrapping, or an explicit statement that no document is available.
- In a detail view whose requirements document exceeds the screen, scrolling reaches the end of the document, and closing the detail returns to the structured list without an expanded detail when the list is opened again.

### 4. Release scope and empty state
- The list contains only tasks of the current release; when a project is set for the session only tasks of that project are shown, and when no project is set the client adds no project restriction of its own; when there is no current release or no matching task, the view states that explicitly instead of showing unrelated releases or tasks.
- When the active project has no current release or the current release has no tasks, the client shows an explicit empty state and does not list unrelated releases or projects; when no project is set, the client imposes no unrequested project restriction.

### 5. Real interactive terminal verification of the task list and detail
- In a real interactive terminal session on the full product stack, the current release's task list is observed as a compact colour-coded list with the active task marked, and selecting a task opens its detail view; a return to printing full requirements documents for every task is treated as a regression.

## End-to-end Scope

—

## Scope Boundaries

- A structured task-list view for the tasks of the current release in Forgel Code.
- Status colour coding with readable status labels and a separate visible marker for the active task.
- Navigation through long task lists and scrolling within long task details.
- On-demand detail view for a selected task showing its name, status and requirements document in a labelled, formatted layout.
- Closing the detail view and returning to the structured list.
- Explicit empty state and correct project and release scope for the task list.
- Real interactive terminal verification of the task-list and detail behaviour.
- Redesigning or changing the live progress stream, the in-flight action indicator, window resize redraw, startup history limit, agent questions, project modes, slash-command entry or paste behaviour delivered by other parts of this release.
- Changing engine-side task data, release planning, task ordering or task status semantics.
- Adding search, sorting, filtering controls or pagination beyond a navigable structured list.
- Editing a task's requirements or changing a task's status from this view.
- Replacing the client's existing logo, version block, screen regions or work-state section.

## Risks

- Very long requirements documents or narrow terminal windows can break wrapping and scrolling in the detail view if the layout is not robust.
- Colour treatment alone may be unreadable on terminals with limited palettes or accessibility needs; visible status wording and a non-colour active marker mitigate this.
- A long task list may fill the screen and lose the active or selected task if scrolling is not tied to the visible region.
- Expectations built around the older full-detail output may conflict with the structured view until they are updated to the new behaviour without weakening unrelated expectations.
- The structured list must remain clearly distinct from the existing work-state section and must not be confused with the startup history.

## Open Questions

- None.

## Assumptions

- The engine's existing task-list data already provides each task's name, status, requirements document and current-release membership; no engine change is required for this task.
- This work replaces the existing task-list output in the client rather than adding a second command or a duplicate task-list screen.
- The exact colour palette and layout styling are left to the client as long as statuses are visibly distinguishable, readable and consistent.
- The real-terminal task-detail scenario of the project's declared end-to-end verification is the end-to-end surface for this task; later verification work in this release may extend it.
- Requirements documents are displayed using the client's existing readable text presentation conventions.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — Initial task specification.
- 1.1.0 — Grouped requirements and acceptance into work packages and removed technical detail from the specification text.
- 1.2.0 — Titled each work package so the packages validate.
- 1.3.0 — Restated the language constraint as on-screen text wording with no process wording.
