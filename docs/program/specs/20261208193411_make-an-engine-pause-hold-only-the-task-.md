# Task Spec: Make an engine pause hold only the task it pauses

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make an engine pause hold only the task it pauses |
| Project | — |
| Task | `20261208193411_make-an-engine-pause-hold-only-the-task-` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-08T19:34:11+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A pause on one task is currently described — in the engine's behaviour description, in the audit of that behaviour, and in parts of its verification — as a hold on the whole project's queue, and a task that was paused pending a handover stays paused after the handed-over work is accepted. The result is that one held task is indistinguishable from a stalled project, work that should come back needs a manual restart, and the project's own descriptions and checks disagree about what a pause does, which threatens the green test gate.

**Outcome:** A paused task performs no work while the pause stands. The project's other queued tasks are taken, worked through their own states and reported exactly as when no task is paused. The project's own state names the paused task as paused and never presents the project as blocked, idle or waiting because of it. When a task created by a handover is accepted, the source task paused pending that handover leaves the paused state and continues from the stage the pause recorded. The engine's behaviour description, its delivery audit and its verification all state that same pause semantics, and the project's verification passes.

## Product Intent

A hold must be as narrow as the reason for it: holding one task stops that task and nothing else. The owner must be able to tell a deliberate hold from a blocked queue by looking at the project's state, and work that was waiting on a handover must come back by itself instead of needing a manual restart. The engine's published description of its own behaviour, the audit of that behaviour and its checks must tell one and the same story about pausing, so the project's own verification stays green.

## User Experience

The owner pauses one task of a project and keeps watching the project: the other queued tasks still go through their states and reach their results, and each of them is reported the way it always was. The project's state shows that one task is paused rather than leaving the impression that the project is stalled. The owner later sees the task a handover produced accepted, and the source task that was waiting on it comes back to work by itself, continuing from the point where it was held. Reading the engine's behaviour description and its audit, the owner finds one and the same description of what a pause does.

## Roadmap

—

## Goals

- Make a pause stop exactly one task and nothing else in its project's queue.
- Make the project's own state tell a paused task's pause apart from a blocked or idle project.
- Make an accepted handover return its paused source to work without a manual step.
- Make the engine's behaviour description, that behaviour's audit and its verification state one and the same pause semantics.
- Keep the project's verification green with that change.

## Non-Goals

- Changing how pausing the whole engine behaves
- Changing how the release handles a task that is still paused when the release reaches its audit
- Changing how tasks that are not paused are reported today
- Adding a new command or operation to the engine's command surface
- Marking a paused task as finished, failed or cancelled
- Changing anything outside this repository

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Automated checks that read documentation text are forbidden; correctness of documentation is judged by reading it. | docs/program/decisions.md D-023 and the project's native rules on documentation being text verified by review |
| — | Changing the engine itself is permitted when it is required to reach the agreed experience. | docs/program/decisions.md D-022 and D-026 |

## Functional Requirements

- **FR-1**: While a pause stands on a task, that task is never started: it performs no work and its record states that it is paused.
- **FR-2**: The hold is on that task alone: the project's other queued tasks are taken and worked through their own states to their results while the pause stands, exactly as they are when no task is paused.
- **FR-3**: The pause changes nothing about another task's state, order or report.
- **FR-4**: Only an explicit retry, rework or restart of the paused task lifts the pause, and the task then continues from the stage the pause recorded; the engine's automatic retry schedule never lifts a pause.
- **FR-5**: The project's own state names a paused task as paused and never describes the project as blocked, idle or waiting for a decision because of that pause while other queued work remains.
- **FR-6**: A paused task stays visible in the project's own task list with its paused state, and work that is running, in review or finished is reported in those states as it is today.
- **FR-7**: When the task a handover created is accepted, the source task that was paused pending that handover leaves the paused state and becomes eligible to run again, continuing from the stage the pause recorded.
- **FR-8**: While the handed-over task is not accepted, its paused source stays paused.
- **FR-9**: A source that was resumed by hand, or cancelled, before the handed-over task is accepted is not disturbed by that acceptance.
- **FR-10**: The engine's own behaviour description states one pause semantics consistently — never started while paused, the project's other queued tasks keep running and are reported as today, the project's state reports the paused task as paused, and an accepted handover resumes its paused source — and contains no passage saying that a paused task holds the project's queue back.
- **FR-11**: The delivery audit of that behaviour states the same pause semantics and no longer records a paused task as keeping its project from advancing.
- **FR-12**: The project's verification exercises each pause behaviour stated here and contains no check that asserts a paused task holds the project's queue back.
- **FR-13**: The project's verification passes with the change, and no existing check is removed, skipped or weakened to make it pass.

