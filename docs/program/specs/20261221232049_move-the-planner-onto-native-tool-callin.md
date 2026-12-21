# Task Spec: Move the planner onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the planner onto native tool calling |
| Project | — |
| Task | `20261221232049_move-the-planner-onto-native-tool-callin` |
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

The planner is one of the remaining model-using roles that still receives plain-text answers and has to recover the model's intended decision out of prose and markup. On a model service that can accept structured action declarations this makes planning fragile and can loop on re-asks. The planner must declare its stage-allowed actions through that capability and act on the structured calls it receives, including asking the owner a clarifying question, while reaching the same outcome through the existing text path when the service offers no such capability.

**Outcome:** When the configured model service supports native tool calling, the planner declares its stage-allowed actions to the model and executes the structured calls it returns — producing the ordered backlog of task specifications and asking the owner a clarifying question through the shared owner-question mechanism — without reading markup or guessed structure out of the model's text. When the service has no tool support, the planner completes the same planning outcomes through the existing text path. No hard limit or retry counter interrupts the development loop, and the native behaviour already in force for other roles is unchanged.

## Product Intent

Every model-using role reaches the model through the native tool-calling capability so no role depends on the model guessing a structure in free text. The planner, as the role that turns a sized request into an ordered backlog, must declare the actions allowed at its stage and execute the structured choices the model returns, including pausing the plan with an owner question and continuing from the recorded answer.

## User Experience

The owner sees a plan built from structured decisions the planner's model returned: ordered task specifications for the release, or clarifying questions with options and free text that pause planning until the owner answers and then continue from that recorded answer. On a model service without tool support the planning experience is unchanged. No planning run is cut short by a new retry counter or hard limit.

## Roadmap

—

## Goals

- The planner declares its stage-allowed actions through the model service's native tool-calling capability.
- The planner executes the structured calls it returns for building the backlog and for asking the owner a question.
- A planner question raised as a structured call pauses planning and continues from the owner's recorded answer.
- Model services without tool support still reach the same planning outcomes through the existing text path.
- No hard limit or retry counter interrupts the development loop, and roles already native are untouched.

## Non-Goals

- Moving the product agent, the requirements writer, the release requirements gate, the planner correction decision gate, the audit verdict gate or any other model-using role onto native tool calling.
- Changing the shared owner-question mechanism itself or how the interactive terminal presents questions.
- Introducing a hard limit or retry counter that interrupts the development loop.
- Changing the existing native behaviour of the roles that already declare their actions natively.
- Changing the release process, the roadmap or the next-release selection.
- Adding or changing any check that reads documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Native tool calling must cover every remaining model-using role by analogy with the coding agent: the planner, the requirements writer, the product agent and the planner gates declare the actions allowed at their stage through the native tool API and execute structured calls, with a text fallback kept; each role needs checks of its own; no hard limit or retry counter that interrupts the development loop may be introduced; the existing native paths of the coding agent, controller and chat agent stay in force. | D-104, owner message requirement 2 |
| — | Every model-using agent gets native tool calling by analogy with the coding agent, so no agent depends on the model guessing structure in free text; no hard limit or counter of repeated attempts that interrupts the development loop may be introduced. | D-100 and D-102, owner message «Новая задача: поддержка native tools для всех агентов по аналогии с кодером» |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085, D-087 and D-094, owner message |
| — | The planning gate and the release audit must verify that every ambiguity in the owner's request was resolved by a question to the owner and the recorded owner answer rather than by a planner assumption; a planner question must pause the plan and continue it from the recorded answer instead of ending in an error. | D-079, owner message item 5c |
| — | The gates in scope are the release requirements gate, the planner correction decision and the gate that judges a returned audit or review verdict against the recorded evidence; question handling remains the shared owner-question mechanism. | Owner answer to question q-f043c429db91, recorded in the plan notes |
| — | Automated checks that read documentation text are forbidden; documentation correctness is established by review of the text. | D-123, owner message |

## Functional Requirements

