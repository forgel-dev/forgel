# Task Spec: Remove task acceptance completely from the engine and re-point the declared real-terminal acceptance scenario

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove task acceptance completely from the engine and re-point the declared real-terminal acceptance scenario |
| Project | — |
| Task | `20261230214302_remove-task-acceptance-completely-from-t` |
| Plan | `20261230205816_remove-task-acceptance-everywhere-in-the` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-30T21:43:02+00:00 |
| Source | Plan `20261230205816_remove-task-acceptance-everywhere-in-the` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine still carries the remains of a separate task-acceptance decision the product no longer has. Review is already the last stage of a task, yet the engine still offers an accept action on its surfaces, still records an acceptance decision and its events, still resumes a task into an acceptance stage, still runs legacy handling that settled tasks parked for an acceptance decision and reconciled previously accepted tasks, still reports acceptance in its cost report and diagnostics, still describes accepting a task to the models, still shows it in help and in current documentation, and still declares a real-terminal client scenario whose criterion asserts an acceptance outcome that no longer exists. The owner decided that task acceptance is removed completely, with no compatibility window and with no migration of old acceptance state.

**Outcome:** The engine performs, records, resumes, reports and advertises no separate task-acceptance decision on any surface: nothing offers or describes accepting a task; no acceptance decision is recorded, queried or reported; a resumed task never resumes into an acceptance stage; the handling built only for the removed acceptance stage is gone and old acceptance state is left untouched and unmigrated; review remains the last stage and sending work back for rework still works everywhere it worked before; the declared real-terminal client scenario that drove accepting a task keeps its declared name and its place in the declared set and is re-pointed to an outcome verifiable at every step — asking to accept a task is not carried out and no acceptance is recorded; and the repository's own checks plus the two declared real-terminal scenarios this change touches pass with nothing else weakened or deleted.

## Product Intent

A clean, truthful surface for the public launch: what the product presents is exactly what it does. Review is the last stage of a task, accepting a task does not exist, sending work back stays, and everything the owner reads — help, command reference, published API documentation, current product documentation, diagnostics and reports — says the same thing as the behaviour.

## User Experience

An owner who reads the engine's help, command reference, API documentation or current product documentation learns that a task is finished when its independent review passes, that there is no acceptance step and no acceptance command, and that work can still be sent back for rework with a stated reason. Anyone who asks the engine to accept a task is told the engine does not do that; nothing is recorded and the task is left exactly as it was. The cost report shows spend per stage and per generation and no acceptance counts. In a real terminal, asking the client to accept a finished task produces no acceptance outcome and records nothing, while sending the same finished task back with a reason still returns it to implementation with that reason readable.

## Roadmap

—

## Goals

- The engine no longer performs, records, resumes, queries, reports or advertises a task-acceptance decision on any surface.
- Review is the single last stage of a task, both in behaviour and in everything the product says about itself.
- Sending work back for rework keeps working everywhere, unchanged.
- Legacy handling that existed only for the removed acceptance stage is gone, and old acceptance state is left untouched without migration.
- Models are never told, offered or shown that accepting a task exists, at any stage.
- A real-terminal run proves that asking the client to accept a task is not carried out and records nothing, while the rework scenario still succeeds, without the scenario disappearing from the declared set.
- No other behaviour, check or documentation meaning is collateral damage.

## Non-Goals

