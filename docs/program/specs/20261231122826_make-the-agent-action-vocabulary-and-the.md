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
