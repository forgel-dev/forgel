# Task Spec: Move the planner gates onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the planner gates onto native tool calling |
| Project | — |
| Task | `20261221232049_move-the-planner-gates-onto-native-tool-` |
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

The planner-facing gates — the release requirements gate, the planner's correction decision and the gate that judges a returned audit or review result against recorded evidence — still rely on the model returning its actions as text or guessed action text. A model service with native structured-call capability may instead emit action syntax embedded in prose or malformed text, making gate judgments fragile and causing avoidable repeats. These gates must declare their stage-allowed actions through the model service's native structured-call capability and carry out returned structured calls, while the structured-text path remains the fallback for services without that capability.

**Outcome:** The release requirements gate, the planner's correction decision and the audit/review verdict gate declare only stage-allowed actions through the model service's native structured-call capability, execute structured calls in order and feed their results back until a final judgment. Services without that capability still reach the same judgments through the preserved structured-text path. No new hard limit or retry counter interrupts the gates. Existing judgment rules, findings filtering, deviation decisions, recorded-evidence reasoning and recorded owner answers stay intact, each of the three roles has its own coverage, and the real end-to-end check fails if any of them regresses to action syntax in prose or guessed action text when native structured calls are available.

## Product Intent

Every planner-facing gate should work on one consistent structured action contract rather than on brittle text interpretation. A model service that can call actions natively receives the stage's declared actions and returns structured calls; a service that cannot keeps working through the existing structured-text path. The gates must stay strictly inside their stage authority and must keep using recorded owner questions and answers as the governing source for ambiguity.

## User Experience

The owner and maintainers see the same planning, correction and verdict outcomes as before, with fewer failures caused by action text in prose or invented action text. Each gate role works through structured calls when the model service supports them and still works without that support. No gate offers or accepts an action outside its stage, ambiguity continues to be settled by recorded owner answers, and no new arbitrary limit stops gate work mid-loop.

## Roadmap

—

## Goals

- Move the release requirements gate, the planner's correction decision and the audit/review verdict gate onto native structured-call declaration and execution.
- Preserve each gate's existing judgment rules, authority and recorded-evidence behaviour.
- Keep the structured-text fallback fully functional for model services without native structured calls.
- Enforce stage-allowed action boundaries for every one of the three gate roles.
- Preserve recorded owner questions and answers as the governing source for ambiguity resolution.
- Prove with per-role coverage and a real end-to-end regression check that native structured calls are used and no role falls back to action syntax in prose or guessed action text when they are available.
- Introduce no hard limit or retry counter that interrupts gate work.

## Non-Goals

- Converting the product agent, the planner or the requirements writer themselves in this task
- Converting other model-using roles such as the release auditor, task reviewer, release train, prerelease, adoption, repository-initialisation or dependency roles, watchdog judge, selection agent, quality check or completeness decision
- Changing the existing native behaviour of the coding agent, the controller or the chat agent
- Changing how owner questions are recorded, delivered, answered or granted to roles
- Changing the deterministic recorded-evidence rules of the audit/review verdict judgment or letting it add findings or replace the audit or review
- Introducing a hard turn limit, attempt cap or retry counter into the gate action loops
- Changing the Forgel Code client or adding a new user interface
- Adding coverage that inspects written guidance instead of behaviour

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Native tool calling must cover every remaining model-using role by analogy with the coding agent, including the planner gates that filter review findings and judge specification deviations and the question-and-answer handling they use: roles declare stage-allowed actions through the native tool API and execute structured calls, with JSON/text fallback kept; each role needs tests; a real run and an end-to-end check must prove no role falls back to tool markup or fixed JSON in text when native tools are available and must fail on regression; no hard limit or retry counter that interrupts the development loop may be introduced; the existing native paths of the coding agent, controller and chat agent stay in force. | User decision log, D-104 (owner message, requirement 2). |
| — | The planning gate and the release audit must verify that every ambiguity in the owner's request was resolved by a question to the owner and the recorded owner answer, not by a planner assumption; all recorded questions and answers must be in their context; a planner question pauses the plan and continues from the recorded answer; plan notes must cite the recorded owner answer for each ambiguity. | User decision log, D-079. |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | User decision log, D-085, restated inside D-104. |
| — | Every end-to-end scenario must have a deterministic, verifiable outcome and state must be fully reset between scenarios or related groups, with a reset cost proportionate to the goal. | User decision log, D-122. |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, D-123. |
| — | Any test at any stage runs only through one internal test-progress wrapper that emits structured real-time progress events suitable for passing to the watchdog. | User decision log, D-129. |
| — | The gates in scope are the release requirements gate, the planner's correction decision and the gate that judges a returned audit or review verdict against the recorded evidence; question-and-answer handling stays the shared owner-question mechanism. | Recorded owner answer to question q-f043c429db91 in the planner plan notes. |