- Removing deploy and cleaning the obsolete command layer (dead console commands, completions, advertised actions that do not exist, handling of unknown operations) — recorded as later releases of the same request.
- Changing the client repository: its own accept command and its local refusal of an accept request belong to other tasks of this release, and this task neither modifies that repository nor depends on its changes.
- Migrating, rewriting or deleting acceptance state already recorded in existing projects, and providing any compatibility window.
- Changing acceptance criteria as task content, the meaning of acceptance criteria, release approval and rejection gates, reconciliation decisions, file-proposal accept/reject decisions, or the acceptance role of a separate end-to-end repository.
- Rewriting historical records: recorded product decisions, past release records, changelog entries and past audit snapshots stay as they are.
- A full documentation rewrite; only help text, command documentation, API documentation and current product documentation are brought into line with delivered behaviour.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The proposed Forgel Code command set is approved, including rework and excluding task acceptance. | Owner request, Decisions section (D-163) |
| — | Remove task acceptance everywhere; keep rework. | Owner request, Decisions section and section 4.1 (D-164) |
| — | Remove legacy acceptance support completely, with no compatibility window; old acceptance state is not migrated. | Owner request, Decisions section and section 4.1 (D-165) |
| — | Review is the last stage: a task whose independent review passes is done; there is no separate acceptance state, owner sign-off, acceptance policy or acceptance gate. | Recorded owner instruction 'Review is the last stage' (PLAN.md D-120, FORGEL.md, AGENTS.md) |
| — | This is one request covering the current engine repository and the Forgel Code client repository; the engine may be changed where the configured experience requires it. | Owner request, opening paragraph (D-174) and the standing permission recorded as D-121/D-141 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log (D-123), matching the recorded owner rule D-106 |
| — | End-to-end rules are binding: every scenario has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios or groups with a cost proportionate to the goal. | User decision log (D-122) |

## Functional Requirements

- **FR-1**: No engine surface (interactive console, chat surface, scriptable command surface, daemon operation surface) performs a task-acceptance decision: a request to accept a task is refused as an action the engine does not have and leaves the task unchanged.
- **FR-2**: Review remains the last stage of a task: a task whose independent review passes is finished, and sending work back for rework with a stated reason stays available on every surface that offered it, returning the task to implementation with that reason recorded.
- **FR-3**: No acceptance decision is recorded against a task, no acceptance event is recorded, no task history gains an acceptance stage, and the engine never reports a task as accepted.
- **FR-4**: No engine surface, report or view queries, aggregates or reports a task-acceptance decision.
- **FR-5**: The handling built only for the removed acceptance stage is gone: nothing completes a task parked for an acceptance decision, reconciles a task carrying a previously recorded acceptance, resumes a task into an acceptance stage, or records an acceptance decision or acceptance event.
- **FR-6**: Acceptance state already recorded in a project is left exactly as it is — not migrated, rewritten or deleted — and yields no acceptance outcome, report, event or stage.
- **FR-7**: Removing that legacy handling changes no other task behaviour: tasks are still recovered, retried, reworked, resumed and completed as before.
- **FR-8**: The cost report contains no acceptance section — no acceptance count and no per-decision lines — and its own description does not promise task acceptance, while cost by stage and by generation stay.
- **FR-9**: Diagnostic output advertises no acceptance step, names only stages that exist, and shows no unfilled acceptance placeholder.
- **FR-10**: The local console no longer treats a finished task as accepted and no longer offers that action; a finished task is reported as finished after its review, and the console's greeting, help and outcome wording contains no acceptance of a task.
- **FR-11**: The action set offered to the chat agent contains no accept action, its instructions neither list nor describe nor give an example of accepting a task, and the catalogue of operations describes a task's process as ending at review; rework stays declared and handled.
- **FR-12**: The deciding agent's allowed operations contain no accept operation at any stage, so accepting a task is never offered or chosen, while rework stays allowed and is still carried out.
- **FR-13**: The process description delivered to models presents review as the last stage of a task and no longer states that any role accepts a task or that acceptance is a stage of a task.
- **FR-14**: Help, the command reference, the published API documentation and the current product documentation present review as the last stage of a task, list no acceptance action, carry no acceptance command, acceptance step or acceptance wording for tasks, and name only commands that actually exist.
- **FR-15**: Recorded product decisions, past release records, changelog entries and past audit snapshots are left unchanged as history.
- **FR-16**: The declared real-terminal scenario that drove accepting a finished task from the client keeps its declared name and its place in the declared set, is not deleted, and is re-pointed to an outcome verifiable at every step: the request to accept a task is not carried out, no acceptance outcome is reported, no acceptance is recorded, the task keeps its status, finish moment and history, and the engine's reported view of the task shows no acceptance action and no acceptance stage.
- **FR-17**: That re-pointed scenario's criterion holds both with the client as it stands today and with a client that refuses the request itself, and the declared scenario that sends a finished task back for rework at the same point still succeeds in the same run.
- **FR-18**: Both scenarios run the real product stack in a real terminal, each starting from a fully reset state so that no scenario's order can change any outcome, and both fail when the behaviour regresses.
- **FR-19**: Checks that asserted acceptance now assert the removed behaviour; no check outside that behaviour is deleted, skipped or weakened.

