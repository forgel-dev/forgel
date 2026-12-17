# Agent Run: Move the chat agent onto native tool calling

- Task: `20261215193637_move-the-chat-agent-onto-native-tool-cal`
- Status: `done`
- Repository: `main`
- Steps: 90
- Finished: 2026-12-17T16:15:00+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The chat agent's default announced action set is exactly its existing `AGENT_ACTIONS` and `RESEARCH_ACTIONS`; the existing file-change proposal capability is announced only when the session allows proposals.
- Structured clarification batches remain on the text answer path; the native prompt instructs the model to record reversible ambiguity as plan assumptions rather than introducing an unnamed action.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 90
- Estimated input tokens (all calls): 13032345
- Provider input/output tokens: 16675905 / 106758
- Provider cache hit/miss tokens: 16491264 / 184641
- Estimated prompt at the end: 209799 tokens
- State: not needed

## Specification (`docs/program/specs/20261215193637_move-the-chat-agent-onto-native-tool-cal.md`)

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


## Summary

Moved the chat agent (ProjectAgent) onto the shared native tool-calling foundation.

- Added a single chat action declaration (`chat_declaration`) covering exactly the chat agent's existing actions (`AGENT_ACTIONS` and `RESEARCH_ACTIONS`), with native descriptions/schemas; the existing file-change proposal action is declared only when the session allows proposals.
- Added a native system prompt and native request ending that declare the actions to a tool-capable model and ask it to act through tool calls, while preserving the chat agent's role boundary, context provenance, runtime process/live work state and product-request rules.
- Added a native exchange loop that calls `complete_with_tools`, executes research calls in returned order and feeds their observations back as tool results, records terminal chat actions in order, rejects undeclared/malformed calls with failure results without ending the work, ignores free-text JSON/markup when native tools are available, and returns plain-text owner replies as ordinary answers.
- Kept the existing text answer path unchanged for clients without tool support and reused one answer finalizer so native and text paths record requests, history and calls the same way.
- Kept the coding agent unchanged and added no attempt/retry counter.
- Added tests in `tests/test_agent_native.py` for the offered action set, native prompt, plain replies, structured plan requests with all fields, research call ordering and feedback, multiple actions in order, malformed/undeclared calls, plan validation, markup without re-asks, text fallback equivalence, repeated calls without a cap, and native change proposals.