## Functional Requirements

- **FR-1**: When the model service offers native structured calls, the release requirements gate declares its stage-allowed actions through that capability, executes returned calls in order, feeds each result back and reaches its final judgment through this mechanism without needing action text embedded in prose or guessed action text.
- **FR-2**: When the model service offers native structured calls, the planner's correction decision declares its stage-allowed actions, executes returned calls in order, feeds results back and reaches its final correction decision with the same criteria and outcomes as before.
- **FR-3**: When a judgment about a returned audit or review result involves a model, the verdict gate declares its stage-allowed actions through native structured calls and executes them in order, while its judgment of the returned result against the recorded evidence, its acceptance or rejection outcomes, its authority and its refusal to add findings or replace the audit or review stay unchanged.
- **FR-4**: Each of the three roles offers and accepts only actions allowed at its stage; no action belonging to another stage is offered or accepted.
- **FR-5**: Where the model service cannot call actions natively or reports no such capability, the same action declaration accepts structured action text, feeds results back and reaches the same final judgment as the native path.
- **FR-6**: No new fixed turn limit, attempt cap or retry counter interrupts the action loop of these gates; a gate may take as many action rounds as it needs to reach its judgment.
- **FR-7**: An unknown, disallowed or malformed call is returned to the model as a failed action result; the gate continues and is not terminated by that call.
- **FR-8**: For the same inputs and recorded evidence, gate verdicts, findings filtering, deviation judgments, correction outcomes and reported errors remain equivalent to the prior behaviour, and the existing native behaviour of the coding agent, the controller and the chat agent is unchanged.
- **FR-9**: The release requirements gate and the planner's correction decision receive all recorded owner questions and answers, settle ambiguity only by the recorded owner answer, never substitute an assumption for a missing answer, keep recorded owner decisions binding, and leave the shared owner-question mechanism's recording, delivery, answering and access unchanged.
- **FR-10**: Each of the three roles has its own coverage of the native path, the structured-text fallback path, stage-allowed actions, continuation after an invalid or disallowed call, and equivalence of final judgments between the two paths.
- **FR-11**: A real engine run with a model service offering native structured calls shows that the three roles use native action declaration and structured calls instead of action syntax in prose or fixed action text, and the declared real end-to-end check fails if any of them regresses to action syntax in prose or guessed action text while native structured calls are available.

## User Stories

- As Forgel's owner, I want the planner-facing gates to declare their allowed actions through the model service's native structured-call capability and to carry out structured calls, so gate judgments do not fail or repeat because of action syntax in prose or guessed action text.
- As a maintainer, I want the structured-text fallback preserved for services without that capability, so every supported model service still reaches the same gate judgment.
- As a maintainer, I want each gate role to expose only stage-allowed actions, so gate roles cannot drift beyond their authority.
- As the owner, I want recorded owner questions and answers to keep governing gate ambiguity checks, so decisions stay explicit and are never replaced by assumptions.
- As a reviewer, I want a real end-to-end check that fails when a gate regresses to action syntax in prose or fixed action text while native structured calls are available.

## Acceptance Criteria