## User Stories

- As the owner, I want pausing one task to leave the rest of the project's queue running, so that a single held task does not stall the project.
- As the owner, I want the project's state to show the paused task as paused, so that I can tell a deliberate hold from a blocked queue.
- As the owner, I want an accepted handover to bring its paused source back by itself, so that work resumes without a manual restart from me.
- As a reader of the engine's behaviour, I want the description, the audit and the verification to say the same thing about pausing, so that I can trust the project's own verification.

## Acceptance Criteria

- **AC-1**: A pause standing on a task leaves that task unstarted and its record stating paused, with no work performed for it; judged by the project's own verification.
- **AC-2**: With a task paused, the project's other queued tasks are still taken and worked through their own states to their results and are reported exactly as they are with no task paused; judged by the project's own verification.
- **AC-3**: Retrying, reworking or restarting the paused task lifts the pause and continues the task from the stage the pause recorded, and the automatic retry schedule never lifts a pause; judged by the project's own verification.
- **AC-4**: The project's own state names a paused task as paused and never reports the project as blocked, idle or waiting for a decision because of a pause while other queued work remains; judged by the project's own verification.
- **AC-5**: A paused task is present in the project's own task list in its paused state while running, in-review and finished work is reported in those states as today; judged by the project's own verification.
- **AC-6**: Accepting the task a handover created returns its paused source to work, continuing from the stage the pause recorded, with no manual step; judged by the project's own verification.
- **AC-7**: While the handed-over task is not accepted its paused source stays paused, and a source already resumed by hand or cancelled is not disturbed when the handed-over task is accepted; judged by the project's own verification.
- **AC-8**: The engine's behaviour description presents one pause semantics with no passage stating that a paused task holds the project's queue back; judged by reading the text.
- **AC-9**: The delivery audit of that behaviour presents the same pause semantics and no longer records a paused task as keeping its project from advancing; judged by reading the text.
- **AC-10**: The project's verification exercises each pause behaviour stated here and contains no check asserting that a paused task holds the project's queue back; judged by reading the checks together with the passing verification.
- **AC-11**: The project's verification passes with the change and no existing check was removed, skipped or weakened; judged by the passing verification together with a reading of the checks.

## Work Packages

### 1. A pause stops only the task it is placed on
- While a pause stands on a task, that task is never started: it performs no work and its record states that it is paused.
- The hold is on that task alone: the project's other queued tasks are taken and worked through their own states to their results while the pause stands, exactly as they are when no task is paused.
- The pause changes nothing about another task's state, order or report.
- Only an explicit retry, rework or restart of the paused task lifts the pause, and the task then continues from the stage the pause recorded; the engine's automatic retry schedule never lifts a pause.
- A pause standing on a task leaves that task unstarted and its record stating paused, with no work performed for it; judged by the project's own verification.
- With a task paused, the project's other queued tasks are still taken and worked through their own states to their results and are reported exactly as they are with no task paused; judged by the project's own verification.
- Retrying, reworking or restarting the paused task lifts the pause and continues the task from the stage the pause recorded, and the automatic retry schedule never lifts a pause; judged by the project's own verification.
- The project's own state names a paused task as paused and never reports the project as blocked, idle or waiting for a decision because of a pause while other queued work remains; judged by the project's own verification.

### 2. A paused task is reported as paused and an accepted handover resumes its source
- The project's own state names a paused task as paused and never describes the project as blocked, idle or waiting for a decision because of that pause while other queued work remains.
- A paused task stays visible in the project's own task list with its paused state, and work that is running, in review or finished is reported in those states as it is today.
- When the task a handover created is accepted, the source task that was paused pending that handover leaves the paused state and becomes eligible to run again, continuing from the stage the pause recorded.
- While the handed-over task is not accepted, its paused source stays paused.
- A source that was resumed by hand, or cancelled, before the handed-over task is accepted is not disturbed by that acceptance.
- A paused task is present in the project's own task list in its paused state while running, in-review and finished work is reported in those states as today; judged by the project's own verification.
- Accepting the task a handover created returns its paused source to work, continuing from the stage the pause recorded, with no manual step; judged by the project's own verification.
- While the handed-over task is not accepted its paused source stays paused, and a source already resumed by hand or cancelled is not disturbed when the handed-over task is accepted; judged by the project's own verification.
- The engine's behaviour description presents one pause semantics with no passage stating that a paused task holds the project's queue back; judged by reading the text.

