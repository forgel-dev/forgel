# Task Spec: Move the requirements writer onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the requirements writer onto native tool calling |
| Project | — |
| Task | `20261221232049_move-the-requirements-writer-onto-native` |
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

The requirements writer still asks the model for one fixed structured answer in free text and describes the actions it may take as hand-written text examples. On model services that offer their own structured action declarations, such answers drift into action markup or unusable text, and the task specification cannot be read; unlike the coding agent, the controller and the product agent, this role does not declare the actions allowed at its stage to the model service, nor carry out the structured calls the service returns.

**Outcome:** The requirements writer declares the actions allowed at its planning stage to the model service through the service's own structured action mechanism, carries out the calls it returns in order with results fed back until the role states its final specification, keeps the free-text route as a working fallback for services without that mechanism, and introduces no hard limit or repeat counter that interrupts the development loop; every specification the role produced before is still produced with the same content and rules.

## Product Intent

Every role that turns an owner request into work reaches the model through the same structured action mechanism the coding agent, the controller and the chat agent already use, so no role depends on the model guessing a fixed answer shape in free text and no role emits action markup. The free-text route stays as a fallback for services without structured actions, and nothing in the development loop is capped by a counter.

## User Experience

While planning produces a task specification, the requirements writer inspects the repository, the recorded owner questions and answers and, where the request needs it, external sources through the actions declared to the model service, then returns the formal specification as today. On a model service without structured action support the same role still reaches the same specification through the free-text route. The owner sees the same specification documents in the project and no new interruption of the work.

## Roadmap

—

## Goals

- The requirements writer reaches the model through structured action declarations and carries out structured calls when the service supports them.
- The free-text route stays a working fallback for services without structured action support, driven by the same declaration.
- The role declares only the actions valid at its stage.
- Every specification the role produced before is still produced with the same content and rules.
- No hard limit or repeat counter interrupts the role's loop.
- The role has its own tests for the structured route, the fallback route and the stage boundary of the declared actions.

## Non-Goals

- Moving other roles onto structured action declarations (product agent, planner, planner gates, question handling, auditor, reviewer, release train, prerelease, adoption, repository-initialisation and dependency roles, watchdog judge, selection agent, quality check, completeness decision)
- Changing the already-existing structured paths of the coding agent, the controller or the chat agent
- Changing the formal content rules of a task specification or its layout
- Any hard limit, attempt counter or repeat counter that interrupts the development loop
- Removing or weakening the free-text fallback for services without structured action support
- Any automated check that reads documentation text

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-104: native tool calling must cover every remaining model-using role by analogy with the coding agent - the product agent, planner, requirements writer, the planner gates, the question-and-answer handling they use and the other listed roles declare the actions allowed at their stage through the native tool API and execute structured calls with JSON/text fallback kept; each role needs tests; no hard limit or retry counter that interrupts the development loop may be introduced; the existing native paths of the coding agent, controller and chat agent stay in force. | docs/program/decisions.md, D-104 (owner message, requirement 2) |
| — | D-102: every model-using agent uses native tool calling by analogy with the coding agent - the coder already calls tools through the native tool-calling API while the controller, chat agent, planner, auditor, reviewer and requirements writer receive plain text answers and emit markup instead of JSON; all such roles declare their tools through the provider's native tool-calling API and execute structured tool calls instead of text markup. | docs/program/decisions.md, D-102 (owner message) |
| — | D-100: every model-using agent gets native tool calling by analogy with the coding agent, and no hard limit or counter of repeated attempts may be introduced that interrupts the development loop. | docs/program/decisions.md, D-100 (owner message) |
| — | D-084 / D-086 / D-093: support native tools for all agents by analogy with the coder - declare tools to the model through the native tool-calling API and execute structured tool calls instead of text markup. | docs/program/decisions.md, D-084, D-086, D-093 (owner message) |
| — | D-085 / D-087 / D-094: no hard limits or retry counters that interrupt the development loop may be introduced. | docs/program/decisions.md, D-085, D-087, D-094 (owner message) |
| — | D-123: automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | docs/program/decisions.md, D-123 |

## Functional Requirements

