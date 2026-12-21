# Agent Run: Extend the shared native tool-calling layer to single-shot decision roles

- Task: `20261221232049_extend-the-shared-native-tool-calling-la`
- Status: `done`
- Repository: `main`
- Steps: 52
- Finished: 2026-12-21T23:27:58+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Market decision actions in the role's single ActionDeclaration via an optional flag, and provide run_decision/DecisionRule as the shared single-decision entry point; no request-shaping role or gate was converted, per the specification's non-goals.
- The representative single-decision role used in tests stands in for the roles converted by later tasks, matching the specification's assumption that this task proves the layer with at least one such role.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 52
- Estimated input tokens (all calls): 9080960
- Provider input/output tokens: 10779285 / 61086
- Provider cache hit/miss tokens: 10516736 / 262549
- Estimated prompt at the end: 264691 tokens
- State: not needed

## Specification (`docs/program/specs/20261221232049_extend-the-shared-native-tool-calling-la.md`)

# Task Spec: Extend the shared native tool-calling layer to single-shot decision roles

## Document Information

| Field | Value |
|-------|-------|
| Feature | Extend the shared native tool-calling layer to single-shot decision roles |
| Project | — |
| Task | `20261221232049_extend-the-shared-native-tool-calling-la` |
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

Model-using engine roles that have not yet adopted native tool calling still obtain their results from plain text answers, so a model reaching for an action produces action markup or guessed structured text instead of a structured call, and runs cycle on re-asks. A shared tool-calling foundation exists, but it has not been extended so that a role which must obtain one decision from the model can declare the actions allowed at its stage once, have them offered through the model service's native tool-calling capability, and have the structured calls it returns executed — with the existing free-text path kept for services without tool support and with no invented turn or retry limit. Without this foundation the request-shaping roles and the gates that judge their output cannot move onto native tool calling.

**Outcome:** Any model-using role — in particular a role that must obtain a single decision from the model, such as a verdict, a judgement or a choice — declares the actions allowed at its stage once. A model service that supports native tool calling receives those actions as native tool definitions, the structured calls it returns are executed in the order returned with their results fed back, and the role's answer or decision is returned unchanged. A model service without tool support reaches the same answer or decision through the free-text path. No turn, attempt or repeated-action limit is introduced; an answer without a usable decision is asked again while a complete absence of an answer follows the existing unavailability rule identically on both paths; preemption between executed actions keeps its step boundary for every role. The existing native paths of the coding agent, the controlling agent and the chat agent stay in force.

## Product Intent

Forgel's engine roles act through the model service's native tool-calling capability instead of depending on the model writing action markup or guessing structured text, so runs stop cycling on re-asks, every role still reaches its result on a service without tool support, and nothing artificial interrupts the development loop (owner decisions D-084/D-100/D-102/D-104, D-085, D-133, D-134, D-135).

## User Experience

The owner does not operate this layer directly. While work is shaped, planned or judged, roles obtain their decisions as structured calls from a tool-capable model service rather than as markup inside text, so the run stops cycling on re-asks and keeps moving without hitting an invented limit; on a service without tool support the same decisions arrive through the existing free-text path. The roles that already call tools natively keep behaving exactly as before.

## Roadmap

—

## Goals

- One declaration per role of its stage-allowed actions, used identically by the native path and the free-text path.
- Native execution of structured calls in returned order with results fed back and the role's answer or decision unchanged.
- The free-text path reaches the same outcome for model services without tool support.
- A role that must obtain one decision from the model can do so through the shared layer.
- No turn, attempt or repeated-action limit; an unusable answer is asked again; the existing no-answer rule and step-level preemption are preserved.
- The existing native paths of the coding agent, the controlling agent and the chat agent stay unchanged.

## Non-Goals

