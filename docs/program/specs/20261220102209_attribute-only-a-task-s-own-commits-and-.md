# Task Spec: Attribute only a task's own commits and review its final net change

## Document Information

| Field | Value |
|-------|-------|
| Feature | Attribute only a task's own commits and review its final net change |
| Project | — |
| Task | `20261220102209_attribute-only-a-task-s-own-commits-and-` |
| Plan | `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-20T10:22:09+00:00 |
| Source | Plan `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A task's review is supposed to judge the final state of that task's own work. When one of a task's attempts produces nothing new to record, the repository's current state is recorded as that task's own change. That recorded state can be a change the runtime made only for its own process, so process-only files enter the task's attributed change, and the change presented to the reviewer becomes an early slice of the task's history instead of the task's final state. An addition that the task itself later undid is then still presented as shipped, and the task fails review although the repository's final state meets its requirements.

**Outcome:** A step that produces nothing new records no change as the task's own; a task's attributed change contains only the files its own work changed and never files that only the runtime's own process touched; the change presented for review is always the final state of the task's own work, so a change the task itself later undid reads as undone or as no change of its own, and nothing about the size of the presented change hides the step in which the task undid it; and a task whose own final state satisfies its requirements and whose checks pass is accepted at review.

## Product Intent

Review judges the final state of one task's own work. The runtime's own process records never contaminate what the reviewer sees, and a correct task is accepted even when its attempts included work that was later undone.

## User Experience

The owner sees tasks whose final state meets their requirements accepted at review even when intermediate attempts added work that was later undone, or when the runtime recorded process-only changes between attempts. The reviewer is shown what the task actually shipped rather than process artifacts or superseded additions.

## Roadmap

—

## Goals

- No change is attributed to a task unless the task's own work produced it.
- The task's attributed change lists only files its own work changed.
- The change presented for review is the final state of the task's own work, with an undoing step always visible.
- A task whose own final state satisfies its requirements and whose checks pass is accepted at review.

## Non-Goals

- Changing how the runtime produces its own process records.
- Changing the requirement-writing, planning, quality-check or release-audit stages.
- Changing the rule that a task's changes are produced by its own work.
- Removing or weakening the reviewer's independence or its ability to reject a task.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-120: Review is the last stage — a task whose independent review passes is done; there is no separate acceptance state, owner sign-off or acceptance gate for the reviewed task. | FORGEL.md decision list (owner decisions D-120..D-127), referenced as binding by the owner |
| — | D-116: Before publication the finalizer decides every changed file, product and control record alike, choosing to keep it, undo it or leave it out of the product; the runtime records only the control artifacts it just wrote itself, and a blanket recording of the whole control area is forbidden. | FORGEL.md decision list, referenced as binding by the owner |
| — | D-122: e2e rules are binding on plans, specifications, acceptance criteria, implementation, QA, review and release audit — every scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups. | docs/program/decisions.md |

## Functional Requirements

- **FR-1**: When a step of a task's work produces no new repository content, that step attributes no change to the task; a change that happens to be the repository's latest state at that moment and was not produced by the task's own work is never attributed to the task.
- **FR-2**: A change that only the runtime's own process produced is never attributed to a task's own work, wherever it sits relative to the task's own changes.
- **FR-3**: A task's attributed change, its changed-file list and the change presented for review contain only files that the task's own work changed; a file touched only by the runtime's process or by another task's work never enters the task's attributed change.
- **FR-4**: The change presented for review is the final state of the task's own work, measured against the repository state before the task's own work began and composed only of the task's own work: an addition the same task later undid reads as undone or as no change of the task's own.
- **FR-5**: The step in which a task undoes its own earlier change stays visible in the review evidence regardless of how large or small the resulting change is; a short or collapsed presented change never hides it.
- **FR-6**: When another task's work touched the same files as the task's own work, the change presented for review still shows only the task's own changes and never attributes the other work to the task, while the ordered sequence of the task's own changes, including the step that undid an earlier one, remains visible.
- **FR-7**: A task whose own final state satisfies its requirements and whose checks pass is accepted at review even when its earlier work introduced something that the task later undid.

## User Stories

- As the owner, I want a task's review to judge the final state of the task's own work, so that a task that undid its own earlier addition and satisfies its requirements is accepted.
- As the reviewer, I want the change presented for review to exclude process-only files and other tasks' work, so that I judge only what the task did.
- As the owner, I want the step in which a task undoes its own earlier change to stay visible in the review evidence, so that no size limit hides what the task shipped.

## Acceptance Criteria

