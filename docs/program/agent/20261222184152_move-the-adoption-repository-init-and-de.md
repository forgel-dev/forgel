# Agent Run: Move the adoption, repository-init and dependency roles onto native tool calling

- Task: `20261222184152_move-the-adoption-repository-init-and-de`
- Status: `failed`
- Repository: `main`
- Steps: 1
- Finished: 2026-12-22T18:43:07+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 0
- Estimated input tokens (all calls): 28722
- Provider input/output tokens: 0 / 0
- Provider cache hit/miss tokens: 0 / 0
- Estimated prompt at the end: 28722 tokens
- State: not needed

## Specification (`docs/program/specs/20261222184152_move-the-adoption-repository-init-and-de.md`)

# Task Spec: Move the adoption, repository-init and dependency roles onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the adoption, repository-init and dependency roles onto native tool calling |
| Project | — |
| Task | `20261222184152_move-the-adoption-repository-init-and-de` |
| Plan | `20261222181437_release-auditor-task-reviewer-release-tr` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-22T18:41:52+00:00 |
| Source | Plan `20261222181437_release-auditor-task-reviewer-release-tr` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The adoption, repository-initialisation and dependency roles still learn which stage action was chosen from the free-text part of a model answer. When the model service can return structured action calls, these roles can receive the action as markup written into prose or as a fixed structured passage instead, so the chosen action is neither trustworthy nor reliably bounded by the stage that owns it; and an answer without a structured call from such a service must never be silently resolved through the free-text path.

**Outcome:** The adoption, repository-initialisation and dependency roles offer only their stage-valid actions to the model through the model service's native capability for returning structured action calls and execute the validated calls that come back. The existing text-answer path serves only a model service that cannot return structured action calls. A service that can return them but answers without one produces no action, is reported as unusable and is asked again under the existing continuation rules, with no hard limit or retry counter introduced. The existing native paths of the coding agent, the controller and the chat agent stay in force, and each role is covered so the real-model run and the end-to-end verification can prove no converted role falls back to markup or fixed text and fail on regression.

## Product Intent

Every model-using role of Forgel should choose its actions through the model service's native capability for returning structured action calls, so a stage decision is structured, validated and bounded by what that stage may do, while a service without that capability keeps reaching the same outcome through the existing text path. The owner requires this for the remaining model-using roles, including adoption, repository initialisation and dependency handling, and forbids any hard limit or retry counter that interrupts the development loop.

## User Experience

While a project is adopted, a repository is initialised or dependencies are handled, the owner and the runtime see the responsible role pick and execute its action from a structured call returned by the model, and never from markup written into prose. When the configured model service cannot return such calls, the same outcome is still reached through the existing text-answer path; when it can return them but answers without one, the role acts on nothing, treats the answer as unusable and asks again under the continuation rules already in force. No new attempt ceiling stops the work. The behaviour of these roles stays visible to the real-model run and the end-to-end verification, both of which fail if any converted role falls back to markup or fixed text while the native capability is available.

## Roadmap

—

## Goals

- The adoption, repository-initialisation and dependency roles offer only their stage-valid actions through the model service's native capability for structured action calls.
- Returned structured calls are validated before execution, and invalid or out-of-stage calls are never executed.
- The existing text-answer path still reaches the same stage outcome, and only for a model service that cannot return structured action calls.
- A model service that can return structured action calls but answers without one yields no action, is reported unusable and is asked again under the existing continuation rules.
- The existing native behaviour of the coding agent, the controller and the chat agent is unchanged.
- No hard limit or retry counter that interrupts the development loop is introduced.
- Role-level coverage and observable behaviour support the real-model run and the end-to-end regression proof.

## Non-Goals

