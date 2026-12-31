# Agent Run: Remove task acceptance completely from the engine and re-point the declared real-terminal acceptance scenario

- Task: `20261230214302_remove-task-acceptance-completely-from-t`
- Status: `done`
- Repository: `main`
- Steps: 282
- Finished: 2026-12-31T04:56:50+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The local refusal is marked on the router Reply so a self-explanatory usage error is never sent to the model to explain; other failed replies keep the existing explanation behaviour.
- The recorded direct baseline for the doctor probe was updated to the engine's current output instead of masking host tool lines, which was one of the two options the reviewer named.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 282
- Estimated input tokens (all calls): 62108059
- Provider input/output tokens: 75250804 / 233187
- Provider cache hit/miss tokens: 74457600 / 793204
- Estimated prompt at the end: 106274 tokens
- State: not needed

## Specification (`docs/program/specs/20261230214302_remove-task-acceptance-completely-from-t.md`)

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


## Summary

Addressed the remaining reviewer failures and kept the earlier acceptance-removal work intact.

1. Local console refusal of `/task accept`: the router already returned the `/task` usage for an unavailable action, but `CommandRouter.handle` handed any failed reply to the chat agent to explain, which made a real model call when a credential was configured. `Reply` now carries an `explain` flag (default true); the `/task` unknown-action usage reply sets it false, so the console refuses `/task accept <task>` locally, states the offered actions (`cancel|retry|review`), records nothing and leaves the task unchanged whether or not a model credential is configured. `test_the_console_refuses_a_task_accept_request` now runs with a scripted agent attached and asserts the refusal makes zero model requests; verified also with a fake `FORGEL_MODEL_API_KEY` in the environment.

2. Doctor baseline for forwarded-vs-direct parity: the recorded doctor probe in `tests/fixtures/daemon_command_baseline.json` still carried the removed `accept={accept}` placeholder. It now records the engine's current output (`task pipeline qa=on, review=on`), and both the direct and forwarded probes match it without weakening or skipping the check.

