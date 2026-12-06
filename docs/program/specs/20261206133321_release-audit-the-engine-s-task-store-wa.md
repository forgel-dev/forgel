# Task Spec: Release audit: The engine's task-store, watchdog, release-train, task-review, controller and mo

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The engine's task-store, watchdog, release-train, task-review, controller and mo |
| Project | — |
| Task | `20261206133321_release-audit-the-engine-s-task-store-wa` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-06T16:23:55+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release's engine change set carries observable behaviour in task state and requeueing, unattended operation, release advance, completion and control handoff, and model communication that no attributed, reviewed task produced: the reviewed engine work of this release is limited to the verification additions of two tasks. Without one agreed statement of that behaviour and proof that the project exercises it, engine behaviour reaches publication on the strength of incidental observation, nobody has agreed what it should do, and the release audit cannot attribute it to a requirement.

**Outcome:** The engine behaviour of this change set is stated once as observable behaviour with its acceptance, every stated behaviour is exercised by the project's own verification so that a regression turns it red, every difference found between the delivered engine and the statement is closed in favour of the statement, nothing is removed or weakened, and the release audit can attribute the engine work to an agreed statement and a reviewed task instead of to verification additions alone.

## Product Intent

Forgel develops itself through its own process: a behaviour change is stated, delivered, independently reviewed and accepted before it ships. Engine behaviour that reaches a release without that coverage is a defect of the change set, not a detail of the implementation.

## User Experience

The owner and the release audit read one statement of how the engine behaves in a run, while it works unattended, while a release advances, during independent review and control handoff, and while it talks to the model, each part with the acceptance by which its delivery is judged, together with the project's own verification that exercises it. A released behaviour can be traced to an agreed statement, and a regression turns the project's verification red instead of passing unnoticed.

## Roadmap

—

## Goals

- State once, with acceptance, the engine behaviour this change set delivers in a run, in unattended operation, in release advance, in completion and control handoff, and in model communication.
- Make the project's own verification exercise each stated behaviour so that a regression turns it red.
- Close every difference between the delivered engine and the stated behaviour in favour of the stated behaviour.
- Keep every existing verification intact.
- Give the release audit an attributable, reviewed engine change covering these behaviours instead of verification additions alone.

## Non-Goals

- The separate client's own screen, keyboard handling, marked-up rendering, installer and release.
- The release's installation and version-compatibility work.
- The separate change to the process description the engine gives its agents.
- Introducing a new process step, gate, approval, stage or stage owner.
- Changing how tasks, releases or model calls are recorded, ordered or counted beyond closing a difference with the stated behaviour.
- Redesigning what a person sees in an interactive session.
- Removing, skipping or weakening any existing verification.
- Replacing the verification additions already reviewed in this release.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Tests that read documentation text are forbidden by the project's process rules; correctness of documentation is judged by reading it. | docs/program/decisions.md D-023 |
| — | A specification states behaviour, never an implementation file list; the developer and the reviewer judge the change as a whole. | FORGEL.md and AGENTS.md project rules, D-104 |
| — | Documentation is text and is verified by review; no test, guard or automated check may read a documentation file. | FORGEL.md and AGENTS.md project rules, D-106 |

## Functional Requirements

