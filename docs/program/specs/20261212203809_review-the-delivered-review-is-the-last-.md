# Task Spec: Review the delivered review-is-the-last-stage behaviour

## Document Information

| Field | Value |
|-------|-------|
| Feature | Review the delivered review-is-the-last-stage behaviour |
| Project | — |
| Task | `20261212203809_review-the-delivered-review-is-the-last-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T00:12:36+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine can leave a task waiting after its independent review has already passed: a separate acceptance stage, an owner sign-off and an acceptance policy stand between a passed review and completion, and a leftover change outside a task's change set can return an already reviewed task to a waiting state. This contradicts the binding rule that review is the last stage (D-120) and makes reviewed work sit idle instead of finishing.

**Outcome:** A task whose checks and independent review pass is finished the moment the review passes, with no acceptance stage, no owner sign-off and no acceptance policy anywhere in the product, and it stays finished while the owner's confirmation is recorded. A task whose checks or review fail does not finish, and no acceptance-related configuration changes either outcome. A leftover change outside a task's change set is routed to the task that owns it and settled there without ever returning a reviewed task to a waiting state, and a change no task owns reaches the controlling agent without creating work.

## Product Intent

Review is the last stage of a task: once the independent review passes the task is done, the owner is informed rather than asked to approve, and the same holds for changes that fall outside a delivered change set, which are routed and settled separately instead of pausing delivered work. Automated work must never sit idle waiting for a step the process no longer has.

## User Experience

The owner sees a reviewed task reach its finished state as soon as the review passes, without any approval screen or waiting state. The owner can still confirm a finished task, and that confirmation is recorded without re-opening or re-running it. A change that turns up outside a delivered change set is handled by the task it belongs to, so finished work never falls back into a queue, and no manual step is needed to release it.

## Roadmap

—

## Goals

- A passed independent review completes its task directly, with nothing between review and completion.
- The owner is informed and can confirm a finished task without that confirmation gating or re-opening it.
- No acceptance policy or configuration value exists that can decide whether a task finishes.
- A failing check or review keeps the task unfinished, whatever acceptance-related configuration is present.
- A leftover change is handled by the task that owns it while delivered work stays finished, and an unowned change reaches the controlling agent without creating work.

## Non-Goals

- Changing the human gates for deployment to staging or production; those approvals remain and are unrelated to task completion
- Changing how releases are audited, finalized, tagged or published
- Changing the interactive client, its screens or its command entry
- Removing the owner's ability to confirm, accept or send back decisions from the client; that record stays available
- Introducing a task dependency or ordering graph, or letting the runtime decide which task runs next
- Changing any check, test or review criterion in a way that weakens it

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Review is the last stage: a task whose independent review passes is done, with no separate acceptance state, owner sign-off, acceptance policy or acceptance gate, and an escalated change is routed and settled separately without turning the reviewed task back into a wait; only an explicit controller or audit decision may resume a finished task as separate work. | FORGEL.md and AGENTS.md, D-120 (recorded in the user decision log and the product description) |
| — | Escalated changes are routed, never parked: a change outside a task's change set goes immediately to the task whose recorded change set owns it, that task takes it and resumes work regardless of a pause or a block marker; a change no task owns reaches the controlling agent; the router never creates a task. | FORGEL.md and AGENTS.md, D-114 |
| — | Tasks are created only by a model decision; the runtime never turns a finding, a failed command or an unowned change into a task on its own. | FORGEL.md and AGENTS.md, D-115 |
| — | A failed publication never changes a task: a task stays done when publishing its delivered result fails, and the failure never changes the task's state or asks for it to be reworked. | FORGEL.md and AGENTS.md, D-126 |
| — | Every leftover product change is decided at completion — kept, reverted, ignored or escalated — and nothing is silently left or silently kept. | FORGEL.md and AGENTS.md, D-105 |

## Functional Requirements

- **FR-1**: A task whose checks pass and whose independent review passes reaches its finished state directly from review, with no separate acceptance stage, no owner sign-off and no acceptance gate between a passed review and completion.
- **FR-2**: A task whose review already passed but which is still held in a waiting acceptance state becomes finished rather than staying in that wait.
- **FR-3**: The owner's confirmation of a finished task is recorded as its own record and never changes the task's finished state, its recorded change set or the delivered result of that change set.
- **FR-4**: The product holds no acceptance policy and no acceptance-related configuration for task completion, and no configuration value can introduce a waiting acceptance step or keep a reviewed task from finishing.
- **FR-5**: A task whose checks or independent review fail does not reach the finished state and is returned to work or taken again later, and neither that failure outcome nor the success outcome of a reviewed task depends on any acceptance-related configuration.
- **FR-6**: A leftover change outside a reviewed task's change set is routed to the task whose recorded change set owns it; that task takes the change and continues its work, while the reviewed task stays finished and is never returned to a waiting state.
- **FR-7**: A change that no task owns stays in the escalation and reaches the controlling agent, and routing never creates a task of its own.

## User Stories

- As the owner, I want a reviewed task to be finished immediately so that delivered work is not held by an approval step that no longer exists.
- As the owner, I want my confirmation of a finished task recorded without re-opening it so that my opinion is kept and the delivered result is not disturbed.
- As the owner, I want a failing check or review to keep the task unfinished regardless of any configuration so that the completion rule cannot be configured away.
- As the owner, I want a change that turns up outside a delivered change set to be handled by the task that owns it so that finished work never falls back into a queue.
- As the controlling agent, I want a change that no task owns to reach me without a task being invented so that I decide what happens to it.

## Acceptance Criteria

- **AC-1**: A task with passing checks and a passing independent review is observed in its finished state with no waiting step, and a task held in a waiting acceptance state after a passed review is finished rather than waiting — judged by the repository test gate.
- **AC-2**: The owner's confirmation of a finished task is recorded and the task is still finished, with its recorded change set and its delivered result unchanged — judged by the repository test gate.
- **AC-3**: A failing check or a failing independent review leaves the task unfinished and returned to work, and turning any acceptance-related configuration on or off changes neither this outcome nor the outcome of a passing task — judged by the repository test gate.
- **AC-4**: A leftover change outside a reviewed task's change set reaches the owning task, which continues from it while the reviewed task stays finished, and a change that no task owns reaches the controlling agent with no task created — judged by the repository test gate.

## Work Packages

### 1. A passed review finishes the task
- A task whose checks pass and whose independent review passes reaches its finished state directly from review, with no separate acceptance stage, no owner sign-off and no acceptance gate between a passed review and completion.
- A task whose review already passed but which is still held in a waiting acceptance state becomes finished rather than staying in that wait.
- A task with passing checks and a passing independent review is observed in its finished state with no waiting step, and a task held in a waiting acceptance state after a passed review is finished rather than waiting — judged by the repository test gate.

### 2. The owner's confirmation is a record, not a gate
- The owner's confirmation of a finished task is recorded as its own record and never changes the task's finished state, its recorded change set or the delivered result of that change set.
- The owner's confirmation of a finished task is recorded and the task is still finished, with its recorded change set and its delivered result unchanged — judged by the repository test gate.

### 3. No acceptance policy or configuration decides completion
- The product holds no acceptance policy and no acceptance-related configuration for task completion, and no configuration value can introduce a waiting acceptance step or keep a reviewed task from finishing.
- A task whose checks or independent review fail does not reach the finished state and is returned to work or taken again later, and neither that failure outcome nor the success outcome of a reviewed task depends on any acceptance-related configuration.
- A failing check or a failing independent review leaves the task unfinished and returned to work, and turning any acceptance-related configuration on or off changes neither this outcome nor the outcome of a passing task — judged by the repository test gate.

### 4. Leftover changes are routed without parking reviewed work
- A leftover change outside a reviewed task's change set is routed to the task whose recorded change set owns it; that task takes the change and continues its work, while the reviewed task stays finished and is never returned to a waiting state.
- A change that no task owns stays in the escalation and reaches the controlling agent, and routing never creates a task of its own.
- A leftover change outside a reviewed task's change set reaches the owning task, which continues from it while the reviewed task stays finished, and a change that no task owns reaches the controlling agent with no task created — judged by the repository test gate.

## End-to-end Scope

—

## Scope Boundaries

- Task completion straight from a passed independent review, with no separate acceptance stage, no owner sign-off and no acceptance gate
- The owner's confirmation of a finished task recorded as a separate record that leaves the finished state and the delivered change set untouched
- Removal of any acceptance policy or acceptance-related configuration for task completion, and of any influence such a configuration has on the success or failure outcome
- Failure outcomes: a task whose checks or review fail stays unfinished and returns to work or is taken again later
- Routing and settling of changes that fall outside a reviewed task's change set, without returning that task to a waiting state
- A task left waiting for acceptance after its review already passed being finished rather than kept waiting
- Changing the human gates for deployment to staging or production; those approvals remain and are unrelated to task completion
- Changing how releases are audited, finalized, tagged or published
- Changing the interactive client, its screens or its command entry
- Removing the owner's ability to confirm, accept or send back decisions from the client; that record stays available
- Introducing a task dependency or ordering graph, or letting the runtime decide which task runs next
- Changing any check, test or review criterion in a way that weakens it

## Risks

- A recorded client-facing decision about the owner's accept and send-back staying usable could be read as requiring a sign-off step; the intended resolution is that the decision is recorded without gating completion, and a reviewer may need to see that reading confirmed.
- Tasks already held in a waiting acceptance state in recorded control state may stay stuck if the transition is applied only to newly reviewed tasks.
- Routing a leftover change may still mark the reviewed task as blocked or paused through an existing marker, which would reproduce the wait this task removes.
- An acceptance-related configuration value left in the product but ignored could later be re-wired and reintroduce the gate.
- Dropping the acceptance stage may remove evidence the release audit relied on, so the record about finished tasks must stay available through the separate confirmation record.

## Open Questions

- None.

## Assumptions

- The engine's self-hosted run is the surface that exercises a task's whole lifecycle, so its expectations about a task reaching completion are adjusted by this change; the run is declared as a whole unit rather than narrowed to named scenarios.
- The owner's confirmation keeps its existing entry points, including the client's accept and send-back decisions; only its effect changes — it is a recorded decision about a finished task instead of a gate in front of completion.
- Deployment approval, meaning the approval a person gives before staging or production, is a different mechanism from task acceptance and is left in place.
- An agent without any decision to record simply finishes its task; nothing in the escalation path blocks on a person.
- The behaviour is engine control state, so the repository test gate is the judge.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification.
- 1.1.0 — removed non-functional wording from problem, requirements and acceptance; grouped requirements and acceptance criteria into work packages.
- 1.2.0 — added titles to every work package and restated the acceptance-related setting as a configuration value.
