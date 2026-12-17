# Task Spec: Keep live work activity in the order it happened

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep live work activity in the order it happened |
| Project | — |
| Task | `20261217215138_keep-live-work-activity-in-the-order-it-` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T21:51:58+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the client's live view of running work, status entries of different kinds — task changes, tool activity and release-stage changes — do not reliably appear in the order they actually occurred, and later updates can move or reorder entries that were already shown, so the owner cannot follow the work as it happened and the newest state may appear before older ones.

**Outcome:** Every status entry shown in the client's live work view appears in the order in which it actually occurred, stays in that order as later entries arrive, and the newest state is always presented after the older ones, while the resting status may still summarise the current state and the client's live-activity unit tests pass green.

## Product Intent

The owner watches a release move forward in the client in real time without asking: the real actions of the models and the runtime, the task status changes and the release stage transitions arrive continuously (D-066, D-039), and the live view must read as a truthful chronological account of that work rather than a collection that reshuffles itself.

## User Experience

While work runs, the owner sees task changes, tool activity and release-stage changes appear in the order they happened; each new entry is added after the ones already seen and nothing that was already shown jumps to another position. When the work settles, the view may summarise the current state (current task, last completed, next in queue, current release stage) without the history of that summary appearing out of order.

## Roadmap

—

## Goals

- The live work view of the client shows its entries in the order they actually occurred.
- Once an entry is shown it keeps its position as later entries arrive, so the newest state is always after the older ones.
- Entries of different kinds that arrive for the same answer are interleaved in occurrence order, not grouped by kind.
- The resting status can still summarise the current state without disturbing the shown order.
- The client's live-activity unit tests remain green and unweakened.

## Non-Goals

- Changing which entries the engine emits, their content, their wording or the moment they are emitted
- Changing the compact project-scoped work state section at start (current task, last completed with count, next in queue with count)
- Adding a new kind of live entry or a new state source
- Changing the live indicator that a request is being processed
- Changing the interactive project scope modes or the task list view
- Touching the engine repository or its message stream contract
- Adding any limit, buffer bound or drop rule that discards live entries

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-066: The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | Owner message, item 1 of 'Новые замечания в работу' |
| — | D-039: The client must show current progress on the task or release in real time. | Owner message, item 3 of the second remarks batch |
| — | D-070: The client must show a persistent, live-updating indicator of the current action while a request is processed. | Owner message, item 5 |
| — | D-032: Startup must not print the entire history of completed tasks; a dedicated section of at most two rows shows the current task, the last completed with a count and the next task in the queue with a count. | Owner message 'Замечания по Forgel Code', item 1 |
| — | D-002: The client is a thin UI over the engine's parameterized commands and does not call the model, read project files or run checks itself. | User, 2026-11-16 18:31 |
| — | D-019: Verification must be a full end-to-end run in a real terminal covering the main usage scenarios. | Owner message, 2026-12-02 |
| — | D-023: Tests that read documentation text are forbidden; correctness of documentation is judged by reading it. | Owner message on the README test |

## Functional Requirements

- **FR-1**: R1: Every status entry shown in the client's live work view — a task change, a tool activity and a release-stage change alike — is presented in the order in which it actually occurred, and the newest state is always presented after the older ones.
- **FR-2**: R2: Entries that have already been shown keep their relative position as later entries arrive: a later update never inserts an entry before an earlier one and never reshuffles entries that are already displayed.
- **FR-3**: R3: When a task change, a tool activity and a release-stage change all arrive for the same answer, the live view lists all three in the order they happened, with the release-stage change appearing after the entries that preceded it.
- **FR-4**: R4: When the work settles, the resting status may still summarise the current state without disturbing the order in which the entries that led to it were shown.
- **FR-5**: R5: The live work view keeps its existing behaviour apart from the ordering: entries still appear on their own while work runs without the owner asking, the same kinds of entry carry the same content as before, and the client's existing unit tests covering live activity keep passing with none removed or weakened.

## User Stories

- As the owner watching a release, I want task changes, tool activity and release-stage changes to appear in the order they happened, so that I can follow the work as it progresses.
- As the owner watching a release, I want entries that were already shown to stay where they are as new ones arrive, so that the newest state is always below the older ones and the view never appears to jump back.
- As the owner reading the settled view, I want the resting status to still tell me the current state, so that the summary stays useful without hiding the order of steps that produced it.