## User Stories

- As an owner reading the engine's help or documentation, I want to be told that a task is finished when its review passes and that there is no acceptance step or acceptance command, so that what the product says matches what it does.
- As a caller that used to ask the engine to accept a task, I want that request refused and to change nothing, so that a task's state can never be altered by a decision the product no longer has.
- As an owner, I want to keep sending finished work back for rework with a stated reason, so that removing acceptance costs me no working control.
- As an owner of a project created before this removal, I want my old records left alone rather than migrated behind my back.
- As a reviewer of this change, I want the declared real-terminal scenario to keep its name and prove step by step that asking to accept a task does nothing, so that nothing disappears from the declared set and no evidence is faked.

## Acceptance Criteria

- **AC-1**: Judged by the repository's own checks: a request to accept a task on each engine surface is refused as an action the engine does not have, and the task's status, finish moment, history and recorded result are unchanged afterwards.
- **AC-2**: Judged by the repository's own checks: sending a finished task back for rework with a stated reason still returns it to implementation with that reason recorded, on every surface that offered it.
- **AC-3**: Judged by the repository's own checks: a task whose review passes finishes with no acceptance decision recorded and no acceptance event, and no task history ever contains an acceptance stage.
- **AC-4**: Judged by the repository's own checks: no engine surface, report or view returns an acceptance decision or reports a task as accepted.
- **AC-5**: Judged by the repository's own checks: no runtime pass completes a task parked for an acceptance decision, reconciles a previously accepted task, resumes a task into an acceptance stage, or records an acceptance decision or acceptance event.
- **AC-6**: Judged by the repository's own checks: a project whose stored tasks already carry an old acceptance record is left untouched and yields no acceptance outcome, report, event or stage.
- **AC-7**: Judged by the repository's own checks: recovery, retry, rework, resume and completion of a task behave as before everywhere outside the removed acceptance handling.
- **AC-8**: Judged by the repository's own checks: the cost report carries no acceptance count, no per-decision lines and no promise of task acceptance, and still reports cost by stage and by generation.
- **AC-9**: Judged by the repository's own checks: diagnostic output reports the pipeline without an acceptance step and without an unfilled acceptance placeholder.
- **AC-10**: Judged by the repository's own checks: the local console reports a finished task as finished after its review and never as accepted, and its greeting, help and outcome wording contains no acceptance of a task.
- **AC-11**: Judged by the repository's own checks: the action set and instructions handed to the chat agent contain no accept action, no description and no example of accepting a task, describe a task's process as ending at review, and still declare and handle rework.
- **AC-12**: Judged by the repository's own checks: no allowed operation of the deciding agent at any stage is an accept operation, and rework still returns work to implementation.
- **AC-13**: Judged by the repository's own checks: the process description delivered to models states review as the last stage and contains no statement that a role accepts a task or that acceptance is a stage of a task.
- **AC-14**: Judged by reading the text: help, the command reference, the published API documentation and the current product documentation state review as the last stage, list no acceptance action, contain no acceptance command, step or wording for tasks, and name only commands that exist.
- **AC-15**: Judged by reading the text: recorded product decisions, past release records, changelog entries and past audit snapshots are unchanged.
- **AC-16**: Judged by the declared real-terminal run: under its existing declared name the scenario shows that asking the client to accept a finished task is not carried out, no acceptance outcome appears on the terminal, no acceptance is recorded, and the task keeps its status, finish moment and history.
- **AC-17**: Judged by the declared real-terminal run: in the same run the engine's reported view of the task shows no acceptance action and no acceptance stage, and sending the same finished task back with a stated reason succeeds and leaves it waiting for implementation with that reason readable.
- **AC-18**: Judged by the declared real-terminal run: the re-pointed scenario starts from a fully reset state, gives the same outcome whatever the order of the scenarios, and fails when the behaviour regresses.
- **AC-19**: Judged by the repository's own checks: those checks are green and none outside the removed acceptance behaviour has been deleted, skipped or weakened.