- **FR-1**: When the model service supports structured action declarations, the requirements writer declares the actions allowed at its stage to that service and works through the calls the service returns, instead of asking the model to write one fixed structured answer in free text.
- **FR-2**: The declared set holds only actions valid for the requirements-writer stage - the repository and external-source research the role performs and the owner-question handling it may use - and no action belonging to another stage, such as editing files, committing work, planning a release or accepting a task.
- **FR-3**: Every declared action carries a readable description and a stated set of needed inputs, with every required input included among the declared ones.
- **FR-4**: Calls returned by the model service are carried out in the order returned, several calls may arrive together, each result is returned to the model, and the role continues until the model states its final answer; nothing in this loop is capped by a limit, an attempt counter or a repeat counter.
- **FR-5**: A returned call that names an action the role did not declare, or that carries unusable inputs, is answered with a failure result the model can act on, and the role continues instead of aborting.
- **FR-6**: When the model service cannot return structured calls, the role uses the existing free-text route with the same declaration: action requests written in the answer are carried out and their results returned to the model, and a plain answer is accepted as before.
- **FR-7**: The final specification produced through the structured route carries the same content as before: problem, outcome, product intent, user experience, scope and non-goals, requirements and acceptance criteria, constraints, end-to-end scope, assumptions, external dependencies, risks, goals, user decisions with their sources, user stories, open questions with their research justification, related documents and revision history.
- **FR-8**: The role's existing behaviour is preserved in full: research before asking, recorded owner questions and answers available and cited, a respec decision removes the rejected option without leaving an alternative open, open questions are reserved for product decisions only the owner can make, a reference product is never treated as an external dependency, acceptance criteria carry a real check, and documentation is judged by review with no automated check reading it.
- **FR-9**: The role has its own tests covering the structured route, the free-text fallback route, that a service able to return structured calls is not driven down the free-text action route for the role's own actions, and the stage boundary of the declared set.
- **FR-10**: No hard limit, attempt counter or repeat counter is introduced in the role's structured path or in the mechanism the role relies on.
- **FR-11**: The already-existing structured paths of the coding agent, the controller and the chat agent keep their current behaviour.

## User Stories

- As the owner I want the requirements writer to reach the model through the service's own structured action declarations so that task specifications stop failing on action markup or unusable text in the model's answer.
- As an operator running a model service without structured action support I want the requirements writer to keep working through the free-text route so that the same specification is still produced.
- As a reviewer I want the role to declare only the actions valid at its stage so that the model cannot be led into work belonging to another role.

## Acceptance Criteria

- **AC-1**: On a model service that supports structured action declarations, the role's requests offer exactly its declared stage actions, and the role does not demand a fixed structured answer in free text.
- **AC-2**: The declared set contains no action outside the role's stage and contains every action the role can take, including repository inspection, external-source research and owner-question handling.
- **AC-3**: A turn returning several calls carries them out in order, feeds each result back, and the role returns the model's final specification unchanged.
- **AC-4**: A call with an undeclared action or unusable inputs yields a failure result to the model, and the role continues.
- **AC-5**: On a model service without structured action support the role produces the same specification through the existing free-text route, including carrying out action requests written in the answer.
- **AC-6**: A model service able to return structured calls never receives the role's own actions through the free-text action route.
- **AC-7**: Every specification section and every rule the role applied before the change is still produced and still enforced on the structured route.
- **AC-8**: The role's own tests pass for the structured route, the fallback route, the stage boundary and the absence of an interrupting counter, and the existing checks of the product still pass.
- **AC-9**: Review of the change confirms that no counter or limit interrupts the role's loop, that the free-text fallback stays intact, and that the other roles' structured paths are unchanged.

## Work Packages

### 1. Stage actions the requirements writer declares
- When the model service supports structured action declarations, the requirements writer declares the actions allowed at its stage to that service and works through the calls the service returns, instead of asking the model to write one fixed structured answer in free text.
- The declared set holds only actions valid for the requirements-writer stage - the repository and external-source research the role performs and the owner-question handling it may use - and no action belonging to another stage, such as editing files, committing work, planning a release or accepting a task.
- Every declared action carries a readable description and a stated set of needed inputs, with every required input included among the declared ones.
- On a model service that supports structured action declarations, the role's requests offer exactly its declared stage actions, and the role does not demand a fixed structured answer in free text.
- The declared set contains no action outside the role's stage and contains every action the role can take, including repository inspection, external-source research and owner-question handling.

### 2. Carrying out structured calls without capping the loop
- Calls returned by the model service are carried out in the order returned, several calls may arrive together, each result is returned to the model, and the role continues until the model states its final answer; nothing in this loop is capped by a limit, an attempt counter or a repeat counter.
- A returned call that names an action the role did not declare, or that carries unusable inputs, is answered with a failure result the model can act on, and the role continues instead of aborting.
- No hard limit, attempt counter or repeat counter is introduced in the role's structured path or in the mechanism the role relies on.
- A turn returning several calls carries them out in order, feeds each result back, and the role returns the model's final specification unchanged.
- A call with an undeclared action or unusable inputs yields a failure result to the model, and the role continues.

