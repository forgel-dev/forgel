# Agent Run: Make the agent action vocabulary and the controlling agent's operations match what is handled

- Task: `20261231122826_make-the-agent-action-vocabulary-and-the`
- Status: `done`
- Repository: `main`
- Steps: 76
- Finished: 2026-12-31T13:29:47+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The offered-but-unhandled task-reject action of the conversation agent is removed in favour of the existing rework path, as the specification allows.
- The controlling agent's carried-out send-back spellings (`rework`, `reject`, `task_rework`) stay; only operations not offered at the current stop are refused.
- Release operations are offered at the release-audit stop where the handler carries them out; the failed-task stop no longer offers release operations that its handler never carried out.
- A refused controller decision is logged with the operation name and leaves the task and release records untouched, leaving the work with the controlling agent instead of failing or reworking it.
- Existing tests that used now-removed sample actions (`reject`, or `continue` at a stop offering no `continue`) or expected every operation to apply at every stop were updated to the per-stop offered contract.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 76
- Estimated input tokens (all calls): 14669680
- Provider input/output tokens: 18815106 / 111205
- Provider cache hit/miss tokens: 18527616 / 287490
- Estimated prompt at the end: 301428 tokens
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

Aligned the conversation agent's advertised actions and the controlling agent's offered operations with what the engine actually handles.

- Conversation agent: removed the offered-but-unhandled `reject` task action from the text vocabulary, native declaration and guidance; removed `deploy` from the control-instruction guidance and agent prompts; dropped the stale task-rejection replies and unreachable task-handler leftover; updated the unoffered-action refusal reply to state that the request was not carried out. Sending work back through the existing rework runtime operation is unchanged.
- Controlling agent: every stop now offers only operations its handler carries out (a dedicated offered set for the release-audit stop, task-focused operations at the failed-task stop, and the carried-out `task_rework` offered where handled). `task_action` and `release_action` no longer default unknown operations to rework/fix; an unoffered operation is refused explicitly, naming it, before any task, release, findings or history change and is never substituted with rework or retry. Progress-checkpoint `respec` is now applied as respec rather than falling through to retry. Legitimate operation effects are preserved.
- Documentation updated in `docs/engine-behaviour.md` for the chat action/refusal contract and the controlling-agent refusal contract.
- Added repository tests proving offered actions exist, task-reject and deploy guidance are gone, unoffered chat actions change nothing and report not carried out, unoffered controller operations (including `accept`) are refused without state or history change, and the per-stop offered sets remain valid.