- **AC-1**: Given a model service with native structured calls, the release requirements gate offers its declared stage actions, runs returned calls in order with each result fed back, and reaches a final judgment without action text in prose or guessed action text.
- **AC-2**: Given a model service with native structured calls, the planner's correction decision offers its declared actions, runs returned calls in order with results fed back, and produces the same correction outcomes as the prior behaviour.
- **AC-3**: The verdict gate's model-involved judgment uses native declaration and structured calls, and valid and invalid returned audit or review results are still accepted or rejected with the same recorded-evidence reasoning and without added findings.
- **AC-4**: Review of the declared actions of all three roles shows only actions allowed at their stage and no cross-stage action offered or accepted.
- **AC-5**: With a model service that has no native structured-call capability, each of the three roles reaches the same final judgment through the preserved structured-text path as through the native path.
- **AC-6**: A gate that performs many valid action rounds, beyond any small fixed count, completes its judgment without a new limit or counter interrupting it.
- **AC-7**: An unknown, disallowed or malformed call receives a failed action result, and the gate continues to a final judgment instead of being stopped by that call.
- **AC-8**: Regression evidence shows unchanged verdicts, findings filtering, deviation judgments, correction outcomes and reported errors for the same inputs, and unchanged native behaviour of the coding agent, the controller and the chat agent.
- **AC-9**: Recorded owner questions and answers reach the release requirements gate and the planner's correction decision; ambiguity is settled by the recorded owner answer; an unanswered ambiguity is not resolved by an assumption; and recorded owner decisions remain binding in gate judgments.
- **AC-10**: The shared owner-question mechanism's recording, delivery, answering and access semantics are unchanged, shown by review and by previously existing coverage remaining satisfied.
- **AC-11**: Each of the three roles has its own coverage of the native path, the structured-text fallback path, stage-allowed actions, continuation after an invalid or disallowed call, and judgment equivalence between paths; every new or changed check is observable through the project's declared verification process, and no automated check inspects written guidance instead of behaviour.
- **AC-12**: The declared real end-to-end run with a model service offering native structured calls passes for the three roles; a regression that makes any of them emit action syntax in prose or fixed action text instead of native calls fails it; and the scenarios are deterministic with state reset between scenarios or related groups.

## Work Packages

### 1. Native structured-call declaration and execution for the three gate roles
- When the model service offers native structured calls, the release requirements gate declares its stage-allowed actions through that capability, executes returned calls in order, feeds each result back and reaches its final judgment through this mechanism without needing action text embedded in prose or guessed action text.
- When the model service offers native structured calls, the planner's correction decision declares its stage-allowed actions, executes returned calls in order, feeds results back and reaches its final correction decision with the same criteria and outcomes as before.
- When a judgment about a returned audit or review result involves a model, the verdict gate declares its stage-allowed actions through native structured calls and executes them in order, while its judgment of the returned result against the recorded evidence, its acceptance or rejection outcomes, its authority and its refusal to add findings or replace the audit or review stay unchanged.
- Given a model service with native structured calls, the release requirements gate offers its declared stage actions, runs returned calls in order with each result fed back, and reaches a final judgment without action text in prose or guessed action text.
- Given a model service with native structured calls, the planner's correction decision offers its declared actions, runs returned calls in order with results fed back, and produces the same correction outcomes as the prior behaviour.
- The verdict gate's model-involved judgment uses native declaration and structured calls, and valid and invalid returned audit or review results are still accepted or rejected with the same recorded-evidence reasoning and without added findings.

### 2. Stage authority, structured-text fallback and loop continuity
- Each of the three roles offers and accepts only actions allowed at its stage; no action belonging to another stage is offered or accepted.
- Where the model service cannot call actions natively or reports no such capability, the same action declaration accepts structured action text, feeds results back and reaches the same final judgment as the native path.
- No new fixed turn limit, attempt cap or retry counter interrupts the action loop of these gates; a gate may take as many action rounds as it needs to reach its judgment.
- An unknown, disallowed or malformed call is returned to the model as a failed action result; the gate continues and is not terminated by that call.
- Review of the declared actions of all three roles shows only actions allowed at their stage and no cross-stage action offered or accepted.
- With a model service that has no native structured-call capability, each of the three roles reaches the same final judgment through the preserved structured-text path as through the native path.
- A gate that performs many valid action rounds, beyond any small fixed count, completes its judgment without a new limit or counter interrupting it.
- An unknown, disallowed or malformed call receives a failed action result, and the gate continues to a final judgment instead of being stopped by that call.

### 3. Preserved judgments, recorded owner answers and shared question mechanism
- For the same inputs and recorded evidence, gate verdicts, findings filtering, deviation judgments, correction outcomes and reported errors remain equivalent to the prior behaviour, and the existing native behaviour of the coding agent, the controller and the chat agent is unchanged.
- The release requirements gate and the planner's correction decision receive all recorded owner questions and answers, settle ambiguity only by the recorded owner answer, never substitute an assumption for a missing answer, keep recorded owner decisions binding, and leave the shared owner-question mechanism's recording, delivery, answering and access unchanged.
- Regression evidence shows unchanged verdicts, findings filtering, deviation judgments, correction outcomes and reported errors for the same inputs, and unchanged native behaviour of the coding agent, the controller and the chat agent.
- Recorded owner questions and answers reach the release requirements gate and the planner's correction decision; ambiguity is settled by the recorded owner answer; an unanswered ambiguity is not resolved by an assumption; and recorded owner decisions remain binding in gate judgments.
- The shared owner-question mechanism's recording, delivery, answering and access semantics are unchanged, shown by review and by previously existing coverage remaining satisfied.