- **FR-1**: R1: the record of a task names exactly one current state at a time — waiting, running, paused, in review, held back, accepted, failed or cancelled — where accepted, failed and cancelled are the only final states and a pause is a non-final hold, and the states a task passed through stay readable afterwards.
- **FR-2**: R2: interrupting a running task stops it, takes it out of the project's working task list, marks its own requirements as interrupted at the top, makes those requirements refused on every later work path, and keeps the work it already produced for the audit of the change set.
- **FR-3**: R3: a task can be retried or restarted from its own requirements in any state, running, in review and finished included; a retry continues from where the run stopped, a restart rewrites the requirements and starts over, and the resulting state is visible.
- **FR-4**: R4: a project works on one task at a time and its other tasks wait in the same queue; a finished or interrupted task never delays the next waiting task of its project.
- **FR-5**: R5: with nobody present the engine advances a project's queue one step at a time until it is empty and then waits, and a project with nothing left to do is not picked up again until new work arrives for it.
- **FR-6**: R6: a failed task is retried on its own schedule in which every later attempt waits longer than the one before, and the time of the next attempt is readable from the record of that task.
- **FR-7**: R7: a paused task is never started by the queue and never lets its project advance past it; only an explicit retry, rework or restart lifts the pause, and a release that still holds a paused task is handed to the agent that controls the run and stays unaudited until the task is resumed or the release is stopped.
- **FR-8**: R8: work the engine cannot place is never dropped silently but held back awaiting a decision, and the project's state says so together with the reason.
- **FR-9**: R9: a release advances only after every task in it is accepted and its change set has been audited; publication is refused for a change set whose audit verdict is missing, unfinished or made for another change set.
- **FR-10**: R10: an already published version is refused for a later change before that version's record and change history are touched, and the published version and the reported release outcome are checked against each other.
- **FR-11**: R11: an audit finding that is critical or major sends the change set back to work through the channel that owns it, while a failed audit with no blocking finding publishes with its findings kept in the audit report.
- **FR-12**: R12: completion requires, in order, the task's own checks passing, an independent review finding the change acceptable, and then acceptance; automatic acceptance completes a task with nobody present, a task parked for a person stays in review until that decision is recorded, and a failing check or a failing review never completes the task.
- **FR-13**: R13: a run that cannot obtain a usable model answer after asking again ends as an infrastructure interruption handed to the agent that controls the run, is never blamed on the change under work, leaves the recorded state saying where the run stopped so that recovery is decided from it, and the control decision and its resulting state are visible.
- **FR-14**: R14: one answer is requested per request and the engine works from that answer as text without requiring the model to call tools, while the deployment chooses where the model is reached and with which credentials.
- **FR-15**: R15: an unavailable or unusable answer is asked for again before the engine gives up, and an answer that cannot be read ends the request with its cause and the next step instead of continuing without an outcome, leaving an open session able to answer the next message.
- **FR-16**: R16: the cost of a run is recorded with that run: the number of model calls and the number of tokens reported for the answers it used, including the share served from a cache.
- **FR-17**: R17: every behaviour stated here except the statement of these behaviours itself is exercised by the project's own verification, so that a regression in any of them turns that verification red instead of passing unnoticed, and the verification passes with that coverage in place.
- **FR-18**: R18: no existing verification is removed, skipped or weakened by this work.
- **FR-19**: R19: the agreed behaviour of these areas is described, with its acceptance, in the project's behaviour documentation as behaviour and outcome rather than implementation.

## User Stories

- As the owner, I want every engine behaviour a release ships to be stated with its acceptance and exercised by the project's own verification, so that I can trust a released engine instead of discovering its behaviour by using it.
- As the release audit, I want the engine behaviour of this change set attributed to an agreed statement and a reviewed task, so that I can audit it against requirements instead of against verification additions.

## Acceptance Criteria