### 3. The free-text route kept as the fallback
- When the model service cannot return structured calls, the role uses the existing free-text route with the same declaration: action requests written in the answer are carried out and their results returned to the model, and a plain answer is accepted as before.
- On a model service without structured action support the role produces the same specification through the existing free-text route, including carrying out action requests written in the answer.
- A model service able to return structured calls never receives the role's own actions through the free-text action route.

### 4. The specification the role produces stays the same
- The final specification produced through the structured route carries the same content as before: problem, outcome, product intent, user experience, scope and non-goals, requirements and acceptance criteria, constraints, end-to-end scope, assumptions, external dependencies, risks, goals, user decisions with their sources, user stories, open questions with their research justification, related documents and revision history.
- The role's existing behaviour is preserved in full: research before asking, recorded owner questions and answers available and cited, a respec decision removes the rejected option without leaving an alternative open, open questions are reserved for product decisions only the owner can make, a reference product is never treated as an external dependency, acceptance criteria carry a real check, and documentation is judged by review with no automated check reading it.
- Every specification section and every rule the role applied before the change is still produced and still enforced on the structured route.
- Review of the change confirms that no counter or limit interrupts the role's loop, that the free-text fallback stays intact, and that the other roles' structured paths are unchanged.

### 5. The role's own tests and the untouched roles
- The role has its own tests covering the structured route, the free-text fallback route, that a service able to return structured calls is not driven down the free-text action route for the role's own actions, and the stage boundary of the declared set.
- The already-existing structured paths of the coding agent, the controller and the chat agent keep their current behaviour.
- The role's own tests pass for the structured route, the fallback route, the stage boundary and the absence of an interrupting counter, and the existing checks of the product still pass.

## End-to-end Scope

—

## Scope Boundaries

- The requirements writer's model interaction on the shared structured action mechanism
- Declaring exactly the actions the role may take at its planning stage, from one description that serves both routes
- Carrying out structured calls returned by the model service and returning their results to it until a final specification arrives
- Keeping the existing free-text route as the fallback when the model service cannot return structured calls
- Preserving every capability and every specification rule the role already applies
- The role's own tests for the structured route, the fallback route and the stage boundaries of the declared actions
- Moving other roles onto structured action declarations (product agent, planner, planner gates, question handling, auditor, reviewer, release train, prerelease, adoption, repository-initialisation and dependency roles, watchdog judge, selection agent, quality check, completeness decision)
- Changing the already-existing structured paths of the coding agent, the controller or the chat agent
- Changing the formal content rules of a task specification or its layout
- Any hard limit, attempt counter or repeat counter that interrupts the development loop
- Removing or weakening the free-text fallback for services without structured action support
- Any automated check that reads documentation text

## Risks

- A model that answers with action markup in text even when structured actions are offered would still break the role; the declaration reduces this but cannot force a provider to behave.
- Declaring too wide a set, for example an action belonging to another stage, would let the model attempt work the role may not do; the stage boundary must be enforced in the declaration and tested.
- Because no counter may interrupt the loop, a model that keeps returning unusable calls is not stopped by the role; the owner's recorded decision excludes a counter for this case.
- A model service that is treated as able to return structured calls could stop exercising the free-text route in the declared end-to-end check, leaving the fallback unverified there.
- Existing checks that assert the old free-text demand must be re-aimed at the new behaviour rather than deleted, so coverage is not weakened.

## Open Questions

- None.

## Assumptions

- The shared structured action mechanism already exists in the product and runs a role through its declared actions when the service supports them and through the free-text route otherwise; this task brings the requirements writer onto it rather than building a new one.
- The requirements writer's stage actions are the repository research, the external-source research and the owner-question handling it already performs; the final specification is the model's plain final answer, not a declared action.
- The model service used in real runs supports structured action declarations, so the structured route is the default there, while the free-text route remains reachable and tested.
- The full self-hosting run exercises the whole work flow, including the requirements writer's step, and therefore detects a regression in the role's model interaction.
- The role's existing checks and the existing way a specification is produced stay the baseline: the change is in how the role reaches the model, not in what a specification contains.

## Related Documents

- docs/program/decisions.md
- docs/program/specs
- PLAN.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 - initial specification for moving the requirements writer onto structured action declarations.
- 1.0.1 - requirements and acceptance grouped into work packages of at most four acceptance criteria each; implementation details removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.0.2 - removed the remaining implementation wording about repositories and the shared foundation from constraints and assumptions.
