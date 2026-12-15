# Task Spec: Move the chat agent onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the chat agent onto native tool calling |
| Project | — |
| Task | `20261215193637_move-the-chat-agent-onto-native-tool-cal` |
| Plan | `20261215193224_native-tool-calling-for-the-controlling-` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-15T19:36:37+00:00 |
| Source | Plan `20261215193224_native-tool-calling-for-the-controlling-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The project chat agent still obtains its answer as free text with no actions declared to the model, so the model emits tool-call markup as text and the agent depends on guessing a response shape, re-asking or misreading the answer, while the coding agent already declares its tools natively.

**Outcome:** The project chat agent declares the actions it may take through the shared native tool-calling foundation, executes the structured tool calls the model returns, keeps answering the owner in ordinary prose and acting on the roadmap, the release, tasks and requirements, keeps the existing text answer path for model services without tool support, and introduces no counter or hard limit that interrupts its work; unit tests cover its declarations, execution of returned calls, answers and actions taken through calls, and the fallback.

## Product Intent

Forgel treats native tool calling as the standard way every agent talks to the model, as the coding agent already does, so no agent depends on the model guessing a shape in free text and no agent spends turns on markup answers.

## User Experience

The owner keeps writing to Forgel and Forgel Code as before. The difference is visible in the work: the chat agent answers about the running work and acts on the roadmap, the release, the tasks and the requirements through structured tool calls instead of the model being asked again to fix its formatting, so a release moves forward instead of stalling on re-asks; an ordinary reply still reads as an ordinary message in the owner's language.

## Roadmap

—

## Goals

- The chat agent no longer depends on the model guessing an agreed answer shape in free text when the model service can call actions.
- The chat agent carries out the structured action calls the model returns, in order, with results fed back.
- The chat agent's answers about the running work and its actions on the roadmap, the release, tasks and requirements keep working through announced actions.
- Ordinary owner-facing replies remain ordinary readable messages.
- A model service without action support keeps the chat agent working through the text path.
- No new hard limit or retry counter interrupts the development loop.
- Unit tests prove the announcements, the carrying out of calls, the answers, the actions and the fallback.

## Non-Goals

- Changing the coding agent's tool behaviour.
- Removing the text answer path for a model service that cannot call tools.
- Changing the pipeline stages, their owners, the release policy or the human gates.
- Moving any other role (product agent, planner, requirement writer, auditor, reviewer, the remaining engine roles) onto native tool calling.
- Adding a hard limit or counter of repeated attempts that interrupts the development loop.
- Proving in real runs that no role falls back to tool markup; that verification belongs to a later release.
- Documentation work, or any automated check that reads documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-084: Support native tools for all agents by analogy with the coder — announce actions to the model through the native action-calling capability and carry out structured calls instead of text markup. | Owner's message 2026-12-15: «Новая задача: поддержка native tools для всех агентов по аналогии с кодером» |
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner's message 2026-12-15: «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.» |
| — | D-059: The chat agent has access to the roadmap as an operative working tool. | Owner message (roadmap), recorded in the decision log |
| — | D-062: The chat agent has access to the roadmap, the current release and its current stage, the current task and its stage, and the runtime's control flow, and answers any question about them. | Owner message (real-time interaction), recorded in the decision log |
| — | D-063: The chat agent determines the action a request needs and can perform it directly or hand control to another agent. | Owner message (real-time interaction), recorded in the decision log |
| — | D-065: The chat agent needs the ability to cancel a task, change a task's requirements, replan a release with new requirements, stop the work on a release and update the roadmap. | Owner message (real-time interaction), recorded in the decision log |

## Functional Requirements

- **FR-1**: The chat agent announces to the model, through the shared native tool-calling foundation, the actions it may take in its stage: answering about the running work, recording the owner's request with all its fields, carrying out a runtime operation the owner asks for, inspecting project files, searching and fetching the web, and acting on the roadmap, the release, tasks and their requirements.
- **FR-2**: The announced action set of the chat agent contains only actions the chat agent may perform in its stage; an action owned by another stage or role is never offered to it.
- **FR-3**: When the model service in use can call tools, the chat agent asks the model to answer by calling one of its announced actions rather than by composing a free-text answer of an agreed shape.
- **FR-4**: An owner-facing reply that requires no action is still delivered as an ordinary readable message in the owner's language, not only as an action call.
- **FR-5**: The chat agent carries out the structured action calls the model returns, in the order returned, and each call's result is handed back into the conversation the way the coding agent already does.
- **FR-6**: An action the chat agent takes through a structured call produces the same outcome as the equivalent free-text answer: a recorded owner request keeps all its fields and yields the same planning outcome.
- **FR-7**: A runtime operation the owner asks for is still carried out and its outcome reported to the owner, and a change the owner asks for to the roadmap, the release, a task or its requirements still takes effect.
- **FR-8**: The chat agent still answers the owner with the same correctness about the roadmap, the current release and its stage, the current task and its stage and the runtime control flow, drawn from the same state as before.
- **FR-9**: When native tool calling is available, the chat agent never reads a free-text model answer as an agreed-shape answer and never asks the model again because its answer arrived as tool-call markup; the action is taken from the structured call.
- **FR-10**: When the model service in use cannot call tools, the chat agent keeps working through its existing text answer path and reaches the same answers and actions as through tool calls.
- **FR-11**: Runs that rely on model answers that do not call tools keep working unchanged for the chat agent through the text path.
- **FR-12**: No hard limit or counter of repeated attempts, repeated actions or repeated re-asks is introduced in the chat agent's exchange with the model; its work ends only as it did before this change, because a result was reached or an already accepted cause for stopping applies.
- **FR-13**: All existing chat-agent behaviour stays in force: recorded product decisions, the role boundary of its stage, and the rule that what the model receives carries only role, state, task, constraints and the provenance of its context, with no concrete scenario, incident, failure example, named provider, tool, credential or environment.
- **FR-14**: The coding agent's existing tool behaviour stays unchanged.

## User Stories

- As the owner I want the chat agent to act on structured action calls so that it stops asking the model again to fix its formatting.
- As the owner I want the chat agent to keep answering about the roadmap, the current release and task and the runtime control flow while I ask, so that I trust its answers during work.
- As the owner I want the chat agent to still record my request and carry out the operational actions I ask for, so that asking in chat has the same effect as before.
- As the owner I want an ordinary reply to still read as an ordinary message in my language, so that the native action path does not turn conversation into raw actions.
- As the owner I want the work to continue until a result without a new counter stopping it early.

## Acceptance Criteria

- **AC-1**: With a model service that returns a structured action call, the chat agent performs that action and no free-text model answer is read as an agreed-shape answer; judged by the repository's own checks.
- **AC-2**: The action set offered to the model for the chat agent contains only actions the chat agent may perform in its stage; judged by the repository's own checks and by review.
- **AC-3**: With a model service that can call tools, the chat agent's request to the model announces its actions and asks for an action call instead of a free-text agreed-shape answer; judged by the repository's own checks and by review.
- **AC-4**: Each structured action call returned to the chat agent is carried out in returned order and its result appears in the conversation handed back to the model, as it already does for the coding agent; judged by the repository's own checks.
- **AC-5**: An action taken through a structured call yields the same outcome as the equivalent free-text answer: a recorded owner request keeps all its fields, a requested runtime operation is carried out, and an owner-requested change to the roadmap, the release, a task or its requirements takes effect; judged by the repository's own checks.
- **AC-6**: A question the owner puts about the roadmap, the current release and its stage, the current task and its stage or the runtime control flow is answered correctly from the same state as before; judged by the repository's own checks.
- **AC-7**: An ordinary owner-facing reply arrives as an ordinary readable message in the owner's language while the native action path is in use; judged by the repository's own checks and by review.
- **AC-8**: A model answer arriving as tool-call markup in free text no longer causes the chat agent to ask the model again; the action is taken from the structured call; judged by the repository's own checks.
- **AC-9**: With a model service without tool support, the chat agent reaches the same answers and actions through the text answer path; judged by the repository's own checks.
- **AC-10**: Runs that use model answers that do not call tools still exercise the chat agent end to end and still pass; judged by the repository's own checks.
- **AC-11**: Repeated reading of the work confirms that no counter or hard limit of repeated attempts, actions or re-asks ends the chat agent's work early, and that its loop ends only on a result or an already accepted stopping cause.
- **AC-12**: The repository's unit suite passes and the tests covering the chat agent and the coding agent's tool behaviour still check what they checked before; judged by the repository's own checks.
- **AC-13**: Repeated reading confirms that what the chat agent sends to the model still carries only role, state, task, constraints and context provenance with no concrete scenario, incident, named provider, tool, credential or environment, and that no recorded product decision or stage boundary is contradicted.

## Work Packages

### 1. Chat agent announces its own actions natively
- The chat agent announces to the model, through the shared native tool-calling foundation, the actions it may take in its stage: answering about the running work, recording the owner's request with all its fields, carrying out a runtime operation the owner asks for, inspecting project files, searching and fetching the web, and acting on the roadmap, the release, tasks and their requirements.
- The announced action set of the chat agent contains only actions the chat agent may perform in its stage; an action owned by another stage or role is never offered to it.
- When the model service in use can call tools, the chat agent asks the model to answer by calling one of its announced actions rather than by composing a free-text answer of an agreed shape.
- An owner-facing reply that requires no action is still delivered as an ordinary readable message in the owner's language, not only as an action call.
- With a model service that returns a structured action call, the chat agent performs that action and no free-text model answer is read as an agreed-shape answer; judged by the repository's own checks.
- The action set offered to the model for the chat agent contains only actions the chat agent may perform in its stage; judged by the repository's own checks and by review.
- With a model service that can call tools, the chat agent's request to the model announces its actions and asks for an action call instead of a free-text agreed-shape answer; judged by the repository's own checks and by review.

### 2. Structured action calls are carried out and answers and actions keep working
- The chat agent carries out the structured action calls the model returns, in the order returned, and each call's result is handed back into the conversation the way the coding agent already does.
- An action the chat agent takes through a structured call produces the same outcome as the equivalent free-text answer: a recorded owner request keeps all its fields and yields the same planning outcome.
- A runtime operation the owner asks for is still carried out and its outcome reported to the owner, and a change the owner asks for to the roadmap, the release, a task or its requirements still takes effect.
- The chat agent still answers the owner with the same correctness about the roadmap, the current release and its stage, the current task and its stage and the runtime control flow, drawn from the same state as before.
- Each structured action call returned to the chat agent is carried out in returned order and its result appears in the conversation handed back to the model, as it already does for the coding agent; judged by the repository's own checks.
- An action taken through a structured call yields the same outcome as the equivalent free-text answer: a recorded owner request keeps all its fields, a requested runtime operation is carried out, and an owner-requested change to the roadmap, the release, a task or its requirements takes effect; judged by the repository's own checks.
- A question the owner puts about the roadmap, the current release and its stage, the current task and its stage or the runtime control flow is answered correctly from the same state as before; judged by the repository's own checks.
- An ordinary owner-facing reply arrives as an ordinary readable message in the owner's language while the native action path is in use; judged by the repository's own checks and by review.

### 3. Markup re-asks removed and the text answer path kept
- When native tool calling is available, the chat agent never reads a free-text model answer as an agreed-shape answer and never asks the model again because its answer arrived as tool-call markup; the action is taken from the structured call.
- When the model service in use cannot call tools, the chat agent keeps working through its existing text answer path and reaches the same answers and actions as through tool calls.
- Runs that rely on model answers that do not call tools keep working unchanged for the chat agent through the text path.
- A model answer arriving as tool-call markup in free text no longer causes the chat agent to ask the model again; the action is taken from the structured call; judged by the repository's own checks.
- With a model service without tool support, the chat agent reaches the same answers and actions through the text answer path; judged by the repository's own checks.
- Runs that use model answers that do not call tools still exercise the chat agent end to end and still pass; judged by the repository's own checks.

### 4. No attempt limit, existing behaviour preserved
- No hard limit or counter of repeated attempts, repeated actions or repeated re-asks is introduced in the chat agent's exchange with the model; its work ends only as it did before this change, because a result was reached or an already accepted cause for stopping applies.
- All existing chat-agent behaviour stays in force: recorded product decisions, the role boundary of its stage, and the rule that what the model receives carries only role, state, task, constraints and the provenance of its context, with no concrete scenario, incident, failure example, named provider, tool, credential or environment.
- The coding agent's existing tool behaviour stays unchanged.
- Repeated reading of the work confirms that no counter or hard limit of repeated attempts, actions or re-asks ends the chat agent's work early, and that its loop ends only on a result or an already accepted stopping cause.
- The repository's unit suite passes and the tests covering the chat agent and the coding agent's tool behaviour still check what they checked before; judged by the repository's own checks.
- Repeated reading confirms that what the chat agent sends to the model still carries only role, state, task, constraints and context provenance with no concrete scenario, incident, named provider, tool, credential or environment, and that no recorded product decision or stage boundary is contradicted.

## End-to-end Scope

—

## Scope Boundaries

- Declaring the chat agent's own actions to the model through the shared native tool-calling foundation.
- Executing the structured tool calls the model returns, in order, with each result fed back in the conversation.
- Keeping the existing text answer path for model services without tool support.
- Keeping the chat agent's answers about the roadmap, the current release and its stage, the current task and its stage and the runtime control flow correct.
- Keeping the chat agent's recorded actions in force: recording the owner's request with all its fields, carrying out a runtime operation the owner asks for, inspecting project files, searching and fetching the web, and acting on the roadmap, the release, tasks and their requirements.
- Removing the chat agent's dependence on free-text tool-call markup and the re-asks such markup caused.
- Unit tests for the chat agent's declarations, execution of returned calls, answers, actions and fallback.
- Changing the coding agent's tool behaviour.
- Removing the text answer path for a model service that cannot call tools.
- Changing the pipeline stages, their owners, the release policy or the human gates.
- Moving any other role (product agent, planner, requirement writer, auditor, reviewer, the remaining engine roles) onto native tool calling.
- Adding a hard limit or counter of repeated attempts that interrupts the development loop.
- Proving in real runs that no role falls back to tool markup; that verification belongs to a later release.
- Documentation work, or any automated check that reads documentation text.

## Risks

- The shared foundation this task builds on may be incomplete or still change, leaving the chat agent's announcements inconsistent with it.
- An action set announced too broadly could offer the chat agent an action owned by another stage; the set must be reviewed against its role boundary.
- If the native action path takes over every answer, ordinary replies to the owner — the chat agent's core output — could stop being readable prose.
- A path where the model service reports action support but the chat agent still reads text would keep the markup re-ask loop alive.
- Runs that use a model service without action support must keep working unchanged through the text path.
- The chat agent's live answers depend on receiving the roadmap, release and task state; the native path must not reduce what state it receives.
- Adding any retry cap to the shared execution loop would breach D-085 even if it looks like a safeguard.

## Open Questions

- None.

## Assumptions

- The shared native tool-calling foundation (per-role announcement of permitted actions, carrying out returned structured calls, text answer fallback) is delivered by the preceding task of the same release and is already available in the engine.
- The chat agent's existing action set and outcomes stay the same; only the way its answer is obtained and carried out changes.
- Local and test runs use model answers that do not call tools, and those answers stay on the text path.
- A reply that only produces prose for the owner keeps a plain answer path beside the announced actions.
- The chat agent's existing ability to change the roadmap, cancel a task, change a task's requirements, replan a release and stop a release is in force; this task announces and carries those actions out natively and adds no new product capability beyond that.
- The chat agent determines the required action and either performs it directly or hands control to another agent (D-063); moving it onto native action calls does not change that ownership.
- Whether the model service can call actions is taken from what that service reports, not from a per-role switch.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification for moving the chat agent onto the shared native tool-calling foundation (release 1 of the sized request).
- 1.1.0 — requirements and acceptance grouped into four cohesive work packages with titles; implementation detail removed from requirements, acceptance, constraints, goals, risks and assumptions.
