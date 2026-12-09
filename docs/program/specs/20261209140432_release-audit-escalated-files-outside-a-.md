# Task Spec: Release audit: Escalated files outside a task's change set are routed to the task whose recorde

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: Escalated files outside a task's change set are routed to the task whose recorde |
| Project | — |
| Task | `20261209140432_release-audit-escalated-files-outside-a-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-09T14:09:59+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release audit found a gap in how the engine handles the files a task leaves outside its own change set and how it treats a task that stops. Leftover files could stay with the closing task, a hold recorded against the owning task could keep it parked, and a single stopped task could hold the rest of its milestone. The audit requires the missing behaviour to be present in the product, not merely described.

**Outcome:** Every file a task leaves outside its change set is decided immediately by the engine: it is given to the unfinished task whose recorded work owns it, and that task takes it and resumes from implementation, or, when no task owns it, it becomes a task of its own. No recorded hold and no plan note can park that work, and a task that stops no longer holds the remaining tasks of its milestone, which continue to be taken and finished.

## Product Intent

Forgel runs autonomously and must not dead-end on leftover files or on one stopped task. Ownership of a leftover file is a decision the engine makes itself from recorded evidence, so work moves on instead of being passed from task to task or waiting for a human to clear a hold.

## User Experience

The owner sees a milestone keep moving after one of its tasks stops: the remaining tasks are still picked up and finished. Files a task left outside its change set are taken by the task that owns them, or become a task of their own, so the owner never has to clear a hold, write a plan note or re-queue anything to release that work.

## Roadmap

—

## Goals

- Leftover files are decided by the engine instead of being parked with the closing task
- The owning task takes its files and completes them through its own completion
- A file nobody owns becomes a task of its own instead of a dead end
- No recorded hold and no plan note can park routed work
- One stopped task no longer holds the rest of its milestone

## Non-Goals

- Changing the engine's own project selection rules
- Changing how staging and production approvals are recorded
- Changing how a task's own change set is selected at completion
- Re-deciding files of a task that is already finished and closed
- Changing the separate client application or its screen

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A task's change contains only the change set selected for that task; unrelated changes are never staged, committed or attributed to a task. | D-097, project rules FORGEL.md and AGENTS.md |
| — | Every uncommitted product file is decided at completion: commit, revert, ignore, or escalate; nothing is silently left or silently committed. | D-105, project rules FORGEL.md and AGENTS.md |
| — | An unreleased release is always driven to completion: a failed task is taken again automatically once no pending, running or review task remains, and a paused or held task never holds that pickup. | D-113, project rules AGENTS.md |
| — | Documentation is text and is verified by review; never add, require or accept a test, guard or automated check that reads a documentation file. | D-106 and D-023, project rules and the owner's statement |

## Functional Requirements

- **FR-1**: An owner is identified from recorded evidence only: an unfinished task owns a leftover path when that task's recorded change set, or the work it carried over, names that path or a directory containing it.
- **FR-2**: A finished or cancelled task never becomes the owner of a leftover path.
- **FR-3**: A leftover path is never given to a task of a different repository of the same project.
- **FR-4**: When several unfinished tasks could own a path, an exact match of the recorded path wins over a directory that merely contains it, and among equally strong candidates the most recently created task wins.
- **FR-5**: The owner records the routed path as work it carries over together with the task that path came from, so the origin of every routed path stays visible.
- **FR-6**: The owner resumes from implementation so that the leftover file goes through its own completion, whatever state it was in before: a task that had failed keeps its previous failure as history, a task under review loses its pending acceptance, and a task already running simply takes the path.
- **FR-7**: A hold recorded against the owner from an earlier state is cleared when ownership is decided, because owning a path is a decision and not a blocker; the reason for the earlier hold stays visible as history.
- **FR-8**: The escalating task stops listing a routed path as outstanding, records where the path went, and is accepted once nothing it left behind is still outstanding.
- **FR-9**: A leftover path no unfinished task owns becomes exactly one new pending task carrying that path, whose stated work is derived from the outstanding change, and the escalating task stops waiting for it.
- **FR-10**: A leftover path whose change is no longer present in its repository is released without a new task being created and is recorded as routed nowhere.
- **FR-11**: Routing is the decision and happens as part of the escalating task's completion, before acceptance or any controlling decision; it never waits for a recorded hold, a pause, an approval or another task finishing.
- **FR-12**: No recorded marker and no plan note can park routed work: a task that has taken ownership of routed files is eligible to run in the same way as any other pending task, and a note saying the work waits is not a state that keeps it from running.
- **FR-13**: A task that stops — whether it failed, was held, was cancelled or was paused — no longer holds the rest of its milestone: the remaining tasks of that milestone continue to be taken and finished without the stopped task being resolved first.
- **FR-14**: Stopping one task never changes the milestone's recorded scope: the remaining tasks keep the work they were stated with, and the stopped task keeps its own record and reason.
- **FR-15**: A routed file ends up inside the completed change set of the task that owns it, so no file a task left outside its change set stays outside a completed change set when the milestone completes.

## User Stories

- As the owner, I want a file a finished task left outside its change set to go to the task that owns it so that the work is completed without me intervening.
- As the owner, I want a leftover file nobody owns to become a task of its own so that it is not lost when the milestone moves on.
- As the owner, I want a stopped task to hold only itself so that the rest of the milestone still gets finished.

## Acceptance Criteria

- **AC-1**: A leftover path named by the recorded change set of an unfinished task is taken by that task and recorded as work it carries over with the originating task; the outcome is observable in the task records.
- **AC-2**: A leftover path covered only by a directory the unfinished task changed is also taken by that task; the outcome is observable in the task records.
- **AC-3**: A finished task and a task of a different repository are never chosen as owner, an exact path match beats a containing directory, and among equals the most recently created task wins; the outcome is observable in the task records.
- **AC-4**: A task that had failed, a task under review and a task already running each take the routed path, and the failed owner resumes from implementation with its previous failure preserved and no pending acceptance left; the outcome is observable in the task records.
- **AC-5**: An owner carrying a hold from an earlier state takes the routed path, the hold is gone afterwards, its reason is still visible, and the owner is eligible to run; the outcome is observable in the task records.
- **AC-6**: The escalating task no longer lists a routed path as outstanding, records where it went, and is accepted once nothing it left behind is still outstanding; the outcome is observable in the task records.
- **AC-7**: A leftover path no task owns produces exactly one new pending task carrying that path, whose stated work is derived from the outstanding change, and the escalating task is released; the outcome is observable in the task records.
- **AC-8**: A leftover path whose change is gone from its repository is released without a new task and recorded as routed nowhere; the outcome is observable in the task records.
- **AC-9**: Routing completes without waiting for a recorded hold, a pause, an approval or another task finishing, and a task holding routed files is eligible to run like any other pending task while a note saying the work waits does not hold it; the outcome is observable in the task records and confirmed by review of the routing behaviour.
- **AC-10**: After one task of a milestone stops, the remaining tasks of that milestone are still taken and finished without the stopped task being resolved first, and the milestone's recorded scope is unchanged; the outcome is observable in the milestone's visible state.
- **AC-11**: A routed file ends up inside the completed change set of the task that owns it, so no leftover file stays outside a completed change set when the milestone completes; the outcome is observable in the task records.

## Work Packages

### 1. Ownership evidence and precedence
- An owner is identified from recorded evidence only: an unfinished task owns a leftover path when that task's recorded change set, or the work it carried over, names that path or a directory containing it.
- A finished or cancelled task never becomes the owner of a leftover path.
- A leftover path is never given to a task of a different repository of the same project.
- When several unfinished tasks could own a path, an exact match of the recorded path wins over a directory that merely contains it, and among equally strong candidates the most recently created task wins.
- A leftover path named by the recorded change set of an unfinished task is taken by that task and recorded as work it carries over with the originating task; the outcome is observable in the task records.
- A leftover path covered only by a directory the unfinished task changed is also taken by that task; the outcome is observable in the task records.
- A finished task and a task of a different repository are never chosen as owner, an exact path match beats a containing directory, and among equals the most recently created task wins; the outcome is observable in the task records.

### 2. The owner takes the work and the escalating task is released
- The owner records the routed path as work it carries over together with the task that path came from, so the origin of every routed path stays visible.
- The owner resumes from implementation so that the leftover file goes through its own completion, whatever state it was in before: a task that had failed keeps its previous failure as history, a task under review loses its pending acceptance, and a task already running simply takes the path.
- A hold recorded against the owner from an earlier state is cleared when ownership is decided, because owning a path is a decision and not a blocker; the reason for the earlier hold stays visible as history.
- The escalating task stops listing a routed path as outstanding, records where the path went, and is accepted once nothing it left behind is still outstanding.
- A task that had failed, a task under review and a task already running each take the routed path, and the failed owner resumes from implementation with its previous failure preserved and no pending acceptance left; the outcome is observable in the task records.
- An owner carrying a hold from an earlier state takes the routed path, the hold is gone afterwards, its reason is still visible, and the owner is eligible to run; the outcome is observable in the task records.
- The escalating task no longer lists a routed path as outstanding, records where it went, and is accepted once nothing it left behind is still outstanding; the outcome is observable in the task records.

### 3. Unowned leftovers and their completed change sets
- A leftover path no unfinished task owns becomes exactly one new pending task carrying that path, whose stated work is derived from the outstanding change, and the escalating task stops waiting for it.
- A leftover path whose change is no longer present in its repository is released without a new task being created and is recorded as routed nowhere.
- A routed file ends up inside the completed change set of the task that owns it, so no file a task left outside its change set stays outside a completed change set when the milestone completes.
- A leftover path no task owns produces exactly one new pending task carrying that path, whose stated work is derived from the outstanding change, and the escalating task is released; the outcome is observable in the task records.
- A leftover path whose change is gone from its repository is released without a new task and recorded as routed nowhere; the outcome is observable in the task records.
- A routed file ends up inside the completed change set of the task that owns it, so no leftover file stays outside a completed change set when the milestone completes; the outcome is observable in the task records.

### 4. Immediate decision, no parking, and milestone continuation
- Routing is the decision and happens as part of the escalating task's completion, before acceptance or any controlling decision; it never waits for a recorded hold, a pause, an approval or another task finishing.
- No recorded marker and no plan note can park routed work: a task that has taken ownership of routed files is eligible to run in the same way as any other pending task, and a note saying the work waits is not a state that keeps it from running.
- A task that stops — whether it failed, was held, was cancelled or was paused — no longer holds the rest of its milestone: the remaining tasks of that milestone continue to be taken and finished without the stopped task being resolved first.
- Stopping one task never changes the milestone's recorded scope: the remaining tasks keep the work they were stated with, and the stopped task keeps its own record and reason.
- Routing completes without waiting for a recorded hold, a pause, an approval or another task finishing, and a task holding routed files is eligible to run like any other pending task while a note saying the work waits does not hold it; the outcome is observable in the task records and confirmed by review of the routing behaviour.
- After one task of a milestone stops, the remaining tasks of that milestone are still taken and finished without the stopped task being resolved first, and the milestone's recorded scope is unchanged; the outcome is observable in the milestone's visible state.

## End-to-end Scope

—

## Scope Boundaries

- Deciding the destination of every file a task leaves outside its own change set
- Giving such a file to the unfinished task whose recorded work owns it and resuming that task from implementation
- Creating a task of its own, stated from the outstanding change, for a file no task owns
- Releasing the escalating task once nothing it left behind is still outstanding
- Keeping this work out of any hold that a recorded marker or a plan note could impose
- Continuing the rest of a milestone after one of its tasks stops
- Changing the engine's own project selection rules
- Changing how staging and production approvals are recorded
- Changing how a task's own change set is selected at completion
- Re-deciding files of a task that is already finished and closed
- Changing the separate client application or its screen

## Risks

- Two unfinished tasks could claim the same path and hand it back and forth; the precedence between an exact match and a containing directory is what prevents a routing loop and must stay unambiguous.
- Resuming an owner that is already running could duplicate its work if the resume is treated as a restart instead of as additional carried work.
- Clearing a hold automatically could hide a real reason the work was held; the reason must stay visible as history rather than disappear.
- Continuing a milestone past a stopped task could mask a genuine blocker the owner should have seen; the stopped task must stay visible in the milestone's state.
- Creating a task for an unowned path depends on describing the outstanding change; if that description cannot be produced the file must not be silently dropped.
- A path recorded by a task that never actually produced the change would make the wrong task the owner, so ownership must follow recorded work rather than intent.
- Routing that runs before the escalating task's review is decided could move files while that decision is pending, so the escalating task's record must show clearly where each path went.

## Open Questions

- None.

## Assumptions

- Ownership evidence is the task's recorded change set plus anything it carried over from earlier tasks; nothing else counts as ownership.
- A directory recorded in a change set owns every path beneath it, while an exact path match is stronger evidence than a directory that contains it.
- A task that is already running when it takes a routed path is not restarted; it keeps running and the path is added to the work it carries.
- Resuming an owner from implementation means its own completion runs again for the routed files, not that its stated work is rewritten.
- A leftover path whose change is no longer present in its repository was already handled elsewhere and needs no owner.
- The remaining tasks of a milestone keep their own recorded requirements and acceptance; continuing after a stopped task does not re-state them.
- The full program end-to-end set is run once by the release audit; this task neither narrows nor extends it, so its own proof is the repository's unit checks plus review of the routing and continuation behaviour.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification written from the release audit gap: leftover-file routing to its owner, a task of its own for an unowned file, no marker or plan note parking work, and a stopped task not stopping its milestone.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — titled every work package, removed the remaining gate and command phrasing from acceptance and assumptions, and declared no end-to-end command for this task.
