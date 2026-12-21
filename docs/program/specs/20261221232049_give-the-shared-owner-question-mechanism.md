# Task Spec: Give the shared owner-question mechanism native tool declarations

## Document Information

| Field | Value |
|-------|-------|
| Feature | Give the shared owner-question mechanism native tool declarations |
| Project | — |
| Task | `20261221232049_give-the-shared-owner-question-mechanism` |
| Plan | `20261221230511_product-agent-planner-requirements-write` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-21T23:20:49+00:00 |
| Source | Plan `20261221230511_product-agent-planner-requirements-write` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The shared owner-question mechanism that the product agent, the planner and the requirements writer use still asks the owner in free text or guessed markup, while the coding agent already asks its model as a natively declared action. The requesting roles therefore depend on the model writing markup correctly, and the question's options, optional multi-select and free-text answer are not carried as a structured question into the recorded owner answer.

**Outcome:** The shared owner-question mechanism announces the question to the model as a natively declared action, executes the model's structured question, records the question with its options and optional multi-select, records the owner's answer and resumes the asking role from that answer. The product agent, the planner and the requirements writer all ask through this one mechanism, each covered by its own tests, and a model service without support for declared actions still reaches the same recorded question and answer through the plain-text path. No hard limit or repeat counter interrupts the development loop.

## Product Intent

Forgel's request-shaping roles should reach the owner through one universal question mechanism that speaks the model service's native way of declaring actions, so a question is a real structured action with option lists, multi-select and free text instead of prose the runtime has to interpret, while every role that may not ask the owner never sees that action, and services without support for declared actions keep working through the plain-text path (D-104, D-044, D-046, D-079). The owner's recorded answer to question q-f043c429db91 settled that the question-and-answer handling in scope is this shared owner-question mechanism.

## User Experience

When a requesting role faces a genuine choice for the owner, the owner sees the question with its selectable options and may pick one, pick several where several answers are allowed, or type a free-text answer; several questions at once arrive as a list. The asking role stops at its question, the answer is recorded, and the same role continues from that recorded answer instead of asking again or failing. This is the same whichever of the product agent, the planner or the requirements writer asks, and the owner gets the same question-and-record outcome when the configured model service lacks support for declared actions.

## Roadmap

—

## Goals

- The owner question is a declared, structured action of the asking role rather than prose or guessed markup.
- The structured question is executed, its options and optional multi-select are carried, and the question and the owner's answer are recorded once for all asking roles.
- The asking role resumes from the recorded answer instead of asking again or failing.
- Only the product agent, the planner and the requirements writer are offered the owner-question action.
- Model services without support for declared actions still reach the same recorded question and answer through the plain-text path.
- Each covered role has its own tests, and no hard limit or repeat counter interrupts the development loop.

## Non-Goals