## Acceptance Criteria

- **AC-1**: A1: When a task change, a tool activity and a release-stage change all arrive for the same answer, the live view lists them in the order they happened, with the release-stage change after the entries that preceded it.
- **AC-2**: A2: Subsequent updates do not reorder entries that were already shown; entries already displayed keep their relative position as new ones are added after them.
- **AC-3**: A3: The final resting status may still summarise the current state, and the entries that led to it remain in the order they were shown.
- **AC-4**: A4: The client unit suite covering live activity runs green, with no live-activity test removed, skipped or weakened.

## Work Packages

### 1. All requirements
- R1: Every status entry shown in the client's live work view — a task change, a tool activity and a release-stage change alike — is presented in the order in which it actually occurred, and the newest state is always presented after the older ones.
- R2: Entries that have already been shown keep their relative position as later entries arrive: a later update never inserts an entry before an earlier one and never reshuffles entries that are already displayed.
- R3: When a task change, a tool activity and a release-stage change all arrive for the same answer, the live view lists all three in the order they happened, with the release-stage change appearing after the entries that preceded it.
- R4: When the work settles, the resting status may still summarise the current state without disturbing the order in which the entries that led to it were shown.
- R5: The live work view keeps its existing behaviour apart from the ordering: entries still appear on their own while work runs without the owner asking, the same kinds of entry carry the same content as before, and the client's existing unit tests covering live activity keep passing with none removed or weakened.
- A1: When a task change, a tool activity and a release-stage change all arrive for the same answer, the live view lists them in the order they happened, with the release-stage change after the entries that preceded it.
- A2: Subsequent updates do not reorder entries that were already shown; entries already displayed keep their relative position as new ones are added after them.
- A3: The final resting status may still summarise the current state, and the entries that led to it remain in the order they were shown.
- A4: The client unit suite covering live activity runs green, with no live-activity test removed, skipped or weakened.

## End-to-end Scope

—

## Scope Boundaries

- Ordering of the live work view entries in the client: the order in which they are displayed and the stability of that order as more entries arrive
- All three kinds of live entry: task changes, tool activity and release-stage changes
- The transition from the live entries to the resting summary of the current state when work settles
- The client's unit tests covering live activity
- Changing which entries the engine emits, their content, their wording or the moment they are emitted
- Changing the compact project-scoped work state section at start (current task, last completed with count, next in queue with count)
- Adding a new kind of live entry or a new state source
- Changing the live indicator that a request is being processed
- Changing the interactive project scope modes or the task list view
- Touching the engine repository or its message stream contract
- Adding any limit, buffer bound or drop rule that discards live entries

## Risks

- If an entry's occurrence time is not carried with it and the engine can deliver a later-occurring entry before an earlier-occurring one, the client alone cannot recover the true order; the specification then relies on arrival order, which must be recorded as a gap rather than papered over.
- A summary refresh that rebuilds the live section could reorder or replace already-shown entries; the implementation must distinguish appending a new entry from restating the current status.
- Grouping entries by kind (all task changes, then all tool activity, then all release-stage changes) would satisfy the appearance of a list but break the occurrence order and must be rejected.
- Adding a de-duplication or buffer bound while fixing ordering would silently drop live entries and contradict the rule that no limit or counter interrupts the flow.
- A fix that only orders the unit-test fixtures but not the displayed live view would pass A4 while leaving the real terminal experience unchanged; the named terminal scenario exercises the real client.

## Open Questions

- None.

## Assumptions

- Each live entry carries the information needed to place it at the point in time it occurred, or, where it does not, arrival at the client follows the occurrence order; therefore ordering can be established from what the client already receives without new engine data.
- The client already renders live entries as they arrive; the defect is that entries of different kinds and later snapshots are inserted or reordered rather than appended in occurrence order.
- The resting summary of the current state is a separate, later status of the view and may summarise the current state without being treated as a live entry.
- Entries of different kinds that arrive together belong to the same answer and keep the order in which they occurred relative to one another.

## Related Documents

- docs/engine-contract.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification of live work activity ordering in the client