- Converting the request-shaping roles (product agent, planner, requirements writer) and the gates named in the owner's answer to question q-f043c429db91 (the release requirements gate, the planner correction decision, and the gate that judges a returned audit or review verdict against recorded evidence); they are covered by their own tasks and build on this layer.
- Converting the shared owner-question mechanism; the owner's answer to q-f043c429db91 keeps question handling as the shared owner-question mechanism, covered by its own task.
- The remaining model-using roles (release auditor, task reviewer, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent, quality check and completeness decision) and their real-run regression check — the planner notes deliberately leave these to the next recorded roadmap release.
- The selection agent and its ranking criteria; the owner's answer to question q-f651bc460810 concerns that role's own work and is not exercised here.
- Any new or changed end-to-end scenario; the declared end-to-end set is untouched.
- Any change to the interactive terminal client.
- A hard limit or retry counter that interrupts the development loop.
- A new external dependency, model service or transport.
- Automated checks that read documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Native tool calling must cover every remaining model-using role by analogy with the coding agent: each role declares only the actions allowed at its stage through the native tool API and executes structured calls, with the free-text fallback kept; each role needs tests; the existing native paths of the coding agent, controller and chat agent stay in force; no hard limit or retry counter that interrupts the development loop is introduced. | User decision log, D-104 (owner message, requirement 2) |
| — | Every model-using agent gets native tool calling by analogy with the coding agent, and no hard limit or counter of repeated attempts that interrupts the development loop may be introduced. | User decision log, D-100 and D-102; D-085/D-087 (owner message 'Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить') |
| — | When the model returns an invalid answer without a valid verdict, the runtime re-asks the model until a correct verdict is obtained, with no counter for that case. | User decision log, D-133 |
| — | When there is no answer from the model at all, the existing attempt-counter logic applies: after five calls without an answer the runtime stops the process. | User decision log, D-134 |
| — | The watchdog behaviour is identical on the command path and on the model path. | User decision log, D-135 |
| — | A user message preempts any agent's background work after one completed step (a step inside the agent's work, not the whole task). | User decision log, D-107 and D-120 |
| — | The gates in scope of this release's native tool-calling work are the release requirements gate, the planner correction decision, and the gate that judges a returned audit or review verdict against the recorded evidence; question handling stays the shared owner-question mechanism. | Plan notes, owner's recorded answer to question q-f043c429db91, choice 'Same two gates plus the audit/review verdict gate' |
| — | The engine may be changed where required to achieve this goal. | User decision log, D-121 |

## Functional Requirements

- **FR-1**: A model-using role declares the set of actions allowed at its stage once, and that single declaration both forms the native tool definitions offered to a tool-capable model service and defines the action requests accepted from the model's free-text answer, so the two paths cannot diverge.
- **FR-2**: Only actions allowed at the role's stage are offered; an action outside the declaration is neither offered nor executed and is answered with a failure description that names the declared actions.
- **FR-3**: A declaration is refused as invalid when an action has no name or when two actions share one name.
- **FR-4**: When the model service supports native tool calling and the role declares at least one action, the declared actions are offered natively and the structured calls the model returns are executed directly instead of being read out of the answer's text.
- **FR-5**: Calls returned in one model turn are executed in the order returned, each call's result is given back to the model before it is asked again, and the role's final answer or decision is returned unchanged.
- **FR-6**: A returned call whose action is not declared, or whose arguments cannot be read as named arguments, yields a failure result for that call alone and nothing is executed for it; the model is asked again.
- **FR-7**: When a tool-capable model service answers with action markup in plain text instead of structured calls, that answer is not parsed as actions and the model is asked again.
- **FR-8**: When the model service does not support native tool calling, or when the role declares no actions, the role keeps its existing free-text path and reaches its answer or decision exactly as before.
- **FR-9**: On the free-text path an action request naming a declared action is executed in the order it appears, its result is given back to the model before it is asked again, and the run ends at the first answer that requests no action; an action request naming an undeclared action is refused, reported and not executed; text that names no action is not treated as an action request.
- **FR-10**: Any role that must obtain one decision from the model — a verdict, a judgement or a choice — can obtain it through the shared layer, and the decision is returned unchanged in the form the role already produces.
- **FR-11**: Path selection follows the same rule for every role: native when the model service supports tool calling and the role declares actions, free-text otherwise; the stage-allowed actions are declared and executed in that one place rather than separately by the role.
- **FR-12**: Every role that uses the layer is covered by behaviour showing the native path where tool calling is available and the same outcome on the free-text path where it is not.
- **FR-13**: The layer introduces no limit and no counter on turns, attempts or repeated actions: a run continues while the role still needs actions and ends only when the role states its final answer or decision, except that a complete absence of any answer is handled by the existing unavailability rule unchanged.
- **FR-14**: An answer that states no usable decision, or that carries an unusable call, is asked again, and the layer adds no counter of its own for that case; the existing no-answer rule behaves the same on the native path and on the free-text path.
- **FR-15**: Each executed action is one step, so an owner message arriving between two actions takes control at that boundary for every role using the layer, including a role that obtains a single decision.
- **FR-16**: The native tool-calling behaviour of the roles that already have it — the coding agent, the controlling agent and the chat agent — stays in force unchanged, and every role keeps its free-text path so it still reaches its result on a service without tool support.