- **AC-1**: AC1: a task's record carries one current state at a time, accepted, failed and cancelled are its only final states, a pause is a non-final hold, and the states it passed through stay readable; judged by the repository test gate.
- **AC-2**: AC2: interrupting a running task leaves it stopped, out of the working task list, its own requirements marked and refused on every later work path, with the work it already produced still available for the audit of the change set; judged by the repository test gate.
- **AC-3**: AC3: retry and restart from a task's own requirements succeed in every state, running, in review and finished included, with a visible resulting state, and a finished or interrupted task does not delay the next waiting task of its project; judged by the repository test gate.
- **AC-4**: AC4: a project's queue is worked one task at a time and a finished or interrupted task leaves the next waiting task free to proceed immediately; judged by the repository test gate.
- **AC-5**: AC5: left alone, the engine works a project's queue to empty and then stops picking that project up until new work arrives for it; judged by the repository test gate.
- **AC-6**: AC6: a failed task's later attempts are spaced by strictly increasing waits and the time of the next attempt is readable from its record; judged by the repository test gate.
- **AC-7**: AC7: a paused task is never started and keeps its release unaudited until it is resumed or the release is stopped, and work the engine cannot place is held back with a stated reason in the project's state; judged by the repository test gate.
- **AC-8**: AC8: publication is refused for a change set whose audit verdict is missing, unfinished or made for another change set; judged by the repository test gate.
- **AC-9**: AC9: an already published version is refused for a later change without its record or change history being touched, and the published version agrees with the reported release outcome; judged by the repository test gate.
- **AC-10**: AC10: a critical or major finding sends the change set back to work, and a failed audit with no blocking finding publishes with its findings kept in the audit report; judged by the repository test gate.
- **AC-11**: AC11: completion follows the task's own checks, then an independent acceptable review, then acceptance; automatic acceptance completes a task with nobody present, a task parked for a person stays in review until the decision is recorded, and a failing check or review never completes the task; judged by the repository test gate.
- **AC-12**: AC12: a run without a usable model answer after asking again ends as an infrastructure interruption handed to the agent that controls the run, is not blamed on the change, leaves the record saying where the run stopped, and the control decision and its resulting state are visible; judged by the repository test gate.
- **AC-13**: AC13: one answer is requested per request and worked from as text without requiring tool calls, and an unavailable or unusable answer is asked for again before the engine gives up; judged by the repository test gate.
- **AC-14**: AC14: an answer that cannot be read ends the request with its cause and the next step, and the open session stays open and answers the next message; judged by the repository test gate.
- **AC-15**: AC15: the cost recorded with a run carries the number of model calls and the number of tokens reported for the answers it used, including the share served from a cache; judged by the repository test gate.
- **AC-16**: AC16: every behaviour stated here except the statement of these behaviours itself is exercised by the project's own verification and that verification passes, so a regression in any stated behaviour turns it red; judged by the repository test gate.
- **AC-17**: AC17: no existing verification was removed, skipped or weakened by this work, and no verification reads a documentation file; judged by review.
- **AC-18**: AC18: the stated behaviours of these areas, each with its acceptance, are described as behaviour and outcome in the project's behaviour documentation; judged by review.

## Work Packages

### 1. Task state, interruption and requeueing
- R1: the record of a task names exactly one current state at a time — waiting, running, paused, in review, held back, accepted, failed or cancelled — where accepted, failed and cancelled are the only final states and a pause is a non-final hold, and the states a task passed through stay readable afterwards.
- R2: interrupting a running task stops it, takes it out of the project's working task list, marks its own requirements as interrupted at the top, makes those requirements refused on every later work path, and keeps the work it already produced for the audit of the change set.
- R3: a task can be retried or restarted from its own requirements in any state, running, in review and finished included; a retry continues from where the run stopped, a restart rewrites the requirements and starts over, and the resulting state is visible.
- R4: a project works on one task at a time and its other tasks wait in the same queue; a finished or interrupted task never delays the next waiting task of its project.
- AC1: a task's record carries one current state at a time, accepted, failed and cancelled are its only final states, a pause is a non-final hold, and the states it passed through stay readable; judged by the repository test gate.
- AC2: interrupting a running task leaves it stopped, out of the working task list, its own requirements marked and refused on every later work path, with the work it already produced still available for the audit of the change set; judged by the repository test gate.
- AC3: retry and restart from a task's own requirements succeed in every state, running, in review and finished included, with a visible resulting state, and a finished or interrupted task does not delay the next waiting task of its project; judged by the repository test gate.
- AC4: a project's queue is worked one task at a time and a finished or interrupted task leaves the next waiting task free to proceed immediately; judged by the repository test gate.

