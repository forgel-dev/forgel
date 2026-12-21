# Task Spec: Move the product agent onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the product agent onto native tool calling |
| Project | — |
| Task | `20261221232049_move-the-product-agent-onto-native-tool-` |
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

The product agent still obtains its decisions from the model as free text and must recover structured action data from it, which invites tool-call markup or malformed answers instead of declared, stage-allowed actions. The engine already has one shared native tool-calling foundation and the coding agent, controller and chat agent already use it, so the product agent is the remaining request-shaping role whose decisions are still taken from plain text.

**Outcome:** The product agent declares its stage-allowed actions to a model service through the service's native tool-calling capability and carries out the structured calls the model returns, with each result fed back until the agent states its final answer. When the model service cannot call tools, the agent keeps the existing free-text path and reaches the same recorded outcome. No hard limit or retry counter interrupts the loop, the existing native behaviour of the coding agent, controller and chat agent is unchanged, and each declared action and both paths are covered by the product agent's own tests.

## Product Intent

Every model-using role of the engine should act through the native tool-calling capability of the model service it talks to, declaring at its own stage only the actions it is allowed to take, while a service without tool support still reaches the same outcome through the free-text path. The product agent maintains the single binding product description, sizes the owner's request by volume into one release or several, records later releases on the roadmap, and resolves a contradiction in the owner's decisions by asking the owner instead of choosing for them; these are exactly the actions it must declare and perform as structured calls.

## User Experience

The owner states a product request or a decision and the product agent researches it when needed, updates the product description, decides whether the request is one release or several, records the later releases on the roadmap, and asks the owner one question with options when a decision contradicts an earlier one without stating a replacement. With a model service that supports native tool calling these steps are performed as structured actions instead of being recovered from free text, so a vendor markup or a malformed free-text answer no longer derails the product layer; with a service that cannot call tools the owner sees the same product state and the same owner question.

## Roadmap

—

## Goals

- The product agent declares and performs its stage actions through the native tool-calling capability of a supporting model service instead of recovering them from free text.
- The free-text path remains available and reaches the same recorded product state and owner question for services without tool support.
- Product rules on decisions, sizing, roadmap recording and contradiction questions stay exactly as recorded on both paths.
- No hard limit or retry counter is added, and the existing native behaviour of the coding agent, controller and chat agent is unaffected.
- Each declared action and both paths are covered by the product agent's own tests.

## Non-Goals

- Moving any other model-using role onto native tool calling; the planner, requirements writer, planner gates, release auditor, reviewer, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent, quality check and completeness decision belong to other tasks or later releases
- Changing the native behaviour of the coding agent, controller or chat agent
- Adding, narrowing or rewriting any product decision
- Introducing a hard limit or retry counter that interrupts the development loop
- A real-run regression proof across all roles; it belongs to the later release dedicated to the remaining roles
- Any change to the interactive client's behaviour
- Changing the shared native tool-calling foundation's contract, its free-text fallback or its no-limit behaviour

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-104: Native tool calling must cover every remaining model-using role by analogy with the coding agent: product agent, planner, requirements writer, the planner gates that filter review findings and judge specification deviations, the question-and-answer handling they use, the release auditor, task reviewer, release train, prerelease, adoption, repository initialisation, dependency roles, watchdog judge, selection agent, quality check and completeness decision declare the actions allowed at their stage through the native tool API and execute structured calls, with JSON/text fallback kept; each role needs tests; no hard limit or retry counter that interrupts the development loop may be introduced; the existing native paths of the coding agent, controller and chat agent stay in force. | Owner's current message, requirement 2; recorded as D-104 in the decision log |
| — | D-100: Every model-using agent gets native tool calling by analogy with the coding agent: each role declares the actions it may take to the model through the provider's native tool-calling capability and executes the structured tool calls it returns; no hard limit or counter of repeated attempts may be introduced that interrupts the development loop. | Owner's earlier message; recorded as D-100 in the decision log |
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner's message; recorded as D-085 in the decision log |
| — | D-053, D-054, D-055, D-056, D-057: The product agent estimates the volume of work before planning and decides one release or several; it keeps the full repository-reading and web research reach; the split is decided by volume, not by the number of work streams; only the first release is handed to planning while the later releases are recorded on the roadmap; planning and audit account for the bounded volume of one release. | Owner message, item 1; recorded as D-053..D-057 in the decision log |
| — | D-079: Planning and release audit must verify that every ambiguity in the owner's request was resolved by a question to the owner and the recorded owner answer, not by an assumption; a question pauses the plan and the plan continues from the recorded answer instead of ending in an error. | Owner's message, item 5c; recorded as D-079 in the decision log |
| — | D-119: The product is one binding description; the product agent updates it before planning and appends decisions only from the owner's real messages, never rewriting, narrowing or removing an existing decision; an explicit owner replacement is recorded as a new decision without asking again, and a contradiction without a stated replacement is one owner question with options. | Project rule derived from the owner's decisions, recorded as D-119 in the decision log |