## User Stories

- As a role that must obtain one decision from the model, I want to declare the actions allowed at my stage once, so that my decision arrives as a structured call on a service with tool support and still arrives on a service without it.
- As the owner, I want no invented turn or retry limit interrupting the work, so that a run continues until the role states its answer or decision.
- As the person relying on the roles that already call tools natively, I want their behaviour unchanged, so that moving the other roles onto the shared layer causes no regression.

## Acceptance Criteria

- **AC-1**: For a role using the layer, the action set offered to a tool-capable model service and the action set accepted from a free-text answer are identical and come from one declaration; verified by the engine's own tests.
- **AC-2**: An action outside a role's declaration is refused and reported on both the native and the free-text path, and nothing is executed for it; verified by the engine's own tests.
- **AC-3**: A declaration that names no action or names two actions the same is refused as invalid; verified by the engine's own tests.
- **AC-4**: The action names, descriptions and required arguments offered to the model are exactly those the role declared; verified by the engine's own tests.
- **AC-5**: With a tool-capable model service, the calls a role returns are executed in the order returned and their results reach the model before its next turn, and the role's final answer or decision is unchanged; verified by the engine's own tests.
- **AC-6**: A turn carrying several structured calls executes all of them in order; a turn carrying none ends the run and returns that turn's answer; verified by the engine's own tests.
- **AC-7**: An unknown action or unreadable arguments in a structured call yields a failure result for that call alone and the model is asked again, with none of that call's effects observed; verified by the engine's own tests.
- **AC-8**: An answer from a tool-capable service that carries action markup in text is asked again rather than parsed as actions; verified by the engine's own tests.
- **AC-9**: For the same declared actions, a model service without tool support reaches the same outcome through the free-text path as a tool-capable service reaches through the native path; verified by the engine's own tests.
- **AC-10**: On the free-text path an undeclared action is refused and reported, a plain answer ends the run and is returned unchanged, and a role that declares no actions behaves as before; verified by the engine's own tests.
- **AC-11**: On the free-text path the results of executed actions are given back to the model before it is asked again, in the order the actions appeared; verified by the engine's own tests.
- **AC-12**: A role that obtains one decision through the shared layer yields the same decision on a tool-capable service and on a service without tool support; verified by the engine's own tests.
- **AC-13**: Each role that adopts the layer has behaviour coverage of the native path, the free-text path and its stage-allowed action set; verified by the engine's own tests.
- **AC-14**: Path selection follows the same rule for every role: native when the service supports tool calling and the role declares actions, free-text otherwise; verified by the engine's own tests.
- **AC-15**: A role converted to the layer accepts only the actions its stage declares and no other; verified by the engine's own tests.
- **AC-16**: No turn, attempt or repeated-action limit exists: a role that keeps requesting actions is asked again until it states its final answer or decision, and no interruption of the run is observed for that reason; verified by the engine's own tests.
- **AC-17**: An answer without a usable decision is asked again with no additional counter introduced by the layer, while a complete absence of answer behaves identically on the native and the free-text path under the existing rule; verified by the engine's own tests.
- **AC-18**: An owner message arriving between two executed actions takes control at that boundary for a role using the layer, including a role that obtains a single decision; verified by the engine's own tests.
- **AC-19**: A decision is not lost or altered by the layer when a role needs actions in more than one model turn before it states that decision; verified by the engine's own tests.
- **AC-20**: The native tool-calling behaviour of the coding agent, the controlling agent and the chat agent is unchanged and their existing behaviour coverage still passes; verified by the engine's own tests.
- **AC-21**: Every role that already reaches its result on a service without tool support still does so unchanged; verified by the engine's own tests.

