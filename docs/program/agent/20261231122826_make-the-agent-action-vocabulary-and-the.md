# Agent Run: Make the agent action vocabulary and the controlling agent's operations match what is handled

- Task: `20261231122826_make-the-agent-action-vocabulary-and-the`
- Status: `done`
- Repository: `main`
- Steps: 144
- Finished: 2026-12-31T14:06:49+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A refused operation at the progress checkpoint leaves the running attempt going on from the same place: the coding agent logs the refusal and resets its checkpoint counter, so the task stays in its current state with its findings and history unchanged.
- The text answer path of the controlling agent builds its system prompt per stop from that stop's offered operations; the read-only tools, the permissions context and the JSON format guidance are unchanged.
- The defensive unoffered-operation guards in the daemon and release-train decision application stay even though decide() refuses such operations before they can reach those branches.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 144
- Estimated input tokens (all calls): 21359772
- Provider input/output tokens: 26989007 / 152111
- Provider cache hit/miss tokens: 26571520 / 417487
- Estimated prompt at the end: 139351 tokens
- State: not needed

## Specification (`docs/program/specs/20261231122826_make-the-agent-action-vocabulary-and-the.md`)

# Task Spec: Make the agent action vocabulary and the controlling agent's operations match what is handled

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the agent action vocabulary and the controlling agent's operations match what is handled |
| Project | — |
| Task | `20261231122826_make-the-agent-action-vocabulary-and-the` |
| Plan | `20261231114501_deploy-is-deleted-everywhere-the-console` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-31T12:28:26+00:00 |
| Source | Plan `20261231114501_deploy-is-deleted-everywhere-the-console` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine's model-facing command vocabulary advertises and accepts things that do not exist. The conversation agent offers the model a task-reject action that nothing carries out, and the guidance the engine gives that agent names a control instruction the engine cannot perform (deploy). Dead leftovers of an earlier task-rejection decision path remain behind the conversation agent's task handling. The controlling agent's operation handling maps any operation it does not recognise — including an obsolete task-accept operation — silently onto sending the work back, so a stale or unknown operation is carried out as rework instead of being refused. The command surface must present and accept only what the engine actually does.

**Outcome:** Every action the conversation agent offers to the model exists and is carried out; the unhandled task-reject action is gone in favour of the existing send-back (rework) path, and the guidance the engine gives that agent no longer names actions it cannot perform, including deploy as a control instruction. The controlling agent never offers or accepts an obsolete task-accept operation, and an operation it does not recognise is refused explicitly, leaving the task, the release and the recorded findings unchanged — never silently carried out as rework. Dead leftovers of the removed task-rejection path are gone. Task acceptance remains absent everywhere, while release approval and rejection gates, reconciliation decisions, file-proposal decisions and the meaning of acceptance criteria behave exactly as before. Repository checks prove that the offered actions equal the carried-out actions and that an unknown operation is refused explicitly.

## Product Intent

A public launch must present a clean, truthful command surface: nothing in the product advertises or accepts an operation it cannot perform, so the owner and any agent acting through the engine are never led into an action that does not exist or into an implicit action nobody chose.

## User Experience

When the owner asks for something the conversation agent can do, it does exactly that; asking to send a task back with findings keeps working. Nothing offers, accepts or silently performs a task-acceptance, a task-reject decision or a deploy action the engine does not have, and a request for work that cannot be carried out is answered plainly as not carried out instead of turning into an unrelated send-back. Release approval and rejection, reconciliation and file-proposal decisions keep working as they always have.

## Roadmap

—

## Goals

- The conversation agent offers and is guided towards only actions the engine performs, and it performs them.
- Sending work back stays available through rework, while the task-reject decision and its leftovers are gone.
- The controlling agent refuses an operation it does not offer instead of quietly turning it into rework, and never accepts an obsolete task-accept operation.
- The other meanings of acceptance and rejection keep working, and the repository checks prove it.

## Non-Goals

- Removing the deploy capability itself — its command, its handlers, the material only it uses and its documentation — which belongs to another task of this release.
- Bringing the engine's console command list, command help, diagnostic output and command documentation into line with the live commands, which belongs to another task.
- Any change in the Forgel Code client repository or in the client library.
- Adding another way of sending work back; the existing rework operation with findings stays as it is.
- Changing release approval and rejection gates, reconciliation decisions, file-proposal acceptance and rejection, or the content and meaning of acceptance criteria.
- Reintroducing, migrating or preserving task acceptance in any form.
- A full documentation rewrite; only what the product says about these actions and the checks are brought into line with delivered behaviour.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-163: The proposed Forgel Code command set is approved, including rework and excluding task acceptance. | Owner request, Decisions section |
| — | D-164: Remove task acceptance everywhere; keep rework. | Owner request, Decisions section and section 4.1 |
| — | D-169: Delete deploy everywhere: the client command, the engine command-line capability, handlers, documentation and tests. | Owner request, Decisions section and section 4.2 |
| — | D-171: Quick dead-command fixes are included in this request. | Owner request, Decisions section and section 4.3 |
| — | D-174: This is one request covering the current Forgel engine repository and the Forgel Code client repository. | Owner request, opening paragraph |

## Functional Requirements

- **FR-1**: ['R1: Every action the conversation agent offers to the model is an action the engine carries out; no offered action is left without a working outcome.', 'R2: The conversation agent no longer offers a task-reject decision and no longer describes one: the reply that would result from it cannot occur, while sending work back with concrete findings stays available and unchanged.', 'R3: The guidance the engine gives the conversation agent no longer names deploy as a control instruction it may perform, and every other action that guidance names as one the agent may choose exists and is carried out.', 'R4: An action the engine does not offer is never carried out; when a model answer names such an action nothing changes, and the owner receives a reply saying the request was not carried out rather than an empty or misleading answer.']
- **FR-2**: ['R5: At every stop the controlling agent is offered only decision operations the engine carries out, and an obsolete task-accept operation is neither offered nor accepted anywhere.', "R6: An operation the controlling agent returns that is not among the operations offered at that stop is refused explicitly: the refusal names the unrecognised operation, leaves the task, the release and the task's recorded findings and history unchanged, and is never carried out as rework or as any other implicit equivalent.", "R7: Every decision operation the controlling agent legitimately chooses keeps its present effect on the task or the release, including continuing, finishing, retrying, restarting, sending back with findings, rewriting the task's requirements, re-queueing, re-running the check and review, finalizing, pausing, handing over, running a release operation, asking the owner, stopping, cancelling, blocking and sending a release's change set back for a fix."]
- **FR-3**: ['R8: Behaviour, replies and leftovers that existed only for the removed task-rejection decision are gone, and nothing still reachable or used is removed.']
- **FR-4**: ['R9: Task acceptance stays absent everywhere — nothing offers, performs or answers about accepting or rejecting a task as a decision — while release approval and rejection gates, reconciliation decisions, file-proposal acceptance and rejection, and the meaning of acceptance criteria behave exactly as before.']

## User Stories

- As the owner, I want the conversation agent to offer and perform only actions the engine actually has, so that asking for something never ends in a silent no-op or an unrelated action.
- As the owner, I want sending a task back with findings to keep working exactly as it does, so that removing a leftover decision does not take away a capability I rely on.
- As the owner, I want an operation the controlling agent does not recognise to be refused and reported instead of quietly sending the task back, so that work is never reworked on a decision nobody made.
- As the owner, I want acceptance and rejection to keep their meaning for release approval, reconciliation and file proposals, so that cleaning task-level leftovers does not break the gates I depend on.

## Acceptance Criteria

- **AC-1**: ['AC1: For the conversation agent, the actions offered to the model are exactly the actions with a working outcome, and an offered action returned by the model is carried out rather than refused — verified by the repository test gate.', 'AC2: The task-reject decision is absent from the actions offered and from the guidance the agent receives, while sending a task back with findings still works — verified by the repository test gate.', 'AC3: The guidance the conversation agent receives no longer names deploy as a control instruction it may perform — verified by the repository test gate; and by review, every action that guidance names as one the agent may choose exists and is carried out.', 'AC4: A model answer naming an action the engine does not offer changes nothing and yields a reply stating that the request was not carried out — verified by the repository test gate.']
- **AC-2**: ['AC5: At every stop, every decision operation offered to the controlling agent is one the engine carries out, and no task-accept operation is offered or accepted — verified by the repository test gate.', 'AC6: A controlling-agent decision naming an operation not offered at that stop — including an obsolete task-accept operation — leaves task and release state, findings and history untouched and produces an explicit refusal naming the operation, without sending the task back — verified by the repository test gate.', 'AC7: Each decision operation the controlling agent legitimately chooses keeps its present effect — verified by the repository test gate.']
- **AC-3**: ['AC8: Nothing reachable through any command, action or reply was removed or weakened, and the removed leftovers were unreachable — verified by review together with a passing repository test gate.']
- **AC-4**: ['AC9: Nothing offers, performs or answers about accepting or rejecting a task as a decision — verified by the repository test gate.', 'AC10: Release approval and rejection gates, reconciliation decisions, file-proposal acceptance and rejection, and the meaning of acceptance criteria are unchanged — verified by review with their existing checks passing.']