- **FR-1**: When the configured model service supports native tool calling, the planner declares to the model, through that capability, every action the planner may take at its stage and no action belonging to another stage.
- **FR-2**: The actions the planner declares include producing the ordered backlog of task specifications for the release and asking the owner a clarifying question about an unresolved ambiguity.
- **FR-3**: When the model returns structured calls, the planner executes them as its stage actions instead of interpreting markup or guessed structure found in the model's text.
- **FR-4**: A returned call naming an action that is not allowed at the planner's stage is not executed as a planner action.
- **FR-5**: For the same request and the same model decisions, a planner run receiving structured calls produces the same observable planning outcome as the text path produces: the ordered backlog of task specifications, or an owner question.
- **FR-6**: The planner records the structured decisions it executed as the decision actually taken, so the recorded plan reflects what the model chose rather than a later reinterpretation of its text.
- **FR-7**: A clarifying question the planner raises as a structured call goes through the shared owner-question mechanism: the question is recorded for the owner, planning pauses, and once the owner's answer is recorded the plan continues from that answer instead of ending in a planning error.
- **FR-8**: A planner question raised through this mechanism carries the shared question capability: several questions at once, choosing among the offered options, a free-text answer, and multi-select where a question allows more than one answer.
- **FR-9**: When the model service does not support native tool calling, the planner still reaches the same planning outcomes — the ordered backlog and the owner question — through the existing text path, and the rest of the process observes no behavioural change.
- **FR-10**: The planner does not abandon a supported native tool-calling capability in favour of the text path; the text path is used only where that capability is unavailable.
- **FR-11**: No hard limit or retry counter that interrupts the development loop is introduced for the planner, and planning does not end on a newly introduced counter when the model keeps answering without a usable result.
- **FR-12**: The roles that already declare their actions natively keep their existing behaviour, and nothing they already do is weakened or removed.
- **FR-13**: The planner's own checks cover the native declaration, execution of structured calls, the owner-question path and the text fallback, and fail when the planner regresses to reading markup or guessed structure out of the model's text while native tool calling is available.

## User Stories

- As the owner I want the planner to declare its stage actions to the model through native tool calling so that the plan I receive comes from structured model decisions rather than from markup the planner has to guess at.
- As the owner I want a planner clarifying question to arrive as a recorded question with options and free text, pause the plan and continue once I answer, so that an ambiguity in my request is settled by me rather than by a planner assumption.
- As the owner I want a model service without tool support to keep working through the text path, so that the planner is never blocked by the model I configured and no retry counter cuts my planning short.

## Acceptance Criteria

- **AC-1**: Against a model service that supports native tool calling, the planner declares its stage-allowed actions through that capability, declares no action belonging to another stage, and includes producing the ordered backlog and asking the owner a clarifying question among the declared actions.
- **AC-2**: A structured call returned by the model for producing the plan or for asking the owner a question is executed as the corresponding planner action without reading markup or guessed structure from the model's text, and a returned call naming an action not allowed at the planner's stage is not executed as a planner action.
- **AC-3**: A planner run given a structured call yields the same observable planning outcome as the text path yields for the same request, and the recorded plan cites the decision the model actually took.
- **AC-4**: A planner clarifying question raised through native tool calling is recorded for the owner, pauses planning, and after the owner's recorded answer the plan continues from that answer instead of ending as a planning error; the question supports several questions at once, choice among offered options, free text and multi-select.
- **AC-5**: With a model service that does not support native tool calling, the planner reaches the same planning outcomes — the ordered backlog and the owner question — through the existing text path, and the rest of the process behaves as before.
- **AC-6**: No hard limit or retry counter interrupts the planner when the model keeps answering without a usable result, and planning does not terminate on a newly introduced counter for that situation.
- **AC-7**: The roles that already declare their actions natively keep their existing behaviour and nothing they already do is weakened, while the planner's own checks fail when the planner regresses to reading markup or guessed structure out of the model's text while native tool calling is available.

## Work Packages

### 1. Planner declares its stage actions natively
- When the configured model service supports native tool calling, the planner declares to the model, through that capability, every action the planner may take at its stage and no action belonging to another stage.
- The actions the planner declares include producing the ordered backlog of task specifications for the release and asking the owner a clarifying question about an unresolved ambiguity.
- Against a model service that supports native tool calling, the planner declares its stage-allowed actions through that capability, declares no action belonging to another stage, and includes producing the ordered backlog and asking the owner a clarifying question among the declared actions.

### 2. Planner executes the structured calls it receives
- When the model returns structured calls, the planner executes them as its stage actions instead of interpreting markup or guessed structure found in the model's text.
- A returned call naming an action that is not allowed at the planner's stage is not executed as a planner action.
- For the same request and the same model decisions, a planner run receiving structured calls produces the same observable planning outcome as the text path produces: the ordered backlog of task specifications, or an owner question.
- The planner records the structured decisions it executed as the decision actually taken, so the recorded plan reflects what the model chose rather than a later reinterpretation of its text.
- A structured call returned by the model for producing the plan or for asking the owner a question is executed as the corresponding planner action without reading markup or guessed structure from the model's text, and a returned call naming an action not allowed at the planner's stage is not executed as a planner action.
- A planner run given a structured call yields the same observable planning outcome as the text path yields for the same request, and the recorded plan cites the decision the model actually took.