## Functional Requirements

- **FR-1**: With a model service that supports native tool calling, the product agent offers its actions to the model through the service's native tool-calling capability instead of asking for a free-text answer of a fixed shape, and the offered set is exactly the actions the product agent may take at its stage: inspecting the attached repositories and researching the web as it already does, updating the product description, sizing the owner's request by volume into one release or several with the later releases recorded on the roadmap, and asking the owner one question with options when a decision contradicts an earlier one without a stated replacement. No action belonging to another role's stage is offered.
- **FR-2**: Structured calls returned by the model are carried out in order with the arguments the model supplied, and each result is fed back in the next turn until the product agent states its final answer; a call naming an action that was not offered, or carrying arguments that cannot be interpreted, is not carried out and its failure is reported back to the model together with the offered action names so the model can correct itself.
- **FR-3**: A product description update, a volume sizing decision and an owner contradiction question carried out as structured calls record the same product state as the free-text path does today under the same rules: the product description keeps its goal, its stacks and what each repository does; decisions are only appended from the owner's real messages and are never rewritten, narrowed or removed; an explicit owner replacement is recorded as a new decision without asking again; a contradiction with no stated replacement records exactly one owner question with options; and a sizing decision records whether the request is one release or several together with the later releases placed on the roadmap.
- **FR-4**: With a model service that does not support native tool calling the product agent keeps the free-text path and reaches the same recorded outcomes, and the same declaration accepts the structured action objects present in the free-text answer; the free-text path never attempts a tool call.
- **FR-5**: The product agent holds no hard limit and no retry counter that interrupts the development loop: it does not cap, count or stop turns, calls or repeated actions of its own, and a sequence of repeated calls continues until the model states its final answer or an existing runtime condition applies.
- **FR-6**: The existing native behaviour of the coding agent, the controller and the chat agent is unchanged by this work.
- **FR-7**: Every action the product agent declares and both paths, native and free-text, are covered by the product agent's own tests: the offered declaration, carrying out a structured call for each action, the failure report for an unoffered or unusable call, the free-text outcome, and the absence of any new interruption on repeated calls.

## User Stories

- As the owner, I want the product agent to declare its stage actions to the model natively so that it performs product-description updates, volume sizing and contradiction questions as structured actions instead of recovering them from free text.
- As the owner, I want the free-text path kept for a model service that cannot call tools so that the product layer still records the same product description, sizing and owner question.
- As the owner, I want no hard limit or retry counter on the product agent so that a long or repeated reasoning sequence is never cut short by the runtime.
- As a developer, I want each product agent action and both paths covered by the agent's own tests so that a regression is caught immediately.

## Acceptance Criteria