## Work Packages

### 1. All requirements
- ['R1: Every action the conversation agent offers to the model is an action the engine carries out; no offered action is left without a working outcome.', 'R2: The conversation agent no longer offers a task-reject decision and no longer describes one: the reply that would result from it cannot occur, while sending work back with concrete findings stays available and unchanged.', 'R3: The guidance the engine gives the conversation agent no longer names deploy as a control instruction it may perform, and every other action that guidance names as one the agent may choose exists and is carried out.', 'R4: An action the engine does not offer is never carried out; when a model answer names such an action nothing changes, and the owner receives a reply saying the request was not carried out rather than an empty or misleading answer.']
- ['R5: At every stop the controlling agent is offered only decision operations the engine carries out, and an obsolete task-accept operation is neither offered nor accepted anywhere.', "R6: An operation the controlling agent returns that is not among the operations offered at that stop is refused explicitly: the refusal names the unrecognised operation, leaves the task, the release and the task's recorded findings and history unchanged, and is never carried out as rework or as any other implicit equivalent.", "R7: Every decision operation the controlling agent legitimately chooses keeps its present effect on the task or the release, including continuing, finishing, retrying, restarting, sending back with findings, rewriting the task's requirements, re-queueing, re-running the check and review, finalizing, pausing, handing over, running a release operation, asking the owner, stopping, cancelling, blocking and sending a release's change set back for a fix."]
- ['R8: Behaviour, replies and leftovers that existed only for the removed task-rejection decision are gone, and nothing still reachable or used is removed.']
- ['R9: Task acceptance stays absent everywhere — nothing offers, performs or answers about accepting or rejecting a task as a decision — while release approval and rejection gates, reconciliation decisions, file-proposal acceptance and rejection, and the meaning of acceptance criteria behave exactly as before.']
- ['AC1: For the conversation agent, the actions offered to the model are exactly the actions with a working outcome, and an offered action returned by the model is carried out rather than refused — verified by the repository test gate.', 'AC2: The task-reject decision is absent from the actions offered and from the guidance the agent receives, while sending a task back with findings still works — verified by the repository test gate.', 'AC3: The guidance the conversation agent receives no longer names deploy as a control instruction it may perform — verified by the repository test gate; and by review, every action that guidance names as one the agent may choose exists and is carried out.', 'AC4: A model answer naming an action the engine does not offer changes nothing and yields a reply stating that the request was not carried out — verified by the repository test gate.']
- ['AC5: At every stop, every decision operation offered to the controlling agent is one the engine carries out, and no task-accept operation is offered or accepted — verified by the repository test gate.', 'AC6: A controlling-agent decision naming an operation not offered at that stop — including an obsolete task-accept operation — leaves task and release state, findings and history untouched and produces an explicit refusal naming the operation, without sending the task back — verified by the repository test gate.', 'AC7: Each decision operation the controlling agent legitimately chooses keeps its present effect — verified by the repository test gate.']
- ['AC8: Nothing reachable through any command, action or reply was removed or weakened, and the removed leftovers were unreachable — verified by review together with a passing repository test gate.']
- ['AC9: Nothing offers, performs or answers about accepting or rejecting a task as a decision — verified by the repository test gate.', 'AC10: Release approval and rejection gates, reconciliation decisions, file-proposal acceptance and rejection, and the meaning of acceptance criteria are unchanged — verified by review with their existing checks passing.']

## End-to-end Scope

—

## Scope Boundaries

- The actions the conversation agent offers to the model and the actions it actually carries out.
- The guidance the engine gives the conversation agent where it names actions the agent may choose.
- The decision operations the controlling agent may choose at each stop, and the refusal of an operation it does not offer.
- Leftovers that existed only for the removed task-rejection decision path.
- Checks that hold the offered actions equal to the carried-out actions and prove the refusal of an unknown operation.
- Removing the deploy capability itself — its command, its handlers, the material only it uses and its documentation — which belongs to another task of this release.
- Bringing the engine's console command list, command help, diagnostic output and command documentation into line with the live commands, which belongs to another task.
- Any change in the Forgel Code client repository or in the client library.
- Adding another way of sending work back; the existing rework operation with findings stays as it is.
- Changing release approval and rejection gates, reconciliation decisions, file-proposal acceptance and rejection, or the content and meaning of acceptance criteria.
- Reintroducing, migrating or preserving task acceptance in any form.
- A full documentation rewrite; only what the product says about these actions and the checks are brought into line with delivered behaviour.

## Risks

- Removing the task-reject action touches guidance the agent receives, the offered actions and the checks that use a sample action; over-eager cleanup could delete a still-live behaviour or an assertion that still matters.
- Turning an unrecognised controlling-agent operation into an explicit refusal can convert a case that previously limped on into a stop, so every operation the agent legitimately returns must keep its effect or the flow halts on a valid decision.
- The deploy wording removed here borders the deploy-capability removal owned by another task; overlap on the same behaviour could be duplicated or undone.
- A refusal that is not clean would leave partial state behind — recorded findings or a moved task state — so the refusal itself could damage the task it refuses.
- Release approval and rejection, reconciliation, file-proposal decisions and acceptance criteria share the words accept and reject with the removed task decision; a careless sweep would break them.
- If an undeclared action still produced an empty answer, one defect (advertising a missing action) would be traded for another (a silent no-op).

## Open Questions

- None.

## Assumptions

- The offered-but-unhandled task-reject action of the conversation agent is removed rather than given a handler, because sending work back stays reachable through the existing rework path (the owner allowed either).
- The controlling agent's own send-back spelling is genuinely carried out today and therefore stays; only an operation outside what is offered at that stop is refused.
- The dead leftovers are the unreachable part of the conversation agent's task handling and the replies kept for the removed task-rejection decision; the live task actions stay as they are.
- An explicit refusal means: no state change on the task, the release or the recorded findings, a report that names the unrecognised operation, and the work left for the controlling agent — never a silently substituted rework.
- Comparing the offered action set with the carried-out action set uses checks the repository already has for the actions a role may choose.
- The deploy capability itself, the engine console command list, help, diagnostic output and command documentation belong to the other tasks of this release; this task only stops the engine telling its agent to perform actions it cannot do.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the task.
- 1.0.1 — requirements and acceptance grouped into work packages of at most four acceptance criteria; implementation wording removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.


## Summary

Finished the remaining defects of the task on top of the previous attempt.

This attempt changed two production files and two test files:
- src/forgel/controller.py: the text (non-native) answer path no longer sends a single system prompt listing the whole operation vocabulary at every stop. The prompt is now built per stop from the operations that stop offers (the same set the native declaration carries), so at task_failure, release_audit, dependency_blocked and every other stop the prompt offers only operations decide() accepts and the engine carries out. The generic role, tool and JSON guidance is unchanged.
- src/forgel/coding_agent.py: at the progress-checkpoint stop the coding agent now catches ControllerOperationRefused before ControllerError, logs the explicit refusal naming the operation and continues the attempt unchanged instead of turning it into CheckpointUnavailable and failing the task with a new infrastructure failure. A refused operation therefore leaves task state, findings and history untouched on the reachable progress-checkpoint path, not only at the other controller stops.
- tests/test_controller.py: added a test that for every controller stop (and the default stop) the system prompt of the text answer path lists exactly the stop's decision operations and never accept.
- tests/test_coding_agent.py: added two tests covering the reachable refusal path: the refusal at a progress checkpoint leaves the stored task, its result and the ledger events unchanged and logs the refusal naming the operation; and a full coding-agent run that receives an unoffered operation at the checkpoint continues from the same place, completes through a legitimate finish decision, records only that decision and never fails the task.

The earlier-attempt work stays: the unhandled task-reject action and its leftovers are removed from the conversation agent, deploy is no longer named as a control instruction in its guidance, the controlling agent offers only carried-out operations per stop, an unoffered operation (including accept) is refused explicitly instead of becoming rework, and docs/engine-behaviour.md describes the delivered refusal contract, which now matches the behaviour at every stop including the progress checkpoint.

