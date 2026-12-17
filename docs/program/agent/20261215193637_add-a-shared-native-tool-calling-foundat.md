# Agent Run: Add a shared native tool-calling foundation for engine roles

- Task: `20261215193637_add-a-shared-native-tool-calling-foundat`
- Status: `done`
- Repository: `main`
- Steps: 16
- Finished: 2026-12-17T15:49:07+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Text-path action objects use the existing engine convention of a JSON object with an "action" field plus its arguments, matching the native function name and JSON arguments.
- An answer without any declared action object on the native path is the role's final answer and is returned unchanged without parsing; on the text path the same holds when no action object is present.
- A call naming an undeclared action or carrying arguments that cannot be interpreted is reported back as a failed-call result on both the native and text paths, and the turn loop continues.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 16
- Estimated input tokens (all calls): 1458707
- Provider input/output tokens: 1242134 / 24687
- Provider cache hit/miss tokens: 1150848 / 91286
- Estimated prompt at the end: 132052 tokens
- State: not needed

## Specification (`docs/program/specs/20261215193637_add-a-shared-native-tool-calling-foundat.md`)

# Task Spec: Add a shared native tool-calling foundation for engine roles

## Document Information

| Field | Value |
|-------|-------|
| Feature | Add a shared native tool-calling foundation for engine roles |
| Project | — |
| Task | `20261215193637_add-a-shared-native-tool-calling-foundat` |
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

Only the coding agent declares tools to the model today; the controlling agent, the chat agent and the remaining engine roles ask for a structured answer in free text and then parse it out of the reply, so the model often answers in tool-call markup instead and the controlling agent cycles asking again. Before any role can be moved, the engine needs one shared way for a role to declare the actions it may take, offer them to the model through native tool calling, carry out the calls the model returns and feed the results back, while keeping the existing text answer path for services without tool support.

**Outcome:** The engine has one shared foundation that any role can use without re-stating anything: the role declares its permitted actions, the declaration is offered to the model through native tool calling when the service supports it, the returned calls are carried out in order with their results fed back until the role states its final answer, the existing text answer path stays the fallback when native tool calling is unavailable, and no hard limit or counter of repeated attempts is introduced. Unit tests cover declaration, delivery, execution and dispatch of calls, the fallback and the repetition. No role is moved onto the foundation by this task.

## Product Intent

Forgel should treat native tool calling as the standard way every agent talks to the model, exactly as the coding agent does today, so that no agent depends on the model guessing a shape in free text and no agent burns turns on markup answers.

## User Experience

The owner keeps using Forgel and Forgel Code as before; this task is the shared foundation beneath them and is not visible on its own. The visible difference arrives when roles move onto it: the controlling agent, the chat agent and later the planner, auditor and reviewer act on structured tool calls instead of asking the model again and again to fix its formatting.

## Roadmap

—

## Goals

- Every role that produces a structured answer can obtain it as native tool calls through one shared foundation instead of guessing a shape in free text.
- The foundation is the single place where a role's permitted actions are declared, offered, carried out and dispatched.
- The existing text answer path keeps working when native tool calling is unavailable.
- No new hard limit or counter interrupts the development loop.

## Non-Goals

- Moving the controlling agent onto the shared foundation; its decision and read-only inspection actions are declared in a separate task that follows this one.
- Moving the chat agent onto the shared foundation; its actions and reply behaviour are moved in a separate task that follows this one.
- Moving the planner, the requirements writer, the release auditor, the reviewer, the quality check, the completeness decision or any other remaining role onto the foundation; those are later releases.
- Changing the coding agent's tool behaviour, its action set or the guards it already has.
- Removing or narrowing the text answer path for a model service that cannot call tools.
- Changing pipeline stages, their owners, the human gates or the release policy.
- Any change to the Forgel Code client, which talks only to the engine's parameterized commands.
- Real-run proof that a role no longer falls back to markup in its answer when native tool calling is available; that verification belongs to the later release that moves the audit and review roles.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-084: Support native tools for all agents by analogy with the coder: declare tools to the model through the native tool-calling capability and carry out structured tool calls instead of text markup. | Owner's message: «Новая задача: поддержка native tools для всех агентов по аналогии с кодером»; docs/program/decisions.md |
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner's message: «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.»; docs/program/decisions.md |
| — | D-113: An unreleased release is always driven to completion and never parked by an early stop; no counter or early stop may end the work. | FORGEL.md and docs/program/decisions.md |
| — | D-110: A requirements document states functional requirements only, with no interface, contract, endpoint, request or response format, schema, command, file, identifier or runtime step. | FORGEL.md and docs/program/decisions.md |