### 4. Per-role coverage and real end-to-end regression proof
- Each of the three roles has its own coverage of the native path, the structured-text fallback path, stage-allowed actions, continuation after an invalid or disallowed call, and equivalence of final judgments between the two paths.
- A real engine run with a model service offering native structured calls shows that the three roles use native action declaration and structured calls instead of action syntax in prose or fixed action text, and the declared real end-to-end check fails if any of them regresses to action syntax in prose or guessed action text while native structured calls are available.
- Each of the three roles has its own coverage of the native path, the structured-text fallback path, stage-allowed actions, continuation after an invalid or disallowed call, and judgment equivalence between paths; every new or changed check is observable through the project's declared verification process, and no automated check inspects written guidance instead of behaviour.
- The declared real end-to-end run with a model service offering native structured calls passes for the three roles; a regression that makes any of them emit action syntax in prose or fixed action text instead of native calls fails it; and the scenarios are deterministic with state reset between scenarios or related groups.

## End-to-end Scope

—

## Scope Boundaries

- Native structured-call declaration and execution for the release requirements gate
- Native structured-call declaration and execution for the planner's correction decision
- Native structured-call declaration and execution for the audit/review verdict gate
- Stage-allowed action boundaries for these three roles
- Preserved structured-text fallback for model services without native structured calls
- Preserved use of the shared owner-question mechanism and recorded owner answers
- Per-role coverage and a real end-to-end regression check for native structured calls
- Converting the product agent, the planner or the requirements writer themselves in this task
- Converting other model-using roles such as the release auditor, task reviewer, release train, prerelease, adoption, repository-initialisation or dependency roles, watchdog judge, selection agent, quality check or completeness decision
- Changing the existing native behaviour of the coding agent, the controller or the chat agent
- Changing how owner questions are recorded, delivered, answered or granted to roles
- Changing the deterministic recorded-evidence rules of the audit/review verdict judgment or letting it add findings or replace the audit or review
- Introducing a hard turn limit, attempt cap or retry counter into the gate action loops
- Changing the Forgel Code client or adding a new user interface
- Adding coverage that inspects written guidance instead of behaviour

## Risks

- Model services differ in native structured-call support and argument shape, so the preserved action-text path and handling of unusable calls must stay reliable.
- A model service with native capability can still answer with action syntax in prose or action text; without the real end-to-end regression check the work could pass isolated coverage while missing the required behaviour.
- Moving the gates carelessly could widen their stage authority into actions owned by another stage.
- The audit and review verdict judgment is an authority boundary; changing how its judgment is obtained must not alter its recorded-evidence rules or outcomes.
- Recorded owner answers are binding for gate decisions; omitting them from the gate's view would let assumptions replace owner decisions.
- Removing limits from gate loops requires that a failing call sequence stays visible without silently stopping the gate.
- End-to-end scenarios must stay deterministic and isolated, otherwise the regression check becomes flaky and unusable as evidence.

## Open Questions

- None.

## Assumptions

- The engine already has a shared way for a role to declare its allowed actions and to carry out structured calls returned by a model; this task extends it to the three gate roles.
- A model service with native structured-call capability can return zero or more calls in one turn and accepts their results back in the conversation; a service without that capability keeps working through the existing action-text path.
- The release requirements gate and the planner's correction decision already receive recorded owner questions and answers through the shared owner-question mechanism; that flow is preserved while the action mechanism changes.
- The deterministic recorded-evidence rules of the audit and review verdict judgment stay fixed; the native structured-call requirement applies where that judgment involves a model, without changing those rules.
- Real end-to-end verification uses the engine's own end-to-end scenario runs with model answers supplied from outside the product instead of a paid external model service, while the real engine runtime and gate paths are exercised.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md
- docs/prompts.md

## Revision History

- 1.0.0 — initial specification for moving the planner gates onto native tool calling.
- 1.1.0 — regrouped requirements and acceptance into work packages of at most four acceptance criteria each; removed implementation detail and test commands from the behaviour sections; removed the end-to-end command declaration so the specification carries no test command.
- 1.2.0 — removed remaining implementation wording from the problem statement and stage-boundary descriptions; kept the work packages intact.