## Work Packages

### 1. Acceptance decision removed from the engine's surfaces, review kept as the last stage, rework kept working
- No engine surface (interactive console, chat surface, scriptable command surface, daemon operation surface) performs a task-acceptance decision: a request to accept a task is refused as an action the engine does not have and leaves the task unchanged.
- Review remains the last stage of a task: a task whose independent review passes is finished, and sending work back for rework with a stated reason stays available on every surface that offered it, returning the task to implementation with that reason recorded.
- Judged by the repository's own checks: a request to accept a task on each engine surface is refused as an action the engine does not have, and the task's status, finish moment, history and recorded result are unchanged afterwards.
- Judged by the repository's own checks: sending a finished task back for rework with a stated reason still returns it to implementation with that reason recorded, on every surface that offered it.

### 2. No acceptance decision, acceptance event, acceptance stage or acceptance report anywhere in the engine
- No acceptance decision is recorded against a task, no acceptance event is recorded, no task history gains an acceptance stage, and the engine never reports a task as accepted.
- No engine surface, report or view queries, aggregates or reports a task-acceptance decision.
- Judged by the repository's own checks: a task whose review passes finishes with no acceptance decision recorded and no acceptance event, and no task history ever contains an acceptance stage.
- Judged by the repository's own checks: no engine surface, report or view returns an acceptance decision or reports a task as accepted.

### 3. Legacy acceptance handling removed and old acceptance state left untouched without migration
- The handling built only for the removed acceptance stage is gone: nothing completes a task parked for an acceptance decision, reconciles a task carrying a previously recorded acceptance, resumes a task into an acceptance stage, or records an acceptance decision or acceptance event.
- Acceptance state already recorded in a project is left exactly as it is — not migrated, rewritten or deleted — and yields no acceptance outcome, report, event or stage.
- Removing that legacy handling changes no other task behaviour: tasks are still recovered, retried, reworked, resumed and completed as before.
- Judged by the repository's own checks: no runtime pass completes a task parked for an acceptance decision, reconciles a previously accepted task, resumes a task into an acceptance stage, or records an acceptance decision or acceptance event.
- Judged by the repository's own checks: a project whose stored tasks already carry an old acceptance record is left untouched and yields no acceptance outcome, report, event or stage.
- Judged by the repository's own checks: recovery, retry, rework, resume and completion of a task behave as before everywhere outside the removed acceptance handling.

### 4. Cost report, diagnostics and local console speak only of the stages that exist
- The cost report contains no acceptance section — no acceptance count and no per-decision lines — and its own description does not promise task acceptance, while cost by stage and by generation stay.
- Diagnostic output advertises no acceptance step, names only stages that exist, and shows no unfilled acceptance placeholder.
- The local console no longer treats a finished task as accepted and no longer offers that action; a finished task is reported as finished after its review, and the console's greeting, help and outcome wording contains no acceptance of a task.
- Judged by the repository's own checks: the cost report carries no acceptance count, no per-decision lines and no promise of task acceptance, and still reports cost by stage and by generation.
- Judged by the repository's own checks: diagnostic output reports the pipeline without an acceptance step and without an unfilled acceptance placeholder.
- Judged by the repository's own checks: the local console reports a finished task as finished after its review and never as accepted, and its greeting, help and outcome wording contains no acceptance of a task.

### 5. Model-facing material offers no acceptance action, no acceptance instruction and no acceptance stage
- The action set offered to the chat agent contains no accept action, its instructions neither list nor describe nor give an example of accepting a task, and the catalogue of operations describes a task's process as ending at review; rework stays declared and handled.
- The deciding agent's allowed operations contain no accept operation at any stage, so accepting a task is never offered or chosen, while rework stays allowed and is still carried out.
- The process description delivered to models presents review as the last stage of a task and no longer states that any role accepts a task or that acceptance is a stage of a task.
- Judged by the repository's own checks: the action set and instructions handed to the chat agent contain no accept action, no description and no example of accepting a task, describe a task's process as ending at review, and still declare and handle rework.
- Judged by the repository's own checks: no allowed operation of the deciding agent at any stage is an accept operation, and rework still returns work to implementation.
- Judged by the repository's own checks: the process description delivered to models states review as the last stage and contains no statement that a role accepts a task or that acceptance is a stage of a task.