Existing tests whose sample actions or loop expectations encoded the old unoffered-operation behavior were updated to the delivered contract.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/agent.py`
- `src/forgel/chat.py`
- `src/forgel/controller.py`
- `src/forgel/daemon.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/release_train.py`
- `tests/test_agent.py`
- `tests/test_agent_native.py`
- `tests/test_chat_router.py`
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

## Final Test Output

```
running tests.test_controller.ControllerTest.test_a_decision_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_decision_is_parsed (0.036s)
running tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.035745, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output (0.461s)
FORGEL_TEST_EVENT {"duration": 0.461371, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole (0.038s)
running tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.038477, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032085, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031753, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix
passed tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016948, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking
passed tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018644, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec
passed tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec (0.043s)
FORGEL_TEST_EVENT {"duration": 0.043227, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output (0.472s)
FORGEL_TEST_EVENT {"duration": 0.472075, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_transport_error_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_transport_error_is_retried (0.036s)
FORGEL_TEST_EVENT {"duration": 0.035894, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework
passed tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031211, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted
passed tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted (0.034s)
FORGEL_TEST_EVENT {"duration": 0.033875, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision (0.029s)
FORGEL_TEST_EVENT {"duration": 0.02926, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_operation_offered_at_another_stop_is_refused_here", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_operation_offered_at_another_stop_is_refused_here
passed tests.test_controller.ControllerTest.test_an_operation_offered_at_another_stop_is_refused_here (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031354, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_operation_offered_at_another_stop_is_refused_here", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030803, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033423, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again
passed tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again (0.035s)
FORGEL_TEST_EVENT {"duration": 0.034791, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040646, "status": "passed", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_start"}
running tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages
passed tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019596, "status": "passed", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_start"}
running tests.test_controller.ControllerTest.test_finish_is_a_progress_operation
passed tests.test_controller.ControllerTest.test_finish_is_a_progress_operation (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016613, "status": "passed", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_start"}
running tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request
passed tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request (0.037s)
FORGEL_TEST_EVENT {"duration": 0.037251, "status": "passed", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_start"}
running tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work
passed tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017591, "status": "passed", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file
passed tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file (0.042s)
running tests.test_controller.ControllerTest.test_the_controller_can_page_the_context
FORGEL_TEST_EVENT {"duration": 0.041773, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_page_the_context (0.034s)
FORGEL_TEST_EVENT {"duration": 0.03376, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads
passed tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads (0.035s)
FORGEL_TEST_EVENT {"duration": 0.035108, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only
passed tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021184, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions
passed tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055759, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_start"}
running tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable
passed tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable (0.035s)
running tests.test_controller.ControllerTest.test_tool_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.035016, "status": "passed", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_tool_markup_is_asked_again (0.035s)
running tests.test_controller.ControllerTest.test_xml_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.035373, "status": "passed", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_xml_markup_is_asked_again (0.036s)
FORGEL_TEST_EVENT {"duration": 0.035916, "status": "passed", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_start"}
passed tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041041, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision
passed tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036478, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015606, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016489, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision
passed tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066452, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support
passed tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031511, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need
passed tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021134, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051866, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again (0.035s)
FORGEL_TEST_EVENT {"duration": 0.035099, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json
passed tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json (0.048s)
FORGEL_TEST_EVENT {"duration": 0.047672, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry
passed tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048938, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered
passed tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered (0.018s)
FORGEL_TEST_EVENT {"duration": 0.01762, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped
passed tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped (0.072s)
FORGEL_TEST_EVENT {"duration": 0.071962, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome
passed tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome (0.113s)
FORGEL_TEST_EVENT {"duration": 0.113043, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues
passed tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036587, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order
passed tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order (0.113s)
FORGEL_TEST_EVENT {"duration": 0.112976, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages
passed tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040935, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run
passed tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063756, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064138, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned (0.062s)
FORGEL_TEST_EVENT {"duration": 0.06186, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan
passed tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066301, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context
passed tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064952, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer
passed tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070226, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer
passed tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer (0.113s)
FORGEL_TEST_EVENT {"duration": 0.113038, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it
passed tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it (0.136s)
FORGEL_TEST_EVENT {"duration": 0.135623, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded
passed tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded (6.070s)
FORGEL_TEST_EVENT {"duration": 6.070308, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action (0.088s)
FORGEL_TEST_EVENT {"duration": 0.088349, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions
passed tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions (0.052s)
running tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact
FORGEL_TEST_EVENT {"duration": 0.052009, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062006, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open
passed tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012566, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer
passed tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052991, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055097, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_finish"}
running tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer (0.009s)
running tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository
FORGEL_TEST_EVENT {"duration": 0.009294, "status": "passed", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_start"}
passed tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062006, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_finish"}
running tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_start"}
passed tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060245, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_start"}
running tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued
passed tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued (0.022s)
running tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer
FORGEL_TEST_EVENT {"duration": 0.022442, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer (0.061s)
running tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt
FORGEL_TEST_EVENT {"duration": 0.060644, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_start"}
passed tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt (0.046s)
FORGEL_TEST_EVENT {"duration": 0.046367, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_start"}
running tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop
passed tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop (0.103s)
FORGEL_TEST_EVENT {"duration": 0.103177, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_start"}
running tests.test_agent.AgentTest.test_broken_json_is_not_dumped
passed tests.test_agent.AgentTest.test_broken_json_is_not_dumped (6.054s)
FORGEL_TEST_EVENT {"duration": 6.053913, "status": "passed", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects
passed tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019353, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_finish"}
running tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029005, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_finish"}
running tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker (0.012s)
FORGEL_TEST_EVENT {"duration": 0.01214, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_reads_only_tracked_documents
passed tests.test_agent.AgentTest.test_context_reads_only_tracked_documents (0.181s)
FORGEL_TEST_EVENT {"duration": 0.18129, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping
passed tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping (0.017s)
running tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden
FORGEL_TEST_EVENT {"duration": 0.016986, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_start"}
passed tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013377, "status": "passed", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_start"}
running tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback
passed tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016248, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_finish"}
running tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_start"}
passed tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation (0.018s)
FORGEL_TEST_EVENT {"duration": 0.01762, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_start"}
running tests.test_agent.AgentTest.test_failure_is_explained_to_the_user
passed tests.test_agent.AgentTest.test_failure_is_explained_to_the_user (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017666, "status": "passed", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_start"}
running tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped
passed tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped (6.060s)
FORGEL_TEST_EVENT {"duration": 6.059508, "status": "passed", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_start"}
running tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash
passed tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash (6.050s)
running tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order
FORGEL_TEST_EVENT {"duration": 6.049508, "status": "passed", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_start"}
passed tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013639, "status": "passed", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_start"}
running tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out
passed tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017031, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_finish"}
running tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_start"}
passed tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012776, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_start"}
running tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump
passed tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump (6.027s)
FORGEL_TEST_EVENT {"duration": 6.027111, "status": "passed", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_finish"}
running tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_start"}
passed tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text (0.076s)
FORGEL_TEST_EVENT {"duration": 0.075501, "status": "passed", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_finish"}
running tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_start"}
passed tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary (0.110s)
running tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action
FORGEL_TEST_EVENT {"duration": 0.110009, "status": "passed", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_start"}
passed tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action (0.013s)
running tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json
FORGEL_TEST_EVENT {"duration": 0.012684, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_start"}
passed tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json (0.014s)
running tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed
FORGEL_TEST_EVENT {"duration": 0.013557, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_start"}
passed tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed (0.042s)
FORGEL_TEST_EVENT {"duration": 0.04222, "status": "passed", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_start"}
running tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts
passed tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts (0.013s)
running tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns
FORGEL_TEST_EVENT {"duration": 0.01308, "status": "passed", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_start"}
passed tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns (0.178s)
FORGEL_TEST_EVENT {"duration": 0.17826, "status": "passed", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_finish"}
running tests.test_agent.AgentTest.test_structured_reply_aliases_are_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_start"}
passed tests.test_agent.AgentTest.test_structured_reply_aliases_are_read (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009673, "status": "passed", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_start"}
running tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions
passed tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions (0.107s)
FORGEL_TEST_EVENT {"duration": 0.106655, "status": "passed", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake
passed tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012377, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository
passed tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository (0.073s)
FORGEL_TEST_EVENT {"duration": 0.073406, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan
passed tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067059, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_finish"}
running tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule (0.010s)
FORGEL_TEST_EVENT {"duration": 0.0096, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions
passed tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions (0.009s)
running tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup
FORGEL_TEST_EVENT {"duration": 0.008813, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041618, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase
passed tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014942, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_start"}
running tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user
passed tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019815, "status": "passed", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_finish"}
running tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_start"}
passed tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067546, "status": "passed", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path (0.066s)
FORGEL_TEST_EVENT {"duration": 0.06631, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available
passed tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059524, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported
passed tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064022, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them
passed tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054173, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework
passed tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010875, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_reject_and_no_deploy_guidance", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_reject_and_no_deploy_guidance
passed tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_reject_and_no_deploy_guidance (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013662, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_reject_and_no_deploy_guidance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively
passed tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively (0.049s)
FORGEL_TEST_EVENT {"duration": 0.049217, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again
passed tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051538, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again
passed tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again (0.038s)
FORGEL_TEST_EVENT {"duration": 0.0382, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060881, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome
passed tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome (0.126s)
FORGEL_TEST_EVENT {"duration": 0.126166, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape
passed tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape (0.049s)
running tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat
FORGEL_TEST_EVENT {"duration": 0.049105, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat (0.087s)
FORGEL_TEST_EVENT {"duration": 0.087368, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped
passed tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped (0.319s)
FORGEL_TEST_EVENT {"duration": 0.318524, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060553, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields (0.047s)
FORGEL_TEST_EVENT {"duration": 0.046807, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues
passed tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037882, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories (1.299s)
FORGEL_TEST_EVENT {"duration": 1.299296, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created (0.566s)
FORGEL_TEST_EVENT {"duration": 0.565995, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories
passed tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories (0.438s)
FORGEL_TEST_EVENT {"duration": 0.438134, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project (0.116s)
FORGEL_TEST_EVENT {"duration": 0.116172, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands (0.021s)
running tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled
FORGEL_TEST_EVENT {"duration": 0.020648, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled (0.537s)
FORGEL_TEST_EVENT {"duration": 0.536976, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008793, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_help
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_help (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007706, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_list_and_status
passed tests.test_chat_router.RouterTest.test_list_and_status (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012762, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_creates_a_project
passed tests.test_chat_router.RouterTest.test_new_creates_a_project (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011564, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_without_name_derives_one
passed tests.test_chat_router.RouterTest.test_new_without_name_derives_one (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013385, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_pause_and_resume
passed tests.test_chat_router.RouterTest.test_pause_and_resume (0.008s)
running tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes
FORGEL_TEST_EVENT {"duration": 0.007586, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013424, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement
passed tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019649, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015099, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010877, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_staging_approval_through_chat
passed tests.test_chat_router.RouterTest.test_staging_approval_through_chat (0.015s)
running tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace
FORGEL_TEST_EVENT {"duration": 0.015498, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013292, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_unknown_project_is_reported
passed tests.test_chat_router.RouterTest.test_unknown_project_is_reported (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00793, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release
passed tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072968, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan
passed tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084158, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work
passed tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090929, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects (0.108s)
FORGEL_TEST_EVENT {"duration": 0.108433, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results (0.072s)
FORGEL_TEST_EVENT {"duration": 0.07188, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072799, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure
passed tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure (0.085s)
FORGEL_TEST_EVENT {"duration": 0.085391, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016474, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints
passed tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints (0.007s)
running tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set
FORGEL_TEST_EVENT {"duration": 0.006734, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set (0.047s)
FORGEL_TEST_EVENT {"duration": 0.046718, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018416, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause
passed tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause (0.074s)
FORGEL_TEST_EVENT {"duration": 0.074112, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported
passed tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported (0.008s)
running tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message
FORGEL_TEST_EVENT {"duration": 0.007908, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065149, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project (0.014s)
running tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action
FORGEL_TEST_EVENT {"duration": 0.013833, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070425, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014994, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text (0.012s)
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action
FORGEL_TEST_EVENT {"duration": 0.01163, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068354, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065992, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action (0.078s)
FORGEL_TEST_EVENT {"duration": 0.077699, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action (0.099s)
FORGEL_TEST_EVENT {"duration": 0.098766, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067556, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review (0.078s)
FORGEL_TEST_EVENT {"duration": 0.077742, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068316, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent (0.085s)
FORGEL_TEST_EVENT {"duration": 0.084647, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog (0.013s)
running tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating
FORGEL_TEST_EVENT {"duration": 0.013022, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012313, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011607, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value (0.008s)
running tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language
FORGEL_TEST_EVENT {"duration": 0.007582, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089167, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work (0.016s)
running tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues
FORGEL_TEST_EVENT {"duration": 0.015568, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues (12.187s)
FORGEL_TEST_EVENT {"duration": 12.187344, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework
passed tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework (0.206s)
FORGEL_TEST_EVENT {"duration": 0.205755, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat (0.110s)
FORGEL_TEST_EVENT {"duration": 0.110408, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019982, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project
passed tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029195, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits (0.035s)
FORGEL_TEST_EVENT {"duration": 0.034875, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source
passed tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061366, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started
passed tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started (0.027s)
FORGEL_TEST_EVENT {"duration": 0.026943, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable
passed tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable (0.044s)
FORGEL_TEST_EVENT {"duration": 0.043622, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task
passed tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task (0.030s)
running tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work
FORGEL_TEST_EVENT {"duration": 0.029867, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work (0.033s)
FORGEL_TEST_EVENT {"duration": 0.03277, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable
passed tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017757, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017167, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped
passed tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped (0.025s)
running tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review
FORGEL_TEST_EVENT {"duration": 0.025215, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review (0.026s)
FORGEL_TEST_EVENT {"duration": 0.026165, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework
passed tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework (0.038s)
running tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started
FORGEL_TEST_EVENT {"duration": 0.038496, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018433, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure
passed tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000216, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller
passed tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller (0.033s)
FORGEL_TEST_EVENT {"duration": 0.032535, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller
passed tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021064, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_an_unoffered_controller_operation_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_unoffered_controller_operation_changes_nothing", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_an_unoffered_controller_operation_changes_nothing (0.036s)
FORGEL_TEST_EVENT {"duration": 0.035988, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_unoffered_controller_operation_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_unoffered_progress_decision_changes_nothing", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_an_unoffered_progress_decision_changes_nothing
passed tests.test_daemon.DaemonTest.test_an_unoffered_progress_decision_changes_nothing (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019214, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_unoffered_progress_decision_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_done_project_is_not_rerun", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_done_project_is_not_rerun
passed tests.test_daemon.DaemonTest.test_done_project_is_not_rerun (1.866s)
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
running tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped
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
FORGEL_TEST_EVENT {"duration": 1.866202, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_done_project_is_not_rerun", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051467, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state
passed tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state (0.584s)
running tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds
FORGEL_TEST_EVENT {"duration": 0.584056, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051428, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry
passed tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027744, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_once_processes_a_pending_project", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_once_processes_a_pending_project
passed tests.test_daemon.DaemonTest.test_once_processes_a_pending_project (2.315s)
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
running tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 2.315041, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_once_processes_a_pending_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work (0.039s)
FORGEL_TEST_EVENT {"duration": 0.03947, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000208, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed
passed tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed (0.129s)
FORGEL_TEST_EVENT {"duration": 0.12885, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort
passed tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort (0.264s)
FORGEL_TEST_EVENT {"duration": 0.263577, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task
passed tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085654, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite
passed tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite (0.102s)
running tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable
FORGEL_TEST_EVENT {"duration": 0.101569, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable (0.122s)
FORGEL_TEST_EVENT {"duration": 0.122079, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty
passed tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty (0.081s)
FORGEL_TEST_EVENT {"duration": 0.081039, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository (1.531s)
FORGEL_TEST_EVENT {"duration": 1.531395, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing (1.239s)
FORGEL_TEST_EVENT {"duration": 1.239348, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task (1.388s)
FORGEL_TEST_EVENT {"duration": 1.388364, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release (2.011s)
FORGEL_TEST_EVENT {"duration": 2.010796, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate (1.013s)
FORGEL_TEST_EVENT {"duration": 1.013172, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation (1.074s)
FORGEL_TEST_EVENT {"duration": 1.074423, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_conflicting_tag_is_moved_to_the_current_release_commit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_conflicting_tag_is_moved_to_the_current_release_commit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_conflicting_tag_is_moved_to_the_current_release_commit (2.546s)
FORGEL_TEST_EVENT {"duration": 2.545557, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_conflicting_tag_is_moved_to_the_current_release_commit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active (1.185s)
FORGEL_TEST_EVENT {"duration": 1.184923, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied (1.068s)
FORGEL_TEST_EVENT {"duration": 1.067996, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits (1.948s)
FORGEL_TEST_EVENT {"duration": 1.947685, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned (0.967s)
FORGEL_TEST_EVENT {"duration": 0.966509, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned (1.256s)
FORGEL_TEST_EVENT {"duration": 1.255678, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes (1.723s)
FORGEL_TEST_EVENT {"duration": 1.722637, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication (8.317s)
FORGEL_TEST_EVENT {"duration": 8.317491, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped (1.007s)
FORGEL_TEST_EVENT {"duration": 1.007108, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work (0.904s)
FORGEL_TEST_EVENT {"duration": 0.904323, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller (1.068s)
FORGEL_TEST_EVENT {"duration": 1.067601, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff (0.901s)
FORGEL_TEST_EVENT {"duration": 0.901392, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work (1.019s)
FORGEL_TEST_EVENT {"duration": 1.018867, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks (1.070s)
FORGEL_TEST_EVENT {"duration": 1.069607, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task (0.926s)
FORGEL_TEST_EVENT {"duration": 0.925958, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task (1.246s)
FORGEL_TEST_EVENT {"duration": 1.246144, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only (1.054s)
FORGEL_TEST_EVENT {"duration": 1.053806, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available (1.590s)
FORGEL_TEST_EVENT {"duration": 1.590215, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly (0.817s)
FORGEL_TEST_EVENT {"duration": 0.817078, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused (0.733s)
FORGEL_TEST_EVENT {"duration": 0.73257, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun
passed tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun (0.902s)
FORGEL_TEST_EVENT {"duration": 0.901521, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail
passed tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail (1.077s)
FORGEL_TEST_EVENT {"duration": 1.076705, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision (1.294s)
FORGEL_TEST_EVENT {"duration": 1.293855, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported (1.197s)
FORGEL_TEST_EVENT {"duration": 1.197407, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository (1.217s)
FORGEL_TEST_EVENT {"duration": 1.216787, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned (1.132s)
FORGEL_TEST_EVENT {"duration": 1.13235, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned (0.962s)
FORGEL_TEST_EVENT {"duration": 0.96172, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor (1.010s)
FORGEL_TEST_EVENT {"duration": 1.010319, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned (0.956s)
FORGEL_TEST_EVENT {"duration": 0.956018, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository
passed tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository (1.518s)
FORGEL_TEST_EVENT {"duration": 1.518495, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it (0.871s)
FORGEL_TEST_EVENT {"duration": 0.870609, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited (0.791s)
FORGEL_TEST_EVENT {"duration": 0.79066, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work (1.070s)
FORGEL_TEST_EVENT {"duration": 1.069751, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed (0.976s)
FORGEL_TEST_EVENT {"duration": 0.976276, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves (1.749s)
FORGEL_TEST_EVENT {"duration": 1.749269, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication (0.945s)
FORGEL_TEST_EVENT {"duration": 0.944676, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation (1.654s)
FORGEL_TEST_EVENT {"duration": 1.653728, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest (2.799s)
FORGEL_TEST_EVENT {"duration": 2.798516, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks (1.808s)
FORGEL_TEST_EVENT {"duration": 1.808277, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled (0.983s)
FORGEL_TEST_EVENT {"duration": 0.982835, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason
passed tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason (1.045s)
FORGEL_TEST_EVENT {"duration": 1.044796, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped
passed tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped (1.274s)
FORGEL_TEST_EVENT {"duration": 1.273925, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both (2.589s)
FORGEL_TEST_EVENT {"duration": 2.58873, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task
passed tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task (0.962s)
FORGEL_TEST_EVENT {"duration": 0.961545, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task
passed tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task (1.054s)
FORGEL_TEST_EVENT {"duration": 1.05359, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait (1.033s)
FORGEL_TEST_EVENT {"duration": 1.033161, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work (0.918s)
FORGEL_TEST_EVENT {"duration": 0.918089, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state
passed tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state (0.836s)
FORGEL_TEST_EVENT {"duration": 0.835804, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding (0.903s)
FORGEL_TEST_EVENT {"duration": 0.902898, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train (0.774s)
FORGEL_TEST_EVENT {"duration": 0.774154, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task (0.923s)
FORGEL_TEST_EVENT {"duration": 0.923218, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release
passed tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release (0.952s)
FORGEL_TEST_EVENT {"duration": 0.952279, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it (1.149s)
FORGEL_TEST_EVENT {"duration": 1.149359, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision (1.297s)
FORGEL_TEST_EVENT {"duration": 1.297237, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit (1.109s)
FORGEL_TEST_EVENT {"duration": 1.108816, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit
passed tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit (1.212s)
FORGEL_TEST_EVENT {"duration": 1.211628, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding (0.991s)
FORGEL_TEST_EVENT {"duration": 0.990947, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running (0.949s)
FORGEL_TEST_EVENT {"duration": 0.949475, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round (1.071s)
FORGEL_TEST_EVENT {"duration": 1.070597, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller (1.154s)
FORGEL_TEST_EVENT {"duration": 1.154415, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused (0.797s)
FORGEL_TEST_EVENT {"duration": 0.79705, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused (0.962s)
FORGEL_TEST_EVENT {"duration": 0.961866, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context (1.040s)
FORGEL_TEST_EVENT {"duration": 1.039916, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately (1.228s)
FORGEL_TEST_EVENT {"duration": 1.227549, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected
passed tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected (1.104s)
FORGEL_TEST_EVENT {"duration": 1.104345, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents (0.940s)
FORGEL_TEST_EVENT {"duration": 0.939517, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks (0.975s)
FORGEL_TEST_EVENT {"duration": 0.975105, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing (0.925s)
FORGEL_TEST_EVENT {"duration": 0.925296, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing
passed tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing (0.936s)
FORGEL_TEST_EVENT {"duration": 0.935738, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller
passed tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller (1.053s)
FORGEL_TEST_EVENT {"duration": 1.053477, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused (0.744s)
FORGEL_TEST_EVENT {"duration": 0.744126, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used
passed tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used (1.669s)
FORGEL_TEST_EVENT {"duration": 1.669115, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried (0.956s)
FORGEL_TEST_EVENT {"duration": 0.956199, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor (0.926s)
FORGEL_TEST_EVENT {"duration": 0.925531, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request
passed tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request (0.960s)
FORGEL_TEST_EVENT {"duration": 0.959942, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap
passed tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap (0.995s)
FORGEL_TEST_EVENT {"duration": 0.994793, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity
passed tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity (0.898s)
FORGEL_TEST_EVENT {"duration": 0.898035, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure (0.960s)
FORGEL_TEST_EVENT {"duration": 0.960115, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog
passed tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog (0.875s)
FORGEL_TEST_EVENT {"duration": 0.874841, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks (0.873s)
FORGEL_TEST_EVENT {"duration": 0.873252, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set (0.939s)
FORGEL_TEST_EVENT {"duration": 0.939331, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event
passed tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event (0.991s)
FORGEL_TEST_EVENT {"duration": 0.991282, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task (24.700s)
FORGEL_TEST_EVENT {"duration": 24.699613, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings (28.646s)
FORGEL_TEST_EVENT {"duration": 28.646394, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees
passed tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees (1.288s)
FORGEL_TEST_EVENT {"duration": 1.288022, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files
passed tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files (1.572s)
FORGEL_TEST_EVENT {"duration": 1.572041, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_finalization_discards_task_transcripts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_discards_task_transcripts", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_finalization_discards_task_transcripts (1.598s)
FORGEL_TEST_EVENT {"duration": 1.598274, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_discards_task_transcripts", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework (1.170s)
FORGEL_TEST_EVENT {"duration": 1.170098, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only (1.190s)
FORGEL_TEST_EVENT {"duration": 1.189847, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set (0.820s)
FORGEL_TEST_EVENT {"duration": 0.819698, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller (1.095s)
FORGEL_TEST_EVENT {"duration": 1.095226, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository (2.928s)
FORGEL_TEST_EVENT {"duration": 2.928363, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains (1.082s)
FORGEL_TEST_EVENT {"duration": 1.081849, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing (1.801s)
FORGEL_TEST_EVENT {"duration": 1.800699, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused (0.899s)
FORGEL_TEST_EVENT {"duration": 0.898512, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing (0.794s)
FORGEL_TEST_EVENT {"duration": 0.794146, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan
passed tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan (0.787s)
FORGEL_TEST_EVENT {"duration": 0.787107, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release (2.587s)
FORGEL_TEST_EVENT {"duration": 2.587101, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code (1.118s)
FORGEL_TEST_EVENT {"duration": 1.117681, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings (1.874s)
FORGEL_TEST_EVENT {"duration": 1.873696, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line (1.105s)
FORGEL_TEST_EVENT {"duration": 1.104938, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck (1.211s)
FORGEL_TEST_EVENT {"duration": 1.211461, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan
passed tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan (1.123s)
FORGEL_TEST_EVENT {"duration": 1.122912, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict (1.198s)
FORGEL_TEST_EVENT {"duration": 1.197645, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits (1.144s)
FORGEL_TEST_EVENT {"duration": 1.144219, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer (1.214s)
FORGEL_TEST_EVENT {"duration": 1.213633, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings (1.179s)
FORGEL_TEST_EVENT {"duration": 1.179421, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state (0.969s)
FORGEL_TEST_EVENT {"duration": 0.968996, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default (0.959s)
FORGEL_TEST_EVENT {"duration": 0.959182, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement (1.168s)
FORGEL_TEST_EVENT {"duration": 1.168232, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action (1.154s)
FORGEL_TEST_EVENT {"duration": 1.153614, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page (0.911s)
FORGEL_TEST_EVENT {"duration": 0.91078, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap (0.840s)
FORGEL_TEST_EVENT {"duration": 0.839919, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix (1.007s)
FORGEL_TEST_EVENT {"duration": 1.006577, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors (0.997s)
FORGEL_TEST_EVENT {"duration": 0.99661, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged (0.899s)
FORGEL_TEST_EVENT {"duration": 0.899044, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs (0.986s)
FORGEL_TEST_EVENT {"duration": 0.98642, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict (1.062s)
FORGEL_TEST_EVENT {"duration": 1.061568, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release (0.897s)
FORGEL_TEST_EVENT {"duration": 0.897253, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix (0.975s)
FORGEL_TEST_EVENT {"duration": 0.975205, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context (0.990s)
FORGEL_TEST_EVENT {"duration": 0.989977, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement (1.042s)
FORGEL_TEST_EVENT {"duration": 1.042194, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases (1.071s)
FORGEL_TEST_EVENT {"duration": 1.070571, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs (0.974s)
FORGEL_TEST_EVENT {"duration": 0.973767, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions (0.882s)
FORGEL_TEST_EVENT {"duration": 0.881625, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings (1.854s)
FORGEL_TEST_EVENT {"duration": 1.85434, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls (1.483s)
FORGEL_TEST_EVENT {"duration": 1.482718, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page (1.428s)
FORGEL_TEST_EVENT {"duration": 1.428393, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text (1.475s)
FORGEL_TEST_EVENT {"duration": 1.475107, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text (1.441s)
FORGEL_TEST_EVENT {"duration": 1.440751, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision (1.218s)
FORGEL_TEST_EVENT {"duration": 1.218199, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict (1.020s)
FORGEL_TEST_EVENT {"duration": 1.020316, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings (1.205s)
FORGEL_TEST_EVENT {"duration": 1.204722, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions (1.381s)
FORGEL_TEST_EVENT {"duration": 1.381468, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 1.228577, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls (1.229s)
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools (1.320s)
FORGEL_TEST_EVENT {"duration": 1.320366, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions (1.222s)
FORGEL_TEST_EVENT {"duration": 1.22232, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result (1.582s)
FORGEL_TEST_EVENT {"duration": 1.582192, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit (1.315s)
FORGEL_TEST_EVENT {"duration": 1.315201, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk (1.059s)
FORGEL_TEST_EVENT {"duration": 1.058563, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission (0.811s)
FORGEL_TEST_EVENT {"duration": 0.810868, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call (0.884s)
FORGEL_TEST_EVENT {"duration": 0.883607, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose (0.944s)
FORGEL_TEST_EVENT {"duration": 0.943936, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.844061, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_finish"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text (0.844s)
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text (0.799s)
FORGEL_TEST_EVENT {"duration": 0.799474, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues (0.907s)
FORGEL_TEST_EVENT {"duration": 0.906834, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools (1.027s)
FORGEL_TEST_EVENT {"duration": 1.026987, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete (6.632s)
FORGEL_TEST_EVENT {"duration": 6.631719, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error (0.888s)
FORGEL_TEST_EVENT {"duration": 0.887575, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error (0.912s)
FORGEL_TEST_EVENT {"duration": 0.912121, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release
passed tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release (1.614s)
FORGEL_TEST_EVENT {"duration": 1.614384, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it (0.998s)
FORGEL_TEST_EVENT {"duration": 0.998461, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks (1.136s)
FORGEL_TEST_EVENT {"duration": 1.135685, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs (0.890s)
FORGEL_TEST_EVENT {"duration": 0.889683, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit
passed tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit (1.040s)
FORGEL_TEST_EVENT {"duration": 1.039659, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions (0.892s)
FORGEL_TEST_EVENT {"duration": 0.891636, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree (27.773s)
FORGEL_TEST_EVENT {"duration": 27.773324, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state
passed tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state (1.388s)
FORGEL_TEST_EVENT {"duration": 1.388164, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release (0.828s)
FORGEL_TEST_EVENT {"duration": 0.82837, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_version_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_version_rules (0.764s)
FORGEL_TEST_EVENT {"duration": 0.764141, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_finish"}

----------------------------------------------------------------------
Ran 374 tests in 342.874s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 374, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: reject_task|task_reject|reject @ src/forgel
- search_files: deploy @ src/forgel/chat.py
- search_files: accept @ src/forgel/controller.py
- list_files
- search_files: action|ACTION|offered|handled|rework|reject @ src/forgel/chat.py
- search_files: def .*action|ACTIONS|action_tool|action_schema @ src/forgel/chat.py
- search_files: rework|task_rework|reject|accept @ src/forgel/control_flow.py
- search_files: deploy|control instruction|may choose|action @ src/forgel/chat.py
- search_files: task_rework|task_reject|"rework"|rework @ src/forgel/agent.py
- search_files: CHAT_ACTION|chat_action|action_vocabulary|_actions|ACTION_SCHEMA|actions @ src/forgel/agent.py
- read_file: src/forgel/control_flow.py
- read_file: src/forgel/chat.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/chat.py
- read_file: src/forgel/controller.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/chat.py
- read_file: src/forgel/controller.py
- read_file: src/forgel/controller.py
- read_file: src/forgel/controller.py
- search_files: task_action|release_action|CONTROLLER_OPERATIONS|task_accept|"accept" @ src/forgel
- search_files: reject|deploy @ src/forgel/chat.py
- read_file: src/forgel/controller.py
- read_file: src/forgel/controller.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- search_files: def .*decid|def parse|decision_operations|def call|offered|operation not|available operations|not offered @ src/forgel/controller.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/controller.py
- search_files: task_action|release_action|not_allowed|not carried out|unrecognised|unrecognized|unknown action @ tests
- search_files: reject|deploy|chat action|action_not_allowed @ tests/test_chat_router.py
- search_files: CHAT_ACTION_SPECS|chat_declaration|DRAIN_ACTIONS|executed_actions|offered @ tests
- read_file: src/forgel/controller.py
- read_file: src/forgel/chat.py
- read_file: tests/test_controller.py
- search_files: chat_action_not_allowed|chat_action_ @ src/forgel/locales/en.json
- read_file: src/forgel/controller.py
- read_file: src/forgel/controller.py
- search_files: _execute_action|_message|actions= @ tests/test_agent.py
- search_files: action.*reject|reject.*action|task_rework|chat_action_not_allowed|not_allowed|_execute_action @ tests
- read_file: tests/test_agent.py
- read_file: tests/test_chat_router.py
- read_file: tests/test_chat_runtime.py
- search_files: chat_declaration|CHAT_ACTION_SPECS|parse_chat|def parse|unknown action|not_allowed @ src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- search_files: AGENT_ACTIONS|RESEARCH_ACTIONS|def _handle_native|def _execute|dispatch @ src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- search_files: task_accept|accept_task|"accept" @ src/forgel
- read_file: tests/test_client_terminal_decisions.py
- read_file: src/forgel/client.py
- search_files: task_action|release_action|STAGE_DECISION_OPERATIONS|decision_operations|DECISION_ACTIONS|OPERATIONS @ src/forgel
- search_files: controller\.decide\(|_apply_progress_decision|_apply_controller_decision|_controller_stopped|decision\.operation @ src/forgel
- read_file: src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/daemon.py
- search_files: invalid operation|no usable operation|unrecognised|unrecognized|not offered|unknown operation|reject|accept @ tests/test_controller.py
- search_files: invalid operation|no usable operation|unrecognised|unrecognized|not offered|unknown operation|accept|reject @ tests/test_controller_native.py
- search_files: controller.*accept|accept.*controller|task_accept|task_action\("accept"|release_action\("accept"|operation.*accept @ tests
- search_files: chat_task_rejected|task_reject|reject_task|rejected task|Rejected task @ .
- read_file: tests/test_controller.py
- read_file: tests/test_controller_native.py
- read_file: tests/test_controller.py
- read_file: internal/audit/2026-12-30-engine-command-audit.md
- read_file: internal/audit/2026-12-30-engine-command-audit.md
- search_files: deploy|reject|chat_declaration|action_not_allowed|_execute_action|not carried out @ tests/test_agent.py
- search_files: deploy|reject|chat_declaration|AGENT_ACTIONS|CHAT_ACTION_SPECS @ tests/test_agent_native.py
- search_files: deploy @ src/forgel
- search_files: "help":|accept|reject|deploy|send back @ src/forgel/locales/en.json
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: tests/test_agent_native.py
- read_file: src/forgel/agent.py
- search_files: chat_unknown_task|chat_task_rejected|_task\(|_decide|reject @ src/forgel/chat.py
- search_files: chat_task_rejected|chat_unknown_task|cli_task_rejected|client_task_rejected @ src/forgel
- search_files: reject_task|confirm_complete @ src/forgel
- read_file: src/forgel/chat.py
- read_file: src/forgel/client_cli.py
- search_files: reject_task|confirm_complete|task_reject @ tests
- search_files: chat_task_rejected|cli_task_rejected|client_task_rejected|task_reject @ tests
- read_file: tests/test_agent.py
- read_file: tests/test_agent.py
- read_file: src/forgel/agent.py
- search_files: action_not_allowed|not_carried|not carried out|unknown action @ tests
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/planner.py
- search_files: STAGE_NOTES|def _prompt|decision_operations|stage @ src/forgel/controller.py
- search_files: task_failure|task_progress|release_audit|dependency_blocked|release_failed_task @ src/forgel/controller.py
- search_files: _apply_progress_decision|_apply_controller_decision|task_action|release_action|unknown|accept @ tests/test_daemon.py
- search_files: accept|reject|task_action|release_action|not offered|unknown|refus @ tests/test_release_train.py
- read_file: tests/test_daemon.py
- read_file: tests/test_daemon.py
- read_file: src/forgel/controller.py
- read_file: tests/test_release_train.py
- search_files: def .*release|release_resume|release_replan|release_audit|release_finalize|release_stop @ src/forgel/runtime_ops.py
- search_files: release_audit|release_resume|release_finalize|release_fix|release_replan|_hand_audit_failure_to_controller @ src/forgel/release_train.py
- read_file: tests/test_release_train.py
- search_files: release_failed_task|release_audit|controller.*release|operation.*release_ @ tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/runtime_ops.py
- search_files: "operation": @ tests/test_release_train.py
- search_files: "operation": @ tests/test_daemon.py
- search_files: "operation": @ tests/test_coding_agent.py
- search_files: STAGE_DECISION_OPERATIONS|decision_operations\(|decide\( @ tests
- read_file: tests/test_controller_native.py
- read_file: tests/test_controller_native.py
- read_file: tests/test_controller.py
- read_file: tests/test_release_train.py
- read_file: tests/test_controller.py
- read_file: tests/test_controller.py
- read_file: tests/test_controller.py
- read_file: tests/test_controller_native.py
- search_files: SYSTEM_PROMPT|NATIVE_SYSTEM_PROMPT|_prompt|Stage note|task_progress|task_failure @ tests/test_controller.py
- search_files: SYSTEM_PROMPT|NATIVE_SYSTEM_PROMPT|Stage note|operations @ tests/test_controller_native.py
- read_file: tests/test_controller_native.py
- read_file: tests/test_controller_native.py
- read_file: tests/test_agent_native.py
- search_files: action_not_allowed|unknown action|deploy|not carried out|_execute_action|not_allowed @ tests/test_chat_router.py
- read_file: tests/test_i18n.py
- search_files: chat_task_rejected|chat_unknown_task|cli_task_rejected|client_task_rejected @ tests
- read_file: tests/test_controller_native.py
- read_file: tests/test_agent_native.py
- search_files: task_respec|task_cancel|task_rework @ tests
- search_files: task_respec|task_cancel|task_rework|CODING_TOOLS|FORBIDDEN @ src/forgel/coding_tools.py
- search_files: TOOL_NAMES @ src/forgel/coding_tools.py
- search_files: release_audit|STAGE_DECISION_OPERATIONS|decision_operations|task_rework @ src/forgel/release_train.py
- search_files: stage=|\"release_audit\"|\"release_failed_task\"|\"dependency_blocked\" @ tests/test_inspection_observation_delivery.py
- read_file: tests/test_inspection_observation_delivery.py
- read_file: src/forgel/coding_tools.py
- search_files: task_rework|task_respec|task_cancel|task_retry|task_restart @ src/forgel/agent.py
- search_files: release_audit|release_failed_task|task_progress|task_failure|dependency_blocked @ src/forgel/coding_agent.py
- read_file: src/forgel/release_train.py
- search_files: _hand_back_audit|controller_retry @ src/forgel/release_train.py
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- edit_file: src/forgel/agent.py — Remove the offered-but-unhandled task-reject action from the conversation agent vocabulary.
- edit_file: src/forgel/agent.py — Stop naming deploy as a control instruction the conversation agent may choose.
- edit_file: src/forgel/agent.py — Remove the task-reject action description from the conversation agent guidance.
- edit_file: src/forgel/agent.py — Remove the task-reject action from the native chat declaration.
- edit_file: src/forgel/chat.py — Drop the removed task-reject action from the runtime-continuation vocabulary.
- edit_file: src/forgel/chat.py — Remove the unreachable task-rejection leftover in the chat task handler.
- edit_file: src/forgel/locales/en.json — Remove the replies and error text used only by the removed task-rejection path.
- edit_file: src/forgel/locales/ru.json — Remove the replies and error text used only by the removed task-rejection path in Russian.
- edit_file: src/forgel/locales/en.json — Make the refusal of an unoffered action state plainly that nothing was carried out.
- edit_file: src/forgel/locales/ru.json — Make the Russian refusal of an unoffered action state plainly that nothing was carried out.
- read_file: src/forgel/locales/en.json
- read_file: src/forgel/locales/en.json
- read_file: src/forgel/locales/ru.json
- read_file: src/forgel/locales/ru.json
- edit_file: src/forgel/locales/en.json — Remove chat replies used only by the removed task-rejection path.
- edit_file: src/forgel/locales/ru.json — Remove the Russian chat replies used only by the removed task-rejection path.
- edit_file: src/forgel/locales/en.json — State plainly that an unoffered action changed nothing.
- edit_file: src/forgel/locales/ru.json — State plainly in Russian that an unoffered action changed nothing.
- read_file: src/forgel/locales/en.json
- read_file: src/forgel/locales/en.json
- read_file: src/forgel/locales/ru.json
- read_file: src/forgel/locales/ru.json
- search_files: task_rejected @ src
- search_files: task_rejected @ tests
- edit_file: src/forgel/locales/en.json — Remove the unused legacy task-rejection reply.
- edit_file: src/forgel/locales/ru.json — Remove the unused legacy Russian task-rejection reply.
- edit_file: src/forgel/locales/en.json — Remove the unused client task-rejection reply.
- edit_file: src/forgel/locales/ru.json — Remove the unused Russian client task-rejection reply.
- edit_file: src/forgel/controller.py — Add an explicit refusal type for controlling-agent operations that are not offered at the stop.
- edit_file: src/forgel/controller.py — Replace the implicit rework/fix fallback with explicit refusal for unknown controller operations.
- edit_file: src/forgel/controller.py — Offer the controlling agent's carried-out task_rework send-back spelling.
- edit_file: src/forgel/controller.py — Make each stop offer only decision operations its handler carries out, and define the release-audit stop.
- edit_file: src/forgel/controller.py — Keep the progress-stage guidance naming only operations the stage offers.
- edit_file: src/forgel/controller.py — Refuse an unoffered controlling-agent operation explicitly without recording a decision.
- edit_file: src/forgel/controller.py — Keep the prompt field description aligned with the offered operations.
- edit_file: src/forgel/controller.py — Keep the feedback schema description aligned with the offered operations.
- edit_file: src/forgel/controller.py — Keep the feedback description matching the offered operations.
- edit_file: src/forgel/controller.py — Keep the feedback schema description matching the offered operations.
- edit_file: src/forgel/daemon.py — Refuse an unoffered controlling-agent operation before any task state changes.
- edit_file: src/forgel/daemon.py — Leave the task and its history untouched when the controlling agent returns an unoffered operation.
- edit_file: src/forgel/daemon.py — Refuse an unoffered progress-checkpoint operation before changing the task.
- edit_file: src/forgel/daemon.py — Carry out the offered respec operation at a progress checkpoint instead of falling through to retry.
- edit_file: src/forgel/daemon.py — Stop turning any unrecognised progress operation into an implicit retry.
- edit_file: src/forgel/release_train.py — Refuse an unoffered release-audit decision without changing the release.
- edit_file: src/forgel/release_train.py — Track a refused controlling-agent operation separately from an unavailable one.
- edit_file: src/forgel/release_train.py — Keep task and release state unchanged when the failed-task decision is refused.
- edit_file: src/forgel/release_train.py — Refuse an unoffered failed-task decision and leave release and task untouched.
- edit_file: src/forgel/release_train.py — Never carry out an unrecognised failed-task operation as an implicit send-back.
- run: ['python3', '-m', 'unittest', 'tests.test_controller', 'tests.test_controller_native', 'tests.test_agent', 'tests.test_agent_native', 'tests.test_chat_router', 'tests.test_chat_runtime', 'tests.test_daemon', 'tests.test_release_train', 'tests.test_i18n'] — Check baseline impact of the vocabulary changes on the affected test modules.
- context_page: obs-198 page 26 — Inspect the failing test summary details.
- context_page: obs-198 page 27 — Inspect the failing test summary details.
- read_file: tests/test_daemon.py
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- search_files: OPERATIONS @ tests/test_daemon.py
- search_files: OPERATIONS @ tests/test_release_train.py
- edit_file: tests/test_controller.py — Use an operation offered at the task-failure stop in the transport retry test.
- edit_file: tests/test_controller.py — Use an operation offered at the task-failure stop in the DSML re-ask test.
- edit_file: tests/test_controller.py — Use an operation offered at the task-failure stop in the XML re-ask test.
- edit_file: tests/test_agent.py — Use a still-offered sample action in the multi-action parse test.
- edit_file: tests/test_controller_native.py — Ask for the release-audit operation at the stop that offers it.
- edit_file: tests/test_controller_native.py — Keep the structured and text equivalence case at the stop offering release_audit.
- edit_file: tests/test_controller_native.py — Check that release operations are offered only at the release-audit stop.
- edit_file: tests/test_daemon.py — Use the stop's offered operation set in the daemon decision test.
- edit_file: tests/test_daemon.py — Iterate only the operations the task-failure stop offers.
- edit_file: tests/test_release_train.py — Use the per-stop offered operation sets in the release-train decision tests.
- edit_file: tests/test_release_train.py — Assert valid state for offered operations and no change for refused ones.
- edit_file: tests/test_release_train.py — Assert valid state for offered operations and untouched state for refused ones.
- edit_file: src/forgel/agent.py — Remove deploy from the conversation agent guidance entirely.
- edit_file: src/forgel/agent.py — Remove deploy from the native conversation agent guidance entirely.
- edit_file: tests/test_controller.py — Prove unknown and unoffered operations are refused explicitly and leave history untouched.
- edit_file: tests/test_controller.py — Import the explicit refusal type for the controller tests.
- edit_file: tests/test_agent_native.py — Prove the conversation agent offers no task-reject action and no deploy control instruction.
- search_files: ^class |^    def test_ @ tests/test_chat_router.py
- read_file: tests/test_chat_router.py
- read_file: tests/test_daemon.py
- read_file: tests/test_daemon.py
- search_files: def begin|ledger\.append_event @ src/forgel/activity.py
- read_file: tests/test_chat_router.py
- read_file: tests/test_release_train.py
- read_file: tests/test_controller_native.py
- read_file: src/forgel/activity.py
- read_file: tests/test_chat_router.py
- read_file: tests/test_release_train.py
- edit_file: tests/test_chat_router.py — Prove an action the engine does not offer changes nothing and says it was not carried out.
- edit_file: tests/test_daemon.py — Prove unoffered controlling-agent decisions leave the task and history untouched.
- edit_file: tests/test_release_train.py — Prove unoffered failed-task and audit decisions leave the release and task untouched.
- edit_file: tests/test_release_train.py — Check the audit refusal leaves the release without a failure state.
- run: ['python3', '-m', 'unittest', 'tests.test_controller', 'tests.test_controller_native', 'tests.test_agent_native', 'tests.test_chat_router', 'tests.test_chat_runtime', 'tests.test_i18n'] — Verify the updated controller and chat tests pass.
- run: ['python3', '-m', 'unittest', 'tests.test_agent', 'tests.test_daemon'] — Verify the conversation agent and daemon changes and new refusal tests.
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings', 'tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task', 'tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing', 'tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing'] — Verify the release-train controller decision paths and new refusal tests.
- search_files: _hand_audit_failure_to_controller|controller_retry|audit_controller @ tests
- search_files: controller_retry @ src/forgel/release_train.py
- read_file: tests/test_release_train.py
- edit_file: tests/test_release_train.py — Restore the audit routing loop test; audit refusal is covered by its own test.
- edit_file: tests/test_release_train.py — Trigger the release-audit controller stop directly and prove refusal leaves the release unchanged.
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings', 'tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing', 'tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing'] — Verify the corrected release-train refusal tests pass.
- read_file: src/forgel/planner.py
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent', 'tests.test_console', 'tests.test_client', 'tests.test_inspection_observation_delivery'] — Check other modules that exercise controller decisions, chat wording and client actions.
- search_files: chat_task_rejected|chat_unknown_task|cli_task_rejected|client_task_rejected|reject \{task|task reject|accept the task|deploy.*control|control instruction.*deploy @ docs
- search_files: chat_task_rejected|chat_unknown_task|reject \{task|task_reject|accept the task|deploy.*control|control instruction.*deploy @ README.md
- read_file: src/forgel/agent.py
- search_files: reject|accept|deploy|rework @ docs
- search_files: reject|accept|deploy|rework @ README.md
- search_files: reject|accept|deploy|rework @ PLAN.md
- search_files: reject|accept|deploy @ docs/program
- search_files: controlling agent|controller.*operation|operations.*controller|chat action|action vocabulary|offered action|reject the task|task reject|accept the task @ docs
- search_files: controlling agent|controller|task_rework|rework|reject|accept @ docs/engine-behaviour.md
- search_files: controller|controlling agent|rework|task reject|accept @ README.md
- read_file: docs/engine-behaviour.md
- read_file: docs/prompts.md
- read_file: README.md
- search_files: chat agent|conversation agent|project agent|action @ docs/engine-behaviour.md
- search_files: chat agent|controlling agent|controller @ docs/agent-context.md
- search_files: reject|accept|deploy|action @ docs/prompts.md
- read_file: docs/engine-behaviour.md
- read_file: docs/engine-behaviour.md
- search_files: chat agent|asks? the model|action list|actions offered|offer @ docs/engine-behaviour.md
- edit_file: docs/engine-behaviour.md — Document the explicit refusal contract for controlling-agent operations.
- edit_file: docs/engine-behaviour.md — Document that the chat agent offers only actions it carries out and refuses unoffered ones.
- search_files: chat_unknown_task|chat_task_rejected|cli_task_rejected|client_task_rejected @ src
- search_files: deploy @ src/forgel/agent.py
- search_files: reject @ src/forgel/agent.py
- search_files: CONTROLLER_OPERATIONS|_DECISION_SPECS|decision_operations\( @ tests
- read_file: tests/test_control_flow.py
- run: ['python3', '-m', 'unittest', 'tests.test_control_flow', 'tests.test_planner', 'tests.test_native_tools', 'tests.test_console'] — Check control-flow vocabulary and planner/native tool tests after the operation changes.
- run: ['python3', '-m', 'unittest', 'tests.test_release_train'] — Verify all release-train tests after changing controller refusal and offer sets.