- **AC-1**: With a model service that supports native tool calling, the offered action set equals the product agent's stage actions and contains no action of another stage, and the instruction sent asks for tool calls rather than a fixed answer shape; a call naming an unoffered action, or carrying arguments that cannot be interpreted, is not carried out and the model receives a failure naming the offered actions; a test covering each behaviour exists and fails when the behaviour regresses.
- **AC-2**: A structured call for updating the product description, for sizing as one release, for sizing as several releases and for asking an owner contradiction question each produces the same recorded product state and owner question as the free-text path produces today; appended decisions are neither rewritten nor narrowed, an explicit owner replacement is recorded without a question, and one contradiction with no stated replacement yields exactly one question with options; the cases are driven with a model service that reports native tool support and the recorded outcome is asserted.
- **AC-3**: With a model service that reports no tool support the product agent takes the free-text path, never attempts a tool call, reaches the same recorded product state and owner question through structured action objects in the free-text answer, and reports a failure naming the offered actions for an action object it did not declare.
- **AC-4**: Repeated calls of the same action are neither capped, counted nor stopped by the product agent and the sequence continues until the model answers; the existing behaviour of the coding agent, the controller and the chat agent is unchanged and their existing tests pass unchanged; no recorded product decision is added, narrowed or rewritten by this work.
- **AC-5**: A reviewer confirms that the product agent's own tests exercise every declared action and both paths, and that no role other than the product agent was moved onto native tool calling in this change.

## Work Packages

### 1. Native declaration and safe handling of calls
- With a model service that supports native tool calling, the product agent offers its actions to the model through the service's native tool-calling capability instead of asking for a free-text answer of a fixed shape, and the offered set is exactly the actions the product agent may take at its stage: inspecting the attached repositories and researching the web as it already does, updating the product description, sizing the owner's request by volume into one release or several with the later releases recorded on the roadmap, and asking the owner one question with options when a decision contradicts an earlier one without a stated replacement. No action belonging to another role's stage is offered.
- Structured calls returned by the model are carried out in order with the arguments the model supplied, and each result is fed back in the next turn until the product agent states its final answer; a call naming an action that was not offered, or carrying arguments that cannot be interpreted, is not carried out and its failure is reported back to the model together with the offered action names so the model can correct itself.
- With a model service that supports native tool calling, the offered action set equals the product agent's stage actions and contains no action of another stage, and the instruction sent asks for tool calls rather than a fixed answer shape; a call naming an unoffered action, or carrying arguments that cannot be interpreted, is not carried out and the model receives a failure naming the offered actions; a test covering each behaviour exists and fails when the behaviour regresses.

### 2. Structured execution parity
- A product description update, a volume sizing decision and an owner contradiction question carried out as structured calls record the same product state as the free-text path does today under the same rules: the product description keeps its goal, its stacks and what each repository does; decisions are only appended from the owner's real messages and are never rewritten, narrowed or removed; an explicit owner replacement is recorded as a new decision without asking again; a contradiction with no stated replacement records exactly one owner question with options; and a sizing decision records whether the request is one release or several together with the later releases placed on the roadmap.
- A structured call for updating the product description, for sizing as one release, for sizing as several releases and for asking an owner contradiction question each produces the same recorded product state and owner question as the free-text path produces today; appended decisions are neither rewritten nor narrowed, an explicit owner replacement is recorded without a question, and one contradiction with no stated replacement yields exactly one question with options; the cases are driven with a model service that reports native tool support and the recorded outcome is asserted.

### 3. Free-text fallback
- With a model service that does not support native tool calling the product agent keeps the free-text path and reaches the same recorded outcomes, and the same declaration accepts the structured action objects present in the free-text answer; the free-text path never attempts a tool call.
- With a model service that reports no tool support the product agent takes the free-text path, never attempts a tool call, reaches the same recorded product state and owner question through structured action objects in the free-text answer, and reports a failure naming the offered actions for an action object it did not declare.

### 4. No new interruption and preserved surroundings
- The product agent holds no hard limit and no retry counter that interrupts the development loop: it does not cap, count or stop turns, calls or repeated actions of its own, and a sequence of repeated calls continues until the model states its final answer or an existing runtime condition applies.
- The existing native behaviour of the coding agent, the controller and the chat agent is unchanged by this work.
- Repeated calls of the same action are neither capped, counted nor stopped by the product agent and the sequence continues until the model answers; the existing behaviour of the coding agent, the controller and the chat agent is unchanged and their existing tests pass unchanged; no recorded product decision is added, narrowed or rewritten by this work.