## Functional Requirements

- **FR-1**: Shared declaration — Any engine role can declare, in one shared place, the set of actions it may take in its stage, and that declaration is the single source both for the actions offered to the model natively and for the actions accepted on the text answer path.
- **FR-2**: Shared declaration — When the model service in use reports that it can act through native tool calling, the role's declared actions are offered to the model as part of the request and the model is asked to answer by choosing one of the offered actions.
- **FR-3**: Shared declaration — The offered set equals the role's declaration: a role is never offered an action it may not perform in its stage, and every declared action is offered.
- **FR-4**: Shared declaration — When the model service or the answer source reports no native tool-calling support, the request offers no actions and the role reaches its result through the existing text answer path as before this change.
- **FR-5**: Execution and repetition — Tool calls the model returns are carried out in the order returned, and the result of each is given back to the model in the following turn so the conversation continues with the model seeing its own call and the outcome.
- **FR-6**: Execution and repetition — A turn that returns several tool calls carries out every one of them and returns a result for each.
- **FR-7**: Execution and repetition — The foundation repeats the model turn while the model keeps returning tool calls and ends when the role states its final answer, which reaches the calling stage unchanged.
- **FR-8**: Execution and repetition — A call naming an action the role did not declare is not carried out, and a call whose stated arguments cannot be interpreted is not carried out; in both cases the model receives a failed-call result and the work continues instead of ending.
- **FR-9**: Execution and repetition — The foundation introduces no hard limit and no counter of turns, attempts, repeated actions or repeated re-asks, so it never ends the work early on a count.
- **FR-10**: Compatibility — The coding agent keeps its existing tool behaviour, its action set and its results, and any role can use the foundation without re-stating how declaration, offering, carrying out, repetition or fallback are done.
- **FR-11**: Compatibility — A role reaches the same outcome whether it received the equivalent native tool call or the equivalent structured free-text answer on the fallback path.

## User Stories

- As the owner I want any engine role to state its permitted actions in one place, so that what it may do is declared once and used both when the model acts through native tool calling and when it answers in free text.
- As the owner I want a role's declared actions offered to the model and the returned calls carried out, so that a role's answer is an action rather than guessed text.
- As the owner I want no new limit or counter stopping the work, so that the development loop continues until a result is reached.

## Acceptance Criteria

- **AC-1**: Shared declaration — Judged by test: a role that has declared its actions, talking to a model service that reports tool-calling support, is offered exactly its declared actions in the request.
- **AC-2**: Shared declaration — Judged by test: the actions offered natively and the actions accepted on the text answer path are the same set drawn from one declaration, and an action left out of a role's declaration is not offered.
- **AC-3**: Shared declaration — Judged by test: a model service or answer source that reports no tool-calling support is offered no actions, and the role still reaches its result through the text answer path.
- **AC-4**: Execution and repetition — Judged by test: a model service returning one native tool call causes that action to be carried out and its result to reach the model in the next turn, with no free-text answer being parsed as the structured answer.
- **AC-5**: Execution and repetition — Judged by test: a turn returning several tool calls carries out all of them in order and returns a result for each.
- **AC-6**: Execution and repetition — Judged by test: the repetition runs across successive tool-calling turns until the role states its final answer, which reaches the calling stage unchanged, and a call naming an undeclared action or carrying uninterpretable arguments is reported back as a failed call without ending the work.
- **AC-7**: Execution and repetition — Judged by review of the change and by test: no new counter or hard limit of turns, attempts or repeated actions ends the work early.
- **AC-8**: Compatibility — Judged by test and review: the coding agent's existing tool behaviour is unchanged, the existing tests of the affected roles still pass, and an answer source that supplies answers from outside the product and cannot call tools still drives every role through the text path to the same outcome as before.
- **AC-9**: Compatibility — Judged by test: a role reaches the same outcome from the equivalent native tool call as from the equivalent structured free-text answer.
- **AC-10**: Compatibility — Judged by review: the instructions given to the model still carry only the role, the state, the task, the constraints and the provenance of the context, with no concrete scenario, incident, failure example, named provider, tool, credential or environment added.

