# Task Spec: Keep every planned task of a release running to completion in the release session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep every planned task of a release running to completion in the release session |
| Project | — |
| Task | `20261222041644_keep-every-planned-task-of-a-release-run` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-22T10:11:20+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In a release session whose plan holds several tasks, a later task of the plan can end as failed before its own checks and its independent review have run at all, so the release stops short of completing the work it was planned with. Every planned task of a release has to be taken through its own checks and its independent review, and a task must not be recorded as failed at a point where neither of those has happened.

**Outcome:** A release session with a plan of several tasks works each task in plan order through its own work, its own checks and its independent review and records it complete; the release stays active between tasks and takes up the next planned task until every planned task is complete; no task of the plan is ever ended as failed while its own checks and its independent review have not run; and the declared end-to-end exercise of the release session proves exactly that and fails when a later task ends without them.

## Product Intent

Forgel turns an owner request into a planned release and must deliver the whole plan: every planned task is real work that has to be verified and reviewed before the release moves on. A release session that silently drops a task as failed before its verification makes the release look finished while planned functionality was never checked.

## User Experience

The owner starts a release session with a plan of several tasks and watches the release work through them: the current task is named while it is worked, its own checks and its independent review run on its change set, the task is recorded complete, and the release immediately takes up the next planned task. Nothing in the session reports a task as failed while its work has not yet been checked and reviewed. When all planned tasks are complete the release is at the point where its audit and publication follow.

## Roadmap

—

## Goals

- Every task of a planned release runs through its own checks and its independent review and completes in the release session
- A release whose plan holds several tasks never ends a later task as failed while its checks and its independent review have not run
- The release stays active between tasks and takes up the next planned task until the whole plan is complete
- The declared end-to-end exercise of the release session proves the multi-task walk and fails on a regression of this behaviour

## Non-Goals

- Changing how a release plan is produced, how many tasks a plan holds, or how the next release is chosen
- Changing the release audit, the audit verdict judgment, the version finalization or publication
- Changing the release policy or the process rules for human gates
- Introducing a hard limit or a repeat counter that interrupts the development loop
- Any change to the interactive terminal client or to any repository other than the engine
- Requiring or accepting an automated check that reads documentation text

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-122: end-to-end rules are binding on plans, specifications, acceptance criteria, implementation, QA, review and release audit — every scenario has a deterministic, verifiable outcome (change the criterion or remove the scenario with justification), and state is fully reset between scenarios or their groups at a cost proportionate to the goal. | Owner message introducing the binding end-to-end rules; recorded in the project decision log |
| — | D-123: automated tests that read documentation text are forbidden; correctness of documentation is established by review of the text. | Owner messages on the rule prohibiting documentation tests; recorded in the project decision log |
| — | D-085 / D-087: no hard limits or retry counters that interrupt the development loop may be introduced. | Owner message recorded with the native tool calling request; recorded in the project decision log |

## Functional Requirements

- **FR-1**: Multi-task release session — plan order: in a release session, every task of the release plan is taken up in the plan's recorded order, and each task runs through its own work, its own checks and its independent review.
- **FR-2**: Multi-task release session — completion gate: a task of the release is recorded as complete only after its own checks have run on its change set and its independent review has returned a verdict on that change set.
- **FR-3**: Multi-task release session — no premature failure: a later task of a plan holding several tasks is never recorded as failed while its own checks have not run and its independent review has not returned a verdict; a task whose work has not yet reached its checks and review cannot be ended as failed.
- **FR-4**: Multi-task release session — the release keeps going: after a task completes, the release remains active and running and takes up the next planned task, and it continues that way until every planned task of the release is complete; the release reports which task it is on at every point.
- **FR-5**: Declared real-run evidence: the declared end-to-end exercise of the release session covers a release plan with several tasks and requires each of them to complete through its own checks and its independent review; its result is a failure when any planned task ends without them, and a step that could not be exercised is never counted as a pass.
- **FR-6**: Declared real-run evidence — determinism: the declared release-session scenarios keep deterministic, verifiable outcomes and start from fully reset state, so their result does not depend on the order in which they run.

## User Stories

- As the owner, I want every task of a planned release to go through its own checks and its independent review, so that a release never drops planned work as failed before it has been verified.
- As the owner, I want the release to keep working through the remaining tasks of its plan after each task completes, so that I see the whole plan delivered in one session.
- As the owner, I want the declared end-to-end exercise of the release session to prove this on a plan of several tasks and to fail when a later task ends without its checks and review, so that this can never regress unseen.

## Acceptance Criteria

- **AC-1**: Multi-task release session — in a release session with a plan of several tasks, each planned task is shown completed together with the recorded results of its own checks and the verdict of its independent review on its change set.
- **AC-2**: Multi-task release session — no task of such a release is recorded as failed at a moment when its own checks have not run and its independent review has not returned a verdict.
- **AC-3**: Multi-task release session — after the first task of the plan completes, the release is still running and takes up the next planned task, and the same holds after every earlier task until all planned tasks are complete.
- **AC-4**: Declared real-run evidence — the declared end-to-end exercise of the release session succeeds with a plan of several tasks, each task reaching completion through its own checks and its independent review, and it fails when any later task ends without them.
- **AC-5**: Declared real-run evidence — running the declared release-session scenarios in a different order yields the same outcome for every scenario.