- Converting the release auditor, task reviewer, release train, prerelease, watchdog judge, selection agent, quality check, completeness decision, product agent, planner, requirements writer or the planner gates.
- Changing which actions belong to the adoption, repository-initialisation or dependency stage, or changing who owns those stages.
- Changing the existing native action-calling behaviour of the coding agent, the controller or the chat agent.
- Introducing a hard limit, retry cap or counter that stops the development loop when a model answer is unusable or empty.
- Adding a new declared end-to-end scenario or running the whole declared end-to-end set as part of this change; the real-model run and the end-to-end regression proof over every converted role belong to a later verification step.
- Prescribing how the native capability is obtained from the model service, how the roles are organised internally, or which parts of the product are changed to achieve the behaviour.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-104: Native tool calling must cover every remaining model-using role by analogy with the coding agent, including the release auditor, task reviewer, release train, prerelease, adoption, repository initialisation, dependency roles, watchdog judge, selection agent, quality check and completeness decision: each declares the actions allowed at its stage through the native tool API and executes structured calls, with JSON/text fallback kept, each role covered by tests, a real run and an end-to-end check proving no role falls back to tool markup or fixed JSON when native tools are available and failing on regression, and no hard limit or retry counter that interrupts the development loop; the existing native paths of the coding agent, controller and chat agent stay in force. | Owner decision D-104, recorded in the project decision log |
| — | D-102: Every model-using agent uses native tool calling by analogy with the coding agent, executing structured tool calls instead of text markup, with no hard limit or counter of repeated attempts that interrupts the development loop. | Owner decision D-102, recorded in the project decision log |
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner decision D-085, recorded in the project decision log |
| — | D-122: End-to-end rules bind plans, specifications, acceptance criteria, implementation, verification, review and release audit: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups at a cost proportionate to the goal. | Owner decision D-122, recorded in the project decision log |

## Functional Requirements

- **FR-1**: The adoption role offers only the actions valid at its own stage to the model and offers no action owned by another stage.
- **FR-2**: The repository-initialisation role offers only the actions valid at its own stage to the model and offers no action owned by another stage.
- **FR-3**: The dependency role offers only the actions valid at its own stage to the model and offers no action owned by another stage.
- **FR-4**: When the model service supports returning structured action calls, each of the three roles takes the action from the structured call it returns and executes that call, instead of inferring an action from the free-text part of the answer.
- **FR-5**: A structured call returned for any of the three roles is checked against the offered action and its required arguments before execution; an unknown, malformed or invalid call is executed in no part and is reported as a recoverable failure.
- **FR-6**: When the model service cannot return structured action calls, each of the three roles still reaches its stage outcome through the existing text-answer path.
- **FR-7**: For equivalent inputs, the structured-call path and the text-answer path used for a service without the capability reach the same decision and execute the same stage action for each of the three roles.
- **FR-8**: The existing native action-calling behaviour of the coding agent, the controller and the chat agent is unchanged.
- **FR-9**: No hard limit or retry counter is introduced that interrupts the development loop, and the existing handling of repeated unusable model answers stays in force.
- **FR-10**: When the model service can return structured action calls, each of the three roles treats an action expressed as markup written into prose or as a fixed structured passage inside the free-text answer as an unusable answer, executes no action from it, and is asked again under the existing continuation rules.
- **FR-11**: When the model service can return structured action calls, each of the three roles always selects its action through that capability and never substitutes an action inferred from free text; an answer from such a service that carries no structured call produces no action, is reported as unusable and is asked again under the existing continuation rules.
- **FR-12**: Each of the three roles is covered by checks for the actions it offers, the boundary of its stage, execution of a valid returned call, the text-answer path of a service without the capability and rejection of an unusable answer, and its behaviour stays observable to the real-model run and the end-to-end verification.

## User Stories

- As the owner, I want the adoption, repository-initialisation and dependency roles to choose their stage actions from structured calls returned by the model service, so that markup written into prose does not leak into setup and dependency decisions.
- As an operator whose model service cannot return structured action calls, I want the same three roles to complete through the existing text-answer path so the stage outcome does not depend on that capability.
- As an operator whose model service can return structured action calls but answers without one, I want the role to act on nothing, report the answer as unusable and ask again under the existing continuation rules, so a free-text guess never decides a stage action.
- As a maintainer, I want each of these roles covered by its own checks and visible to the real-model run and the end-to-end verification, so that a regression to markup or fixed text is caught.

## Acceptance Criteria

- **AC-1**: For each of the three roles, the set of actions offered to the model is non-empty and consists exactly of the actions valid at that role's stage; no action of another stage appears in it.
- **AC-2**: For each of the three roles, an action returned outside its stage set is not executed and is reported through the role's existing failure path.
- **AC-3**: For each of the three roles, when the model service supports structured action calls and returns one, exactly that action and its arguments are executed and nothing is inferred from the free text of the answer.
- **AC-4**: For each of the three roles, an unknown, malformed or invalid structured call is not executed and produces a recoverable failure.
- **AC-5**: For each of the three roles, when the model service cannot return a structured action call, the stage outcome is reached through the existing text-answer path.
- **AC-6**: For each of the three roles and equivalent inputs, a model service without the capability, using the text-answer path, reaches the same decision and executes the same stage action as the structured-call path.
- **AC-7**: The coding agent, the controller and the chat agent behave as before, shown by their existing behaviour checks continuing to pass unchanged.
- **AC-8**: Review of the change confirms that no new hard limit or retry counter interrupts these three roles and that the existing handling of repeated unusable answers is untouched.
- **AC-9**: For each of the three roles, when structured action calls are available and the answer expresses its action only as markup in prose or as a fixed structured passage in free text, no action is executed, the answer is reported as unusable and the role is asked again under the existing continuation rules.
- **AC-10**: For each of the three roles, when structured action calls are available, action selection always goes through that capability and never through inference from free text; a service that can return them but answers without one produces no action, is reported as unusable and is asked again under the existing continuation rules, never resolved through the text-answer path.
- **AC-11**: For each of the three roles, coverage exists for the offered actions, the stage boundary, execution of a valid returned call, the text-answer path of a service without the capability and rejection of an unusable answer.
- **AC-12**: The behaviour of these three roles is observable to the real-model run and the end-to-end verification, which fail when any converted role falls back to markup or fixed structured text while the native capability is available.