### 2. Unattended operation of a project's queue
- R5: with nobody present the engine advances a project's queue one step at a time until it is empty and then waits, and a project with nothing left to do is not picked up again until new work arrives for it.
- R6: a failed task is retried on its own schedule in which every later attempt waits longer than the one before, and the time of the next attempt is readable from the record of that task.
- R7: a paused task is never started by the queue and never lets its project advance past it; only an explicit retry, rework or restart lifts the pause, and a release that still holds a paused task is handed to the agent that controls the run and stays unaudited until the task is resumed or the release is stopped.
- R8: work the engine cannot place is never dropped silently but held back awaiting a decision, and the project's state says so together with the reason.
- AC5: left alone, the engine works a project's queue to empty and then stops picking that project up until new work arrives for it; judged by the repository test gate.
- AC6: a failed task's later attempts are spaced by strictly increasing waits and the time of the next attempt is readable from its record; judged by the repository test gate.
- AC7: a paused task is never started and keeps its release unaudited until it is resumed or the release is stopped, and work the engine cannot place is held back with a stated reason in the project's state; judged by the repository test gate.

### 3. How a release advances
- R9: a release advances only after every task in it is accepted and its change set has been audited; publication is refused for a change set whose audit verdict is missing, unfinished or made for another change set.
- R10: an already published version is refused for a later change before that version's record and change history are touched, and the published version and the reported release outcome are checked against each other.
- R11: an audit finding that is critical or major sends the change set back to work through the channel that owns it, while a failed audit with no blocking finding publishes with its findings kept in the audit report.
- AC8: publication is refused for a change set whose audit verdict is missing, unfinished or made for another change set; judged by the repository test gate.
- AC9: an already published version is refused for a later change without its record or change history being touched, and the published version agrees with the reported release outcome; judged by the repository test gate.
- AC10: a critical or major finding sends the change set back to work, and a failed audit with no blocking finding publishes with its findings kept in the audit report; judged by the repository test gate.

### 4. Completion order, acceptance and control handoff
- R12: completion requires, in order, the task's own checks passing, an independent review finding the change acceptable, and then acceptance; automatic acceptance completes a task with nobody present, a task parked for a person stays in review until that decision is recorded, and a failing check or a failing review never completes the task.
- R13: a run that cannot obtain a usable model answer after asking again ends as an infrastructure interruption handed to the agent that controls the run, is never blamed on the change under work, leaves the recorded state saying where the run stopped so that recovery is decided from it, and the control decision and its resulting state are visible.
- AC11: completion follows the task's own checks, then an independent acceptable review, then acceptance; automatic acceptance completes a task with nobody present, a task parked for a person stays in review until the decision is recorded, and a failing check or review never completes the task; judged by the repository test gate.
- AC12: a run without a usable model answer after asking again ends as an infrastructure interruption handed to the agent that controls the run, is not blamed on the change, leaves the record saying where the run stopped, and the control decision and its resulting state are visible; judged by the repository test gate.

### 5. How the engine talks to the model
- R14: one answer is requested per request and the engine works from that answer as text without requiring the model to call tools, while the deployment chooses where the model is reached and with which credentials.
- R15: an unavailable or unusable answer is asked for again before the engine gives up, and an answer that cannot be read ends the request with its cause and the next step instead of continuing without an outcome, leaving an open session able to answer the next message.
- R16: the cost of a run is recorded with that run: the number of model calls and the number of tokens reported for the answers it used, including the share served from a cache.
- AC13: one answer is requested per request and worked from as text without requiring tool calls, and an unavailable or unusable answer is asked for again before the engine gives up; judged by the repository test gate.
- AC14: an answer that cannot be read ends the request with its cause and the next step, and the open session stays open and answers the next message; judged by the repository test gate.
- AC15: the cost recorded with a run carries the number of model calls and the number of tokens reported for the answers it used, including the share served from a cache; judged by the repository test gate.