Verification: the declared task test command (16 modules, 476 tests) passed; `tests.test_command_forwarding` passed (24 tests); the full `python3 -m unittest discover -s tests` passed (2794 tests, 0 failures, 0 skipped) on the final run.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `docs/daemon-api.md`
- `docs/engine-behaviour.md`
- `environment.yaml`
- `src/forgel/agent.py`
- `src/forgel/chat.py`
- `src/forgel/client.py`
- `src/forgel/client_cli.py`
- `src/forgel/console.py`
- `src/forgel/control_flow.py`
- `src/forgel/costs.py`
- `src/forgel/daemon.py`
- `src/forgel/escalation_routing.py`
- `src/forgel/ledger.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/release_train.py`
- `src/forgel/runtime_model.py`
- `src/forgel/task_review.py`
- `src/forgel/tasks.py`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/fixtures/daemon_command_baseline.json`
- `tests/test_agent_native.py`
- `tests/test_chat_router.py`
- `tests/test_client.py`
- `tests/test_client_terminal_decisions.py`
- `tests/test_console.py`
- `tests/test_controller.py`
- `tests/test_controller_native.py`
- `tests/test_costs.py`
- `tests/test_daemon.py`
- `tests/test_daemon_api.py`
- `tests/test_doctor.py`
- `tests/test_escalation_routing.py`
- `tests/test_runtime_model.py`
- `tests/test_storage_sessions.py`
- `tests/test_task_review.py`
- `tests/test_tasks.py`

## Commands

- `["python3", "-m", "compileall", "-q", "src/forgel", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["python3", "-m", "py_compile", "src/forgel/ledger.py", "src/forgel/tasks.py", "src/forgel/task_review.py", "src/forgel/costs.py", "src/forgel/console.py", "src/forgel/client.py", "src/forgel/client_cli.py", "src/forgel/control_flow.py", "src/forgel/agent.py", "src/forgel/runtime_model.py", "src/forgel/daemon.py", "src/forgel/release_train.py", "tests/e2e/run_client_terminal_e2e.py"]` → exit 2
- `["python3", "-m", "unittest", "tests.test_cost_report"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_costs", "tests.test_doctor", "tests.test_controller", "tests.test_controller_native"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "tests.test_console", "tests.test_storage_sessions", "tests.test_runtime_model", "tests.test_escalation_routing", "tests.test_client_terminal_decisions"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_task_review", "tests.test_tasks", "tests.test_daemon", "tests.test_chat_router", "tests.test_agent_native"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_terminal_decisions", "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "tests.test_chat_router"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_release_train", "tests.test_runtime_ops", "tests.test_ledger", "tests.test_pipeline_settle"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "tests.test_console", "tests.test_storage_sessions", "tests.test_runtime_model", "tests.test_escalation_routing", "tests.test_client_terminal_decisions", "tests.test_i18n"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_agent", "tests.test_client_terminal_gate", "tests.test_client_terminal_remote", "tests.test_client_terminal_verify", "tests.test_activity_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_runtime_model"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client", "tests.test_console", "tests.test_storage_sessions", "tests.test_escalation_routing", "tests.test_i18n"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_runtime_model"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_decisions", "tests.test_controller", "tests.test_controller_native", "tests.test_costs", "tests.test_doctor"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review", "tests.test_daemon", "tests.test_tasks", "tests.test_escalation_routing"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request", "tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent_native", "tests.test_chat_router", "tests.test_client", "tests.test_client_terminal_decisions", "tests.test_console", "tests.test_controller", "tests.test_controller_native", "tests.test_costs", "tests.test_daemon", "tests.test_daemon_api", "tests.test_doctor", "tests.test_escalation_routing", "tests.test_runtime_model", "tests.test_storage_sessions", "tests.test_task_review", "tests.test_tasks"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "tests.test_client_terminal_decisions", "tests.test_console", "tests.test_costs", "tests.test_daemon", "tests.test_tasks", "tests.test_task_review"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent_native", "tests.test_chat_router", "tests.test_client", "tests.test_client_terminal_decisions", "tests.test_console", "tests.test_controller", "tests.test_controller_native", "tests.test_costs", "tests.test_daemon", "tests.test_daemon_api", "tests.test_doctor", "tests.test_escalation_routing", "tests.test_runtime_model", "tests.test_storage_sessions", "tests.test_task_review", "tests.test_tasks"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent_native", "tests.test_chat_router", "tests.test_client", "tests.test_client_terminal_decisions", "tests.test_console", "tests.test_controller", "tests.test_controller_native", "tests.test_costs", "tests.test_daemon", "tests.test_daemon_api", "tests.test_doctor", "tests.test_escalation_routing", "tests.test_runtime_model", "tests.test_storage_sessions", "tests.test_task_review", "tests.test_tasks"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_escalation_routing"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent_native", "tests.test_chat_router", "tests.test_client", "tests.test_client_terminal_decisions", "tests.test_console", "tests.test_controller", "tests.test_controller_native", "tests.test_costs", "tests.test_daemon", "tests.test_daemon_api", "tests.test_doctor", "tests.test_escalation_routing", "tests.test_runtime_model", "tests.test_storage_sessions", "tests.test_task_review", "tests.test_tasks"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent_native", "tests.test_chat_router", "tests.test_client", "tests.test_client_terminal_decisions", "tests.test_console", "tests.test_controller", "tests.test_controller_native", "tests.test_costs", "tests.test_daemon", "tests.test_daemon_api", "tests.test_doctor", "tests.test_escalation_routing", "tests.test_runtime_model", "tests.test_storage_sessions", "tests.test_task_review", "tests.test_tasks"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent_native", "tests.test_chat_router", "tests.test_client", "tests.test_client_terminal_decisions", "tests.test_console", "tests.test_controller", "tests.test_controller_native", "tests.test_costs", "tests.test_daemon", "tests.test_daemon_api", "tests.test_doctor", "tests.test_escalation_routing", "tests.test_runtime_model", "tests.test_storage_sessions", "tests.test_task_review", "tests.test_tasks"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent_native", "tests.test_chat_router", "tests.test_client", "tests.test_client_terminal_decisions", "tests.test_console", "tests.test_controller", "tests.test_controller_native", "tests.test_costs", "tests.test_daemon", "tests.test_daemon_api", "tests.test_doctor", "tests.test_escalation_routing", "tests.test_runtime_model", "tests.test_storage_sessions", "tests.test_task_review", "tests.test_tasks"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request", "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_doctor"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request", "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline"]` → exit 0
- `["env", "FORGEL_MODEL_API_KEY=dummy", "FORGEL_MODEL_BASE_URL=http://127.0.0.1:9", "python3", "-m", "unittest", "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request", "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework"]` → exit 0
- `["env", "FORGEL_MODEL_API_KEY=dummy", "FORGEL_MODEL_BASE_URL=http://127.0.0.1:9", "python3", "-m", "unittest", "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent_native", "tests.test_chat_router", "tests.test_client", "tests.test_client_terminal_decisions", "tests.test_console", "tests.test_controller", "tests.test_controller_native", "tests.test_costs", "tests.test_daemon", "tests.test_daemon_api", "tests.test_doctor", "tests.test_escalation_routing", "tests.test_runtime_model", "tests.test_storage_sessions", "tests.test_task_review", "tests.test_tasks"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_lock.DaemonLockTest.test_sigint_stops_the_daemon_and_releases_the_lock"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_lock"]` → exit 0
- `["diff", "-rq", "tmp/baseline/src", "src"]` → exit 1
- `["diff", "-rq", "tmp/baseline/tests", "tests"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent_native", "tests.test_chat_router", "tests.test_client", "tests.test_client_terminal_decisions", "tests.test_command_forwarding", "tests.test_console", "tests.test_controller", "tests.test_controller_native", "tests.test_costs", "tests.test_daemon", "tests.test_daemon_api", "tests.test_doctor", "tests.test_escalation_routing", "tests.test_runtime_model", "tests.test_storage_sessions", "tests.test_task_review", "tests.test_tasks"]` → exit 0

## Final Test Output

```
running tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path (0.037s)
running tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available
FORGEL_TEST_EVENT {"duration": 0.037384, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041766, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported
passed tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported (0.036s)
FORGEL_TEST_EVENT {"duration": 0.035635, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them (0.034s)
running tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework
FORGEL_TEST_EVENT {"duration": 0.033699, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006696, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030554, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again
passed tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031049, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again
passed tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again (0.026s)
FORGEL_TEST_EVENT {"duration": 0.026409, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order
passed tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order (0.035s)
FORGEL_TEST_EVENT {"duration": 0.035005, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066302, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030481, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat
passed tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065149, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped
passed tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped (0.240s)
FORGEL_TEST_EVENT {"duration": 0.240209, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053313, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields
passed tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040592, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031242, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories (0.960s)
FORGEL_TEST_EVENT {"duration": 0.959693, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created
passed tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created (0.309s)
FORGEL_TEST_EVENT {"duration": 0.309387, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories
passed tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories (0.346s)
FORGEL_TEST_EVENT {"duration": 0.346365, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project
passed tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project (0.075s)
FORGEL_TEST_EVENT {"duration": 0.07532, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013441, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled
passed tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled (0.402s)
FORGEL_TEST_EVENT {"duration": 0.402042, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008309, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_help
passed tests.test_chat_router.RouterTest.test_help (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007236, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_list_and_status
passed tests.test_chat_router.RouterTest.test_list_and_status (0.012s)
running tests.test_chat_router.RouterTest.test_new_creates_a_project
FORGEL_TEST_EVENT {"duration": 0.011661, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_new_creates_a_project (0.010s)
running tests.test_chat_router.RouterTest.test_new_without_name_derives_one
FORGEL_TEST_EVENT {"duration": 0.010346, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_new_without_name_derives_one (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011109, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_pause_and_resume
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_pause_and_resume (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006478, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes
passed tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013423, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement
passed tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement (0.018s)
running tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate
FORGEL_TEST_EVENT {"duration": 0.018072, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate (0.017s)
running tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon
FORGEL_TEST_EVENT {"duration": 0.017217, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon (0.011s)
running tests.test_chat_router.RouterTest.test_staging_approval_through_chat
FORGEL_TEST_EVENT {"duration": 0.010837, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_staging_approval_through_chat (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013998, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace
passed tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011111, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_unknown_project_is_reported
passed tests.test_chat_router.RouterTest.test_unknown_project_is_reported (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009222, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release
passed tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072963, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan
passed tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan (0.229s)
FORGEL_TEST_EVENT {"duration": 0.228979, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work
passed tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067626, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103763, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062828, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059531, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure
passed tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070017, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints (0.008s)
running tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set
FORGEL_TEST_EVENT {"duration": 0.007618, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set (0.029s)
running tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language
FORGEL_TEST_EVENT {"duration": 0.029091, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012607, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause
passed tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053791, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007593, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message
passed tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062934, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012295, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065932, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014461, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text (0.011s)
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action
FORGEL_TEST_EVENT {"duration": 0.011477, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058559, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061702, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064365, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060784, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058312, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064092, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059443, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052736, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012413, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating (0.011s)
running tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent
FORGEL_TEST_EVENT {"duration": 0.011045, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent (0.011s)
running tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value
FORGEL_TEST_EVENT {"duration": 0.011214, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value (0.007s)
running tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language
FORGEL_TEST_EVENT {"duration": 0.00657, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language (0.084s)
FORGEL_TEST_EVENT {"duration": 0.083904, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work (0.015s)
running tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues
FORGEL_TEST_EVENT {"duration": 0.014742, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues (12.168s)
FORGEL_TEST_EVENT {"duration": 12.168027, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework
passed tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework (0.102s)
FORGEL_TEST_EVENT {"duration": 0.101581, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059738, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan
passed tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012596, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017609, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project", "type": "test_start"}
error: The session could not be continued: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048508, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero
error: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022013, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over
passed tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012317, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object
error: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020448, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation
passed tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037671, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument
passed tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument (0.033s)
running tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json
FORGEL_TEST_EVENT {"duration": 0.033051, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json", "type": "test_start"}
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpf5jik4ey/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpf5jik4ey/model-script.json does not exist
passed tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json (0.043s)
FORGEL_TEST_EVENT {"duration": 0.042871, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone
passed tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone (0.022s)
running tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project
FORGEL_TEST_EVENT {"duration": 0.021833, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018513, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session
passed tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session (0.044s)
FORGEL_TEST_EVENT {"duration": 0.043948, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request
passed tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025987, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_answers_a_question", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_say_answers_a_question
passed tests.test_client.ClientCommandsTest.test_say_answers_a_question (0.359s)
FORGEL_TEST_EVENT {"duration": 0.359109, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_answers_a_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds
passed tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds (0.383s)
FORGEL_TEST_EVENT {"duration": 0.382871, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself (0.026s)
FORGEL_TEST_EVENT {"duration": 0.02552, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request
passed tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request (0.546s)
FORGEL_TEST_EVENT {"duration": 0.546265, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner
[spec] task 1/1: writing
[plan] client-d276c396: 1 task(s) recorded and queued
passed tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner (1.030s)
FORGEL_TEST_EVENT {"duration": 1.030419, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope", "type": "test_start"}
error: say needs text: --text "..." or a trailing argument
passed tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope (0.021s)
running tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session
FORGEL_TEST_EVENT {"duration": 0.020659, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session (0.037s)
FORGEL_TEST_EVENT {"duration": 0.037291, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others
passed tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others (0.043s)
running tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look
FORGEL_TEST_EVENT {"duration": 0.042861, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look (0.052s)
running tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question
FORGEL_TEST_EVENT {"duration": 0.0525, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question (0.024s)
running tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker
FORGEL_TEST_EVENT {"duration": 0.023646, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031816, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project
passed tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029712, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions
passed tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041758, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031866, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on
passed tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031026, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart
passed tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023593, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release (0.028s)
running tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running
FORGEL_TEST_EVENT {"duration": 0.028179, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025916, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds (0.025s)
running tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload
FORGEL_TEST_EVENT {"duration": 0.025242, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019769, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release
passed tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023572, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_task_accept_json_is_refused_and_changes_nothing
usage: forgel task [-h] [--json] [--home HOME] [--session SESSION]
                   [--project PROJECT_FLAG] [--task TASK_ID] [--actor ACTOR]
                   [--notes NOTES] [--title TITLE] [--require REQUIRE]
                   [--accept ACCEPT] [--constraint CONSTRAINT] [--repo REPO]
                   [--test-command TEST_COMMAND]
                   [project_id] {reject,retry,cancel,add,review}
forgel task: error: argument action: invalid choice: 'accept' (choose from reject, retry, cancel, add, review)
passed tests.test_client.ClientCommandsTest.test_task_accept_json_is_refused_and_changes_nothing (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021099, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_leaves_unfinished_work_unchanged", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_task_accept_json_leaves_unfinished_work_unchanged
usage: forgel task [-h] [--json] [--home HOME] [--session SESSION]
                   [--project PROJECT_FLAG] [--task TASK_ID] [--actor ACTOR]
                   [--notes NOTES] [--title TITLE] [--require REQUIRE]
                   [--accept ACCEPT] [--constraint CONSTRAINT] [--repo REPO]
                   [--test-command TEST_COMMAND]
                   [project_id] {reject,retry,cancel,add,review}
forgel task: error: argument action: invalid choice: 'accept' (choose from reject, retry, cancel, add, review)
passed tests.test_client.ClientCommandsTest.test_task_accept_json_leaves_unfinished_work_unchanged (0.021s)
FORGEL_TEST_EVENT {"duration": 0.02105, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_leaves_unfinished_work_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason
error: task 20261231045447_add-a-health-endpoint needs --notes with the reason it is sent back
passed tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023538, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task
passed tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task (0.025s)
running tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.025346, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025936, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue
passed tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue (0.025s)
FORGEL_TEST_EVENT {"duration": 0.02476, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on
passed tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on (0.146s)
FORGEL_TEST_EVENT {"duration": 0.145983, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply
passed tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply (0.020s)
FORGEL_TEST_EVENT {"duration": 0.02024, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed
passed tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed (0.398s)
FORGEL_TEST_EVENT {"duration": 0.397922, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed", "type": "test_finish"}
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_command_choice_refusal_is_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_command_choice_refusal_is_recognised", "type": "test_start"}
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_command_choice_refusal_is_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000366, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_command_choice_refusal_is_recognised", "type": "test_finish"}
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_naming_what_is_offered_is_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_naming_what_is_offered_is_recognised", "type": "test_start"}
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_naming_what_is_offered_is_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_naming_what_is_offered_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_without_the_offered_commands_is_not_read_as_one", "type": "test_start"}
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_without_the_offered_commands_is_not_read_as_one
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_without_the_offered_commands_is_not_read_as_one (0.000s)
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_without_the_offered_commands_is_not_read_as_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_screen_without_an_exit_status_states_none", "type": "test_start"}
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_screen_without_an_exit_status_states_none
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_screen_without_an_exit_status_states_none (0.000s)
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_screen_without_an_exit_status_states_none", "type": "test_finish"}
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_successful_task_report_is_not_a_client_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_successful_task_report_is_not_a_client_refusal", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.3e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_successful_task_report_is_not_a_client_refusal", "type": "test_finish"}
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_successful_task_report_is_not_a_client_refusal (0.000s)
running tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018041, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing
passed tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing (0.021s)
running tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads
FORGEL_TEST_EVENT {"duration": 0.020629, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads (0.025s)
running tests.test_client_terminal_decisions.DecisionContractTest.test_the_rework_from_the_same_prompt_returns_the_finished_task
FORGEL_TEST_EVENT {"duration": 0.024571, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_rework_from_the_same_prompt_returns_the_finished_task", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionContractTest.test_the_rework_from_the_same_prompt_returns_the_finished_task (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015887, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_rework_from_the_same_prompt_returns_the_finished_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome", "type": "test_finish"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason (0.000s)
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome
passed tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000207, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome", "type": "test_finish"}
running tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007184, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions
passed tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002079, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions", "type": "test_finish"}
running tests.test_client_terminal_decisions.PromptRefusalTest.test_a_prompt_saying_no_offered_command_matches_is_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_prompt_saying_no_offered_command_matches_is_recognised", "type": "test_start"}
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_a_prompt_saying_no_offered_command_matches_is_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000158, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_prompt_saying_no_offered_command_matches_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_suggestion_entry_for_accept_is_recognised", "type": "test_start"}
running tests.test_client_terminal_decisions.PromptRefusalTest.test_a_suggestion_entry_for_accept_is_recognised
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_a_suggestion_entry_for_accept_is_recognised (0.000s)
running tests.test_client_terminal_decisions.PromptRefusalTest.test_an_ordinary_screen_states_no_command_matching
FORGEL_TEST_EVENT {"duration": 0.000229, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_suggestion_entry_for_accept_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_an_ordinary_screen_states_no_command_matching", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_an_ordinary_screen_states_no_command_matching", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_no_offered_command_statement_is_not_a_suggestion_entry", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_no_offered_command_statement_is_not_a_suggestion_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_prompt_refusal_is_never_a_carried_acceptance_outcome", "type": "test_start"}
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_an_ordinary_screen_states_no_command_matching (0.000s)
running tests.test_client_terminal_decisions.PromptRefusalTest.test_no_offered_command_statement_is_not_a_suggestion_entry
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_no_offered_command_statement_is_not_a_suggestion_entry (0.000s)
running tests.test_client_terminal_decisions.PromptRefusalTest.test_the_prompt_refusal_is_never_a_carried_acceptance_outcome
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_the_prompt_refusal_is_never_a_carried_acceptance_outcome (0.000s)
running tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_is_read_back_from_the_input_window
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_prompt_refusal_is_never_a_carried_acceptance_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_is_read_back_from_the_input_window", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_is_read_back_from_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_start"}
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_is_read_back_from_the_input_window (0.000s)
running tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon (1.255s)
FORGEL_TEST_EVENT {"duration": 1.254627, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine (1.697s)
FORGEL_TEST_EVENT {"duration": 1.697491, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged (1.338s)
FORGEL_TEST_EVENT {"duration": 1.338067, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input (4.207s)
FORGEL_TEST_EVENT {"duration": 4.207161, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it (2.089s)
FORGEL_TEST_EVENT {"duration": 2.088909, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it (3.914s)
FORGEL_TEST_EVENT {"duration": 3.913624, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (30.393s)
FORGEL_TEST_EVENT {"duration": 30.393082, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen (2.285s)
FORGEL_TEST_EVENT {"duration": 2.28459, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged (0.002s)
running tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing
FORGEL_TEST_EVENT {"duration": 0.00179, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing (0.636s)
FORGEL_TEST_EVENT {"duration": 0.636081, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged (0.569s)
FORGEL_TEST_EVENT {"duration": 0.568515, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon (0.314s)
FORGEL_TEST_EVENT {"duration": 0.314323, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure
passed tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure (2.694s)
FORGEL_TEST_EVENT {"duration": 2.693914, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order (0.059s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message
FORGEL_TEST_EVENT {"duration": 0.058705, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011289, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request (0.019s)
FORGEL_TEST_EVENT {"duration": 0.0195, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state (3.304s)
FORGEL_TEST_EVENT {"duration": 3.30396, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once (0.122s)
FORGEL_TEST_EVENT {"duration": 0.121595, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop
passed tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop (2.343s)
FORGEL_TEST_EVENT {"duration": 2.343479, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order (0.227s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps
FORGEL_TEST_EVENT {"duration": 0.227426, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps (0.091s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon
FORGEL_TEST_EVENT {"duration": 0.090898, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon (0.025s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs
FORGEL_TEST_EVENT {"duration": 0.024786, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012912, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one
passed tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one (0.413s)
FORGEL_TEST_EVENT {"duration": 0.412956, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character
passed tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character (0.008s)
running tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported
FORGEL_TEST_EVENT {"duration": 0.008064, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011322, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported
passed tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported (0.022s)
running tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome
FORGEL_TEST_EVENT {"duration": 0.021791, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023504, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole
passed tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole (0.015s)
running tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked
FORGEL_TEST_EVENT {"duration": 0.015475, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked (0.010s)
FORGEL_TEST_EVENT {"duration": 0.00969, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007758, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text
passed tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056237, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061534, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00781, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks
passed tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020634, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported
passed tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported (0.013s)
running tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line
FORGEL_TEST_EVENT {"duration": 0.013401, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013213, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059578, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open
passed tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059173, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer
passed tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer (0.036s)
FORGEL_TEST_EVENT {"duration": 0.035704, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged", "type": "test_start"}
running tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged
passed tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014388, "status": "passed", "test": "tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output", "type": "test_start"}
running tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output
passed tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output (0.008s)
running tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance
FORGEL_TEST_EVENT {"duration": 0.007748, "status": "passed", "test": "tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007215, "status": "passed", "test": "tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008266, "status": "passed", "test": "tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open", "type": "test_start"}
running tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open
passed tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open (0.257s)
FORGEL_TEST_EVENT {"duration": 0.25719, "status": "passed", "test": "tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076416, "status": "passed", "test": "tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_help_puts_plain_language_first
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_help_puts_plain_language_first", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_help_puts_plain_language_first (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007647, "status": "passed", "test": "tests.test_console.ConsoleTest.test_help_puts_plain_language_first", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022251, "status": "passed", "test": "tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request", "type": "test_start"}
running tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request
passed tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023357, "status": "passed", "test": "tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning", "type": "test_start"}
running tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning
passed tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning (0.010s)
FORGEL_TEST_EVENT {"duration": 0.00977, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work", "type": "test_start"}
running tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work
passed tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work (0.013s)
running tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work
FORGEL_TEST_EVENT {"duration": 0.013242, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work (0.014s)
running tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work
FORGEL_TEST_EVENT {"duration": 0.013605, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007028, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console", "type": "test_start"}
running tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console
passed tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00788, "status": "passed", "test": "tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_starts_with_a_selected_project", "type": "test_start"}
running tests.test_console.ConsoleTest.test_starts_with_a_selected_project
passed tests.test_console.ConsoleTest.test_starts_with_a_selected_project (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012003, "status": "passed", "test": "tests.test_console.ConsoleTest.test_starts_with_a_selected_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause", "type": "test_start"}
running tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause
passed tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01361, "status": "passed", "test": "tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request
passed tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request (0.015s)
running tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag
FORGEL_TEST_EVENT {"duration": 0.014692, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011976, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered
passed tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054326, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012664, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens
passed tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009602, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared
passed tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013908, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_decision_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_decision_is_parsed (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020379, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output (0.279s)
FORGEL_TEST_EVENT {"duration": 0.278958, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole (0.024s)
running tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.023805, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019227, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018926, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix
passed tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012248, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking (0.011s)
running tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec
FORGEL_TEST_EVENT {"duration": 0.011315, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec (0.027s)
running tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.026575, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output (0.344s)
FORGEL_TEST_EVENT {"duration": 0.343698, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_transport_error_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_transport_error_is_retried (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023596, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework
passed tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework (0.022s)
running tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted
FORGEL_TEST_EVENT {"duration": 0.021763, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted (0.021s)
running tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.021293, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision (0.020s)
running tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again
FORGEL_TEST_EVENT {"duration": 0.019636, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again (0.021s)
FORGEL_TEST_EVENT {"duration": 0.02069, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019443, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again
passed tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again (0.022s)
FORGEL_TEST_EVENT {"duration": 0.02172, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021567, "status": "passed", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_start"}
running tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages
passed tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011157, "status": "passed", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_finish_is_a_progress_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_finish_is_a_progress_operation (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010193, "status": "passed", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_start"}
running tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request
passed tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020851, "status": "passed", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_start"}
running tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work
passed tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010835, "status": "passed", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file
passed tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file (0.051s)
FORGEL_TEST_EVENT {"duration": 0.050876, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_can_page_the_context
passed tests.test_controller.ControllerTest.test_the_controller_can_page_the_context (0.052s)
FORGEL_TEST_EVENT {"duration": 0.05205, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads
passed tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024844, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only
passed tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011359, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027801, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_start"}
running tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable
passed tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022073, "status": "passed", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_tool_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_tool_markup_is_asked_again (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023813, "status": "passed", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_xml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_xml_markup_is_asked_again (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023174, "status": "passed", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_start"}
passed tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation (0.000s)
FORGEL_TEST_EVENT {"duration": 9.7e-05, "status": "passed", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues (0.022s)
running tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision
FORGEL_TEST_EVENT {"duration": 0.02222, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021615, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011032, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016871, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision
passed tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision (0.043s)
FORGEL_TEST_EVENT {"duration": 0.042751, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support
passed tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023335, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need
passed tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need (0.012s)
FORGEL_TEST_EVENT {"duration": 0.01187, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021612, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019434, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json
passed tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023851, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry (0.026s)
FORGEL_TEST_EVENT {"duration": 0.026179, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered
passed tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010881, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped (0.100s)
FORGEL_TEST_EVENT {"duration": 0.100427, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome
passed tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome (0.101s)
FORGEL_TEST_EVENT {"duration": 0.100952, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues
passed tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024878, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order
passed tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order (0.026s)
running tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages
FORGEL_TEST_EVENT {"duration": 0.025624, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027373, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_finish"}
running tests.test_costs.CostEntryPointTest.test_the_entry_point_routes_cost_to_the_ledger_report
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostEntryPointTest.test_the_entry_point_routes_cost_to_the_ledger_report", "type": "test_start"}
passed tests.test_costs.CostEntryPointTest.test_the_entry_point_routes_cost_to_the_ledger_report (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014743, "status": "passed", "test": "tests.test_costs.CostEntryPointTest.test_the_entry_point_routes_cost_to_the_ledger_report", "type": "test_finish"}
running tests.test_costs.CostReportTest.test_an_old_acceptance_record_is_not_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_an_old_acceptance_record_is_not_reported", "type": "test_start"}
passed tests.test_costs.CostReportTest.test_an_old_acceptance_record_is_not_reported (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013482, "status": "passed", "test": "tests.test_costs.CostReportTest.test_an_old_acceptance_record_is_not_reported", "type": "test_finish"}
running tests.test_costs.CostReportTest.test_cli_prints_the_ledger_totals
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_cli_prints_the_ledger_totals", "type": "test_start"}
passed tests.test_costs.CostReportTest.test_cli_prints_the_ledger_totals (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013547, "status": "passed", "test": "tests.test_costs.CostReportTest.test_cli_prints_the_ledger_totals", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_cost_summary_aggregates_recorded_events", "type": "test_start"}
running tests.test_costs.CostReportTest.test_cost_summary_aggregates_recorded_events
passed tests.test_costs.CostReportTest.test_cost_summary_aggregates_recorded_events (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012477, "status": "passed", "test": "tests.test_costs.CostReportTest.test_cost_summary_aggregates_recorded_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_cost_summary_of_an_empty_project_is_zero", "type": "test_start"}
running tests.test_costs.CostReportTest.test_cost_summary_of_an_empty_project_is_zero
passed tests.test_costs.CostReportTest.test_cost_summary_of_an_empty_project_is_zero (0.010s)
running tests.test_costs.CostReportTest.test_report_total_equals_the_sum_of_event_costs
FORGEL_TEST_EVENT {"duration": 0.010478, "status": "passed", "test": "tests.test_costs.CostReportTest.test_cost_summary_of_an_empty_project_is_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_report_total_equals_the_sum_of_event_costs", "type": "test_start"}
passed tests.test_costs.CostReportTest.test_report_total_equals_the_sum_of_event_costs (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012637, "status": "passed", "test": "tests.test_costs.CostReportTest.test_report_total_equals_the_sum_of_event_costs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_the_console_reports_cost_on_a_scripted_home", "type": "test_start"}
running tests.test_costs.CostReportTest.test_the_console_reports_cost_on_a_scripted_home
passed tests.test_costs.CostReportTest.test_the_console_reports_cost_on_a_scripted_home (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016164, "status": "passed", "test": "tests.test_costs.CostReportTest.test_the_console_reports_cost_on_a_scripted_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_the_removed_acceptance_reporting_is_gone", "type": "test_start"}
running tests.test_costs.CostReportTest.test_the_removed_acceptance_reporting_is_gone
passed tests.test_costs.CostReportTest.test_the_removed_acceptance_reporting_is_gone (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010914, "status": "passed", "test": "tests.test_costs.CostReportTest.test_the_removed_acceptance_reporting_is_gone", "type": "test_finish"}
running tests.test_costs.LegacyLedgerTest.test_cost_command_reads_a_legacy_ledger
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.LegacyLedgerTest.test_cost_command_reads_a_legacy_ledger", "type": "test_start"}
passed tests.test_costs.LegacyLedgerTest.test_cost_command_reads_a_legacy_ledger (0.006s)
FORGEL_TEST_EVENT {"duration": 0.00629, "status": "passed", "test": "tests.test_costs.LegacyLedgerTest.test_cost_command_reads_a_legacy_ledger", "type": "test_finish"}
running tests.test_costs.LegacyLedgerTest.test_cost_report_reads_a_legacy_ledger_without_migrating
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.LegacyLedgerTest.test_cost_report_reads_a_legacy_ledger_without_migrating", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00558, "status": "passed", "test": "tests.test_costs.LegacyLedgerTest.test_cost_report_reads_a_legacy_ledger_without_migrating", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.LegacyLedgerTest.test_normal_ledger_migrates_a_legacy_file", "type": "test_start"}
passed tests.test_costs.LegacyLedgerTest.test_cost_report_reads_a_legacy_ledger_without_migrating (0.006s)
running tests.test_costs.LegacyLedgerTest.test_normal_ledger_migrates_a_legacy_file
passed tests.test_costs.LegacyLedgerTest.test_normal_ledger_migrates_a_legacy_file (0.010s)
FORGEL_TEST_EVENT {"duration": 0.00959, "status": "passed", "test": "tests.test_costs.LegacyLedgerTest.test_normal_ledger_migrates_a_legacy_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits
passed tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018933, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source
passed tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031399, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started
passed tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started (0.017s)
running tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable
FORGEL_TEST_EVENT {"duration": 0.017267, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024039, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task (0.021s)
running tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work
FORGEL_TEST_EVENT {"duration": 0.02102, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024756, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable
passed tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020845, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019166, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped
passed tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped (0.028s)
FORGEL_TEST_EVENT {"duration": 0.028418, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review
passed tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review (0.031s)
running tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework
FORGEL_TEST_EVENT {"duration": 0.030521, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040665, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started
passed tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started (0.021s)
running tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure
FORGEL_TEST_EVENT {"duration": 0.021154, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure (0.000s)
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller
passed tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller (0.033s)
running tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller
FORGEL_TEST_EVENT {"duration": 0.032936, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller (0.019s)
running tests.test_daemon.DaemonTest.test_done_project_is_not_rerun
FORGEL_TEST_EVENT {"duration": 0.018505, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_done_project_is_not_rerun", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_done_project_is_not_rerun (1.390s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.389835, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_done_project_is_not_rerun", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped
passed tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped (0.029s)
running tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state
FORGEL_TEST_EVENT {"duration": 0.028984, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state (0.415s)
FORGEL_TEST_EVENT {"duration": 0.414893, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds (0.025s)
running tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry
FORGEL_TEST_EVENT {"duration": 0.024923, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry (0.011s)
FORGEL_TEST_EVENT {"duration": 0.01142, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_once_processes_a_pending_project", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_once_processes_a_pending_project
passed tests.test_daemon.DaemonTest.test_once_processes_a_pending_project (1.362s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.362302, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_once_processes_a_pending_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work
passed tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015569, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8e-05, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output (0.000s)
running tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed
passed tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed (0.038s)
running tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort
FORGEL_TEST_EVENT {"duration": 0.038336, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024735, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task
passed tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task (0.025s)
running tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite
FORGEL_TEST_EVENT {"duration": 0.024811, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite (0.024s)
running tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable
FORGEL_TEST_EVENT {"duration": 0.024244, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023908, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty
passed tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty (0.026s)
FORGEL_TEST_EVENT {"duration": 0.026378, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.471s)
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.470536, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.438s)
FORGEL_TEST_EVENT {"duration": 0.438423, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.554s)
FORGEL_TEST_EVENT {"duration": 0.554011, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome
passed tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome (0.442s)
FORGEL_TEST_EVENT {"duration": 0.441531, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.132s)
FORGEL_TEST_EVENT {"duration": 0.132024, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.128s)
FORGEL_TEST_EVENT {"duration": 0.127519, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.109s)
FORGEL_TEST_EVENT {"duration": 0.10888, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result
passed tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result (0.113s)
FORGEL_TEST_EVENT {"duration": 0.113283, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.535s)
FORGEL_TEST_EVENT {"duration": 0.53513, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.120s)
FORGEL_TEST_EVENT {"duration": 0.120009, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.137s)
FORGEL_TEST_EVENT {"duration": 0.137277, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.222s)
FORGEL_TEST_EVENT {"duration": 0.222339, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
running tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used (0.225s)
FORGEL_TEST_EVENT {"duration": 0.225293, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.128s)
FORGEL_TEST_EVENT {"duration": 0.128208, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving
passed tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving (0.114s)
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
FORGEL_TEST_EVENT {"duration": 0.114127, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.125s)
FORGEL_TEST_EVENT {"duration": 0.125004, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104183, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012459, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
FORGEL_TEST_EVENT {"duration": 8.5e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (3.050s)
FORGEL_TEST_EVENT {"duration": 3.049875, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021858, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object (0.365s)
FORGEL_TEST_EVENT {"duration": 0.365074, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer (0.270s)
FORGEL_TEST_EVENT {"duration": 0.269821, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text (0.379s)
FORGEL_TEST_EVENT {"duration": 0.378587, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout (0.139s)
FORGEL_TEST_EVENT {"duration": 0.138652, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint (2.734s)
FORGEL_TEST_EVENT {"duration": 2.733629, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused (0.206s)
FORGEL_TEST_EVENT {"duration": 0.205599, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener
passed tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener (0.213s)
running tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start
FORGEL_TEST_EVENT {"duration": 0.213177, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start (0.206s)
FORGEL_TEST_EVENT {"duration": 0.206101, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short
passed tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short (0.994s)
FORGEL_TEST_EVENT {"duration": 0.994335, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003219, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon
passed tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon (0.787s)
FORGEL_TEST_EVENT {"duration": 0.787092, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time (0.515s)
FORGEL_TEST_EVENT {"duration": 0.514937, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing (0.204s)
FORGEL_TEST_EVENT {"duration": 0.203914, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused (0.205s)
FORGEL_TEST_EVENT {"duration": 0.205046, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private (0.080s)
FORGEL_TEST_EVENT {"duration": 0.080247, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait
passed tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait (0.506s)
FORGEL_TEST_EVENT {"duration": 0.505762, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon (0.287s)
FORGEL_TEST_EVENT {"duration": 0.287497, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one (0.218s)
FORGEL_TEST_EVENT {"duration": 0.218061, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input (0.425s)
FORGEL_TEST_EVENT {"duration": 0.42536, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013963, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing (0.078s)
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface
FORGEL_TEST_EVENT {"duration": 0.077792, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014111, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library (0.358s)
FORGEL_TEST_EVENT {"duration": 0.358212, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_finish"}
running tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing", "type": "test_start"}
passed tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing (0.090s)
FORGEL_TEST_EVENT {"duration": 0.089689, "status": "passed", "test": "tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation (0.186s)
FORGEL_TEST_EVENT {"duration": 0.186359, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings
passed tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023075, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_finish"}
running tests.test_escalation_routing.DeveloperResumeTest.test_the_runtime_runs_implementation_for_a_developer_resume
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.DeveloperResumeTest.test_the_runtime_runs_implementation_for_a_developer_resume", "type": "test_start"}
passed tests.test_escalation_routing.DeveloperResumeTest.test_the_runtime_runs_implementation_for_a_developer_resume (0.030s)
FORGEL_TEST_EVENT {"duration": 0.02995, "status": "passed", "test": "tests.test_escalation_routing.DeveloperResumeTest.test_the_runtime_runs_implementation_for_a_developer_resume", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_controller_hold_keeps_its_recorded_reason", "type": "test_start"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_controller_hold_keeps_its_recorded_reason
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_controller_hold_keeps_its_recorded_reason (0.113s)
FORGEL_TEST_EVENT {"duration": 0.113308, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_controller_hold_keeps_its_recorded_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_directory_in_the_change_set_owns_the_path_beneath_it", "type": "test_start"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_directory_in_the_change_set_owns_the_path_beneath_it
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_directory_in_the_change_set_owns_the_path_beneath_it (0.106s)
FORGEL_TEST_EVENT {"duration": 0.105673, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_directory_in_the_change_set_owns_the_path_beneath_it", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_is_resumed_at_implementation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_is_resumed_at_implementation", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_is_resumed_at_implementation (0.126s)
FORGEL_TEST_EVENT {"duration": 0.126236, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_is_resumed_at_implementation", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_keeps_its_failure_as_history
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_keeps_its_failure_as_history", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_keeps_its_failure_as_history (0.137s)
FORGEL_TEST_EVENT {"duration": 0.136577, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_keeps_its_failure_as_history", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_or_foreign_task_never_owns_the_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_or_foreign_task_never_owns_the_path", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_or_foreign_task_never_owns_the_path (0.100s)
FORGEL_TEST_EVENT {"duration": 0.100241, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_or_foreign_task_never_owns_the_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_source_stays_finished_while_its_file_is_routed", "type": "test_start"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_source_stays_finished_while_its_file_is_routed
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_source_stays_finished_while_its_file_is_routed (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062048, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_source_stays_finished_while_its_file_is_routed", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_held_owner_keeps_the_hold_reason_as_history
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_held_owner_keeps_the_hold_reason_as_history", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_held_owner_keeps_the_hold_reason_as_history (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099482, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_held_owner_keeps_the_hold_reason_as_history", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_plan_note_does_not_park_a_task_that_took_routed_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_plan_note_does_not_park_a_task_that_took_routed_files", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_plan_note_does_not_park_a_task_that_took_routed_files (0.112s)
FORGEL_TEST_EVENT {"duration": 0.111706, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_plan_note_does_not_park_a_task_that_took_routed_files", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_recorded_exact_path_beats_a_containing_directory
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_recorded_exact_path_beats_a_containing_directory", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_recorded_exact_path_beats_a_containing_directory (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104942, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_recorded_exact_path_beats_a_containing_directory", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_review_owner_loses_its_pending_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_review_owner_loses_its_pending_acceptance", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_review_owner_loses_its_pending_acceptance (0.101s)
FORGEL_TEST_EVENT {"duration": 0.100694, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_review_owner_loses_its_pending_acceptance", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_routed_path_is_not_handed_on_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_routed_path_is_not_handed_on_again", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_routed_path_is_not_handed_on_again (0.098s)
FORGEL_TEST_EVENT {"duration": 0.098494, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_routed_path_is_not_handed_on_again", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_running_owner_takes_the_path_without_restarting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_running_owner_takes_the_path_without_restarting", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_running_owner_takes_the_path_without_restarting (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099267, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_running_owner_takes_the_path_without_restarting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_already_decided_path_is_cleared_and_released", "type": "test_start"}
running tests.test_escalation_routing.EscalationRoutingTest.test_an_already_decided_path_is_cleared_and_released
passed tests.test_escalation_routing.EscalationRoutingTest.test_an_already_decided_path_is_cleared_and_released (0.093s)
FORGEL_TEST_EVENT {"duration": 0.092852, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_already_decided_path_is_cleared_and_released", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_an_owner_is_resumed_even_with_a_legacy_block_marker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_owner_is_resumed_even_with_a_legacy_block_marker", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_an_owner_is_resumed_even_with_a_legacy_block_marker (0.101s)
FORGEL_TEST_EVENT {"duration": 0.101312, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_owner_is_resumed_even_with_a_legacy_block_marker", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_an_unowned_path_waits_for_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_unowned_path_waits_for_the_controller", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_an_unowned_path_waits_for_the_controller (0.094s)
FORGEL_TEST_EVENT {"duration": 0.093932, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_unowned_path_waits_for_the_controller", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_the_most_recently_created_owner_wins_an_equal_claim
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_the_most_recently_created_owner_wins_an_equal_claim", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_the_most_recently_created_owner_wins_an_equal_claim (0.102s)
FORGEL_TEST_EVENT {"duration": 0.101597, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_the_most_recently_created_owner_wins_an_equal_claim", "type": "test_finish"}
running tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan", "type": "test_start"}
passed tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue", "type": "test_start"}
running tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work
passed tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue
passed tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff
FORGEL_TEST_EVENT {"duration": 0.000461, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called
FORGEL_TEST_EVENT {"duration": 0.000831, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor
FORGEL_TEST_EVENT {"duration": 0.000643, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points
FORGEL_TEST_EVENT {"duration": 0.000384, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules
FORGEL_TEST_EVENT {"duration": 0.000406, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007124, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule
passed tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule (0.005s)
running tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule
FORGEL_TEST_EVENT {"duration": 0.005174, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule (0.002s)
running tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact
FORGEL_TEST_EVENT {"duration": 0.002222, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact (0.003s)
running tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies
FORGEL_TEST_EVENT {"duration": 0.002553, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost
FORGEL_TEST_EVENT {"duration": 0.000399, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009232, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost", "type": "test_finish"}
running tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set
FORGEL_TEST_EVENT {"duration": 0.000886, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000792, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions
passed tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000859, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions", "type": "test_finish"}
running tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map (0.002s)
running tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision
FORGEL_TEST_EVENT {"duration": 0.0017, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate
FORGEL_TEST_EVENT {"duration": 0.000737, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000872, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases
passed tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003135, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live
passed tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000744, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live", "type": "test_finish"}
running tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000634, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage
passed tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage (0.011s)
running tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request
FORGEL_TEST_EVENT {"duration": 0.010971, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.000712, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work
FORGEL_TEST_EVENT {"duration": 0.000626, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation
FORGEL_TEST_EVENT {"duration": 0.000416, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000636, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim", "type": "test_start"}
running tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim
passed tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037889, "status": "passed", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim", "type": "test_start"}
running tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim
passed tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027962, "status": "passed", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim", "type": "test_finish"}
running tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction", "type": "test_start"}
passed tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00783, "status": "passed", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions", "type": "test_start"}
running tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions
passed tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067466, "status": "passed", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact
passed tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact (0.066s)
FORGEL_TEST_EVENT {"duration": 0.06598, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete
passed tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051713, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session
passed tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session (0.034s)
FORGEL_TEST_EVENT {"duration": 0.033768, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged
passed tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013923, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged", "type": "test_finish"}
running tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent", "type": "test_start"}
passed tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent (0.040s)
FORGEL_TEST_EVENT {"duration": 0.03986, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_start"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade
passed tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032146, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_start"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade
passed tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022633, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist", "type": "test_start"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist
passed tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014824, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist", "type": "test_start"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist
passed tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist (0.018s)
FORGEL_TEST_EVENT {"duration": 0.01765, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends", "type": "test_start"}
running tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends
passed tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends (0.183s)
running tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error
FORGEL_TEST_EVENT {"duration": 0.183431, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error (0.317s)
FORGEL_TEST_EVENT {"duration": 0.317183, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_start"}
running tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error
passed tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error (0.322s)
FORGEL_TEST_EVENT {"duration": 0.321817, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step", "type": "test_start"}
running tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step
passed tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014944, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step", "type": "test_start"}
running tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step
passed tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013413, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step", "type": "test_finish"}
running tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log", "type": "test_start"}
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056795, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time", "type": "test_start"}
running tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time (0.058s)
running tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact
FORGEL_TEST_EVENT {"duration": 0.057589, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact", "type": "test_start"}
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact (0.189s)
FORGEL_TEST_EVENT {"duration": 0.18862, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact", "type": "test_finish"}
running tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_start"}
passed tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e (0.000s)
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned (0.250s)
FORGEL_TEST_EVENT {"duration": 0.250254, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported (0.451s)
FORGEL_TEST_EVENT {"duration": 0.451016, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review (0.371s)
FORGEL_TEST_EVENT {"duration": 0.370773, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task (0.371s)
FORGEL_TEST_EVENT {"duration": 0.370954, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun
passed tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun (0.732s)
FORGEL_TEST_EVENT {"duration": 0.731812, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance (0.489s)
FORGEL_TEST_EVENT {"duration": 0.488944, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record (0.469s)
FORGEL_TEST_EVENT {"duration": 0.469255, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished
passed tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished (0.470s)
FORGEL_TEST_EVENT {"duration": 0.469897, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly (0.617s)
FORGEL_TEST_EVENT {"duration": 0.617069, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait (0.500s)
FORGEL_TEST_EVENT {"duration": 0.500432, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy (0.505s)
FORGEL_TEST_EVENT {"duration": 0.505148, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task (0.460s)
FORGEL_TEST_EVENT {"duration": 0.460009, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer (0.454s)
FORGEL_TEST_EVENT {"duration": 0.454116, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_stage_is_not_resumed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_stage_is_not_resumed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_stage_is_not_resumed (0.101s)
FORGEL_TEST_EVENT {"duration": 0.101229, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_stage_is_not_resumed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path
passed tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path (0.113s)
FORGEL_TEST_EVENT {"duration": 0.113007, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict (0.242s)
FORGEL_TEST_EVENT {"duration": 0.242326, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings (0.245s)
FORGEL_TEST_EVENT {"duration": 0.244956, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict (0.251s)
FORGEL_TEST_EVENT {"duration": 0.250856, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed (0.551s)
FORGEL_TEST_EVENT {"duration": 0.551029, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected (0.245s)
FORGEL_TEST_EVENT {"duration": 0.245345, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted (0.233s)
FORGEL_TEST_EVENT {"duration": 0.233311, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again (0.248s)
FORGEL_TEST_EVENT {"duration": 0.247956, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review (0.280s)
FORGEL_TEST_EVENT {"duration": 0.280193, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected (0.308s)
FORGEL_TEST_EVENT {"duration": 0.308125, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected (0.245s)
FORGEL_TEST_EVENT {"duration": 0.244903, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected (0.260s)
FORGEL_TEST_EVENT {"duration": 0.259799, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again (0.267s)
FORGEL_TEST_EVENT {"duration": 0.266713, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting (0.163s)
FORGEL_TEST_EVENT {"duration": 0.162785, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks (1.327s)
FORGEL_TEST_EVENT {"duration": 1.326576, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_task_parked_for_an_acceptance_is_left_untouched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_an_acceptance_is_left_untouched", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_task_parked_for_an_acceptance_is_left_untouched (0.566s)
FORGEL_TEST_EVENT {"duration": 0.565718, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_an_acceptance_is_left_untouched", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict
passed tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict (0.246s)
FORGEL_TEST_EVENT {"duration": 0.245826, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion (0.248s)
FORGEL_TEST_EVENT {"duration": 0.248236, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it (0.296s)
FORGEL_TEST_EVENT {"duration": 0.296178, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun (0.282s)
FORGEL_TEST_EVENT {"duration": 0.281725, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_escalated_task_still_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_still_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_escalated_task_still_finishes_on_its_green_review (0.503s)
FORGEL_TEST_EVENT {"duration": 0.502867, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_still_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_old_acceptance_record_is_left_exactly_as_it_is
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_old_acceptance_record_is_left_exactly_as_it_is", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_old_acceptance_record_is_left_exactly_as_it_is (0.143s)
FORGEL_TEST_EVENT {"duration": 0.143094, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_old_acceptance_record_is_left_exactly_as_it_is", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task (1.568s)
FORGEL_TEST_EVENT {"duration": 1.568164, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits (0.605s)
FORGEL_TEST_EVENT {"duration": 0.604666, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event (0.380s)
FORGEL_TEST_EVENT {"duration": 0.379581, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record (0.385s)
FORGEL_TEST_EVENT {"duration": 0.385275, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance (0.489s)
FORGEL_TEST_EVENT {"duration": 0.489163, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed (0.088s)
FORGEL_TEST_EVENT {"duration": 0.08814, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task
passed tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task (0.235s)
FORGEL_TEST_EVENT {"duration": 0.234599, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded (0.243s)
FORGEL_TEST_EVENT {"duration": 0.242835, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail (0.180s)
FORGEL_TEST_EVENT {"duration": 0.179635, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole (0.183s)
FORGEL_TEST_EVENT {"duration": 0.183169, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state (0.215s)
FORGEL_TEST_EVENT {"duration": 0.215482, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files (0.250s)
FORGEL_TEST_EVENT {"duration": 0.250141, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict (0.237s)
FORGEL_TEST_EVENT {"duration": 0.236653, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup (0.241s)
FORGEL_TEST_EVENT {"duration": 0.241449, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role (0.177s)
FORGEL_TEST_EVENT {"duration": 0.176567, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_legacy_acceptance_handlers_are_gone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_legacy_acceptance_handlers_are_gone", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_legacy_acceptance_handlers_are_gone (0.097s)
FORGEL_TEST_EVENT {"duration": 0.096715, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_legacy_acceptance_handlers_are_gone", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work (0.332s)
FORGEL_TEST_EVENT {"duration": 0.331894, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts (0.440s)
FORGEL_TEST_EVENT {"duration": 0.439539, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role (0.173s)
FORGEL_TEST_EVENT {"duration": 0.172547, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs (0.183s)
FORGEL_TEST_EVENT {"duration": 0.182666, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass (0.238s)
FORGEL_TEST_EVENT {"duration": 0.23761, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_finish"}
running tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_start"}
passed tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001855, "status": "passed", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task
passed tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task (0.016s)
running tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time
FORGEL_TEST_EVENT {"duration": 0.016378, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013737, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded
passed tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded (0.017s)
running tests.test_tasks.TasksTest.test_a_finished_handover_does_not_lift_the_paused_source
FORGEL_TEST_EVENT {"duration": 0.017384, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_finished_handover_does_not_lift_the_paused_source", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_finished_handover_does_not_lift_the_paused_source (0.017s)
running tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review
FORGEL_TEST_EVENT {"duration": 0.017272, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_finished_handover_does_not_lift_the_paused_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016028, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks
passed tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015486, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task
passed tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020075, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported (0.017s)
running tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage
FORGEL_TEST_EVENT {"duration": 0.016928, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029361, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.023866, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported (0.024s)
running tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting
passed tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting (0.154s)
running tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task
FORGEL_TEST_EVENT {"duration": 0.154474, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018919, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance
passed tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance (0.014s)
running tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation
FORGEL_TEST_EVENT {"duration": 0.014475, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014332, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result
passed tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015494, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed
passed tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed (0.014s)
running tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold
FORGEL_TEST_EVENT {"duration": 0.013611, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015243, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_an_old_acceptance_record_left_in_review_is_not_settled", "type": "test_start"}
running tests.test_tasks.TasksTest.test_an_old_acceptance_record_left_in_review_is_not_settled
passed tests.test_tasks.TasksTest.test_an_old_acceptance_record_left_in_review_is_not_settled (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013606, "status": "passed", "test": "tests.test_tasks.TasksTest.test_an_old_acceptance_record_left_in_review_is_not_settled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_start"}
running tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count
passed tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010626, "status": "passed", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_cancel_a_pending_task
passed tests.test_tasks.TasksTest.test_cancel_a_pending_task (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01385, "status": "passed", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_start"}
running tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts
passed tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts (0.137s)
FORGEL_TEST_EVENT {"duration": 0.136829, "status": "passed", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_create_list_and_update
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_create_list_and_update (0.016s)
running tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task
FORGEL_TEST_EVENT {"duration": 0.015612, "status": "passed", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015897, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016087, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_start"}
running tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name
passed tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name (0.015s)
running tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued
FORGEL_TEST_EVENT {"duration": 0.015097, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023754, "status": "passed", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_start"}
running tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff
passed tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017407, "status": "passed", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance
passed tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024068, "status": "passed", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_start"}
running tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order
passed tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016851, "status": "passed", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_start"}
running tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked
passed tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014728, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_start"}
running tests.test_tasks.TasksTest.test_project_state_tracks_tasks
passed tests.test_tasks.TasksTest.test_project_state_tracks_tasks (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018199, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description
passed tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description (0.014s)
running tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content
FORGEL_TEST_EVENT {"duration": 0.014468, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014562, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task
passed tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013642, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference
passed tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference (0.012s)
running tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches
FORGEL_TEST_EVENT {"duration": 0.012203, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches (0.013s)
running tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time
FORGEL_TEST_EVENT {"duration": 0.01254, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012872, "status": "passed", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_start"}
running tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped
passed tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped (0.022s)
running tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause
FORGEL_TEST_EVENT {"duration": 0.022499, "status": "passed", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020558, "status": "passed", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance
passed tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance (0.012s)
running tests.test_tasks.TasksTest.test_tasks_run_in_creation_order
FORGEL_TEST_EVENT {"duration": 0.011658, "status": "passed", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_tasks_run_in_creation_order (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014992, "status": "passed", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_start"}
running tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause
passed tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017419, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_start"}
running tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed
passed tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed (0.014s)
running tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back
FORGEL_TEST_EVENT {"duration": 0.014303, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016838, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_start"}
running tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable
passed tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019695, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_finish"}

----------------------------------------------------------------------
Ran 500 tests in 127.135s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 500, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: test_the_console_refuses_a_task_accept_request @ tests/test_console.py — Locate the failing console test
- search_files: test_every_operation_matches_the_recorded_direct_baseline @ tests/test_command_forwarding.py — Locate the doctor baseline test
- read_file: tests/test_console.py — Read the console test
- read_file: tests/test_command_forwarding.py — Read the forwarding baseline test
- run: ['python3', '-m', 'unittest', 'tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request', 'tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline'] — See current failures
- search_files: /task @ src/forgel/console.py — Find task command handling in console
- run: ['python3', '-c', "import json;d=json.load(open('tests/fixtures/daemon_command_baseline.json'));print(json.dumps(d['probes']['doctor'],indent=1))"] — Read the recorded doctor baseline entry
- read_file: src/forgel/console.py — Inspect console command table
- search_files: def _handle_task|command == "/task"|"/task" @ src/forgel/console.py — Locate /task handler
- search_files: doctor @ tests/fixtures/daemon_command_baseline.json — Find doctor entry in baseline
- search_files: \{qa\}|\{accept\}|def _snapshot|def _normalize|PROBES =|task pipeline @ tests/test_command_forwarding.py — Inspect snapshot normalization and doctor probe
- read_file: tests/test_command_forwarding.py — Read normalization and snapshot code
- search_files: qa|review=|\{accept\}|format|replace\("\{ @ tests/test_command_forwarding.py — Find placeholder substitution logic
- read_file: tests/fixtures/daemon_command_baseline.json — Read doctor baseline block
- read_file: tests/test_command_forwarding.py — Read probe definitions and imports
- run: ['python3', '-m', 'unittest', 'tests.test_doctor'] — Run doctor tests
- search_files: task pipeline|qa= @ src/forgel — Find doctor pipeline wording
- search_files: task pipeline @ tmp/baseline/tests/fixtures/daemon_command_baseline.json — Check original recorded baseline wording
- search_files: \{qa\}|\{accept\}|_render|substitute|placeholders @ tmp/baseline/tests/test_command_forwarding.py — Check baseline comparison in the pre-change test
- search_files: recorded @ tmp/baseline/tests/test_command_forwarding.py — Read original baseline comparison
- read_file: src/forgel/cli.py — Read doctor pipeline output code
- read_file: tmp/baseline/src/forgel/cli.py — Compare doctor pipeline code before the change
- read_file: src/forgel/locales/en.json — Read current doctor locale strings
- read_file: tmp/baseline/tests/test_command_forwarding.py — Read original normalization
- read_file: tmp/baseline/src/forgel/locales/en.json — Check baseline pipeline wording
- search_files: def _say @ src/forgel/cli.py — Read _say formatting
- read_file: tmp/baseline/src/forgel/cli.py — Read baseline _say
- read_file: src/forgel/cli.py — Read current _say
- read_file: tmp/baseline/src/forgel/cli.py — Read baseline doctor pipeline call
- search_files: Usage:|startswith\("/task|/task  @ src/forgel/console.py — Inspect console /task handling
- search_files: def _run_command|def _handle_command|elif command ==|parts\[0\]|command =  @ src/forgel/console.py — Find command dispatch
- read_file: src/forgel/console.py — Read console dispatch
- read_file: src/forgel/console.py — Read rest of run_console
- search_files: usage_task|task accept|Usage: @ src/forgel/chat.py — Find router refusal of task accept
- search_files: def _run\( @ tests/test_console.py — Inspect console test helper
- read_file: tests/test_console.py — Read console test setup
- search_files: "task"|/task|task_usage|task_action @ src/forgel/chat.py — Find slash command parsing in chat router
- read_file: src/forgel/chat.py — Read router _task handler
- read_file: src/forgel/console.py — Read console loop end
- read_file: src/forgel/chat.py — Read router handle dispatch
- search_files: external|socket|deepseek|api_key @ tests/test_console.py — Check for external call guard in console tests
- search_files: task_usage|chat_task_usage @ src/forgel/locales/en.json — Read task usage wording
- search_files: def build_model_client @ src/forgel — Check whether building a model client makes a network call
- search_files: FORGEL_MODEL_API_KEY|network|socket @ tests/__init__.py — Check test package guards
- read_file: src/forgel/model.py — Inspect build_model_client
- edit_file: tests/fixtures/daemon_command_baseline.json — Update recorded doctor baseline to the engine's current wording
- run: ['python3', '-m', 'unittest', 'tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request', 'tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline'] — Verify both previously failing tests pass
- bash: FORGEL_MODEL_API_KEY=dummy FORGEL_MODEL_BASE_URL=http://127.0.0.1:9 python3 -m unittest tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request — Check the console refusal holds with a configured model credential
- run: ['env', 'FORGEL_MODEL_API_KEY=dummy', 'FORGEL_MODEL_BASE_URL=http://127.0.0.1:9', 'python3', '-m', 'unittest', 'tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request'] — Check the console refusal holds with a configured model credential
- search_files: task accept|task_accept|accept the latest @ tmp/baseline/src/forgel/chat.py — Compare baseline router accept handling
- search_files: def handle\( @ src/forgel/chat.py — Inspect CommandRouter.handle path
- read_file: src/forgel/chat.py — Read handle implementation
- search_files: class Reply|failed: @ src/forgel/chat.py — Inspect Reply definition
- search_files: chat_task_usage|/task accept|/task < @ tests — Find tests on task usage refusal
- search_files: explain_failure @ src/forgel — See explain_failure conditions
- read_file: tests/test_chat_router.py — Read chat router refusal test
- read_file: src/forgel/chat.py — Read Reply dataclass
- read_file: src/forgel/agent.py — Read explain_failure
- search_files: explain_failure|explanation @ tests — Find tests relying on failure explanation
- search_files: failed=True|failure_default|explain @ tests/test_console.py — Check console tests around failure explanations
- search_files: failed=True|failure_default|explain @ tests/test_chat_router.py — Check router tests around failure explanations
- read_file: tmp/baseline/src/forgel/chat.py — Compare baseline task handler for accept/rework
- search_files: failed|mistake|wrong|error @ tests/test_console.py — Check console tests expecting failure explanations
- read_file: src/forgel/chat.py — Confirm Reply definition before editing
- edit_file: src/forgel/chat.py — Add a flag for self-explanatory local refusals
- edit_file: src/forgel/chat.py — Skip model explanation for local refusals
- edit_file: src/forgel/chat.py — Refuse an unavailable task action locally without asking the model
- read_file: tests/test_console.py — Read console test imports
- search_files: ProjectAgent\(|self\._run\(.*agent|_FlakyClient\( @ tests/test_console.py — See how console tests inject an agent
- search_files: class ScriptedModelClient @ src/forgel/model.py — Inspect scripted client request recording
- read_file: src/forgel/model.py — Read ScriptedModelClient
- edit_file: tests/test_console.py — Prove the refusal is local with a configured agent and makes no model request
- run: ['python3', '-m', 'unittest', 'tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request', 'tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work', 'tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework'] — Verify local refusal and rework behavior
- run: ['env', 'FORGEL_MODEL_API_KEY=dummy', 'FORGEL_MODEL_BASE_URL=http://127.0.0.1:9', 'python3', '-m', 'unittest', 'tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request'] — Confirm the refusal holds with a model credential configured
- search_files: def _base_env @ tests/test_command_forwarding.py — Check whether baseline host tool lines are deterministic
- run: ['python3', '-m', 'unittest', 'tests.test_agent_native', 'tests.test_chat_router', 'tests.test_client', 'tests.test_client_terminal_decisions', 'tests.test_console', 'tests.test_controller', 'tests.test_controller_native', 'tests.test_costs', 'tests.test_daemon', 'tests.test_daemon_api', 'tests.test_doctor', 'tests.test_escalation_routing', 'tests.test_runtime_model', 'tests.test_storage_sessions', 'tests.test_task_review', 'tests.test_tasks'] — Run the declared task test command
- read_file: tests/test_command_forwarding.py — Check the probe environment PATH
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository's declared unit suite as the reviewer requested
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_lock.DaemonLockTest.test_sigint_stops_the_daemon_and_releases_the_lock'] — Check whether the daemon lock failure is a flake
- read_file: tests/test_daemon_lock.py — Inspect the failing test for relation to our change
- search_files: doctor_required_tool|tool_missing|def _doctor_tool|shutil.which|which\( @ src/forgel/cli.py — Check whether doctor host tool lines depend on ambient PATH
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_lock'] — Verify the unrelated daemon lock module is green
- read_file: src/forgel/cli.py — Check doctor tool probe environment
- recall: from 145 — Recover the previous attempt's reported file list
- search_files: "action": "done" @ .forgel/agent — Find the previous attempt's done report with its file list
- run: ['diff', '-rq', 'tmp/baseline/src', 'src'] — List changed source files against the pre-task snapshot
- run: ['diff', '-rq', 'tmp/baseline/tests', 'tests'] — List changed test files against the pre-task snapshot
- recall: from 197 — Recover previous attempt's recorded file list if it read the transcript
- search_files: acceptance|accepted|task_accept @ src/forgel *.py — Verify no stray task-acceptance engine references remain
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Re-run the full suite to confirm a green result after the unrelated flake
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding'] — Verify the whole forwarding module is green after the baseline update