### 3. Planner question reaches the owner and resumes the plan
- A clarifying question the planner raises as a structured call goes through the shared owner-question mechanism: the question is recorded for the owner, planning pauses, and once the owner's answer is recorded the plan continues from that answer instead of ending in a planning error.
- A planner question raised through this mechanism carries the shared question capability: several questions at once, choosing among the offered options, a free-text answer, and multi-select where a question allows more than one answer.
- A planner clarifying question raised through native tool calling is recorded for the owner, pauses planning, and after the owner's recorded answer the plan continues from that answer instead of ending as a planning error; the question supports several questions at once, choice among offered options, free text and multi-select.

### 4. Services without tool support keep the text path
- When the model service does not support native tool calling, the planner still reaches the same planning outcomes — the ordered backlog and the owner question — through the existing text path, and the rest of the process observes no behavioural change.
- The planner does not abandon a supported native tool-calling capability in favour of the text path; the text path is used only where that capability is unavailable.
- With a model service that does not support native tool calling, the planner reaches the same planning outcomes — the ordered backlog and the owner question — through the existing text path, and the rest of the process behaves as before.

### 5. No new counter and no regression for roles already native
- No hard limit or retry counter that interrupts the development loop is introduced for the planner, and planning does not end on a newly introduced counter when the model keeps answering without a usable result.
- The roles that already declare their actions natively keep their existing behaviour, and nothing they already do is weakened or removed.
- The planner's own checks cover the native declaration, execution of structured calls, the owner-question path and the text fallback, and fail when the planner regresses to reading markup or guessed structure out of the model's text while native tool calling is available.
- No hard limit or retry counter interrupts the planner when the model keeps answering without a usable result, and planning does not terminate on a newly introduced counter for that situation.
- The roles that already declare their actions natively keep their existing behaviour and nothing they already do is weakened, while the planner's own checks fail when the planner regresses to reading markup or guessed structure out of the model's text while native tool calling is available.

## End-to-end Scope

—

## Scope Boundaries

- The planner's declaration of its stage-allowed actions through the model service's native tool-calling capability.
- Execution of the structured calls the model returns for the planner's stage actions.
- The planner's clarifying question raised as a structured call and routed through the shared owner-question mechanism.
- The text path kept for model services without tool support.
- Covering the planner's native path, owner-question path and fallback path with the planner's own checks.
- Preservation of the existing native behaviour of the roles that already declare their actions natively.
- Moving the product agent, the requirements writer, the release requirements gate, the planner correction decision gate, the audit verdict gate or any other model-using role onto native tool calling.
- Changing the shared owner-question mechanism itself or how the interactive terminal presents questions.
- Introducing a hard limit or retry counter that interrupts the development loop.
- Changing the existing native behaviour of the roles that already declare their actions natively.
- Changing the release process, the roadmap or the next-release selection.
- Adding or changing any check that reads documentation text.

## Risks

- The declared end-to-end runs use a model service without tool support, so the native planner path is proven only by the planner's own checks in this task; a regression on a real tool-capable service could be caught late by the later item that adds the cross-role real-run proof.
- Deciding exactly which actions count as allowed at the planning stage could mismatch an existing planning step and cause a valid model call to be rejected; the declared set must mirror the planner's existing actions.
- The planner already pauses on questions pending the owner's answer; connecting the structured question call to that flow without regressing the continuation from the recorded answer is the main functional risk.
- Many existing checks supply the planner's model answer as plain text; forcing the native path unconditionally would break them, so the choice of path must follow the capability the service reports.
- Re-asking when the model returns no usable structured result without a counter is required, and an uncooperative model could repeat indefinitely; the owner's decision excludes a counter for that case, so only a genuine absence of an answer would end a run.

## Open Questions

- None.

## Assumptions

- The model service's native tool-calling capability and the shared owner-question mechanism already exist in the engine and are reused as they are.
- The planner's stage-allowed actions are the actions it already performs today — producing the ordered backlog of task specifications and asking the owner a clarifying question through the shared mechanism — and this task invents no new planning action.
- The planner uses the native path whenever the configured model service reports tool support and the text path otherwise, matching the behaviour of the roles that already declare actions natively.
- Runs and checks that drive the planner with plain-text model answers keep working through the fallback path.
- The declared end-to-end runs drive the planner on a model service that reports no tool support, so this task's native path is proven by the planner's own checks; the cross-role real-run proof is a separately planned later item.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/prompts.md
- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification of the planner native tool-calling task.
- 1.1.0 — grouped requirements and acceptance into work packages and removed implementation detail from the behavioural sections.
- 1.2.0 — work packages given explicit titles and wording reduced to observable behaviour.