### 5. Coverage by the product agent's own tests
- Every action the product agent declares and both paths, native and free-text, are covered by the product agent's own tests: the offered declaration, carrying out a structured call for each action, the failure report for an unoffered or unusable call, the free-text outcome, and the absence of any new interruption on repeated calls.
- A reviewer confirms that the product agent's own tests exercise every declared action and both paths, and that no role other than the product agent was moved onto native tool calling in this change.

## End-to-end Scope

—

## Scope Boundaries

- Moving the product agent's stage decisions onto the engine's shared native tool-calling foundation
- Declaring the product agent's stage-allowed actions through the native tool-calling capability of a supporting model service
- Carrying out structured calls returned by the model in order, with results fed back until the final answer
- Reporting an undeclared or unusable action call back to the model without carrying it out
- Keeping the existing free-text path, with the same declaration, for model services without tool support
- Preserving the recorded product-description and sizing outcomes and the owner contradiction-question rules on both paths
- The product agent's own tests for each declared action and for both paths
- Moving any other model-using role onto native tool calling; the planner, requirements writer, planner gates, release auditor, reviewer, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent, quality check and completeness decision belong to other tasks or later releases
- Changing the native behaviour of the coding agent, controller or chat agent
- Adding, narrowing or rewriting any product decision
- Introducing a hard limit or retry counter that interrupts the development loop
- A real-run regression proof across all roles; it belongs to the later release dedicated to the remaining roles
- Any change to the interactive client's behaviour
- Changing the shared native tool-calling foundation's contract, its free-text fallback or its no-limit behaviour

## Risks

- Parity gaps between the two paths: a reply that carries both text and structured calls, or an argument shape the free-text path accepted but the structured path rejects, could record a different product state than today and needs explicit coverage.
- With no cap or counter allowed, a model that keeps calling the same action runs until it answers or an existing runtime condition applies; the product agent must not introduce a hidden stop of its own.
- Declaring too many actions to the product agent would let it act outside its stage, so the offered set must be exactly its stage actions and this must be asserted by a test.
- Deciding a message's kind stays on the free-text path for now; if it is later considered part of the product agent's declaration, a follow-up change is needed rather than a silent mixture of paths.
- The later release owns the real-run proof across all roles; until it lands, the regression guarantee for the product agent rests on its own tests and on review.

## Open Questions

- None.

## Assumptions

- The engine's shared native tool-calling foundation delivered earlier in this release already offers declared actions natively, carries out returned calls in order and falls back to the free-text path when the service has no tool support.
- The current recorded behaviour of the free-text path is the reference for parity; this work changes how product-layer decisions are obtained from the model, not what the product description, sizing result or owner question must contain.
- Deciding whether an owner message is a question, a product request or an answer to an open question is a separate, narrow classification and is not one of the product agent's declared stage actions; it may stay on the free-text path.
- The product agent's research into repositories and the web is part of its allowed actions, as recorded in D-054, and therefore belongs to the offered declaration together with the product-description update, volume sizing and the owner contradiction question.
- Model services in the product agent's tests are represented by local services that report whether they support native tool calling, so no external provider is contacted.
- The owner's recorded answer to question q-f043c429db91 settled that the release covers the roles that turn an owner request into work including the product agent, and that the shared owner-question handling is delivered by its own task; this work only ensures that the contradiction question is raised as the product agent's declared action.
- The real-run proof that no role falls back to tool markup or fixed structured text when native tools are available belongs to the later release for the remaining roles and is not proven here.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/prompts.md
- src/forgel/native_tools.py
- src/forgel/product.py
- tests/test_product.py
- tests/test_native_tools.py
- tests/test_agent_native.py

## Revision History

- 1.0.0 — initial specification for the product agent native tool-calling task
- 1.1.0 — requirements and acceptance grouped into cohesive work packages of at most four acceptance criteria; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions
- 1.2.0 — each work package carries a title