### 6. Attribution, coverage and the agreed statement
- R17: every behaviour stated here except the statement of these behaviours itself is exercised by the project's own verification, so that a regression in any of them turns that verification red instead of passing unnoticed, and the verification passes with that coverage in place.
- R18: no existing verification is removed, skipped or weakened by this work.
- R19: the agreed behaviour of these areas is described, with its acceptance, in the project's behaviour documentation as behaviour and outcome rather than implementation.
- AC16: every behaviour stated here except the statement of these behaviours itself is exercised by the project's own verification and that verification passes, so a regression in any stated behaviour turns it red; judged by the repository test gate.
- AC17: no existing verification was removed, skipped or weakened by this work, and no verification reads a documentation file; judged by review.
- AC18: the stated behaviours of these areas, each with its acceptance, are described as behaviour and outcome in the project's behaviour documentation; judged by review.

## End-to-end Scope

—

## Scope Boundaries

- The current state of a task and the states it passes through, its interruption, and its retry or restart from its own requirements.
- Unattended operation: working a project's queue to empty, waiting when nothing is left, the spacing of retries, the pause hold, and work held back awaiting a decision.
- Release advance: acceptance before an audit, refusal of a change set whose audit verdict is missing, unfinished or made for another change set, refusal of an already published version, and how an audit finding is handled.
- Completion and control handoff: independent review and acceptance as the order of completion, automatic acceptance, a task parked for a person, and an infrastructure interruption handed to the agent that controls the run.
- Model communication: one requested answer worked from as text, asking again for an unavailable or unusable answer, the cause and next step left by an answer that cannot be read, and the cost recorded with a run.
- The agreed statement of these behaviours with its acceptance, the project's own verification that exercises them, and closing every difference found in favour of the statement.
- The separate client's own screen, keyboard handling, marked-up rendering, installer and release.
- The release's installation and version-compatibility work.
- The separate change to the process description the engine gives its agents.
- Introducing a new process step, gate, approval, stage or stage owner.
- Changing how tasks, releases or model calls are recorded, ordered or counted beyond closing a difference with the stated behaviour.
- Redesigning what a person sees in an interactive session.
- Removing, skipping or weakening any existing verification.
- Replacing the verification additions already reviewed in this release.

## Risks

- Coverage can be written against today's implementation rather than the stated behaviour, turning it into a record of what happens now instead of a guarantee.
- Making coverage pass by weakening a stated behaviour — dropping a final state, a recorded field or a retry wait — would satisfy the verification while breaking the product.
- Stating behaviour so abstractly that nothing observable can disagree with it leaves the release audit with the same gap it reported.
- Describing a stage, owner or gate that does not exist would contradict the process description the engine gives its agents.
- Coverage work that touches what a person sees in a session can be mistaken for a change to the separate client and pulled out of this repository.
- A difference closed in favour of the statement may itself require a behaviour change, and a partial change leaves two contradictory behaviours in place at once.
- The release audit may still report the change set as unattributed if the statement and the coverage do not name the same behaviours one for one.

## Open Questions

- None.

## Assumptions

- The audit's recorded delivery is the starting point: the behaviours already exist, and this task states them, gives them coverage in the project's own verification, and closes any difference found rather than starting the behaviour over.
- Proof of engine behaviour comes from the project's own verification; the release audit separately runs the full program-level end-to-end verification, so this task adds no program-level verification of its own.
- The project's behaviour documentation may already describe these areas; text that already states them correctly satisfies the requirement and only missing or contradicting text is rewritten.
- Where the stated wording and the audit's own wording differ, both are read as the same product fact: waiting is the engine's pending state, held back is its blocked state, resume continues a recorded run, and restart rewrites the requirements first.
- Closing a difference may change engine behaviour, because the stated behaviour, not the current implementation, decides the outcome.
- The model may be reached through a local driver that supplies the answer, so behaviour about asking again, unusable answers and recorded cost is judged the same whether the answers come from a paid service or a local driver.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- FORGEL.md
- AGENTS.md
- docs/program/decisions.md

## Revision History

- 1.2.0 — every work package now carries a title; documentation correctness is judged by reading only and coverage is scoped to behaviour other than the documentation statement.
- 1.1.0 — regrouped every requirement and acceptance criterion into six cohesive work packages of at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
- 1.0.0 — initial specification of the release-audit gap for the engine behaviour change set.