## Work Packages

### 1. Stage-bounded action offers for the three roles
- The adoption role offers only the actions valid at its own stage to the model and offers no action owned by another stage.
- The repository-initialisation role offers only the actions valid at its own stage to the model and offers no action owned by another stage.
- The dependency role offers only the actions valid at its own stage to the model and offers no action owned by another stage.
- For each of the three roles, the set of actions offered to the model is non-empty and consists exactly of the actions valid at that role's stage; no action of another stage appears in it.
- For each of the three roles, an action returned outside its stage set is not executed and is reported through the role's existing failure path.

### 2. Structured call execution and validation
- When the model service supports returning structured action calls, each of the three roles takes the action from the structured call it returns and executes that call, instead of inferring an action from the free-text part of the answer.
- A structured call returned for any of the three roles is checked against the offered action and its required arguments before execution; an unknown, malformed or invalid call is executed in no part and is reported as a recoverable failure.
- For each of the three roles, when the model service supports structured action calls and returns one, exactly that action and its arguments are executed and nothing is inferred from the free text of the answer.
- For each of the three roles, an unknown, malformed or invalid structured call is not executed and produces a recoverable failure.

### 3. Text-answer path limited to a service without the capability, and preserved existing roles
- When the model service cannot return structured action calls, each of the three roles still reaches its stage outcome through the existing text-answer path.
- For equivalent inputs, the structured-call path and the text-answer path used for a service without the capability reach the same decision and execute the same stage action for each of the three roles.
- The existing native action-calling behaviour of the coding agent, the controller and the chat agent is unchanged.
- No hard limit or retry counter is introduced that interrupts the development loop, and the existing handling of repeated unusable model answers stays in force.
- For each of the three roles, when the model service cannot return a structured action call, the stage outcome is reached through the existing text-answer path.
- For each of the three roles and equivalent inputs, a model service without the capability, using the text-answer path, reaches the same decision and executes the same stage action as the structured-call path.
- The coding agent, the controller and the chat agent behave as before, shown by their existing behaviour checks continuing to pass unchanged.
- Review of the change confirms that no new hard limit or retry counter interrupts these three roles and that the existing handling of repeated unusable answers is untouched.

### 4. Rejection of unusable native answers and role-level coverage
- When the model service can return structured action calls, each of the three roles treats an action expressed as markup written into prose or as a fixed structured passage inside the free-text answer as an unusable answer, executes no action from it, and is asked again under the existing continuation rules.
- When the model service can return structured action calls, each of the three roles always selects its action through that capability and never substitutes an action inferred from free text; an answer from such a service that carries no structured call produces no action, is reported as unusable and is asked again under the existing continuation rules.
- Each of the three roles is covered by checks for the actions it offers, the boundary of its stage, execution of a valid returned call, the text-answer path of a service without the capability and rejection of an unusable answer, and its behaviour stays observable to the real-model run and the end-to-end verification.
- For each of the three roles, when structured action calls are available and the answer expresses its action only as markup in prose or as a fixed structured passage in free text, no action is executed, the answer is reported as unusable and the role is asked again under the existing continuation rules.
- For each of the three roles, when structured action calls are available, action selection always goes through that capability and never through inference from free text; a service that can return them but answers without one produces no action, is reported as unusable and is asked again under the existing continuation rules, never resolved through the text-answer path.
- For each of the three roles, coverage exists for the offered actions, the stage boundary, execution of a valid returned call, the text-answer path of a service without the capability and rejection of an unusable answer.
- The behaviour of these three roles is observable to the real-model run and the end-to-end verification, which fail when any converted role falls back to markup or fixed structured text while the native capability is available.

## End-to-end Scope

—

## Scope Boundaries