Verified with the task's test modules plus the changed coding-agent tests: 481 tests passed (python3 -m unittest tests.test_controller tests.test_controller_native tests.test_agent tests.test_agent_native tests.test_chat_router tests.test_daemon tests.test_release_train tests.test_coding_agent).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/agent.py`
- `src/forgel/chat.py`
- `src/forgel/coding_agent.py`
- `src/forgel/controller.py`
- `src/forgel/daemon.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/release_train.py`
- `tests/test_agent.py`
- `tests/test_agent_native.py`
- `tests/test_chat_router.py`
- `tests/test_coding_agent.py`
- `tests/test_controller.py`
- `tests/test_controller_native.py`
- `tests/test_daemon.py`
- `tests/test_release_train.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_controller_native", "tests.test_agent", "tests.test_agent_native", "tests.test_chat_router", "tests.test_chat_runtime", "tests.test_daemon", "tests.test_release_train", "tests.test_i18n"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_controller_native", "tests.test_agent_native", "tests.test_chat_router", "tests.test_chat_runtime", "tests.test_i18n"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent", "tests.test_daemon"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing", "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing", "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent", "tests.test_console", "tests.test_client", "tests.test_inspection_observation_delivery"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_control_flow", "tests.test_planner", "tests.test_native_tools", "tests.test_console"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_controller_native", "tests.test_agent", "tests.test_agent_native", "tests.test_chat_router", "tests.test_daemon", "tests.test_release_train"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_controller_native", "tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_operation_changes_nothing_and_continues"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_controller_native", "tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_operation_changes_nothing_and_continues", "tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_decision_leaves_the_task_unchanged"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_controller_native", "tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_operation_changes_nothing_and_continues", "tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_decision_leaves_the_task_unchanged"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_controller_native", "tests.test_agent", "tests.test_agent_native", "tests.test_chat_router", "tests.test_daemon", "tests.test_release_train", "tests.test_coding_agent"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src/forgel/controller.py", "src/forgel/coding_agent.py", "tests/test_controller.py", "tests/test_coding_agent.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_controller_native", "tests.test_agent", "tests.test_agent_native", "tests.test_chat_router", "tests.test_daemon", "tests.test_release_train", "tests.test_coding_agent"]` → exit 0

## Final Test Output