- **AC-1**: For an attempt that produces nothing new, the task's attributed change is unchanged and contains no change the task did not produce itself — judged by the repository's own checks.
- **AC-2**: For a process-only change positioned between the task's own changes, the task's changed-file list contains no file touched only by that change — judged by the repository's own checks.
- **AC-3**: For a task whose recorded attribution includes a change the task did not produce, the attributed change and its file list exclude every file only that change touched — judged by the repository's own checks.
- **AC-4**: For a task that adds work and later undoes it within its own work, the change presented for review reports no remaining change of the task's own for that work, and the review evidence still shows the ordered sequence of the task's own changes including the undoing one — judged by the repository's own checks.
- **AC-5**: For a task whose files were also modified by another task's work, the change presented for review contains only the task's own changes and none of the other work, and the ordered sequence of the task's own changes with the undoing one stays visible — judged by the repository's own checks.
- **AC-6**: For a task whose intermediate addition was undone and whose final state meets its requirements and whose checks pass, the review passes — judged by the repository's own checks.
- **AC-7**: For a task whose own change is small after undoing an addition as well as one whose change is large, the review evidence always carries the ordered sequence of the task's own changes with the undoing one present — judged by review of the review evidence and the repository's own checks.

## Work Packages

### 1. Attribution of a task's own change
- When a step of a task's work produces no new repository content, that step attributes no change to the task; a change that happens to be the repository's latest state at that moment and was not produced by the task's own work is never attributed to the task.
- A change that only the runtime's own process produced is never attributed to a task's own work, wherever it sits relative to the task's own changes.
- A task's attributed change, its changed-file list and the change presented for review contain only files that the task's own work changed; a file touched only by the runtime's process or by another task's work never enters the task's attributed change.
- For an attempt that produces nothing new, the task's attributed change is unchanged and contains no change the task did not produce itself — judged by the repository's own checks.
- For a process-only change positioned between the task's own changes, the task's changed-file list contains no file touched only by that change — judged by the repository's own checks.
- For a task whose recorded attribution includes a change the task did not produce, the attributed change and its file list exclude every file only that change touched — judged by the repository's own checks.

### 2. Review of the final state of the task's own work
- The change presented for review is the final state of the task's own work, measured against the repository state before the task's own work began and composed only of the task's own work: an addition the same task later undid reads as undone or as no change of the task's own.
- The step in which a task undoes its own earlier change stays visible in the review evidence regardless of how large or small the resulting change is; a short or collapsed presented change never hides it.
- When another task's work touched the same files as the task's own work, the change presented for review still shows only the task's own changes and never attributes the other work to the task, while the ordered sequence of the task's own changes, including the step that undid an earlier one, remains visible.
- A task whose own final state satisfies its requirements and whose checks pass is accepted at review even when its earlier work introduced something that the task later undid.
- For a task that adds work and later undoes it within its own work, the change presented for review reports no remaining change of the task's own for that work, and the review evidence still shows the ordered sequence of the task's own changes including the undoing one — judged by the repository's own checks.
- For a task whose files were also modified by another task's work, the change presented for review contains only the task's own changes and none of the other work, and the ordered sequence of the task's own changes with the undoing one stays visible — judged by the repository's own checks.
- For a task whose intermediate addition was undone and whose final state meets its requirements and whose checks pass, the review passes — judged by the repository's own checks.
- For a task whose own change is small after undoing an addition as well as one whose change is large, the review evidence always carries the ordered sequence of the task's own changes with the undoing one present — judged by review of the review evidence and the repository's own checks.

## End-to-end Scope

—

## Scope Boundaries

- Which changes are attributed to a task: only changes the task's own work produced; a step that produces nothing new attributes no change.
- The task's attributed file set and attributed change, limited to files the task's own work changed.
- The change presented for review as the final state of the task's own work, with the ordered sequence of the task's own changes kept as evidence.
- The review outcome for a task whose intermediate work was undone by the same task before completion.
- Changing how the runtime produces its own process records.
- Changing the requirement-writing, planning, quality-check or release-audit stages.
- Changing the rule that a task's changes are produced by its own work.
- Removing or weakening the reviewer's independence or its ability to reject a task.

## Risks

- The repository's latest state may be recorded as a task's own change in more than one place, so a fix in one place may leave another path still attributing a change the task did not produce.
- When a task's own changes span another task's work on the same files, treating the span as a whole would attribute foreign changes; showing each of the task's own changes separately must stay.
- Evidence size limits in the review path could still cut off a long sequence of a task's own changes and hide the undoing step unless the final own change and the undoing step are guaranteed to be present.
- Removing process-only files from the attribution too aggressively could drop files the task itself changed in the same runtime-produced change.

## Open Questions

- None.

## Assumptions

- The defect lies in how a task's attributed change is assembled and how the review evidence is derived from it; the runtime's own process records stay as they are.
- A task's own changes are those produced by its own working steps; the repository's latest state when a step produces nothing new is not one of them.
- When the span of a task's own changes contains other work on the same files, the review evidence shows the task's own changes one after another instead of the span as a whole, so nothing foreign is attributed to the task.
- A runtime-produced change may also carry files the task itself changed; only its own process-only files may be excluded, so a task's own files are never dropped.
- The task is proven by the repository's own checks only, since it changes neither the user-facing surfaces nor any declared end-to-end scenario.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification of how a task's change is attributed and reviewed as its final own state
- 1.1.0 — split into two cohesive work packages, removed implementation detail from requirements and acceptance
- 1.2.0 — explicit work package grouping with integer indices
- 1.3.0 — named the work packages with titles and removed remaining implementation wording