## Work Packages

### 1. One stage-allowed action declaration per role
- A model-using role declares the set of actions allowed at its stage once, and that single declaration both forms the native tool definitions offered to a tool-capable model service and defines the action requests accepted from the model's free-text answer, so the two paths cannot diverge.
- Only actions allowed at the role's stage are offered; an action outside the declaration is neither offered nor executed and is answered with a failure description that names the declared actions.
- A declaration is refused as invalid when an action has no name or when two actions share one name.
- For a role using the layer, the action set offered to a tool-capable model service and the action set accepted from a free-text answer are identical and come from one declaration; verified by the engine's own tests.
- An action outside a role's declaration is refused and reported on both the native and the free-text path, and nothing is executed for it; verified by the engine's own tests.
- A declaration that names no action or names two actions the same is refused as invalid; verified by the engine's own tests.
- The action names, descriptions and required arguments offered to the model are exactly those the role declared; verified by the engine's own tests.

### 2. Native execution of structured calls
- When the model service supports native tool calling and the role declares at least one action, the declared actions are offered natively and the structured calls the model returns are executed directly instead of being read out of the answer's text.
- Calls returned in one model turn are executed in the order returned, each call's result is given back to the model before it is asked again, and the role's final answer or decision is returned unchanged.
- A returned call whose action is not declared, or whose arguments cannot be read as named arguments, yields a failure result for that call alone and nothing is executed for it; the model is asked again.
- When a tool-capable model service answers with action markup in plain text instead of structured calls, that answer is not parsed as actions and the model is asked again.
- With a tool-capable model service, the calls a role returns are executed in the order returned and their results reach the model before its next turn, and the role's final answer or decision is unchanged; verified by the engine's own tests.
- A turn carrying several structured calls executes all of them in order; a turn carrying none ends the run and returns that turn's answer; verified by the engine's own tests.
- An unknown action or unreadable arguments in a structured call yields a failure result for that call alone and the model is asked again, with none of that call's effects observed; verified by the engine's own tests.
- An answer from a tool-capable service that carries action markup in text is asked again rather than parsed as actions; verified by the engine's own tests.

### 3. Free-text fallback for services without tool support
- When the model service does not support native tool calling, or when the role declares no actions, the role keeps its existing free-text path and reaches its answer or decision exactly as before.
- On the free-text path an action request naming a declared action is executed in the order it appears, its result is given back to the model before it is asked again, and the run ends at the first answer that requests no action; an action request naming an undeclared action is refused, reported and not executed; text that names no action is not treated as an action request.
- For the same declared actions, a model service without tool support reaches the same outcome through the free-text path as a tool-capable service reaches through the native path; verified by the engine's own tests.
- On the free-text path an undeclared action is refused and reported, a plain answer ends the run and is returned unchanged, and a role that declares no actions behaves as before; verified by the engine's own tests.
- On the free-text path the results of executed actions are given back to the model before it is asked again, in the order the actions appeared; verified by the engine's own tests.

### 4. Single-decision roles on the shared layer
- Any role that must obtain one decision from the model — a verdict, a judgement or a choice — can obtain it through the shared layer, and the decision is returned unchanged in the form the role already produces.
- Path selection follows the same rule for every role: native when the model service supports tool calling and the role declares actions, free-text otherwise; the stage-allowed actions are declared and executed in that one place rather than separately by the role.
- Every role that uses the layer is covered by behaviour showing the native path where tool calling is available and the same outcome on the free-text path where it is not.
- A role that obtains one decision through the shared layer yields the same decision on a tool-capable service and on a service without tool support; verified by the engine's own tests.
- Each role that adopts the layer has behaviour coverage of the native path, the free-text path and its stage-allowed action set; verified by the engine's own tests.
- Path selection follows the same rule for every role: native when the service supports tool calling and the role declares actions, free-text otherwise; verified by the engine's own tests.
- A role converted to the layer accepts only the actions its stage declares and no other; verified by the engine's own tests.

