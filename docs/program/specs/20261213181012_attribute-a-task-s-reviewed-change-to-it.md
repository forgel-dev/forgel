# Task Spec: Attribute a task's reviewed change to its own commits only

## Document Information

| Field | Value |
|-------|-------|
| Feature | Attribute a task's reviewed change to its own commits only |
| Project | — |
| Task | `20261213181012_attribute-a-task-s-reviewed-change-to-it` |
| Plan | `20261213103833_size-a-large-product-request-by-volume-i` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T18:10:12+00:00 |
| Source | Plan `20261213103833_size-a-large-product-request-by-volume-i` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A task's reviewed change is not reliably its own. When other tasks' work is recorded between a task's own changes, what review sees can include work the task never made, so a task that stayed inside its requirements is judged against someone else's work and reported with files it never touched. The change handed to review also names the task's files but does not carry what the task actually changed, so an unrelated change inside the task's own work has nothing to be judged against.

**Outcome:** The change a task is reviewed for consists only of the changes its own work made: what those changes did to files and the file list itself cover nothing else. Work recorded in between by other tasks never appears in that change, in the reported file list or in the task's report, and never causes the task to fail review. A task whose own changes stay within its requirements passes review despite interleaved unrelated work, while a genuinely unrelated change inside the task's own work is still detected, still fails review, and is named. Reviewing the same task again yields the same reviewed change.

## Product Intent

The owner wants the record of what a task did to be exactly what that task did. Review, the reported file list and the task report must describe the task's own work, so an independent review can accept work that follows its requirements even when unrelated work landed between the task's own changes, and can still catch an unrelated change that the task itself introduced.

## User Experience

The owner reads a task's review outcome and report and sees only the files that task changed, even though other tasks' work landed between the task's own changes. A task that stayed inside its requirements is not sent back because of someone else's change, and when a task itself slipped in a change nobody asked for, that change is named and the task is returned for rework.

## Roadmap

—

## Goals

- Make the change a task is reviewed for consist only of that task's own changes, both in what it did to files and in the file list.
- Ensure interleaved work of other tasks never enters a task's reviewed change, reported file list or report, and never fails the task.
- Keep detection of an unrelated change inside a task's own work, with the offending file named.
- Give a truthful, empty result for a task with no work of its own.
- Give the same reviewed change every time the same task is reviewed.

## Non-Goals

- Changing how the system selects, records or publishes the work of a task
- Changing the review's product judgment beyond deciding which change belongs to the task
- Adding an acceptance gate, owner sign-off or a new task state after review
- Changing release version or tag policy
- Changing the terminal client or any of its screens, modes or commands
- Changing roadmaps, request sizing, planning or real-time chat behaviour
- Removing or weakening any existing check

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A task commit contains only the change set selected for that task; unrelated changes are never staged, committed or attributed to a task. | FORGEL.md / AGENTS.md native rules (D-097) |
| — | A specification states behaviour, never an implementation file list; the developer and the reviewer judge the change as a whole. | FORGEL.md / AGENTS.md native rules (D-104) |
| — | Every uncommitted product file is decided at completion: commit, revert, ignore or escalate; nothing is silently left or silently committed. | FORGEL.md / AGENTS.md native rules (D-105) |
| — | Review is the last stage: a task whose independent review passes is done, and there is no separate acceptance state, sign-off or gate. | FORGEL.md / AGENTS.md native rules (D-120) |
| — | Unit tests belong to each repository's own gate; the environment contract declares build, setup and end-to-end gates only. | FORGEL.md / AGENTS.md native rules (D-125) |
| — | End-to-end verification is the real user experience on the full product stack, and a skipped end-to-end check is never a pass. | FORGEL.md / AGENTS.md end-to-end verification rules (D-112) |

## Functional Requirements

- **FR-1**: The change a task is reviewed for is composed only of the changes that the task's own work made; work recorded in between by other tasks is never part of it.
- **FR-2**: The reviewed change carries what the task's own work did to the files it touched, enough for a reviewer to read the change itself and not only the names of files.
- **FR-3**: The file list a task is reviewed and reported for contains only files of the task's own changes.
- **FR-4**: A task whose own changes stay within its requirements passes review even when unrelated work by other tasks was recorded between its own changes.
- **FR-5**: A change inside a task's own work that is unrelated to the task's requirements is still detected and still causes review to fail.
- **FR-6**: A failed review identifies the file that carries a change unrelated to the task's requirements.
- **FR-7**: The report of a task describes its reviewed change as its own work and lists only the files of that work.
- **FR-8**: A task with no work of its own is reviewed for an empty change, and its report states that the task has no change of its own instead of showing other tasks' work.
- **FR-9**: Reviewing the same task again produces the same reviewed change, also after further work by other tasks was recorded in between.

## User Stories

- As the owner, I want a task's review to see only that task's own changes so that work I already accepted is never sent back because of another task's change.
- As the owner, I want the task report to list only the files that task changed so that I can trust what the report says about the work.
- As the owner, I want an unrelated change made by the task itself to be caught and named so that a task cannot slip in work nobody asked for.
- As a reviewer, I want to read what a task actually changed so that I can judge the change itself and not just the files it touched.
- As the owner, I want a task with no work of its own to be shown as having no change so that the report never pretends other tasks' work is its own.

## Acceptance Criteria