## Work Packages

### 1. Shared per-role action declaration and its offering to the model
- Shared declaration — Any engine role can declare, in one shared place, the set of actions it may take in its stage, and that declaration is the single source both for the actions offered to the model natively and for the actions accepted on the text answer path.
- Shared declaration — When the model service in use reports that it can act through native tool calling, the role's declared actions are offered to the model as part of the request and the model is asked to answer by choosing one of the offered actions.
- Shared declaration — The offered set equals the role's declaration: a role is never offered an action it may not perform in its stage, and every declared action is offered.
- Shared declaration — When the model service or the answer source reports no native tool-calling support, the request offers no actions and the role reaches its result through the existing text answer path as before this change.
- Shared declaration — Judged by test: a role that has declared its actions, talking to a model service that reports tool-calling support, is offered exactly its declared actions in the request.
- Shared declaration — Judged by test: the actions offered natively and the actions accepted on the text answer path are the same set drawn from one declaration, and an action left out of a role's declaration is not offered.
- Shared declaration — Judged by test: a model service or answer source that reports no tool-calling support is offered no actions, and the role still reaches its result through the text answer path.

### 2. Carrying out returned tool calls and the repetition around them
- Execution and repetition — Tool calls the model returns are carried out in the order returned, and the result of each is given back to the model in the following turn so the conversation continues with the model seeing its own call and the outcome.
- Execution and repetition — A turn that returns several tool calls carries out every one of them and returns a result for each.
- Execution and repetition — The foundation repeats the model turn while the model keeps returning tool calls and ends when the role states its final answer, which reaches the calling stage unchanged.
- Execution and repetition — A call naming an action the role did not declare is not carried out, and a call whose stated arguments cannot be interpreted is not carried out; in both cases the model receives a failed-call result and the work continues instead of ending.
- Execution and repetition — Judged by test: a model service returning one native tool call causes that action to be carried out and its result to reach the model in the next turn, with no free-text answer being parsed as the structured answer.
- Execution and repetition — Judged by test: a turn returning several tool calls carries out all of them in order and returns a result for each.
- Execution and repetition — Judged by test: the repetition runs across successive tool-calling turns until the role states its final answer, which reaches the calling stage unchanged, and a call naming an undeclared action or carrying uninterpretable arguments is reported back as a failed call without ending the work.

### 3. No new limit and unchanged role behaviour
- Execution and repetition — The foundation introduces no hard limit and no counter of turns, attempts, repeated actions or repeated re-asks, so it never ends the work early on a count.
- Compatibility — The coding agent keeps its existing tool behaviour, its action set and its results, and any role can use the foundation without re-stating how declaration, offering, carrying out, repetition or fallback are done.
- Compatibility — A role reaches the same outcome whether it received the equivalent native tool call or the equivalent structured free-text answer on the fallback path.
- Execution and repetition — Judged by review of the change and by test: no new counter or hard limit of turns, attempts or repeated actions ends the work early.
- Compatibility — Judged by test and review: the coding agent's existing tool behaviour is unchanged, the existing tests of the affected roles still pass, and an answer source that supplies answers from outside the product and cannot call tools still drives every role through the text path to the same outcome as before.
- Compatibility — Judged by test: a role reaches the same outcome from the equivalent native tool call as from the equivalent structured free-text answer.
- Compatibility — Judged by review: the instructions given to the model still carry only the role, the state, the task, the constraints and the provenance of the context, with no concrete scenario, incident, failure example, named provider, tool, credential or environment added.

## End-to-end Scope

—

## Scope Boundaries