Tests run: `python3 -m unittest tests.test_agent_native`, plus affected existing modules (`test_agent`, `test_controller_native`, `test_native_tools`, `test_roadmap_edits`, `test_proposed_changes`, `test_work_state`, `test_console`, `test_telegram`) and `python3 -m compileall -q -x templates src tests` — all passed.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/agent.py`
- `tests/test_agent_native.py`

## Commands

- `["ls", "tests"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program/plans"]` → exit 0
- `["python3", "-m", "py_compile", "src/forgel/agent.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent", "tests.test_native_tools", "tests.test_controller_native"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent_native"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_agent_native"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent", "tests.test_agent_native", "tests.test_controller_native", "tests.test_native_tools", "tests.test_roadmap_edits", "tests.test_proposed_changes", "tests.test_conversation"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent_native", "tests.test_agent", "tests.test_controller_native", "tests.test_native_tools"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent_native", "tests.test_agent", "tests.test_controller_native", "tests.test_native_tools", "tests.test_roadmap_edits", "tests.test_proposed_changes"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_state", "tests.test_console", "tests.test_telegram"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent_native"]` → exit 0

## Final Test Output

```
...............
----------------------------------------------------------------------
Ran 15 tests in 0.724s

OK

```

## Actions

- bash: ls src/forgel/ && echo --- && ls tests/ | head -50 — List source and test layout to locate the chat agent and tool-calling foundation.
- search_files: tool_call|tool_calls|native_tool|native tool @ src/forgel
- read_file: src/forgel/native_tools.py
- read_file: src/forgel/controller.py
- search_files: chat agent|chat_agent|def chat|class Chat @ src/forgel
- search_files: run_role|controller_declaration|ActionDeclaration @ src/forgel
- search_files: \.complete\(|complete_with_tools|supports_tools @ src/forgel/chat.py
- read_file: src/forgel/controller.py
- search_files: project agent|chat agent @ src/forgel
- search_files: def answer|def respond|def say|def handle_message|def _answer @ src/forgel
- search_files: ^def |^class |^    def  @ src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- search_files: native|ActionDeclaration|run_role|supports_tools @ src/forgel/agent.py
- bash: ls tests | grep -i -E "native|chat|agent|tool" — Find relevant test files.
- list_files
- read_file: src/forgel/controller.py
- run: ['ls', 'tests'] — List test files to locate relevant existing tests.
- search_files: native_tools|controller_declaration|run_role @ tests
- read_file: tests/test_native_tools.py
- read_file: tests/test_controller_native.py
- read_file: src/forgel/repo_tools.py
- search_files: RESEARCH_ACTIONS|AGENT_ACTIONS|parse_answer|AgentResult\( @ src/forgel
- search_files: project_agent|\.handle\(|AgentResult @ src/forgel/live.py
- read_file: src/forgel/agent.py
- search_files: ProjectAgent|\.handle\( @ src/forgel
- search_files: agent\.handle|ProjectAgent @ tests
- read_file: src/forgel/chat.py
- read_file: src/forgel/agent.py
- read_file: tests/test_agent.py
- search_files: class ScriptedModelClient|class ModelClient|supports_tools|complete_with_tools @ src/forgel/model.py
- read_file: src/forgel/model.py
- read_file: src/forgel/model.py
- read_file: src/forgel/model.py
- read_file: src/forgel/controller.py
- search_files: NATIVE_SYSTEM_PROMPT|def _native_supported|declared natively|native= @ src/forgel/controller.py
- read_file: src/forgel/controller.py
- read_file: src/forgel/controller.py
- search_files: result\.kind|result\.actions|agent\.handle|narrate\( @ src/forgel/live.py
- search_files: def _execute_action|proxy\.text @ src/forgel/chat.py
- search_files: def _answer|self\._agent|_agent\. @ src/forgel/live.py
- read_file: src/forgel/chat.py
- read_file: src/forgel/live.py
- search_files: _record_call|AgentResult|result\.kind|result\.text|narrate @ src/forgel/agent.py
- read_file: src/forgel/chat.py
- search_files: def _run_runtime_operation @ src/forgel/chat.py
- read_file: src/forgel/chat.py
- search_files: AGENT_ACTIONS|chat_action|plan @ tests/test_agent.py
- read_file: tests/test_agent.py
- read_file: tests/test_agent.py
- read_file: tests/test_agent.py
- read_file: tests/test_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/model.py
- search_files: change_proposals|CHANGE_PROPOSAL_PROMPT @ src/forgel
- search_files: change_proposals|dict\(result\.actions|result\.actions|result\.kind @ tests
- read_file: src/forgel/agent.py
- read_file: src/forgel/live.py
- search_files: file_changes|change_proposals|proposal @ tests/test_proposed_changes.py
- search_files: action == "reject"|action == "run" @ src/forgel/chat.py
- read_file: src/forgel/agent.py
- search_files: reject @ src/forgel/chat.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- search_files: accept|approve_staging|CHANGE_PROPOSAL_PROMPT @ tests/test_agent.py
- run: ['ls', 'docs/program/specs'] — List task specs to read the plan and preceding task context.
- search_files: native tool|native action|chat agent @ docs/program *.md
- read_file: docs/program/specs/20261215193637_add-a-shared-native-tool-calling-foundat.md
- run: ['ls', 'docs/program/plans'] — Find the plan document for the native tool-calling release.
- read_file: docs/program/plans/20261215193224_native-tool-calling-for-the-controlling-.md
- search_files: args\.get\(|arguments\.get\(|action_args @ src/forgel/runtime_ops.py
- search_files: def run_operation|operation ==|OPERATIONS @ src/forgel/runtime_ops.py
- search_files: RUNTIME_OPERATIONS @ src/forgel/control_flow.py
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/control_flow.py
- read_file: src/forgel/product.py
- search_files: TASK_REFERENCE_RULES @ src/forgel/prompts.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/prompts.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/conversation.py
- search_files: conversation_page|_session_history @ tests
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/outcome.py
- read_file: tests/test_conversation.py
- edit_file: src/forgel/agent.py — Import the shared native tool-calling declaration types.
- edit_file: src/forgel/agent.py — Define the chat agent's native system prompt and its single action declaration.
- search_files: def _looks_structured|def _research|def _finish @ src/forgel/agent.py
- edit_file: src/forgel/agent.py — Add helpers to detect tool support and parse a returned native call.
- edit_file: src/forgel/agent.py — Allow the session history prompt to name the native paging action.
- edit_file: src/forgel/agent.py — Keep the native paging instruction aligned with declared tools.
- search_files: def handle\(|def _save_open|def _classify @ src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- edit_file: src/forgel/agent.py — Normalize native question and file-change arguments into the shared answer shape.
- edit_file: src/forgel/agent.py — Add the native exchange loop, research step and shared answer finalizer to the chat agent.
- edit_file: src/forgel/agent.py — Wire the chat agent to the native path when the model service supports tools.
- edit_file: src/forgel/agent.py — Share the research execution helper between the text and native paths.
- search_files: if candidate.get\("questions"\):|if answer is None: @ src/forgel/agent.py
- read_file: src/forgel/agent.py
- edit_file: src/forgel/agent.py — Use the shared answer finalizer for the text path as well.
- run: ['python3', '-m', 'py_compile', 'src/forgel/agent.py'] — Check the edited module compiles.
- run: ['python3', '-m', 'unittest', 'tests.test_agent', 'tests.test_native_tools', 'tests.test_controller_native'] — Run existing agent and native tool tests to verify no regressions.
- read_file: tests/test_chat_runtime.py
- read_file: tests/test_roadmap_edits.py
- write_file: tests/test_agent_native.py — Add unit tests for the chat agent's native tool calling behaviour and fallback.
- run: ['python3', '-m', 'unittest', 'tests.test_agent_native'] — Run the new native chat agent tests.
- search_files: open_question @ src/forgel
- search_files: open_question @ tests
- edit_file: tests/test_agent_native.py — Align the request-field assertion with the request document renderer.
- edit_file: tests/test_agent_native.py — Remove a meaningless ledger assertion from the research test.
- edit_file: tests/test_agent_native.py — Keep the questions test focused on the structured batch returned.
- edit_file: tests/test_agent_native.py — Remove a redundant assignment in the chat action test.
- run: ['python3', '-m', 'unittest', 'tests.test_agent_native'] — Re-run the native chat agent tests after fixes.
- edit_file: tests/test_agent_native.py — Remove an unused import from the new tests.
- search_files: ^lint:|flake8|ruff|pyflakes|mypy @ Makefile
- read_file: Makefile
- run: ['python3', '-m', 'unittest', 'tests.test_agent', 'tests.test_agent_native', 'tests.test_controller_native', 'tests.test_native_tools', 'tests.test_roadmap_edits', 'tests.test_proposed_changes', 'tests.test_conversation'] — Run the chat-related test modules after the native path change.
- search_files: TOOL_NAMES @ src/forgel/coding_tools.py
- read_file: src/forgel/coding_tools.py
- edit_file: src/forgel/agent.py — Keep the native prompt aligned with the declared action set.
- edit_file: src/forgel/agent.py — Remove the reference to an undeclared questions action.
- edit_file: src/forgel/agent.py — Remove the schema of an action the requirements do not name.
- edit_file: src/forgel/agent.py — Keep only the chat agent's existing action set in the default declaration.
- edit_file: src/forgel/agent.py — Remove normalization for an action that is no longer declared.
- edit_file: src/forgel/agent.py — Do not mention an undeclared action in the native session prompt.
- search_files: if name == "conversation_page":|if name == "questions": @ src/forgel/agent.py
- read_file: src/forgel/agent.py
- edit_file: src/forgel/agent.py — Drop native handlers for actions that are not part of the chat action set.
- edit_file: tests/test_agent_native.py — Assert the offered set equals the chat agent's existing action set.
- edit_file: tests/test_agent_native.py — Remove tests for actions that are not part of the chat action set.
- run: ['python3', '-m', 'unittest', 'tests.test_agent_native', 'tests.test_agent', 'tests.test_controller_native', 'tests.test_native_tools'] — Re-run native and existing agent tests after narrowing the declaration.
- edit_file: src/forgel/agent.py — Make the native prompt consistent with the action set and the product-request guard.
- search_files: questions action|conversation_page|file_changes @ src/forgel/agent.py
- read_file: src/forgel/agent.py
- edit_file: src/forgel/agent.py — Remove the last reference to an undeclared action from the native exchange.
- run: ['python3', '-m', 'unittest', 'tests.test_agent_native', 'tests.test_agent', 'tests.test_controller_native', 'tests.test_native_tools', 'tests.test_roadmap_edits', 'tests.test_proposed_changes'] — Re-run the affected tests after finalizing the declaration and prompt.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint compilation check.
- run: ['python3', '-m', 'unittest', 'tests.test_work_state', 'tests.test_console', 'tests.test_telegram'] — Verify chat consumers still pass after the refactor.