### 6. Help, command reference, published API documentation and current product documentation match the delivered behaviour while history stays history
- Help, the command reference, the published API documentation and the current product documentation present review as the last stage of a task, list no acceptance action, carry no acceptance command, acceptance step or acceptance wording for tasks, and name only commands that actually exist.
- Recorded product decisions, past release records, changelog entries and past audit snapshots are left unchanged as history.
- Judged by reading the text: help, the command reference, the published API documentation and the current product documentation state review as the last stage, list no acceptance action, contain no acceptance command, step or wording for tasks, and name only commands that exist.
- Judged by reading the text: recorded product decisions, past release records, changelog entries and past audit snapshots are unchanged.

### 7. The declared real-terminal acceptance scenario keeps its name and is re-pointed to a verifiable outcome, with the rework scenario still passing
- The declared real-terminal scenario that drove accepting a finished task from the client keeps its declared name and its place in the declared set, is not deleted, and is re-pointed to an outcome verifiable at every step: the request to accept a task is not carried out, no acceptance outcome is reported, no acceptance is recorded, the task keeps its status, finish moment and history, and the engine's reported view of the task shows no acceptance action and no acceptance stage.
- That re-pointed scenario's criterion holds both with the client as it stands today and with a client that refuses the request itself, and the declared scenario that sends a finished task back for rework at the same point still succeeds in the same run.
- Both scenarios run the real product stack in a real terminal, each starting from a fully reset state so that no scenario's order can change any outcome, and both fail when the behaviour regresses.
- Judged by the declared real-terminal run: under its existing declared name the scenario shows that asking the client to accept a finished task is not carried out, no acceptance outcome appears on the terminal, no acceptance is recorded, and the task keeps its status, finish moment and history.
- Judged by the declared real-terminal run: in the same run the engine's reported view of the task shows no acceptance action and no acceptance stage, and sending the same finished task back with a stated reason succeeds and leaves it waiting for implementation with that reason readable.
- Judged by the declared real-terminal run: the re-pointed scenario starts from a fully reset state, gives the same outcome whatever the order of the scenarios, and fails when the behaviour regresses.

### 8. Repository checks follow the removed behaviour without weakening any other check
- Checks that asserted acceptance now assert the removed behaviour; no check outside that behaviour is deleted, skipped or weakened.
- Judged by the repository's own checks: those checks are green and none outside the removed acceptance behaviour has been deleted, skipped or weakened.

## End-to-end Scope

—

## Scope Boundaries

- Removal of the task-acceptance decision from every engine surface: interactive console, chat surface, scriptable command surface and the daemon operation surface.
- Removal of task-acceptance recording and reporting: the acceptance decision on a task, acceptance events, acceptance queries and the acceptance section of the cost report.
- Removal of the handling built only for the removed acceptance stage: completing tasks parked for an acceptance decision, reconciling tasks carrying a previously recorded acceptance, resuming a task into an acceptance stage, and the leftover acceptance-decision handling.
- Diagnostics and the local console: pipeline wording, the completion view and help wording.
- Model-facing material: the chat agent's action set, its instructions, the deciding agent's allowed operations and the process description delivered to models.
- Help, the command reference, the published API documentation and the current product documentation of the engine.
- The declared real-terminal scenario that drove accepting a task from the client, kept under its declared name and place and re-pointed in place to a step-by-step verifiable outcome, together with the declared rework scenario.
- Checks that asserted the removed behaviour, brought in line with it.
- Removing deploy and cleaning the obsolete command layer (dead console commands, completions, advertised actions that do not exist, handling of unknown operations) — recorded as later releases of the same request.
- Changing the client repository: its own accept command and its local refusal of an accept request belong to other tasks of this release, and this task neither modifies that repository nor depends on its changes.
- Migrating, rewriting or deleting acceptance state already recorded in existing projects, and providing any compatibility window.
- Changing acceptance criteria as task content, the meaning of acceptance criteria, release approval and rejection gates, reconciliation decisions, file-proposal accept/reject decisions, or the acceptance role of a separate end-to-end repository.
- Rewriting historical records: recorded product decisions, past release records, changelog entries and past audit snapshots stay as they are.
- A full documentation rewrite; only help text, command documentation, API documentation and current product documentation are brought into line with delivered behaviour.