- One shared mechanism in the engine that lets any role declare the set of actions it may take in its stage and be served by native tool calling.
- Offering a role's declared actions to the model through native tool calling when the model service supports it.
- Carrying out the tool calls the model returns, in order, with each result given back to the model in the following turn.
- The repetition that keeps asking the model while it returns tool calls, until the role states its final answer, with no new hard limit or counter of repeated attempts.
- Keeping the existing text answer path as the fallback for a model service or answer source without tool support.
- Handling a call naming an action the role did not declare, or carrying arguments that cannot be interpreted, without ending the role's work.
- Unit tests for the declaration, the delivery to the model, execution and dispatch of returned calls, the fallback path and the repetition.
- Moving the controlling agent onto the shared foundation; its decision and read-only inspection actions are declared in a separate task that follows this one.
- Moving the chat agent onto the shared foundation; its actions and reply behaviour are moved in a separate task that follows this one.
- Moving the planner, the requirements writer, the release auditor, the reviewer, the quality check, the completeness decision or any other remaining role onto the foundation; those are later releases.
- Changing the coding agent's tool behaviour, its action set or the guards it already has.
- Removing or narrowing the text answer path for a model service that cannot call tools.
- Changing pipeline stages, their owners, the human gates or the release policy.
- Any change to the Forgel Code client, which talks only to the engine's parameterized commands.
- Real-run proof that a role no longer falls back to markup in its answer when native tool calling is available; that verification belongs to the later release that moves the audit and review roles.

## Risks

- A role's declaration could later be made broader than its stage allows, so each role's action set must be reviewed when that role moves onto the foundation.
- A role whose answer to the owner is ordinary prose could lose readable replies if the tool path took over every answer; the foundation keeps the final answer a plain reply and the text fallback intact.
- A model service that reports tool-calling support while answering in markup could still cause repeated re-asks for roles this task does not move; the tasks moving those roles must address it.
- Runs that receive their answers from outside the product and cannot call tools must keep working on the text path; if the foundation treated them as tool-capable, every such run would break.
- The coding agent already carries its own guards against repeating the same action, which sit against the rule that no counter interrupts the work; this task adds none and leaves the coding agent untouched, but the shared repetition must not inherit them.
- No end-to-end surface is declared here because no role moves yet; the scripted-model control and session runs are exercised by the tasks that move the controlling agent and the chat agent.

## Open Questions

- None.

## Assumptions

- The engine can already ask a model service for native tool calls and can tell from that service whether it supports them; this change extends their use by every role and builds no new way of reaching the model.
- A role's existing action set and outcome stay the same; only how the answer is obtained and carried out changes, and only for roles moved in later tasks.
- Answers supplied from outside the product, used by local and test runs, do not use native tool calling and therefore stay on the text answer path.
- A call naming an undeclared action and a call whose arguments cannot be interpreted are reported back to the model as failed-call results and the repetition continues; the intent was silent and this detail is decided here.
- The guards the coding agent already has against repeating the same action stay untouched and out of scope because the coding agent is unchanged; the shared repetition adds no guard of its own.
- The foundation serves a role within one repository and depends on nothing in the client.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification of the shared native tool-calling foundation for engine roles (Release 1).
- 1.0.1 — requirements and acceptance grouped into cohesive work packages; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.0.2 — work packages given explicit titles.


## Summary