### 3. Description, audit and verification state the same pause semantics and stay green
- The engine's own behaviour description states one pause semantics consistently — never started while paused, the project's other queued tasks keep running and are reported as today, the project's state reports the paused task as paused, and an accepted handover resumes its paused source — and contains no passage saying that a paused task holds the project's queue back.
- The delivery audit of that behaviour states the same pause semantics and no longer records a paused task as keeping its project from advancing.
- The project's verification exercises each pause behaviour stated here and contains no check that asserts a paused task holds the project's queue back.
- The project's verification passes with the change, and no existing check is removed, skipped or weakened to make it pass.
- The delivery audit of that behaviour presents the same pause semantics and no longer records a paused task as keeping its project from advancing; judged by reading the text.
- The project's verification exercises each pause behaviour stated here and contains no check asserting that a paused task holds the project's queue back; judged by reading the checks together with the passing verification.
- The project's verification passes with the change and no existing check was removed, skipped or weakened; judged by the passing verification together with a reading of the checks.

## End-to-end Scope

—

## Scope Boundaries

- A per-task pause that stops only the task it is placed on
- The project's own state and task list reporting a paused task as paused while the rest of the queue is unaffected
- An accepted handover returning its paused source task to work
- Aligning the engine's behaviour description, that behaviour's delivery audit and the verification on the same pause semantics
- Keeping the project's verification green with that change
- Changing how pausing the whole engine behaves
- Changing how the release handles a task that is still paused when the release reaches its audit
- Changing how tasks that are not paused are reported today
- Adding a new command or operation to the engine's command surface
- Marking a paused task as finished, failed or cancelled
- Changing anything outside this repository

## Risks

- Existing checks may already assert the opposite behaviour, that a paused task holds the project back; they must be replaced by checks of the requested behaviour without weakening any other check, or the verification goes red or the requirement is silently dropped.
- The delivery audit currently records the opposite outcome as a closed difference; correcting it must align the audit to the announced behaviour instead of reading as removal of an announced behaviour.
- Returning a paused source to work automatically could restart work the owner no longer wants if the source was paused for a different reason; only a source recorded as paused pending that specific handover may be returned to work.
- A handover can outlive its source — the source may be resumed by hand or cancelled before the handed-over task is accepted — and acceptance must leave that source alone.
- If the precedence between reporting running work and reporting a paused task is wrong, the project's state could report the wrong work as happening.
- This change is proven by the project's own verification only; the full declared end-to-end set still runs once for the release, and any regression it finds there counts as a release defect.
- A pause on a task whose requirements were later marked cancelled must not return that task to work; the cancel rules win over the handover resume.

## Open Questions

- None.

## Assumptions

- The pause in question is the hold placed on a single task; pausing the whole engine so that no new work starts is a separate operation outside this task.
- 'Reported as they are today' means the states and reporting of tasks that are not paused stay exactly as they are now.
- 'Accepted' means the task reached its accepted final state after its own checks, an independent review and acceptance.
- Automatic retries do not lift a pause; only an explicit retry, rework or restart of that task does, which is what the engine already states.
- The precedence between reporting running work and reporting a paused task stays as today: a project with work actually running reports that running work, and the pause is still readable in the project's task list.
- Documentation consistency is judged by a person reading it, and the behaviour itself is proven by the project's verification without any check reading a documentation text.
- The engine's existing retry, rework and restart operations remain the only manual ways to lift a pause; acceptance of the handed-over task is the only automatic way one is lifted.
- Only a source recorded as paused pending that specific handover is returned to work by that acceptance.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- AGENTS.md
- FORGEL.md
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification: a pause holds only the task it is placed on, the project state reports the paused task as paused without blocking the queue, an accepted handover resumes its paused source, and the behaviour description, its audit and the verification state the same pause semantics.
- 1.1.0 — grouped requirements and acceptance into three cohesive work packages, each covering at most four acceptance criteria; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions; kept documentation consistency as a review-only judgement.