- **AC-1**: Given a task whose own changes have another task's work recorded between them, the change the first task is reviewed for contains only the first task's changes and none of the other task's.
- **AC-2**: Given that situation, the reviewed change still shows what the task did to the files it touched, so a reviewer can read the change itself.
- **AC-3**: Given that situation, every file reported for the task belongs to its own changes, and no file of the interleaved work appears in its file list or in its report.
- **AC-4**: A task whose own changes match its requirements passes review although unrelated work of another task was recorded between its own changes.
- **AC-5**: A task whose own work contains a change unrelated to its requirements fails review, and the outcome identifies that unrelated change rather than blaming other work.
- **AC-6**: The report of a failed review names the file that carries the unrelated change.
- **AC-7**: The report of a task presents its reviewed change as its own work and lists only the files of that work.
- **AC-8**: A task with no work of its own is reviewed for an empty change and its report says so, rather than showing other tasks' work.
- **AC-9**: Reviewing the same task twice yields the same reviewed change, including after more work by other tasks was recorded in between.

## Work Packages

### 1. Which change belongs to a task
- The change a task is reviewed for is composed only of the changes that the task's own work made; work recorded in between by other tasks is never part of it.
- The file list a task is reviewed and reported for contains only files of the task's own changes.
- Given a task whose own changes have another task's work recorded between them, the change the first task is reviewed for contains only the first task's changes and none of the other task's.
- Given that situation, every file reported for the task belongs to its own changes, and no file of the interleaved work appears in its file list or in its report.

### 2. What the task's own change did
- The reviewed change carries what the task's own work did to the files it touched, enough for a reviewer to read the change itself and not only the names of files.
- Given that situation, the reviewed change still shows what the task did to the files it touched, so a reviewer can read the change itself.

### 3. Verdicts on the task's own work
- A task whose own changes stay within its requirements passes review even when unrelated work by other tasks was recorded between its own changes.
- A change inside a task's own work that is unrelated to the task's requirements is still detected and still causes review to fail.
- A failed review identifies the file that carries a change unrelated to the task's requirements.
- A task whose own changes match its requirements passes review although unrelated work of another task was recorded between its own changes.
- A task whose own work contains a change unrelated to its requirements fails review, and the outcome identifies that unrelated change rather than blaming other work.
- The report of a failed review names the file that carries the unrelated change.

### 4. What the task report says
- The report of a task describes its reviewed change as its own work and lists only the files of that work.
- A task with no work of its own is reviewed for an empty change, and its report states that the task has no change of its own instead of showing other tasks' work.
- The report of a task presents its reviewed change as its own work and lists only the files of that work.
- A task with no work of its own is reviewed for an empty change and its report says so, rather than showing other tasks' work.

### 5. Same task, same reviewed change
- Reviewing the same task again produces the same reviewed change, also after further work by other tasks was recorded in between.
- Reviewing the same task twice yields the same reviewed change, including after more work by other tasks was recorded in between.

## End-to-end Scope

—

## Scope Boundaries

- Building the change a task is reviewed for from the task's own work only, including what those changes did to the files
- Deriving the file list a task is reviewed and reported for from the task's own changes only
- Keeping other tasks' interleaved work out of the reviewed change, the reported file list and the report
- Passing review for a task whose own changes match its requirements despite interleaved unrelated work
- Detecting and failing review for an unrelated change inside the task's own work, naming the file that carries it
- Reviewing a task with no work of its own for an empty change, and saying so
- Producing the same reviewed change on a repeated review of the same task
- Changing how the system selects, records or publishes the work of a task
- Changing the review's product judgment beyond deciding which change belongs to the task
- Adding an acceptance gate, owner sign-off or a new task state after review
- Changing release version or tag policy
- Changing the terminal client or any of its screens, modes or commands
- Changing roadmaps, request sizing, planning or real-time chat behaviour
- Removing or weakening any existing check

## Risks

- Judging a change as unrelated can drift into subjective rejection; it must stay anchored to the task's recorded requirements.
- The rule that an unselected file goes to the task whose recorded change it belongs to can interact with this change, because a file owned by another task must never be pulled into this task's reviewed change.
- If a task's own work cannot be distinguished, its reviewed change could come out empty or wrong; that must be reported truthfully instead of falling back to the whole body of work.
- The wider pipeline this change belongs to is verified elsewhere, so a regression may surface only later rather than in this task's own checks.
- A stored or previously computed change could make a repeated review disagree with the first one, which would break the stability the owner expects.
- Removing other tasks' work from a reviewed change must not hide a genuinely missing file that the task's own work needed, otherwise review could pass an incomplete change.

## Open Questions

- None.

## Assumptions

- The task's own work is recognisable from the project's record of work because each task's work is recorded as its own attributed unit; the specification does not prescribe how that recognition is performed.
- The content of a reviewed change means the changed state of the files the task touched, as a reviewer reads it; no particular presentation format is required.
- Each task already has a report; the existing report is corrected to describe the task's own work rather than gaining a new surface for the owner.
- Work recorded inside a task's own attributed unit counts as that task's own work, even if a reader believes it belongs elsewhere; such work is caught by the requirement that an unrelated change in the task's own work still fails review.
- Judging a change as unrelated compares the task's own changes against the requirements recorded for that task.
- A task with no work of its own is a legitimate case shown as empty, not an error and not the whole body of work.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification: attribute a task's reviewed change, file list and report to its own work only, keep interleaved work invisible and harmless, and still fail an unrelated change inside the task's own work.
- 1.1.0 — grouped requirements and acceptance into five work packages of at most four acceptance criteria.
- 1.2.0 — gave every work package an explicit title and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