## Work Packages

### 1. Every planned task of a release runs through its checks and its independent review and completes
- Multi-task release session — plan order: in a release session, every task of the release plan is taken up in the plan's recorded order, and each task runs through its own work, its own checks and its independent review.
- Multi-task release session — completion gate: a task of the release is recorded as complete only after its own checks have run on its change set and its independent review has returned a verdict on that change set.
- Multi-task release session — no premature failure: a later task of a plan holding several tasks is never recorded as failed while its own checks have not run and its independent review has not returned a verdict; a task whose work has not yet reached its checks and review cannot be ended as failed.
- Multi-task release session — the release keeps going: after a task completes, the release remains active and running and takes up the next planned task, and it continues that way until every planned task of the release is complete; the release reports which task it is on at every point.
- Multi-task release session — in a release session with a plan of several tasks, each planned task is shown completed together with the recorded results of its own checks and the verdict of its independent review on its change set.
- Multi-task release session — no task of such a release is recorded as failed at a moment when its own checks have not run and its independent review has not returned a verdict.
- Multi-task release session — after the first task of the plan completes, the release is still running and takes up the next planned task, and the same holds after every earlier task until all planned tasks are complete.

### 2. The declared end-to-end exercise of the release session proves the multi-task walk and fails on regression
- Declared real-run evidence: the declared end-to-end exercise of the release session covers a release plan with several tasks and requires each of them to complete through its own checks and its independent review; its result is a failure when any planned task ends without them, and a step that could not be exercised is never counted as a pass.
- Declared real-run evidence — determinism: the declared release-session scenarios keep deterministic, verifiable outcomes and start from fully reset state, so their result does not depend on the order in which they run.
- Declared real-run evidence — the declared end-to-end exercise of the release session succeeds with a plan of several tasks, each task reaching completion through its own checks and its independent review, and it fails when any later task ends without them.
- Declared real-run evidence — running the declared release-session scenarios in a different order yields the same outcome for every scenario.

## End-to-end Scope

—

## Scope Boundaries

- Taking every task of a release plan through its own work, its own checks and its independent review in a release session, in the plan's order
- Keeping the release active and running between tasks until every planned task is complete
- Forbidding a planned task from being recorded as failed while its own checks and its independent review have not run
- Proving the multi-task behaviour in the declared end-to-end exercise of the release session and failing it on a regression
- Changing how a release plan is produced, how many tasks a plan holds, or how the next release is chosen
- Changing the release audit, the audit verdict judgment, the version finalization or publication
- Changing the release policy or the process rules for human gates
- Introducing a hard limit or a repeat counter that interrupts the development loop
- Any change to the interactive terminal client or to any repository other than the engine
- Requiring or accepting an automated check that reads documentation text

## Risks

- The premature failure may have more than one cause — how the next task is taken up, what state is carried over from an earlier task, how a task's failure is recorded — and fixing one of them may leave the session still able to end a later task before its checks and review.
- If the change suppresses a genuine failure of a task's own checks or of its independent review, a real defect could pass unnoticed; the completion gate must distinguish 'checks and review have not run yet' from 'checks and review ran and failed'.
- Suppressing the automatic re-take of failed work, or driving a failed task back into the plan silently, would contradict the standing rule that an unreleased release is always driven to completion.
- The shared release-session machinery affects the other declared release-session scenarios as well; a change here can turn another declared scenario red, and the release audit treats any failed declared scenario as a release defect.
- The long walk through a plan of several tasks has a time budget; added passes or waiting introduced by the fix may exceed it and make the scenario fail for a reason unrelated to the behaviour.
- A fix that makes the gate too strict, such as requiring an explicit verdict record before any completion, could block tasks that already complete correctly and stall the release.

## Open Questions

- None.

## Assumptions

- The declared release-session exercise is the one whose scenarios cover a walk through a plan of several tasks; within it, the release-lifecycle scenario is the one that proves each planned task reaches completion through its own checks and its independent review, and only that scenario is declared as affected.
- A task's own checks are the verification steps the engine runs on the task's change set before it can complete, and the independent review is the separate reviewer verdict on that same change set.
- Tasks of one plan are worked one at a time, so the release names a single current task while the other planned tasks wait their turn.
- The release audit and publication still run after all planned tasks are complete; this task only guarantees that no planned task is dropped as failed before its checks and review.
- The engine already reports its current task and already re-takes failed work; the observable difference appears there, and how the behaviour is produced is left to the implementer.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification.
- 1.1.0 — grouped requirements and acceptance into two cohesive work packages, with no package carrying more than four acceptance criteria; removed verification mechanics from requirements, constraints, goals, user stories, risks and assumptions.