Added a shared native tool-calling foundation for engine roles in src/forgel/native_tools.py, with unit tests in tests/test_native_tools.py. The foundation provides an action declaration (Action, ActionDeclaration) whose single set of actions produces both native tool definitions and the accepted structured free-text actions. run_role offers the declaration to tool-capable model services, carries out returned calls in order with each result fed back as a tool message, reports undeclared actions and uninterpretable arguments as failed calls while continuing the work, repeats until the model states its final answer unchanged, and introduces no turn, attempt or repetition limit. For clients without tool support it keeps the existing text answer path using the same declaration and feeds action results back until the final answer. No engine role, coding agent behaviour, pipeline stage or client was changed.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/native_tools.py`
- `tests/test_native_tools.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["ls", "-a"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_native_tools", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_native_tools", "-v"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel/native_tools.py", "tests/test_native_tools.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_native_tools", "-v"]` → exit 0

## Final Test Output

```
test_a_declaration_rejects_duplicate_or_empty_names (tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names) ... ok
test_client_without_tool_support_is_offered_no_actions (tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions) ... ok
test_declared_actions_are_offered_exactly_natively (tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively) ... ok
test_empty_declaration_uses_the_text_path (tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path) ... ok
test_external_answer_source_uses_the_text_path (tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path) ... ok
test_failed_calls_are_reported_and_the_work_continues (tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues) ... ok
test_native_and_text_paths_reach_the_same_outcome (tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome) ... ok
test_no_counter_or_hard_limit_ends_the_repetition (tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition) ... ok
test_one_native_call_is_carried_out_and_its_result_returned (tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned) ... ok
test_several_native_calls_run_in_order_with_a_result_each (tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each) ... ok
test_text_path_accepts_the_same_declared_action_set (tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.003s

OK

```

## Actions

- bash: ls -la; echo ---; ls src/forgel; echo ---; ls tests | head -80 — Inspect repository layout to find engine model-calling code.
- search_files: tool_calls|tools=|native_tool|tool_choice @ src/forgel — Locate existing native tool-calling support used by the coding agent.
- read_file: src/forgel/model.py
- run: ['bash', '-lc', 'ls src/forgel; echo ---; git status --short | head -50'] — List engine modules and check uncommitted changes.
- run: ['ls', 'src/forgel'] — List engine modules.
- read_file: src/forgel/coding_agent.py — See existing native tool loop in coding agent.
- search_files: complete_with_tools|supports_tools @ src/forgel — Find all users of native tool calling.
- read_file: src/forgel/model_output.py
- read_file: src/forgel/coding_tools.py
- search_files: TOOL_SPECS @ src/forgel/coding_agent.py — See how tool specs are defined for the coding agent.
- read_file: src/forgel/coding_tools.py
- search_files: first_object|last_object|json_objects @ src/forgel — See how roles parse structured free-text answers.
- search_files: complete_with_tools|TOOL_SPECS|coding_tools @ tests — Find existing tests for native tool calling.
- search_files: def _tool_action|def parse_actions @ src/forgel/coding_agent.py — Inspect existing tool call parsing helpers.
- read_file: src/forgel/watchdog.py — Inspect watchdog native tool loop as an existing pattern.
- read_file: tests/test_model.py — See tests for complete_with_tools.
- read_file: tests/test_coding_agent.py — See existing native tool test setup for coding agent.
- search_files: native tool|native_tool|tool foundation|foundation @ docs — Check for documented naming or design expectations.
- search_files: ActionDeclaration|ActionSpec|ToolAction|tool_foundation @ src/forgel — Check for any existing partial foundation from previous attempt.
- read_file: src/forgel/coding_agent.py — Inspect _tool_action helper.
- read_file: src/forgel/coding_agent.py — Inspect parse_actions helper.
- read_file: docs/program/agent/20261215193637_add-a-shared-native-tool-calling-foundat.transcript.jsonl — Check what the previous attempt left behind.
- list_files — Find relevant test file naming conventions.
- read_file: src/forgel/controller.py — Inspect controller structured text answer shape.
- read_file: src/forgel/chat.py — Inspect chat role answer path.
- read_file: src/forgel/watchdog.py — Inspect WatchedModelClient complete_with_tools support.
- run: ['ls', '-a'] — Check project configuration files.
- read_file: Makefile
- read_file: pyproject.toml — Check lint/test configuration.
- write_file: src/forgel/native_tools.py
- write_file: tests/test_native_tools.py
- run: ['python3', '-m', 'unittest', 'tests.test_native_tools', '-v'] — Run the new unit tests.
- edit_file: tests/test_native_tools.py — Check the failed-call result in the request after the unknown action.
- run: ['python3', '-m', 'unittest', 'tests.test_native_tools', '-v'] — Verify all new unit tests pass.
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel/native_tools.py', 'tests/test_native_tools.py'] — Check the new files compile cleanly.