### 5. Loop integrity, re-asking and step boundaries
- The layer introduces no limit and no counter on turns, attempts or repeated actions: a run continues while the role still needs actions and ends only when the role states its final answer or decision, except that a complete absence of any answer is handled by the existing unavailability rule unchanged.
- An answer that states no usable decision, or that carries an unusable call, is asked again, and the layer adds no counter of its own for that case; the existing no-answer rule behaves the same on the native path and on the free-text path.
- Each executed action is one step, so an owner message arriving between two actions takes control at that boundary for every role using the layer, including a role that obtains a single decision.
- No turn, attempt or repeated-action limit exists: a role that keeps requesting actions is asked again until it states its final answer or decision, and no interruption of the run is observed for that reason; verified by the engine's own tests.
- An answer without a usable decision is asked again with no additional counter introduced by the layer, while a complete absence of answer behaves identically on the native and the free-text path under the existing rule; verified by the engine's own tests.
- An owner message arriving between two executed actions takes control at that boundary for a role using the layer, including a role that obtains a single decision; verified by the engine's own tests.
- A decision is not lost or altered by the layer when a role needs actions in more than one model turn before it states that decision; verified by the engine's own tests.

### 6. Existing native paths stay in force
- The native tool-calling behaviour of the roles that already have it — the coding agent, the controlling agent and the chat agent — stays in force unchanged, and every role keeps its free-text path so it still reaches its result on a service without tool support.
- The native tool-calling behaviour of the coding agent, the controlling agent and the chat agent is unchanged and their existing behaviour coverage still passes; verified by the engine's own tests.
- Every role that already reaches its result on a service without tool support still does so unchanged; verified by the engine's own tests.

## End-to-end Scope

—

## Scope Boundaries

- One declaration per role of the actions allowed at its stage, serving both the native path and the free-text path.
- Native path: declared actions offered to a tool-capable model service, returned structured calls executed in order, results fed back, the role's answer or decision returned unchanged.
- Free-text path kept as the fallback when the model service has no tool support or the role declares no actions.
- Use of the shared layer by a role that must obtain one decision from the model.
- Loop integrity: no turn, attempt or repeated-action limit; an unusable call or a decision-less answer is asked again; the existing no-answer rule is unchanged; preemption keeps its step boundary between executed actions.
- Existing native paths of the coding agent, the controlling agent and the chat agent stay in force.
- Behaviour coverage of each rule above.
- Converting the request-shaping roles (product agent, planner, requirements writer) and the gates named in the owner's answer to question q-f043c429db91 (the release requirements gate, the planner correction decision, and the gate that judges a returned audit or review verdict against recorded evidence); they are covered by their own tasks and build on this layer.
- Converting the shared owner-question mechanism; the owner's answer to q-f043c429db91 keeps question handling as the shared owner-question mechanism, covered by its own task.
- The remaining model-using roles (release auditor, task reviewer, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent, quality check and completeness decision) and their real-run regression check — the planner notes deliberately leave these to the next recorded roadmap release.
- The selection agent and its ranking criteria; the owner's answer to question q-f651bc460810 concerns that role's own work and is not exercised here.
- Any new or changed end-to-end scenario; the declared end-to-end set is untouched.
- Any change to the interactive terminal client.
- A hard limit or retry counter that interrupts the development loop.
- A new external dependency, model service or transport.
- Automated checks that read documentation text.

## Risks