## Risks

- Removing acceptance touches many checks, instructions, help texts and documents at once; the main failure mode is weakening or deleting checks instead of removing only what described the removed feature.
- The deciding agent's current accept operation falls through to a default branch that returns work to implementation; removing it carelessly could leave an accept request silently producing a different decision, or break the rework path. Accepting must change nothing and rework must keep working.
- Dropping the handling that completed tasks parked for an acceptance decision means a task already parked in that state is no longer settled by the runtime; an explicit retry, re-review or controlling-agent decision is needed. The owner forbids a compatibility window, so such a task must be left visibly as it is rather than settled silently.
- The word acceptance is overloaded in this product (criteria, reconciliation, file proposals, release gates, the separate end-to-end acceptance repository). Over-broad removal would break those unrelated meanings.
- Because documentation is judged by reading it, a stale acceptance mention can survive; every help text, command reference, API description and current document has to be read, not only searched.
- The re-pointed scenario must pass with the client as it is now (which still forwards an accept request) and with the client after its own change (which refuses it locally); a criterion tied to only one of those paths would fail in the other and force the scenario to be declared twice.
- The engine's task action surface changes before the client does, so the client's accept command is broken in between; this ordering is expected and must not be worked around by keeping an acceptance path in the engine.
- Two later releases of the same request touch the same behaviour areas (deploy removal and command-layer cleanup); straying into them now blurs ownership and creates avoidable collisions.

## Open Questions

- None.

## Assumptions

- Task acceptance means the separate owner decision to accept a task (or to reject it as an acceptance decision). Acceptance criteria as task content and in specifications, the meaning of acceptance criteria, release approval and rejection gates, reconciliation decisions, file-proposal accept/reject decisions and the acceptance role of a separate end-to-end repository are different things and stay.
- The engine's task action that returns work to implementation is the rework path and stays; only accepting a task is removed from that action set.
- The deciding agent is the agent that chooses a runtime operation at a failed, paused, blocked or dependent stage; the chat agent is the agent that answers the owner and routes requests.
- Current product documentation means the engine's user-facing documentation as it stands today; recorded decisions, past release records, changelog entries and past audit snapshots are history and are not rewritten.
- The re-pointed scenario is judged on the recorded state of the task and the engine's reported view of it, plus the terminal not reporting an acceptance outcome; the accept request may be refused by the engine or, after the later client task, by the client itself, so the criterion is stated on the outcome both paths share.
- Old acceptance records may exist in projects created before this removal; they stay exactly as recorded, are never read into a decision, report or event, and are never migrated.
- The declared scenario's existing name and its position in the declared set are kept exactly, so no other task of the release owns the same declaration.
- The two real-terminal scenarios this task touches are already part of the declared end-to-end set, and the rest of that set is left to the release audit.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md
- README.md
- docs/daemon-api.md
- docs/engine-behaviour.md
- tests/e2e/README.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification of the engine-side removal of task acceptance and the re-pointing of the declared real-terminal acceptance scenario (release 1 of the request).
- 1.0.1 — grouped the requirements and acceptance criteria into eight cohesive work packages of at most four acceptance criteria each, with integer indices.
- 1.0.2 — gave every work package a title and removed remaining implementation wording from requirements, acceptance, constraints, goals, stories, risks and assumptions.
- 1.0.3 — reworded the documentation constraint so documentation is stated as text judged by reading it, and kept the state of old acceptance records out of implementation wording.