```
running tests.test_controller.ControllerTest.test_a_decision_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_decision_is_parsed (0.036s)
FORGEL_TEST_EVENT {"duration": 0.035657, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output (0.465s)
FORGEL_TEST_EVENT {"duration": 0.464966, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole (0.033s)
FORGEL_TEST_EVENT {"duration": 0.032713, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision (0.030s)
FORGEL_TEST_EVENT {"duration": 0.02979, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again
passed tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again (0.027s)
FORGEL_TEST_EVENT {"duration": 0.026668, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix (0.015s)
running tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking
FORGEL_TEST_EVENT {"duration": 0.015062, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking (0.015s)
running tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec
FORGEL_TEST_EVENT {"duration": 0.015158, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec (0.045s)
FORGEL_TEST_EVENT {"duration": 0.04509, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output (0.410s)
FORGEL_TEST_EVENT {"duration": 0.410424, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_transport_error_is_retried
passed tests.test_controller.ControllerTest.test_a_transport_error_is_retried (0.026s)
running tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework
FORGEL_TEST_EVENT {"duration": 0.02578, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037586, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted
passed tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted (0.031s)
running tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.030647, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.029671, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_operation_offered_at_another_stop_is_refused_here", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision (0.030s)
running tests.test_controller.ControllerTest.test_an_operation_offered_at_another_stop_is_refused_here
passed tests.test_controller.ControllerTest.test_an_operation_offered_at_another_stop_is_refused_here (0.030s)
FORGEL_TEST_EVENT {"duration": 0.03021, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_operation_offered_at_another_stop_is_refused_here", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again
passed tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again (0.028s)
FORGEL_TEST_EVENT {"duration": 0.02789, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision (0.028s)
FORGEL_TEST_EVENT {"duration": 0.028447, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again
passed tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029901, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again (0.034s)
FORGEL_TEST_EVENT {"duration": 0.033842, "status": "passed", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_start"}
running tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages
passed tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015575, "status": "passed", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_start"}
running tests.test_controller.ControllerTest.test_finish_is_a_progress_operation
passed tests.test_controller.ControllerTest.test_finish_is_a_progress_operation (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015333, "status": "passed", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_start"}
running tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request
passed tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027342, "status": "passed", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_start"}
running tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work
passed tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014339, "status": "passed", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file
passed tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032179, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_controller_can_page_the_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_page_the_context (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029768, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads
passed tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031126, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only
passed tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014746, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions
passed tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions (0.040s)
FORGEL_TEST_EVENT {"duration": 0.039565, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_text_prompt_offers_exactly_the_stop_operations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_text_prompt_offers_exactly_the_stop_operations", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_text_prompt_offers_exactly_the_stop_operations (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069256, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_text_prompt_offers_exactly_the_stop_operations", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable (0.033s)
running tests.test_controller.ControllerTest.test_tool_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.033413, "status": "passed", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_tool_markup_is_asked_again (0.037s)
FORGEL_TEST_EVENT {"duration": 0.03684, "status": "passed", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_xml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_xml_markup_is_asked_again (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032218, "status": "passed", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_start"}
running tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation
passed tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024357, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021317, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010717, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011059, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision
FORGEL_TEST_EVENT {"duration": 0.041182, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision (0.041s)
running tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support
passed tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020582, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010629, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019674, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019496, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json
passed tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025773, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027128, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered
passed tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013914, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped
passed tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042362, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067349, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues
passed tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023708, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order
passed tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025316, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages
passed tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024012, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042427, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled (0.041s)
running tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned
FORGEL_TEST_EVENT {"duration": 0.041293, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned (0.043s)
FORGEL_TEST_EVENT {"duration": 0.04266, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan (0.040s)
FORGEL_TEST_EVENT {"duration": 0.039695, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context
passed tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context (0.038s)
FORGEL_TEST_EVENT {"duration": 0.03833, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer
passed tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041246, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer
passed tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053386, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it (0.045s)
FORGEL_TEST_EVENT {"duration": 0.044835, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded
passed tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded (6.057s)
FORGEL_TEST_EVENT {"duration": 6.056975, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action
passed tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action (0.102s)
FORGEL_TEST_EVENT {"duration": 0.101883, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions (0.136s)
running tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact
FORGEL_TEST_EVENT {"duration": 0.136072, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045369, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open
passed tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010282, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer
FORGEL_TEST_EVENT {"duration": 0.041495, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_finish"}
passed tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer (0.041s)
running tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work (0.042s)
running tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer
FORGEL_TEST_EVENT {"duration": 0.042011, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015636, "status": "passed", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_start"}
running tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository
passed tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084137, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_start"}
running tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering
passed tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering (0.102s)
FORGEL_TEST_EVENT {"duration": 0.101523, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_finish"}
running tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_start"}
passed tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued (0.033s)
FORGEL_TEST_EVENT {"duration": 0.032818, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer
passed tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer (0.048s)
FORGEL_TEST_EVENT {"duration": 0.047945, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_start"}
running tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt
passed tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt (0.038s)
FORGEL_TEST_EVENT {"duration": 0.03771, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_start"}
running tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop
passed tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop (0.078s)
FORGEL_TEST_EVENT {"duration": 0.077834, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_finish"}
running tests.test_agent.AgentTest.test_broken_json_is_not_dumped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_start"}
passed tests.test_agent.AgentTest.test_broken_json_is_not_dumped (6.066s)
FORGEL_TEST_EVENT {"duration": 6.066098, "status": "passed", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects
passed tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052821, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions
passed tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093211, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_finish"}
running tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036842, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_reads_only_tracked_documents
passed tests.test_agent.AgentTest.test_context_reads_only_tracked_documents (0.211s)
FORGEL_TEST_EVENT {"duration": 0.211369, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_finish"}
running tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping (0.013s)
running tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden
FORGEL_TEST_EVENT {"duration": 0.012724, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_start"}
passed tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden (0.008s)
running tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback
FORGEL_TEST_EVENT {"duration": 0.008071, "status": "passed", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_start"}
passed tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012035, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_finish"}
running tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_start"}
passed tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation (0.012s)
running tests.test_agent.AgentTest.test_failure_is_explained_to_the_user
FORGEL_TEST_EVENT {"duration": 0.011625, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_start"}
passed tests.test_agent.AgentTest.test_failure_is_explained_to_the_user (0.012s)
running tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped
FORGEL_TEST_EVENT {"duration": 0.012161, "status": "passed", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_start"}
passed tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped (6.050s)
running tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash
FORGEL_TEST_EVENT {"duration": 6.049502, "status": "passed", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_start"}
passed tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash (6.052s)
FORGEL_TEST_EVENT {"duration": 6.052013, "status": "passed", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_start"}
running tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order
passed tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017586, "status": "passed", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_finish"}
running tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_start"}
passed tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021786, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_start"}
running tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback
passed tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023393, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_start"}
running tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump
passed tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump (6.031s)
FORGEL_TEST_EVENT {"duration": 6.031497, "status": "passed", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_finish"}
running tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_start"}
passed tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053819, "status": "passed", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_start"}
running tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary
passed tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary (0.102s)
FORGEL_TEST_EVENT {"duration": 0.101596, "status": "passed", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_finish"}
running tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_start"}
passed tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012309, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_start"}
running tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json
FORGEL_TEST_EVENT {"duration": 0.012906, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_start"}
passed tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json (0.013s)
running tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed
passed tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed (0.051s)
FORGEL_TEST_EVENT {"duration": 0.050789, "status": "passed", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_start"}
running tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts
passed tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012742, "status": "passed", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_start"}
running tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns
passed tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns (0.216s)
FORGEL_TEST_EVENT {"duration": 0.215794, "status": "passed", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_start"}
running tests.test_agent.AgentTest.test_structured_reply_aliases_are_read
passed tests.test_agent.AgentTest.test_structured_reply_aliases_are_read (0.017s)
FORGEL_TEST_EVENT {"duration": 0.01688, "status": "passed", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_start"}
running tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions
passed tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions (0.155s)
running tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake
FORGEL_TEST_EVENT {"duration": 0.155071, "status": "passed", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake (0.013s)
running tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository
FORGEL_TEST_EVENT {"duration": 0.013358, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository (0.076s)
FORGEL_TEST_EVENT {"duration": 0.07636, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_finish"}
running tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05335, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_finish"}
running tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007635, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions
passed tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007052, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup
passed tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup (0.056s)
running tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase
FORGEL_TEST_EVENT {"duration": 0.056391, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020259, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_start"}
running tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user
passed tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015578, "status": "passed", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_finish"}
running tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_start"}
passed tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status (0.071s)
FORGEL_TEST_EVENT {"duration": 0.070852, "status": "passed", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path (0.074s)
FORGEL_TEST_EVENT {"duration": 0.073782, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available
passed tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available (0.077s)
FORGEL_TEST_EVENT {"duration": 0.076966, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported
passed tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported (0.076s)
FORGEL_TEST_EVENT {"duration": 0.0764, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them (0.078s)
running tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework
FORGEL_TEST_EVENT {"duration": 0.077882, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017444, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_reject_and_no_deploy_guidance", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_reject_and_no_deploy_guidance
passed tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_reject_and_no_deploy_guidance (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015915, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_reject_and_no_deploy_guidance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively
passed tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively (0.094s)
FORGEL_TEST_EVENT {"duration": 0.093924, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again
passed tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070297, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again (0.034s)
running tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order
FORGEL_TEST_EVENT {"duration": 0.033641, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order (0.038s)
FORGEL_TEST_EVENT {"duration": 0.038334, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome
passed tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076369, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape
passed tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040409, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat
passed tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat (0.234s)
FORGEL_TEST_EVENT {"duration": 0.23391, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped (0.445s)
running tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model
FORGEL_TEST_EVENT {"duration": 0.445111, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051997, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields
passed tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063733, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues
passed tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051716, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories (1.388s)
FORGEL_TEST_EVENT {"duration": 1.388404, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created (0.358s)
FORGEL_TEST_EVENT {"duration": 0.357841, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories
passed tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories (0.614s)
FORGEL_TEST_EVENT {"duration": 0.614191, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project (0.091s)
FORGEL_TEST_EVENT {"duration": 0.091427, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017003, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled
passed tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled (0.839s)
FORGEL_TEST_EVENT {"duration": 0.83916, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect (0.017s)
running tests.test_chat_router.RouterTest.test_help
FORGEL_TEST_EVENT {"duration": 0.01733, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_help (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014876, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_list_and_status
passed tests.test_chat_router.RouterTest.test_list_and_status (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027185, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_creates_a_project
passed tests.test_chat_router.RouterTest.test_new_creates_a_project (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021894, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_without_name_derives_one
passed tests.test_chat_router.RouterTest.test_new_without_name_derives_one (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022334, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_pause_and_resume
passed tests.test_chat_router.RouterTest.test_pause_and_resume (0.017s)
FORGEL_TEST_EVENT {"duration": 0.01735, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes
passed tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes (0.029s)
running tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement
FORGEL_TEST_EVENT {"duration": 0.028834, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027931, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate
passed tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015848, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon
passed tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012981, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_staging_approval_through_chat
passed tests.test_chat_router.RouterTest.test_staging_approval_through_chat (0.015s)
running tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace
FORGEL_TEST_EVENT {"duration": 0.015443, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012911, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_unknown_project_is_reported
passed tests.test_chat_router.RouterTest.test_unknown_project_is_reported (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008123, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release
passed tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release (0.079s)
FORGEL_TEST_EVENT {"duration": 0.078988, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan (0.130s)
FORGEL_TEST_EVENT {"duration": 0.130203, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work (0.126s)
FORGEL_TEST_EVENT {"duration": 0.126408, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects (0.136s)
FORGEL_TEST_EVENT {"duration": 0.136296, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062399, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out (0.059s)
running tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure
FORGEL_TEST_EVENT {"duration": 0.059301, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076143, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015315, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints
passed tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints (0.007s)
running tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set
FORGEL_TEST_EVENT {"duration": 0.00652, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set (0.031s)
running tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language
FORGEL_TEST_EVENT {"duration": 0.030534, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language (0.013s)
running tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause
FORGEL_TEST_EVENT {"duration": 0.013446, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060543, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported
passed tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007795, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message (0.075s)
FORGEL_TEST_EVENT {"duration": 0.075099, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project
passed tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project (0.026s)
FORGEL_TEST_EVENT {"duration": 0.026142, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action (0.157s)
FORGEL_TEST_EVENT {"duration": 0.157308, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy (0.039s)
FORGEL_TEST_EVENT {"duration": 0.039259, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027635, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action (0.156s)
FORGEL_TEST_EVENT {"duration": 0.156287, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action (0.151s)
FORGEL_TEST_EVENT {"duration": 0.150506, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action (0.129s)
FORGEL_TEST_EVENT {"duration": 0.129154, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action (0.081s)
FORGEL_TEST_EVENT {"duration": 0.081256, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action (0.065s)
FORGEL_TEST_EVENT {"duration": 0.06477, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066779, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action (0.090s)
FORGEL_TEST_EVENT {"duration": 0.089732, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent (0.130s)
FORGEL_TEST_EVENT {"duration": 0.129607, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog (0.014s)
running tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating
FORGEL_TEST_EVENT {"duration": 0.014131, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013724, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent (0.013s)
running tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value
FORGEL_TEST_EVENT {"duration": 0.012846, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007706, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language
passed tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language (0.113s)
FORGEL_TEST_EVENT {"duration": 0.112791, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034399, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues
passed tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues (12.266s)
FORGEL_TEST_EVENT {"duration": 12.265639, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework
passed tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework (0.131s)
FORGEL_TEST_EVENT {"duration": 0.130605, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat
passed tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059166, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012215, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016684, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020408, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source
passed tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036441, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started
passed tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017804, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable
passed tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024476, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task
passed tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task (0.021s)
running tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work
FORGEL_TEST_EVENT {"duration": 0.020934, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034427, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable
passed tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable (0.020s)
running tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it
FORGEL_TEST_EVENT {"duration": 0.02017, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024397, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped
passed tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped (0.050s)
FORGEL_TEST_EVENT {"duration": 0.050002, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review
passed tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045251, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064727, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started
passed tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started (0.018s)
running tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure
FORGEL_TEST_EVENT {"duration": 0.018188, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure (0.000s)
running tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller
passed tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031751, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller
passed tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018383, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_unoffered_controller_operation_changes_nothing", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_an_unoffered_controller_operation_changes_nothing
passed tests.test_daemon.DaemonTest.test_an_unoffered_controller_operation_changes_nothing (0.024s)
running tests.test_daemon.DaemonTest.test_an_unoffered_progress_decision_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.023902, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_unoffered_controller_operation_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_unoffered_progress_decision_changes_nothing", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_an_unoffered_progress_decision_changes_nothing (0.013s)
running tests.test_daemon.DaemonTest.test_done_project_is_not_rerun
FORGEL_TEST_EVENT {"duration": 0.013205, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_unoffered_progress_decision_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_done_project_is_not_rerun", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_done_project_is_not_rerun (1.834s)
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
FORGEL_TEST_EVENT {"duration": 1.833695, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_done_project_is_not_rerun", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped
passed tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051179, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state
passed tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state (0.336s)
FORGEL_TEST_EVENT {"duration": 0.335513, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds
passed tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds (0.025s)
running tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry
FORGEL_TEST_EVENT {"duration": 0.025241, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012837, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_once_processes_a_pending_project", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_once_processes_a_pending_project
passed tests.test_daemon.DaemonTest.test_once_processes_a_pending_project (1.561s)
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
running tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.560741, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_once_processes_a_pending_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work (0.022s)
running tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output
FORGEL_TEST_EVENT {"duration": 0.021587, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work", "type": "test_finish"}
passed tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed
passed tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064002, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort
passed tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort (0.044s)
running tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.04374, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task (0.043s)
FORGEL_TEST_EVENT {"duration": 0.043436, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite
passed tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite (0.038s)
running tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable
FORGEL_TEST_EVENT {"duration": 0.038409, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040006, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty
passed tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty (0.043s)
FORGEL_TEST_EVENT {"duration": 0.043497, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository (0.931s)
FORGEL_TEST_EVENT {"duration": 0.931229, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing (0.772s)
FORGEL_TEST_EVENT {"duration": 0.772147, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task (1.690s)
FORGEL_TEST_EVENT {"duration": 1.690052, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release (2.351s)
FORGEL_TEST_EVENT {"duration": 2.351311, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate (1.245s)
FORGEL_TEST_EVENT {"duration": 1.244835, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation
passed tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation (1.379s)
FORGEL_TEST_EVENT {"duration": 1.3795, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_conflicting_tag_is_moved_to_the_current_release_commit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_conflicting_tag_is_moved_to_the_current_release_commit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_conflicting_tag_is_moved_to_the_current_release_commit (2.762s)
FORGEL_TEST_EVENT {"duration": 2.76166, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_conflicting_tag_is_moved_to_the_current_release_commit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active (1.078s)
FORGEL_TEST_EVENT {"duration": 1.077942, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied (1.265s)
FORGEL_TEST_EVENT {"duration": 1.265499, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits
passed tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits (1.909s)
FORGEL_TEST_EVENT {"duration": 1.908704, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned (1.159s)
FORGEL_TEST_EVENT {"duration": 1.159494, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned (0.986s)
FORGEL_TEST_EVENT {"duration": 0.986239, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes (1.818s)
FORGEL_TEST_EVENT {"duration": 1.818335, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication (4.054s)
FORGEL_TEST_EVENT {"duration": 4.054313, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped (0.772s)
FORGEL_TEST_EVENT {"duration": 0.772371, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work (0.925s)
FORGEL_TEST_EVENT {"duration": 0.924767, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller (0.976s)
FORGEL_TEST_EVENT {"duration": 0.975518, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff (1.049s)
FORGEL_TEST_EVENT {"duration": 1.04875, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work (1.085s)
FORGEL_TEST_EVENT {"duration": 1.084984, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks (0.880s)
FORGEL_TEST_EVENT {"duration": 0.879532, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task (1.026s)
FORGEL_TEST_EVENT {"duration": 1.026312, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task (0.849s)
FORGEL_TEST_EVENT {"duration": 0.849202, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only (0.981s)
FORGEL_TEST_EVENT {"duration": 0.980915, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available (2.399s)
FORGEL_TEST_EVENT {"duration": 2.398665, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly (0.946s)
FORGEL_TEST_EVENT {"duration": 0.945517, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused (0.906s)
FORGEL_TEST_EVENT {"duration": 0.906109, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun (1.290s)
FORGEL_TEST_EVENT {"duration": 1.290237, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail
passed tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail (1.100s)
FORGEL_TEST_EVENT {"duration": 1.100155, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision (0.898s)
FORGEL_TEST_EVENT {"duration": 0.897638, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported
passed tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported (1.138s)
FORGEL_TEST_EVENT {"duration": 1.13828, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository
passed tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository (1.000s)
FORGEL_TEST_EVENT {"duration": 0.999933, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned (1.144s)
FORGEL_TEST_EVENT {"duration": 1.144041, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned (1.126s)
FORGEL_TEST_EVENT {"duration": 1.125646, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor (1.208s)
FORGEL_TEST_EVENT {"duration": 1.207694, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned (1.166s)
FORGEL_TEST_EVENT {"duration": 1.165899, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository (1.820s)
FORGEL_TEST_EVENT {"duration": 1.820441, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it (0.770s)
FORGEL_TEST_EVENT {"duration": 0.770147, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited (0.877s)
FORGEL_TEST_EVENT {"duration": 0.877298, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work (0.928s)
FORGEL_TEST_EVENT {"duration": 0.927952, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed (0.968s)
FORGEL_TEST_EVENT {"duration": 0.968295, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves (1.560s)
FORGEL_TEST_EVENT {"duration": 1.560462, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication (0.775s)
FORGEL_TEST_EVENT {"duration": 0.774917, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation (1.646s)
FORGEL_TEST_EVENT {"duration": 1.645569, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest (1.777s)
FORGEL_TEST_EVENT {"duration": 1.777348, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks (1.082s)
FORGEL_TEST_EVENT {"duration": 1.082304, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled
passed tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled (0.776s)
FORGEL_TEST_EVENT {"duration": 0.776353, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason
passed tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason (0.939s)
FORGEL_TEST_EVENT {"duration": 0.939277, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped (0.836s)
FORGEL_TEST_EVENT {"duration": 0.835542, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both
passed tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both (2.114s)
FORGEL_TEST_EVENT {"duration": 2.114045, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task (1.013s)
FORGEL_TEST_EVENT {"duration": 1.012849, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task (1.212s)
FORGEL_TEST_EVENT {"duration": 1.211942, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait (0.895s)
FORGEL_TEST_EVENT {"duration": 0.895372, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work
passed tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work (0.771s)
FORGEL_TEST_EVENT {"duration": 0.770815, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state
passed tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state (0.974s)
FORGEL_TEST_EVENT {"duration": 0.973759, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding
passed tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding (0.883s)
FORGEL_TEST_EVENT {"duration": 0.88305, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train (0.894s)
FORGEL_TEST_EVENT {"duration": 0.893774, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task (0.798s)
FORGEL_TEST_EVENT {"duration": 0.79814, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release (1.192s)
FORGEL_TEST_EVENT {"duration": 1.191988, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it
passed tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it (1.467s)
FORGEL_TEST_EVENT {"duration": 1.466801, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision
passed tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision (1.389s)
FORGEL_TEST_EVENT {"duration": 1.388645, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit (1.005s)
FORGEL_TEST_EVENT {"duration": 1.004977, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit
passed tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit (1.106s)
FORGEL_TEST_EVENT {"duration": 1.106028, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding (1.790s)
FORGEL_TEST_EVENT {"duration": 1.789948, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running (1.390s)
FORGEL_TEST_EVENT {"duration": 1.390156, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round (1.362s)
FORGEL_TEST_EVENT {"duration": 1.362478, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller (1.315s)
FORGEL_TEST_EVENT {"duration": 1.314987, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused (1.202s)
FORGEL_TEST_EVENT {"duration": 1.201962, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused (0.919s)
FORGEL_TEST_EVENT {"duration": 0.919189, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context (1.107s)
FORGEL_TEST_EVENT {"duration": 1.106642, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately
passed tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately (1.432s)
FORGEL_TEST_EVENT {"duration": 1.432373, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected
passed tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected (1.123s)
FORGEL_TEST_EVENT {"duration": 1.123288, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents (1.087s)
FORGEL_TEST_EVENT {"duration": 1.087075, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks (1.089s)
FORGEL_TEST_EVENT {"duration": 1.088671, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing (0.874s)
FORGEL_TEST_EVENT {"duration": 0.87386, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing
passed tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing (0.799s)
FORGEL_TEST_EVENT {"duration": 0.799416, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller
passed tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller (1.095s)
FORGEL_TEST_EVENT {"duration": 1.094508, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused (0.916s)
FORGEL_TEST_EVENT {"duration": 0.916302, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used (1.708s)
FORGEL_TEST_EVENT {"duration": 1.708486, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried (1.037s)
FORGEL_TEST_EVENT {"duration": 1.037276, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor
passed tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor (1.104s)
FORGEL_TEST_EVENT {"duration": 1.104063, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request
passed tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request (1.316s)
FORGEL_TEST_EVENT {"duration": 1.315562, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap
passed tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap (1.019s)
FORGEL_TEST_EVENT {"duration": 1.01874, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity (0.946s)
FORGEL_TEST_EVENT {"duration": 0.945992, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure (0.934s)
FORGEL_TEST_EVENT {"duration": 0.933928, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog
passed tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog (0.770s)
FORGEL_TEST_EVENT {"duration": 0.769544, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks (0.925s)
FORGEL_TEST_EVENT {"duration": 0.924938, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set
passed tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set (0.997s)
FORGEL_TEST_EVENT {"duration": 0.997142, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event (0.761s)
FORGEL_TEST_EVENT {"duration": 0.761289, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task (26.671s)
FORGEL_TEST_EVENT {"duration": 26.671247, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings (29.094s)
FORGEL_TEST_EVENT {"duration": 29.093676, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees (0.992s)
FORGEL_TEST_EVENT {"duration": 0.991873, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files
passed tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files (1.890s)
FORGEL_TEST_EVENT {"duration": 1.889707, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_finalization_discards_task_transcripts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_discards_task_transcripts", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_finalization_discards_task_transcripts (1.582s)
FORGEL_TEST_EVENT {"duration": 1.58163, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_discards_task_transcripts", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework (0.902s)
FORGEL_TEST_EVENT {"duration": 0.902025, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only
passed tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only (1.199s)
FORGEL_TEST_EVENT {"duration": 1.199427, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set
passed tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set (0.692s)
FORGEL_TEST_EVENT {"duration": 0.691585, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller (1.008s)
FORGEL_TEST_EVENT {"duration": 1.00767, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository
passed tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository (2.802s)
FORGEL_TEST_EVENT {"duration": 2.801537, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains (1.167s)
FORGEL_TEST_EVENT {"duration": 1.167222, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing (1.974s)
FORGEL_TEST_EVENT {"duration": 1.974157, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused (1.018s)
FORGEL_TEST_EVENT {"duration": 1.017879, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing (0.856s)
FORGEL_TEST_EVENT {"duration": 0.855546, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan (1.015s)
FORGEL_TEST_EVENT {"duration": 1.015213, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release
passed tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release (2.224s)
FORGEL_TEST_EVENT {"duration": 2.224039, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code (1.081s)
FORGEL_TEST_EVENT {"duration": 1.08136, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings (1.795s)
FORGEL_TEST_EVENT {"duration": 1.794859, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line (1.253s)
FORGEL_TEST_EVENT {"duration": 1.252535, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck (1.806s)
FORGEL_TEST_EVENT {"duration": 1.805872, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan (1.300s)
FORGEL_TEST_EVENT {"duration": 1.300353, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict (1.316s)
FORGEL_TEST_EVENT {"duration": 1.315928, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits (1.271s)
FORGEL_TEST_EVENT {"duration": 1.270673, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer (1.209s)
FORGEL_TEST_EVENT {"duration": 1.209295, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings (1.314s)
FORGEL_TEST_EVENT {"duration": 1.314257, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state (1.050s)
FORGEL_TEST_EVENT {"duration": 1.049865, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default (1.060s)
FORGEL_TEST_EVENT {"duration": 1.059604, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement (1.044s)
FORGEL_TEST_EVENT {"duration": 1.043747, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action (1.227s)
FORGEL_TEST_EVENT {"duration": 1.226566, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page (1.324s)
FORGEL_TEST_EVENT {"duration": 1.324239, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap (1.239s)
FORGEL_TEST_EVENT {"duration": 1.238728, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix (1.132s)
FORGEL_TEST_EVENT {"duration": 1.132297, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors (1.388s)
FORGEL_TEST_EVENT {"duration": 1.38798, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged (1.181s)
FORGEL_TEST_EVENT {"duration": 1.18053, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs (1.404s)
FORGEL_TEST_EVENT {"duration": 1.403895, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict (1.284s)
FORGEL_TEST_EVENT {"duration": 1.283796, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release (1.104s)
FORGEL_TEST_EVENT {"duration": 1.103927, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix (1.150s)
FORGEL_TEST_EVENT {"duration": 1.149883, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context (1.097s)
FORGEL_TEST_EVENT {"duration": 1.097036, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement (1.130s)
FORGEL_TEST_EVENT {"duration": 1.130374, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases (0.904s)
FORGEL_TEST_EVENT {"duration": 0.90387, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs (1.021s)
FORGEL_TEST_EVENT {"duration": 1.021041, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions (0.915s)
FORGEL_TEST_EVENT {"duration": 0.914703, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings (1.038s)
FORGEL_TEST_EVENT {"duration": 1.037674, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls (1.203s)
FORGEL_TEST_EVENT {"duration": 1.202538, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page (1.363s)
FORGEL_TEST_EVENT {"duration": 1.362704, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text (1.210s)
FORGEL_TEST_EVENT {"duration": 1.21033, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text (1.149s)
FORGEL_TEST_EVENT {"duration": 1.149185, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision (1.114s)
FORGEL_TEST_EVENT {"duration": 1.114166, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict (1.036s)
FORGEL_TEST_EVENT {"duration": 1.035736, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings (1.073s)
FORGEL_TEST_EVENT {"duration": 1.073475, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions (1.183s)
FORGEL_TEST_EVENT {"duration": 1.183479, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls (1.156s)
FORGEL_TEST_EVENT {"duration": 1.155919, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools (1.265s)
FORGEL_TEST_EVENT {"duration": 1.26511, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions (1.225s)
FORGEL_TEST_EVENT {"duration": 1.225079, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result (1.115s)
FORGEL_TEST_EVENT {"duration": 1.114665, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit (1.115s)
FORGEL_TEST_EVENT {"duration": 1.114799, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk (1.068s)
FORGEL_TEST_EVENT {"duration": 1.067874, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission (1.140s)
FORGEL_TEST_EVENT {"duration": 1.139878, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call (1.116s)
FORGEL_TEST_EVENT {"duration": 1.115913, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose (1.237s)
FORGEL_TEST_EVENT {"duration": 1.236974, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text (1.517s)
FORGEL_TEST_EVENT {"duration": 1.51671, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text (1.503s)
FORGEL_TEST_EVENT {"duration": 1.502795, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues (1.355s)
FORGEL_TEST_EVENT {"duration": 1.355429, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools (1.274s)
FORGEL_TEST_EVENT {"duration": 1.274379, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete (5.039s)
FORGEL_TEST_EVENT {"duration": 5.03913, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error (1.266s)
FORGEL_TEST_EVENT {"duration": 1.265748, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error (1.124s)
FORGEL_TEST_EVENT {"duration": 1.123697, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release (2.135s)
FORGEL_TEST_EVENT {"duration": 2.134533, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it (1.228s)
FORGEL_TEST_EVENT {"duration": 1.228109, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks
passed tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks (1.116s)
FORGEL_TEST_EVENT {"duration": 1.116483, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs
passed tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs (0.791s)
FORGEL_TEST_EVENT {"duration": 0.790747, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit (0.736s)
FORGEL_TEST_EVENT {"duration": 0.736461, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions (0.704s)
FORGEL_TEST_EVENT {"duration": 0.704158, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree
passed tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree (32.675s)
FORGEL_TEST_EVENT {"duration": 32.674651, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state (1.910s)
FORGEL_TEST_EVENT {"duration": 1.910384, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release
passed tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release (0.750s)
FORGEL_TEST_EVENT {"duration": 0.749841, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_version_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_version_rules (0.723s)
FORGEL_TEST_EVENT {"duration": 0.722553, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole (0.829s)
FORGEL_TEST_EVENT {"duration": 0.8285, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite (0.607s)
FORGEL_TEST_EVENT {"duration": 0.607409, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit (0.909s)
FORGEL_TEST_EVENT {"duration": 0.908836, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project (0.577s)
FORGEL_TEST_EVENT {"duration": 0.57696, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output (0.859s)
FORGEL_TEST_EVENT {"duration": 0.859186, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files (0.895s)
FORGEL_TEST_EVENT {"duration": 0.89524, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository
passed tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository (1.562s)
FORGEL_TEST_EVENT {"duration": 1.561568, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded (0.846s)
FORGEL_TEST_EVENT {"duration": 0.845569, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt (1.037s)
FORGEL_TEST_EVENT {"duration": 1.037144, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task (0.921s)
FORGEL_TEST_EVENT {"duration": 0.921391, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over (0.768s)
FORGEL_TEST_EVENT {"duration": 0.767764, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt (0.725s)
FORGEL_TEST_EVENT {"duration": 0.725101, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call (0.442s)
FORGEL_TEST_EVENT {"duration": 0.442002, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_decision_leaves_the_task_unchanged", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_decision_leaves_the_task_unchanged
passed tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_decision_leaves_the_task_unchanged (0.525s)
FORGEL_TEST_EVENT {"duration": 0.525416, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_decision_leaves_the_task_unchanged", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_operation_changes_nothing_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_operation_changes_nothing_and_continues", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_operation_changes_nothing_and_continues (1.291s)
FORGEL_TEST_EVENT {"duration": 1.290903, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_operation_changes_nothing_and_continues", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions (1.230s)
FORGEL_TEST_EVENT {"duration": 1.229932, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn (0.877s)
FORGEL_TEST_EVENT {"duration": 0.877067, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt (0.790s)
FORGEL_TEST_EVENT {"duration": 0.790192, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work (0.840s)
FORGEL_TEST_EVENT {"duration": 0.839536, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.401861, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show (0.402s)
running tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done
passed tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done (0.765s)
FORGEL_TEST_EVENT {"duration": 0.76504, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share (1.759s)
FORGEL_TEST_EVENT {"duration": 1.758667, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project (0.683s)
FORGEL_TEST_EVENT {"duration": 0.683455, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected
passed tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected (0.465s)
FORGEL_TEST_EVENT {"duration": 0.464895, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_working_read_is_bounded_to_one_page_and_complete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_working_read_is_bounded_to_one_page_and_complete", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_working_read_is_bounded_to_one_page_and_complete (0.542s)
FORGEL_TEST_EVENT {"duration": 0.541781, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_working_read_is_bounded_to_one_page_and_complete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size
passed tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size (0.446s)
FORGEL_TEST_EVENT {"duration": 0.445574, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why
passed tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why (0.429s)
FORGEL_TEST_EVENT {"duration": 0.428623, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config
passed tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config (0.454s)
FORGEL_TEST_EVENT {"duration": 0.453945, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens
passed tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens (0.471s)
FORGEL_TEST_EVENT {"duration": 0.470679, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions (1.760s)
FORGEL_TEST_EVENT {"duration": 1.760319, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task (2.065s)
FORGEL_TEST_EVENT {"duration": 2.065016, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them (2.221s)
FORGEL_TEST_EVENT {"duration": 2.220913, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded (1.110s)
FORGEL_TEST_EVENT {"duration": 1.109881, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers
passed tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers (0.582s)
FORGEL_TEST_EVENT {"duration": 0.58195, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit
FORGEL_TEST_EVENT {"duration": 0.53864, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit (0.539s)
running tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha
passed tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha (0.599s)
FORGEL_TEST_EVENT {"duration": 0.599074, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_oversized_observation_keeps_every_prompt_within_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_oversized_observation_keeps_every_prompt_within_budget", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_oversized_observation_keeps_every_prompt_within_budget (1.446s)
FORGEL_TEST_EVENT {"duration": 1.446101, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_oversized_observation_keeps_every_prompt_within_budget", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files (1.386s)
FORGEL_TEST_EVENT {"duration": 1.385749, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell
passed tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell (0.494s)
FORGEL_TEST_EVENT {"duration": 0.49418, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured
passed tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured (1.194s)
FORGEL_TEST_EVENT {"duration": 1.193728, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files (1.011s)
FORGEL_TEST_EVENT {"duration": 1.010986, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work (1.111s)
FORGEL_TEST_EVENT {"duration": 1.11129, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact (1.323s)
FORGEL_TEST_EVENT {"duration": 1.323361, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files (1.216s)
FORGEL_TEST_EVENT {"duration": 1.215856, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues (0.859s)
[agent] 20261231140550_inspect-and-finish: context handoff to session 2 (~7317/3072 tokens)
FORGEL_TEST_EVENT {"duration": 0.859425, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_context_page_returns_every_page_without_repeating_the_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_context_page_returns_every_page_without_repeating_the_action", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_context_page_returns_every_page_without_repeating_the_action (0.802s)
FORGEL_TEST_EVENT {"duration": 0.801524, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_context_page_returns_every_page_without_repeating_the_action", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task (1.597s)
FORGEL_TEST_EVENT {"duration": 1.59685, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed (0.389s)
FORGEL_TEST_EVENT {"duration": 0.389098, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed
passed tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed (0.446s)
FORGEL_TEST_EVENT {"duration": 0.445932, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files (0.941s)
FORGEL_TEST_EVENT {"duration": 0.941106, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails
passed tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails (0.648s)
FORGEL_TEST_EVENT {"duration": 0.648482, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost
passed tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost (1.996s)
FORGEL_TEST_EVENT {"duration": 1.996248, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change (0.421s)
FORGEL_TEST_EVENT {"duration": 0.421034, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text (0.395s)
FORGEL_TEST_EVENT {"duration": 0.395134, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash (0.403s)
FORGEL_TEST_EVENT {"duration": 0.402801, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable (0.589s)
FORGEL_TEST_EVENT {"duration": 0.589321, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration
passed tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration (0.560s)
FORGEL_TEST_EVENT {"duration": 0.560339, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs (1.903s)
FORGEL_TEST_EVENT {"duration": 1.903447, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step (1.265s)
[agent] 20261231140602_record-the-handoff: context handoff to session 2 (~6218/3072 tokens)
running tests.test_coding_agent.CodingAgentTest.test_handoff_state_is_bounded_and_pages_survive_handover
[agent] 20261231140602_record-the-handoff: context handoff to session 3 (~7898/3072 tokens)
FORGEL_TEST_EVENT {"duration": 1.265111, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_state_is_bounded_and_pages_survive_handover", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_handoff_state_is_bounded_and_pages_survive_handover (1.368s)
[agent] 20261231140603_keep-the-handoff-state-bounded: context handoff to session 2 (~12301/9000 tokens)
FORGEL_TEST_EVENT {"duration": 1.367517, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_state_is_bounded_and_pages_survive_handover", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session
passed tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session (1.016s)
FORGEL_TEST_EVENT {"duration": 1.015837, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry
passed tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry (0.563s)
FORGEL_TEST_EVENT {"duration": 0.563065, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_long_step_observations_are_delivered_paged_in_the_prompt", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_long_step_observations_are_delivered_paged_in_the_prompt
passed tests.test_coding_agent.CodingAgentTest.test_long_step_observations_are_delivered_paged_in_the_prompt (2.418s)
FORGEL_TEST_EVENT {"duration": 2.417625, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_long_step_observations_are_delivered_paged_in_the_prompt", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_native_context_page_reads_a_long_observation_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_native_context_page_reads_a_long_observation_page", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_native_context_page_reads_a_long_observation_page (1.032s)
FORGEL_TEST_EVENT {"duration": 1.032162, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_native_context_page_reads_a_long_observation_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary
passed tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary (0.549s)
FORGEL_TEST_EVENT {"duration": 0.548654, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_page_continuations_past_the_repeat_limit_reach_the_line_end
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_page_continuations_past_the_repeat_limit_reach_the_line_end", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_page_continuations_past_the_repeat_limit_reach_the_line_end (0.942s)
FORGEL_TEST_EVENT {"duration": 0.942079, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_page_continuations_past_the_repeat_limit_reach_the_line_end", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected (0.746s)
FORGEL_TEST_EVENT {"duration": 0.74609, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed (0.612s)
FORGEL_TEST_EVENT {"duration": 0.611998, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_prompt_observation_pages_a_long_one", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_prompt_observation_pages_a_long_one
passed tests.test_coding_agent.CodingAgentTest.test_prompt_observation_pages_a_long_one (0.392s)
FORGEL_TEST_EVENT {"duration": 0.392189, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_prompt_observation_pages_a_long_one", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes (0.389s)
FORGEL_TEST_EVENT {"duration": 0.388836, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines (0.404s)
FORGEL_TEST_EVENT {"duration": 0.403712, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action (0.408s)
FORGEL_TEST_EVENT {"duration": 0.408462, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file
passed tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file (0.412s)
FORGEL_TEST_EVENT {"duration": 0.411505, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action (1.091s)
FORGEL_TEST_EVENT {"duration": 1.090927, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_recall_pages_a_long_step_and_reads_any_character_range
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_pages_a_long_step_and_reads_any_character_range", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_recall_pages_a_long_step_and_reads_any_character_range (1.403s)
FORGEL_TEST_EVENT {"duration": 1.402631, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_pages_a_long_step_and_reads_any_character_range", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript (1.081s)
FORGEL_TEST_EVENT {"duration": 1.080838, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reports_an_empty_range_past_the_recorded_steps", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_recall_reports_an_empty_range_past_the_recorded_steps
passed tests.test_coding_agent.CodingAgentTest.test_recall_reports_an_empty_range_past_the_recorded_steps (0.973s)
FORGEL_TEST_EVENT {"duration": 0.973056, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reports_an_empty_range_past_the_recorded_steps", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_recall_reports_when_selected_steps_exceed_one_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reports_when_selected_steps_exceed_one_page", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_recall_reports_when_selected_steps_exceed_one_page (0.982s)
FORGEL_TEST_EVENT {"duration": 0.981611, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reports_when_selected_steps_exceed_one_page", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state (0.629s)
FORGEL_TEST_EVENT {"duration": 0.62944, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools
passed tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools (0.570s)
FORGEL_TEST_EVENT {"duration": 0.56972, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file
passed tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file (0.456s)
FORGEL_TEST_EVENT {"duration": 0.455586, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets
passed tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets (0.496s)
FORGEL_TEST_EVENT {"duration": 0.496039, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries (0.580s)
FORGEL_TEST_EVENT {"duration": 0.58006, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path
passed tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path (0.740s)
FORGEL_TEST_EVENT {"duration": 0.739836, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match (0.573s)
FORGEL_TEST_EVENT {"duration": 0.572508, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode
passed tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode (0.705s)
FORGEL_TEST_EVENT {"duration": 0.705055, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository (0.641s)
FORGEL_TEST_EVENT {"duration": 0.640566, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware (0.677s)
FORGEL_TEST_EVENT {"duration": 0.677394, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop (1.024s)
FORGEL_TEST_EVENT {"duration": 1.023557, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded (0.692s)
FORGEL_TEST_EVENT {"duration": 0.69158, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e (0.576s)
FORGEL_TEST_EVENT {"duration": 0.57562, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs
passed tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs (0.430s)
FORGEL_TEST_EVENT {"duration": 0.429997, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision (0.766s)
FORGEL_TEST_EVENT {"duration": 0.76629, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files (0.751s)
FORGEL_TEST_EVENT {"duration": 0.75081, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file (0.805s)
FORGEL_TEST_EVENT {"duration": 0.804953, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file (0.684s)
FORGEL_TEST_EVENT {"duration": 0.684405, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads (0.566s)
FORGEL_TEST_EVENT {"duration": 0.566212, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files (0.826s)
FORGEL_TEST_EVENT {"duration": 0.825513, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome (0.772s)
FORGEL_TEST_EVENT {"duration": 0.771746, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed
passed tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed (0.479s)
FORGEL_TEST_EVENT {"duration": 0.479294, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules (0.825s)
FORGEL_TEST_EVENT {"duration": 0.825291, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over (0.657s)
FORGEL_TEST_EVENT {"duration": 0.657211, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried (0.877s)
FORGEL_TEST_EVENT {"duration": 0.876582, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file (0.409s)
FORGEL_TEST_EVENT {"duration": 0.408754, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change (0.489s)
FORGEL_TEST_EVENT {"duration": 0.489278, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read (0.589s)
FORGEL_TEST_EVENT {"duration": 0.589379, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read", "type": "test_finish"}

----------------------------------------------------------------------
Ran 481 tests in 439.215s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 481, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: STAGE_NOTES|SYSTEM_PROMPT|NATIVE_SYSTEM_PROMPT|def _prompt|def decide|STAGE_DECISION_OPERATIONS|def decision_operations|class ControllerOperationRefused|class ControllerError @ src/forgel/controller.py — Locate controller prompt and decision refusal code
- search_files: _progress_checkpoint|CheckpointUnavailable|ControllerOperationRefused|ControllerError @ src/forgel/coding_agent.py — Locate progress checkpoint handling in coding agent
- read_file: src/forgel/controller.py — Read controller error classes and prompts
- read_file: src/forgel/controller.py — Read stage decision operations and mapping
- read_file: src/forgel/controller.py — Read native system prompt
- read_file: src/forgel/controller.py — Read stage notes and prompt builder
- read_file: src/forgel/controller.py — Read native decide path
- read_file: src/forgel/controller.py — Read decide functions
- read_file: src/forgel/controller.py — Read tail of decide
- search_files: def _decision_from_operation|def _apply|ControllerOperationRefused|decision_operations\( @ src/forgel/controller.py — Locate operation mapping and refusal raising
- read_file: src/forgel/controller.py — Read operation resolution mapping and refusal
- read_file: src/forgel/controller.py — Read decision construction
- read_file: src/forgel/coding_agent.py — Read run loop checkpoint handling
- read_file: src/forgel/coding_agent.py — Read progress checkpoint implementation
- search_files: ControllerOperationRefused|task_action\(|release_action\( @ src/forgel — Find how refusal is handled at controller stops
- read_file: src/forgel/daemon.py — Read controller decision application at task stops
- read_file: src/forgel/daemon.py — Read refusal handling in daemon
- read_file: src/forgel/coding_agent.py — Read remaining checkpoint decision handling in run loop
- read_file: src/forgel/coding_agent.py — Read run failure path the reviewer referenced
- search_files: status == "handoff"|status = "handoff"|checkpoint.*handoff|control_checkpoint|"control" @ src/forgel/coding_agent.py — See how a checkpoint handoff is processed
- search_files: checkpoint|task_progress @ src/forgel/daemon.py — Find daemon handling of progress checkpoint handoffs
- search_files: handoff @ src/forgel/coding_agent.py — Trace handoff status handling in coding agent
- read_file: src/forgel/daemon.py — Read daemon progress-decision application
- search_files: _apply_progress_decision|result.*control|\.get\("control"\)|"control" @ src/forgel/daemon.py — Find where checkpoint handoff control payload is consumed
- search_files: control @ src/forgel/coding_agent.py — Find where handoff control is stored in task result
- search_files: refus|unoffered|not offered @ tests — Find tests added for the refusal behavior
- search_files: refus|unoffered|not offered|accept @ tests/test_daemon.py — Find added daemon refusal tests
- search_files: refus|unoffered|not offered|accept|STAGE_DECISION|decision_operations|prompt @ tests/test_controller.py — Find added controller refusal tests
- read_file: tests/test_daemon.py — Read added daemon refusal tests
- read_file: tests/test_controller.py — Read added controller refusal tests
- read_file: src/forgel/controller.py — Read decision action declarations and descriptions
- read_file: src/forgel/controller.py — Read remaining decision specs and stage operation tuples
- search_files: SYSTEM_PROMPT|NATIVE_SYSTEM_PROMPT|_prompt\(|STAGE_NOTES @ tests — Check tests referencing controller prompt constants
- search_files: SYSTEM_PROMPT|STAGE_NOTES @ src/forgel — Check references to controller prompt constants in code
- read_file: tests/test_controller.py — Read controller prompt and stage note tests
- search_files: SYSTEM_PROMPT|Operations:|system_prompt|reject|finish|continue @ tests/test_controller_native.py — Check native controller prompt tests
- search_files: "system"|messages\[0\]|SYSTEM_PROMPT|Operations: @ tests/test_controller.py — Check fallback controller system prompt tests
- read_file: tests/test_controller_native.py — Read offered-operation tests in native controller tests
- search_files: CONTROLLER_OPERATIONS @ src/forgel — Find CONTROLLER_OPERATIONS definition
- read_file: src/forgel/control_flow.py — Read controller operations list
- search_files: "task_cancel"|"task_respec"|"release_stop" @ src/forgel/controller.py — Check aliases present in decision specs and mappings
- search_files: controller\.SYSTEM_PROMPT|controller\.NATIVE_SYSTEM_PROMPT|controller import.*SYSTEM_PROMPT @ . — Find references to controller system prompt outside controller module
- search_files: dependency_blocked @ src/forgel — Find dependency_blocked controller stop handling
- read_file: src/forgel/release_train.py — Read release_failed_task controller decision application
- read_file: src/forgel/planner.py — Read planner dependency_blocked handling
- search_files: _dependency_decision|dependency_blocked|DependencyBlocked @ src/forgel/planner.py — Find how dependency decision result is used
- read_file: src/forgel/planner.py — Read dependency decision application in planner
- search_files: offered|refus|unchanged|controlling agent @ docs/engine-behaviour.md — Find the added refusal documentation sentence
- read_file: docs/engine-behaviour.md — Read the added controller refusal paragraph
- read_file: docs/engine-behaviour.md — Read chat action and planning documentation context
- search_files: _progress_checkpoint|progress checkpoint|STEP_CHECKPOINT @ tests/test_coding_agent.py — Find existing progress checkpoint tests
- search_files: class CodingAgent|def create_task|CodingAgent\( @ tests/test_coding_agent.py — See how coding agent tests are built
- read_file: tests/test_coding_agent.py — Read checkpoint tests to model the new refusal test
- search_files: requests\[0\]|\.content|operations @ tests/test_controller.py — Check controller tests asserting on prompt text
- search_files: task_failure|release_audit|dependency_blocked|prompt @ tests/test_controller_native.py — Check native tests asserting on fallback prompt or stage notes
- search_files: controlling agent|SYSTEM_PROMPT @ tests/e2e — Check e2e scripts reading controller prompt
- search_files: Operations offered|Return exactly one JSON object|You are Forgel's controlling agent @ . — Find anything relying on controller prompt wording
- search_files: PERMISSIONS @ src/forgel — Check where controller PERMISSIONS is used
- read_file: src/forgel/controller.py — Check where PERMISSIONS appears in the context window
- search_files: dependency_blocked|_dependency_decision @ tests — Find existing dependency_blocked decision tests
- read_file: src/forgel/planner.py — Read planning loop around dependency handling
- read_file: src/forgel/controller.py — Get exact SYSTEM_PROMPT text for restructuring
- edit_file: src/forgel/controller.py
- search_files: def decision_operations @ src/forgel/controller.py — Locate decision_operations after the prompt edit
- read_file: src/forgel/controller.py — Read decision_operations body
- edit_file: src/forgel/controller.py
- edit_file: src/forgel/controller.py
- edit_file: src/forgel/coding_agent.py
- search_files: ledger\. @ src/forgel/activity.py — Confirm activity recording does not write ledger history
- read_file: tests/test_controller.py — Read controller test fixture and helpers
- read_file: tests/test_coding_agent.py — Read coding agent test fixture
- search_files: def _task\( @ tests/test_coding_agent.py — Read test task helper
- read_file: tests/test_coding_agent.py — Read task fixture helper
- edit_file: tests/test_controller.py
- edit_file: tests/test_coding_agent.py
- run: ['python3', '-m', 'unittest', 'tests.test_controller', 'tests.test_controller_native', 'tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_operation_changes_nothing_and_continues'] — Verify controller prompt and refusal handling tests
- context_page: obs-351 page 5 — Read failing test details
- context_page: obs-351 page 4 — Read failing test names and tracebacks
- edit_file: tests/test_controller.py
- edit_file: tests/test_coding_agent.py
- read_file: src/forgel/model.py — Read ScriptedModelClient interface
- edit_file: tests/test_coding_agent.py
- run: ['python3', '-m', 'unittest', 'tests.test_controller', 'tests.test_controller_native', 'tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_operation_changes_nothing_and_continues', 'tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_decision_leaves_the_task_unchanged'] — Re-run the controller and new refusal tests
- edit_file: tests/test_coding_agent.py
- run: ['python3', '-m', 'unittest', 'tests.test_controller', 'tests.test_controller_native', 'tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_operation_changes_nothing_and_continues', 'tests.test_coding_agent.CodingAgentTest.test_a_refused_progress_decision_leaves_the_task_unchanged'] — Verify the adjusted refusal tests pass
- run: ['python3', '-m', 'unittest', 'tests.test_controller', 'tests.test_controller_native', 'tests.test_agent', 'tests.test_agent_native', 'tests.test_chat_router', 'tests.test_daemon', 'tests.test_release_train', 'tests.test_coding_agent'] — Run all task test modules plus the changed coding agent tests
- search_files: ^lint:|^test: @ Makefile — Check repository lint command
- read_file: Makefile — Read Makefile targets
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src/forgel/controller.py', 'src/forgel/coding_agent.py', 'tests/test_controller.py', 'tests/test_coding_agent.py'] — Compile the edited files to catch syntax issues