- The end-to-end guarantee named by D-104 (a real run proves no role falls back to action markup) cannot be closed by this task; the planner deferred the real-run regression check to the next recorded roadmap release, so until then the guarantee rests on work against model services that do and do not support tool calling.
- A model service that reports tool support and still answers with markup will be asked again with no counter (the owner excludes a counter for this case), so a persistently misbehaving service can run until the existing no-answer rule stops it.
- Later tasks convert the request-shaping roles and gates; if any of them keeps its own action parsing instead of the shared declaration, the two paths drift and part of D-104 fails.
- Treating each executed action as one step changes when a preemption can land; a role whose actions have side effects must leave its state consistent at that boundary.
- Differences in how model services deliver structured calls could lead to an adaptation that becomes a second parsing path; only the declared free-text path may serve as fallback.
- Any safety cap introduced during the work would directly contradict D-085 and D-104 and would be rejected at review or audit.

## Open Questions

- None.

## Assumptions

- The engine already contains a shared tool-calling layer that turns one role declaration into native tool definitions and runs returned calls; this task extends that layer rather than rebuilding it.
- The model service's native tool-calling capability is reached through the product's existing model access, which already reports whether a service supports tool calling.
- A single-decision role is one that obtains one decision from the model rather than running a multi-step agentic dialogue; this task proves the layer with at least one such role, and each request-shaping role and gate is converted by its own task in the planner's order.
- A service that reports tool support is trusted to return structured calls; an answer carrying action markup instead is asked again, following the existing rule that such answers are asked again.
- The five-calls-without-an-answer rule and the step-level preemption already exist and are kept rather than reimplemented.
- The real-run and end-to-end proof that no role falls back to action markup once native tools are available belongs to the later recorded roadmap release (planner notes); this task can show it only against model services that do and do not support tool calling.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification: shared native tool-calling layer extended to single-decision roles, with free-text fallback, no hard limits, preserved preemption and unchanged existing native paths.
- 1.1.0 — grouped requirements and acceptance criteria into six cohesive work packages of at most four acceptance criteria each; removed implementation detail (commands, file paths, identifiers, provider names) and test commands from the specification.
- 1.2.0 — gave every work package an explicit title; removed the documentation assumption and provider-specific wording from the functional fields.


## Summary

Extended the shared native tool-calling layer for single-decision roles. `Action` now marks which declared stage actions state a decision, and `run_decision` uses the same single `ActionDeclaration` to offer tools natively or accept action objects from free text, executing calls in order with results fed back and returning the role's decision unchanged through a `DecisionRule`. Both native and text paths re-ask without any counter when an answer has no usable decision or a call is invalid, propagate model unavailability unchanged, and keep a preemption checkpoint around every executed action. A tool-capable service that answers with action markup in plain text is re-asked instead of parsed on both `run_role` and `run_decision`. Added unit coverage for exact offered tool details, markup re-asking, single-decision path selection, stage-bounded declared actions, native/text decision equivalence across multiple action turns, unbounded action and re-ask turns, complete absence of answer on both paths, and owner-message preemption between actions. Existing tests for the shared layer, coding agent, controlling agent and chat agent still pass.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/native_tools.py`
- `tests/test_native_tools.py`

## Commands

- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program/plans"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["tail", "-n", "30", "docs/program/agent/20261221232049_extend-the-shared-native-tool-calling-la.transcript.jsonl"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_native_tools", "-v"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel/native_tools.py", "tests/test_native_tools.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent", "tests.test_controller_native", "tests.test_agent_native"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_agent"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/native_tools.py", "tests/test_native_tools.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_native_tools", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_native_tools"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_native_tools"]` → exit 0

## Final Test Output