- The adoption role offers its adoption-stage actions through the model service's native capability for returning structured action calls and executes the structured calls it returns.
- The repository-initialisation role offers its repository-initialisation-stage actions through that capability and executes the structured calls it returns.
- The dependency role offers its dependency-stage actions through that capability and executes the structured calls it returns.
- Each of the three roles offers only the actions valid at its own stage and refuses a returned action that lies outside it.
- A returned structured call is checked against the offered action and its required arguments before anything is executed.
- The existing text-answer path is kept solely for a model service that cannot return structured action calls.
- A native-capable model service answering without a structured call yields no action, an unusable answer and a re-ask under the existing continuation rules.
- The existing native action-calling behaviour of the coding agent, the controller and the chat agent stays in force.
- Each of the three roles gains role-level coverage for the actions it offers, its stage boundary, execution of a valid call, the text-answer path for a service without the capability, and rejection of unusable answers.
- Converting the release auditor, task reviewer, release train, prerelease, watchdog judge, selection agent, quality check, completeness decision, product agent, planner, requirements writer or the planner gates.
- Changing which actions belong to the adoption, repository-initialisation or dependency stage, or changing who owns those stages.
- Changing the existing native action-calling behaviour of the coding agent, the controller or the chat agent.
- Introducing a hard limit, retry cap or counter that stops the development loop when a model answer is unusable or empty.
- Adding a new declared end-to-end scenario or running the whole declared end-to-end set as part of this change; the real-model run and the end-to-end regression proof over every converted role belong to a later verification step.
- Prescribing how the native capability is obtained from the model service, how the roles are organised internally, or which parts of the product are changed to achieve the behaviour.

## Risks

- A real model may still express its action as markup in prose or as a fixed structured passage even when structured action calls are offered; the role-level rejection plus the real-model run must surface that as a failure rather than accept it.
- An offered action set may be incomplete or may leak an action of another stage, which would let a role act outside its stage; the stage-boundary checks must fail in both directions.
- The structured-call path and the text-answer path may drift apart so that equivalent inputs produce different decisions; the equivalence check must fail on that divergence.
- A native-capable model service that keeps answering without a structured call is re-asked under the existing continuation rules and, because no new hard limit or retry counter may be introduced, can continue producing unusable answers; only the engine's existing handling of repeated unusable answers remains as the safeguard.
- The three roles may share machinery with the coding agent, the controller or the chat agent, so an unintended change there could regress already-delivered behaviour.
- The real-model run and the end-to-end regression proof that close the owner's requirement are established by a later verification step; if that step does not exercise these three roles, the required proof stays incomplete.
- Real-model evidence is costly and not fully controllable; the end-to-end regression scenario must stay deterministic and state-isolated while still proving that these roles do not fall back when the native capability is available.

## Open Questions

- None.

## Assumptions

- The shared foundation through which model-using roles offer actions to the model and receive structured calls already exists in the product, and the roles that turn an owner request into work already use it; this change reuses it.
- The stage-valid action sets of the adoption, repository-initialisation and dependency stages already exist; this change does not invent new actions.
- The existing text-answer path for these three roles exists and is kept for exactly one case: a model service that cannot return structured action calls.
- Whether the configured model service can return structured action calls is already established by the engine; this change does not alter how that is determined.
- The continuation rules under which a role asks again after an unusable answer already exist in the engine; this change reuses them and adds no new ceiling.
- Role-level checks may run against a controlled model service, because the model service is an external callable service; the real-model run uses the configured real model service.
- The real-model run and the end-to-end regression scenario that observes every converted role are established by a later verification step, not by this change.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification for moving the adoption, repository-initialisation and dependency roles onto the model service's native structured action calls.
- 1.1.0 — Work split into four cohesive packages of at most four acceptance criteria each; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — Every work package given a title.
- 1.3.0 — Removed repository-scoping and task-assignment wording from constraints, risks and assumptions; the constraint now states the behavioural scope only.
- 1.4.0 — Removed the contradiction about a native-capable service answering without a structured call: the text-answer path now serves only a model service that cannot return structured action calls, while a service that can return them but answers without one produces no action, is reported unusable and is asked again under the existing continuation rules, with no hard limit or retry counter introduced; scope, requirements, acceptance, constraints, goals, user stories, assumptions and risks aligned to that single rule.


## Summary

model call failed: model request failed after 1 attempt(s): HTTP 402

## Files Changed

This task's own work only; work another task recorded is not part of it.

No change of this task's own work: this task has no change of its own.

## Commands

- none

## Final Test Output

```
not run
```

## Actions

- none