- The planner gates (the release requirements gate and the planner's correction decision), the audit/review verdict gate, the release auditor, the task reviewer, the release train, prerelease, adoption, repository-init and dependency roles, the watchdog judge, the selection agent, the quality check and the completeness decision — those are separate work of this release or of the next recorded roadmap release.
- The real-run regression proof that no model-using role falls back to markup or fixed text when native actions are available; that proof belongs to the roadmap release covering the remaining roles.
- Changing the existing native action paths of the coding agent, the controller and the chat agent.
- Changing the sibling client repository, its question rendering, its multi-select selection interface or the client-facing question surface.
- Introducing a hard limit, repeat counter or bounded number of attempts that interrupts the development loop.
- Redesigning the question mechanism itself, which roles may use it, or how the owner answers.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Native declared actions must cover every remaining model-using role, including the question-and-answer handling the request-shaping roles use, with the plain-text path kept as fallback, tests for each role, no hard limit or repeat counter that interrupts the development loop, and the existing native paths of the coding agent, the controller and the chat agent staying in force. | User decision log, D-104 (owner message, requirement 2) |
| — | The agent question mechanism is universal and may be used only by the roles that need it: options plus a free-text answer, several questions as a list, with access granted only to the agents entitled to it. | User decision log, D-044 |
| — | A separate variant allowing several chosen options, with selectable options and a free-text form, is part of the question. | User decision log, D-046 |
| — | A planner question must pause the plan and continue it from the recorded owner answer instead of ending in an error; recorded questions and answers must be in the context of the planning gate and the release audit. | User decision log, D-079 |
| — | No hard limits or repeat counters that interrupt the development loop may be introduced. | User decision log, D-085, D-087, D-094 |
| — | Automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, D-123 |
| — | The question handling named in this release is the shared owner-question mechanism. | Plan notes, owner answer to recorded question q-f043c429db91 |
| — | This release covers the request-shaping roles only, ordered so the shared declaration and execution comes first and the shared owner-question declarations second, then the product agent, the planner, the requirements writer, the planner gates and the verdict gate; the remaining model-using roles and their real-run regression check are the next recorded roadmap release. | Plan notes, release framing |

## Functional Requirements

- **FR-1**: The shared owner-question mechanism announces each owner question to the model as an action the model may take directly through the model service's native action-declaring support, so the question is asked by calling that action instead of the model writing markup in text.
- **FR-2**: An announced question carries the question text, its ordered answer options, whether more than one option may be chosen, and the possibility of answering in free text; one question and several questions at once are both expressible.
- **FR-3**: The runtime executes the model's structured question: the question is recorded as pending for the owner, the asking role is suspended, and once the owner has answered the same role resumes from the recorded answer.
- **FR-4**: The owner-question action is announced only to the roles entitled to ask the owner — the product agent, the planner and the requirements writer; for every other role the action is absent from the actions announced as allowed at its stage.
- **FR-5**: An owner answer — one chosen option, several chosen options or typed free text — is recorded against the asked question in the shared record of owner questions and answers, and the resumed role reads its answer from that record.
- **FR-6**: An answer that does not fit the asked question (several choices for a single-choice question, or no choice at all) is not recorded as an answer; the question stays pending and the owner is asked again without the work being stopped.
- **FR-7**: No hard limit, repeat counter or bounded number of attempts is introduced for asking a question or for waiting for the owner's answer, and no stage is stopped by one.
- **FR-8**: When the configured model service does not support declared actions, the same owner question is obtained through the existing plain-text answer path and produces the same recorded question and answer outcome.
- **FR-9**: Both paths record the same question data — question text, its options, whether several answers are allowed and a list of several questions — and both resume the asking role from the same recorded answer.
- **FR-10**: When the model service supports declared actions, the plain-text answer path is not used to obtain the question.
- **FR-11**: The product agent, the planner and the requirements writer ask the owner through this one shared mechanism, each asking by a declared action and resuming from the recorded answer.
- **FR-12**: The mechanism and each of the three covered roles carry their own tests.

## User Stories

- As the owner I want a question from any request-shaping role to arrive as a declared question with selectable options, several answers where several are allowed, and a free-text answer, so that my answer is unambiguous and recorded.
- As the owner I want the asking role to continue from the answer I recorded, so that it does not ask me the same thing twice or fail on a question it raised.
- As the owner I want the same question outcome when the configured model service lacks support for declared actions, so that using a simpler service does not break the work.
- As the owner I want only the roles that are supposed to ask me to see the question action, so that other roles cannot stall the work on a question.

## Acceptance Criteria

- **AC-1**: With a model service that supports declared actions, a request of an entitled role announces the owner-question action through that support with the question text, its options and optional multi-select, and the model's structured question is executed rather than prose being interpreted.
- **AC-2**: A single question, a list of several questions, a question allowing several answers and a free-text answer are each recorded and answered in their own shape.
- **AC-3**: After the owner answers a question, the asking role resumes from the recorded answer and does not ask that same question again.
- **AC-4**: A role that is not entitled to ask the owner is never offered the owner-question action.
- **AC-5**: A recorded answer is available to the resumed role and to later steps that read the shared record of owner questions and answers.
- **AC-6**: A question allowing several answers records every chosen option, a free-text answer records the typed text, and the two are distinguishable in the record.
- **AC-7**: An answer that does not fit the asked question leaves the question pending and the owner is asked again, with no stage stopped or failed.
- **AC-8**: The mechanism holds no bounded attempt count that stops question asking or waiting for the owner's answer.
- **AC-9**: On a model service without support for declared actions, the question is asked and answered through the plain-text path and recorded exactly as on the native path.
- **AC-10**: The same question scenario run on the native path and on the plain-text path yields identical recorded questions and identical resumed behaviour of the asking role.
- **AC-11**: With a model service that supports declared actions, no question is obtained or interpreted through the plain-text path.
- **AC-12**: Each of the product agent, the planner and the requirements writer has its own tests, and they all pass at the repository's test gate.
- **AC-13**: A question raised by the planner suspends planning and planning continues from the recorded owner answer instead of ending in an error.
- **AC-14**: A question raised by the product agent and one raised by the requirements writer are each recorded, and the raising role resumes from the recorded answer.
- **AC-15**: The existing native action behaviour of the coding agent, the controller and the chat agent is unchanged and their tests still pass.

## Work Packages

### 1. Declared question action and its execution
- The shared owner-question mechanism announces each owner question to the model as an action the model may take directly through the model service's native action-declaring support, so the question is asked by calling that action instead of the model writing markup in text.
- An announced question carries the question text, its ordered answer options, whether more than one option may be chosen, and the possibility of answering in free text; one question and several questions at once are both expressible.
- The runtime executes the model's structured question: the question is recorded as pending for the owner, the asking role is suspended, and once the owner has answered the same role resumes from the recorded answer.
- The owner-question action is announced only to the roles entitled to ask the owner — the product agent, the planner and the requirements writer; for every other role the action is absent from the actions announced as allowed at its stage.
- With a model service that supports declared actions, a request of an entitled role announces the owner-question action through that support with the question text, its options and optional multi-select, and the model's structured question is executed rather than prose being interpreted.
- A single question, a list of several questions, a question allowing several answers and a free-text answer are each recorded and answered in their own shape.
- After the owner answers a question, the asking role resumes from the recorded answer and does not ask that same question again.
- A role that is not entitled to ask the owner is never offered the owner-question action.

### 2. Recorded owner answer and unanswered question handling
- An owner answer — one chosen option, several chosen options or typed free text — is recorded against the asked question in the shared record of owner questions and answers, and the resumed role reads its answer from that record.
- An answer that does not fit the asked question (several choices for a single-choice question, or no choice at all) is not recorded as an answer; the question stays pending and the owner is asked again without the work being stopped.
- No hard limit, repeat counter or bounded number of attempts is introduced for asking a question or for waiting for the owner's answer, and no stage is stopped by one.
- A recorded answer is available to the resumed role and to later steps that read the shared record of owner questions and answers.
- A question allowing several answers records every chosen option, a free-text answer records the typed text, and the two are distinguishable in the record.
- An answer that does not fit the asked question leaves the question pending and the owner is asked again, with no stage stopped or failed.
- The mechanism holds no bounded attempt count that stops question asking or waiting for the owner's answer.

### 3. Plain-text fallback with the same outcome
- When the configured model service does not support declared actions, the same owner question is obtained through the existing plain-text answer path and produces the same recorded question and answer outcome.
- Both paths record the same question data — question text, its options, whether several answers are allowed and a list of several questions — and both resume the asking role from the same recorded answer.
- When the model service supports declared actions, the plain-text answer path is not used to obtain the question.
- On a model service without support for declared actions, the question is asked and answered through the plain-text path and recorded exactly as on the native path.
- The same question scenario run on the native path and on the plain-text path yields identical recorded questions and identical resumed behaviour of the asking role.
- With a model service that supports declared actions, no question is obtained or interpreted through the plain-text path.

### 4. Three requesting roles asking through the shared mechanism
- The product agent, the planner and the requirements writer ask the owner through this one shared mechanism, each asking by a declared action and resuming from the recorded answer.
- The mechanism and each of the three covered roles carry their own tests.
- Each of the product agent, the planner and the requirements writer has its own tests, and they all pass at the repository's test gate.
- A question raised by the planner suspends planning and planning continues from the recorded owner answer instead of ending in an error.
- A question raised by the product agent and one raised by the requirements writer are each recorded, and the raising role resumes from the recorded answer.
- The existing native action behaviour of the coding agent, the controller and the chat agent is unchanged and their tests still pass.

## End-to-end Scope

—

## Scope Boundaries

- Declaring the owner question to the model as a native structured action carrying question text, ordered options, optional multi-select and free-text answer.
- Executing the model's structured question: recording the pending question, suspending the asking role, recording the owner's answer and resuming the role from it.
- Recording answers in the shared record of owner questions and answers, covering one chosen option, several chosen options, typed free text and a list of several questions at once.
- Offering the owner-question action only to the product agent, the planner and the requirements writer and to no other role.
- Keeping the plain-text answer path as the fallback for model services without support for declared actions, reaching the same recorded question and answer.
- Own tests for the mechanism and for each of the three covered roles.
- The planner gates (the release requirements gate and the planner's correction decision), the audit/review verdict gate, the release auditor, the task reviewer, the release train, prerelease, adoption, repository-init and dependency roles, the watchdog judge, the selection agent, the quality check and the completeness decision — those are separate work of this release or of the next recorded roadmap release.
- The real-run regression proof that no model-using role falls back to markup or fixed text when native actions are available; that proof belongs to the roadmap release covering the remaining roles.
- Changing the existing native action paths of the coding agent, the controller and the chat agent.
- Changing the sibling client repository, its question rendering, its multi-select selection interface or the client-facing question surface.
- Introducing a hard limit, repeat counter or bounded number of attempts that interrupts the development loop.
- Redesigning the question mechanism itself, which roles may use it, or how the owner answers.

## Risks

- An action-capable model service can still describe a question in prose; the mechanism must still land on a recorded answer or ask again, and the tests must show the declared path is taken when the service supports it.
- The shared record of owner questions and answers is read by later steps such as the planning gate and the release audit; a changed shape for several chosen options or for a list of questions must keep those readers working.
- Another work item of this release adapts the same shared mechanism for the planner gates and the verdict gate; overlapping edits can create conflicts and inconsistent entitlement rules.
- Only entitled roles may be offered the action; silently widening that entitlement would contradict the recorded decision on access.
- An answer that does not fit the question must not be silently accepted, yet asking again must not stop work; a wrong choice here either corrupts the record or interrupts the development loop.
- The program end-to-end set is declared unaffected, while the per-role real-run regression proof is deferred to a later roadmap release; if the release audit expects that proof here, the gap must be stated honestly rather than closed by weakening the requirement.
- The scripted model service used by the program-level end-to-end checks may not emulate declared actions, so a later end-to-end check would need an action-capable scripted service.

## Open Questions

- None.

## Assumptions

- The shared owner-question mechanism is the single existing mechanism the product agent, the planner and the requirements writer already use to ask the owner; its record of questions and answers and its role entitlement already exist.
- The native action declaration and execution support already available to roles in this repository, together with the coding agent's existing native path, provide the capability this task reuses; both the action-capable and the non-capable model cases can be exercised in the repository's tests.
- The real-run and end-to-end regression proof that no role falls back to markup or fixed text belongs to the recorded roadmap release for the remaining roles; this task proves its behaviour through its own tests and records the program end-to-end set as unaffected.
- The owner's answer to question q-f043c429db91 established that question handling in this release is the existing shared owner-question mechanism, so no second question mechanism is created.
- The covered roles' proof belongs to the engine repository and is judged at its test gate.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md
- docs/program/decisions.md
- docs/prompts.md

## Revision History

- 1.1.0 — split into four work packages of at most four acceptance criteria each; requirement and acceptance wording states observable behaviour only.
- 1.0.0 — initial specification for the shared owner-question mechanism with native declared question, recorded answer and plain-text fallback.