```
running tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000141, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions
passed tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions (0.001s)
running tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively
FORGEL_TEST_EVENT {"duration": 0.001082, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path
passed tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path
passed tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues
passed tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00022, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome
passed tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition
FORGEL_TEST_EVENT {"duration": 0.000137, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000693, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details
passed tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned
passed tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned", "type": "test_finish"}
running tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000108, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set
passed tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000157, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set", "type": "test_finish"}
running tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed (0.000s)
running tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision
passed tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000462, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text
passed tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000101, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000165, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000188, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000776, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions
passed tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions
passed tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000256, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00018, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths
passed tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000243, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again
passed tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00011, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again
passed tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000169, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again", "type": "test_finish"}

----------------------------------------------------------------------
Ran 24 tests in 0.007s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 24, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: supports_tools|complete_with_tools @ src/forgel — Locate the shared native tool-calling layer
- list_files — See engine modules
- read_file: src/forgel/native_tools.py
- list_files — See test layout
- search_files: native_tools|run_role|ActionDeclaration @ . — Find usages of the shared layer
- search_files: single-decision|single_decision|verdict|judge @ src/forgel — Locate single-shot decision roles
- search_files: 20261221232049 @ docs/program — Find task artifacts and plan references
- read_file: tests/test_native_tools.py
- bash: ls docs/program/specs/ | tail -30; ls docs/program/plans/ | tail -20 — List recent specs and plans
- search_files: single-shot|single decision|decision role @ docs/program — Find task context in program docs
- run: ['ls', 'docs/program/specs'] — List specs
- run: ['ls', 'docs/program/plans'] — List plans
- read_file: docs/program/plans/20261221230511_product-agent-planner-requirements-write.md
- run: ['ls', 'docs/program'] — List control artifacts
- run: ['ls', 'docs/program/tasks'] — List task records
- run: ['ls', 'docs/program/agent'] — List agent artifacts
- read_file: docs/program/tasks/20261221232049_extend-the-shared-native-tool-calling-la.json
- search_files: "action": "(done|fail)"|"type": "(error|result|done|fail|stop) @ docs/program/agent/20261221232049_extend-the-shared-native-tool-calling-la.transcript.jsonl — See how previous attempt ended
- run: ['tail', '-n', '30', 'docs/program/agent/20261221232049_extend-the-shared-native-tool-calling-la.transcript.jsonl'] — Inspect end of previous attempt transcript
- search_files: native_tools|run_role|ActionDeclaration|single @ docs/program/specs/20261221232049_extend-the-shared-native-tool-calling-la.md — Check spec for details
- read_file: docs/program/specs/20261215193637_add-a-shared-native-tool-calling-foundat.md
- search_files: markup|DSML|<tool|tool_call|action markup @ src/forgel — Find how action markup is detected and re-asked
- read_file: src/forgel/model_output.py
- read_file: src/forgel/model.py
- read_file: src/forgel/model.py
- read_file: src/forgel/preemption.py
- search_files: def .*(verdict|decision|judge|gate|check|select) @ src/forgel — Find single-decision role functions
- read_file: src/forgel/release_train.py
- search_files: def .*gate|def .*finding|def .*deviation|client\.complete\( @ src/forgel/planner.py — Inspect planner single-decision gates
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/planner.py
- search_files: ModelUnavailable|five|unanswered|no answer at all @ tests — Find existing no-answer unavailability tests
- search_files: preemption|checkpoint|owner_message @ tests — Find preemption tests
- search_files: single-shot|single-shot decision|single decision|run_role @ docs — Find design notes on single-shot decisions
- search_files: native_tools|run_role @ tests — See all tests using shared layer
- read_file: docs/program/agent/20261215193637_add-a-shared-native-tool-calling-foundat.review.md
- read_file: docs/program/agent/20261215193637_add-a-shared-native-tool-calling-foundat.qa.md
- read_file: docs/program/specs/20261221232049_move-the-audit-and-review-verdict-gate-o.md
- read_file: docs/program/specs/20261221232049_move-the-planner-gates-onto-native-tool-.md
- search_files: class .*Decision|decision_action|single_decision|run_decision|DecisionRole @ src/forgel — Check for existing decision-oriented shared API
- search_files: no usable decision|no valid decision|no decision|usable decision|no gate decision @ src/forgel — Find re-ask wording patterns for unusable decisions
- read_file: src/forgel/agent.py
- read_file: src/forgel/controller.py
- read_file: src/forgel/watchdog.py
- read_file: src/forgel/watchdog.py
- read_file: src/forgel/watchdog.py
- read_file: tests/test_controller.py
- read_file: tests/test_controller_native.py
- read_file: src/forgel/controller.py
- search_files: foundation|layer|decision @ docs/program/specs/20261221232049_move-the-planner-onto-native-tool-callin.md — Check how planner task expects shared layer
- search_files: foundation|layer|shared @ docs/program/specs/20261221232049_move-the-product-agent-onto-native-tool-.md — Check product agent expectations of shared layer
- read_file: tests/test_watchdog.py
- read_file: tests/test_model.py
- search_files: NO_VERDICT|no answer|unanswered|unavailable @ src/forgel/watchdog.py — Inspect no-answer rule implementation
- search_files: ModelUnavailable @ src/forgel — Find all unavailability producers
- read_file: src/forgel/preemption.py
- read_file: tests/test_command_forwarding.py
- read_file: Makefile
- search_files: line-length|flake8|ruff|black @ . — Check lint configuration
- read_file: pyproject.toml
- run: ['ls', 'tests'] — List test modules to locate native role tests
- edit_file: src/forgel/native_tools.py — Import markup detection and add a generic re-ask instruction
- edit_file: src/forgel/native_tools.py — Add decision rule and validation helpers to the shared layer
- edit_file: src/forgel/native_tools.py — Re-ask when a tool-capable service answers with action markup instead of calls
- edit_file: src/forgel/native_tools.py — Add the single-decision entry point on the shared layer
- edit_file: tests/test_native_tools.py — Import decision helpers and test stubs
- edit_file: src/forgel/native_tools.py — Fix docstring grammar
- read_file: src/forgel/native_tools.py
- read_file: src/forgel/native_tools.py
- edit_file: src/forgel/native_tools.py — Fix docstring grammar
- edit_file: tests/test_native_tools.py — Add a representative single-decision role fixture for the shared-layer tests
- edit_file: tests/test_native_tools.py — Cover single-decision native/text paths, re-asking, absence and preemption
- run: ['python3', '-m', 'unittest', 'tests.test_native_tools', '-v'] — Run the new shared-layer and decision-role tests
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel/native_tools.py', 'tests/test_native_tools.py'] — Check syntax of changed files
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent', 'tests.test_controller_native', 'tests.test_agent_native'] — Verify existing native paths of the coding, controlling and chat agents remain intact
- run: ['python3', '-m', 'unittest', 'tests.test_agent'] — Verify the existing chat/agent behaviour coverage still passes
- run: ['python3', '-m', 'ruff', 'check', 'src/forgel/native_tools.py', 'tests/test_native_tools.py'] — Lint the files changed by this task
- run: ['python3', '-c', "import pathlib; bad=[(p,i,len(l)) for p in ['src/forgel/native_tools.py','tests/test_native_tools.py'] for i,l in enumerate(pathlib.Path(p).read_text().splitlines(),1) if len(l)>100]; print(bad)"] — Check changed files respect the 100-column limit
- edit_file: src/forgel/native_tools.py — Let one action declaration mark which stage actions state a decision
- edit_file: src/forgel/native_tools.py — Expose the declared decision actions from the single declaration
- edit_file: src/forgel/native_tools.py — Remove the duplicated decision-action list from the rule
- edit_file: src/forgel/native_tools.py — Use the decision actions marked in the role declaration
- edit_file: tests/test_native_tools.py — Mark the representative decision actions in the single declaration
- edit_file: tests/test_native_tools.py — Match the reduced DecisionRule shape
- edit_file: tests/test_native_tools.py — Match the reduced DecisionRule shape
- edit_file: tests/test_native_tools.py — Cover declaration-marked decision actions and text-parsed decisions
- run: ['python3', '-m', 'unittest', 'tests.test_native_tools', '-v'] — Re-run all shared-layer and decision-role tests after the declaration change
- search_files: \bAction\( @ tests — Check whether adding a defaulted field affects existing tests
- search_files: DecisionRule|run_decision|decision_names @ src — Confirm no naming conflicts with existing engine symbols
- read_file: src/forgel/native_tools.py
- edit_file: src/forgel/native_tools.py — Reflect the single-decision and markup behaviour in the module summary
- run: ['python3', '-m', 'unittest', 'tests.test_native_tools'] — Final run of the shared-layer and decision-role tests
