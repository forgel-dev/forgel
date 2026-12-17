# Agent Run: Move the controlling agent onto native tool calling

- Task: `20261215193637_move-the-controlling-agent-onto-native-t`
- Status: `done`
- Repository: `main`
- Steps: 55
- Finished: 2026-12-17T15:59:43+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A model service is treated as native-capable using the shared foundation contract: supports_tools is truthy and complete_with_tools is callable.
- Each controller stop offers only the controller operations its runtime handler accepts at that stop, plus the read-only inspection actions and context_page; unknown stage names fall back to the documented controller decision set.
- On the native path, a reply with no declared action call ends the controller attempt with ControllerError (the existing no-answer outcome) instead of re-asking, so markup answers cannot cause re-ask cycling.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 55
- Estimated input tokens (all calls): 5921611
- Provider input/output tokens: 7669688 / 75672
- Provider cache hit/miss tokens: 7546880 / 122808
- Estimated prompt at the end: 150025 tokens
- State: not needed

## Specification (`docs/program/specs/20261215193637_move-the-controlling-agent-onto-native-t.md`)

# Task Spec: Move the controlling agent onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the controlling agent onto native tool calling |
| Project | — |
| Task | `20261215193637_move-the-controlling-agent-onto-native-t` |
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

Only the coding agent declares its actions to the model through the provider's native callable-action capability. The controlling agent receives plain free-text answers, so the model often emits call-markup or a fixed structured shape instead of an action the controller can execute, and the controller spends turns re-asking the model to reformat its answer instead of moving the release forward.

**Outcome:** The controlling agent offers its decision actions and its read-only inspection actions, including a request for a further page of its paged context, to the model as natively declared callable actions on the shared foundation the other roles will use, executes the structured calls the model returns, and keeps its existing free-text answer path for a model service without that capability. With a capable model service it no longer cycles on re-asks triggered by markup answers, and no new hard limit or repeat counter cuts the development loop short. Unit tests cover its decisions, its inspection and context-page requests, the absence of re-ask cycling when native calls are available, and the fallback path.

## Product Intent

Forgel treats native callable actions as the standard way every agent talks to the model, exactly as the coding agent already does, so no agent depends on the model guessing a structure in free text and no agent burns turns on markup answers. This task brings the controlling agent onto that standard on the shared foundation the other roles will also use.

## User Experience

The owner keeps using Forgel and Forgel Code as before; the difference is visible in the work: a stop that the controlling agent handles is resolved by a structured decision and by real inspection evidence rather than by asking the model again and again to fix its formatting, so the release keeps moving instead of stalling on repeated re-asks.

## Roadmap

—

## Goals

- The controlling agent obtains its decision from the model as structured calls rather than as free text.
- The controlling agent reaches real project evidence, including further pages of its context, through declared read-only inspection actions.
- The controller no longer cycles on re-asks triggered by call markup when the model service can call declared actions natively.
- The development loop continues without any new attempt limit or repeat counter.
- A model service without the native capability keeps working through the existing free-text path with the same outcomes.

## Non-Goals

- Moving the chat agent, the planner, the requirements writer, the auditor, the reviewer, the quality check or any other role onto native declared actions; the chat agent is a separate task on the same foundation and the remaining roles belong to later releases.
- Building or changing the shared foundation itself; it is delivered by its own task and this task consumes it.
- Changing the coding agent's behaviour.
- Removing the free-text answer path for a model service without the native capability.
- Introducing any hard limit or counter of repeated attempts that interrupts the development loop.
- Changing pipeline stages, their owners, the stop conditions, the handover rules or the release policy.
- Real-run proof that no role falls back to markup when native calls are available; that verification belongs to a later release.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-084: Support native tools for all agents by analogy with the coder — declare tools to the model through the native tool-calling API and execute structured tool calls instead of text markup. | Owner's message: «Новая задача: поддержка native tools для всех агентов по аналогии с кодером» |
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner's message: «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.» |

## Functional Requirements

- **FR-1**: [Declared action set] When the model service in use can call declared actions natively, the controlling agent offers the model its decision actions as natively declared callable actions — one per action the controller may choose at the current stop — instead of asking the model to write one free-text answer naming an operation.
- **FR-2**: [Declared action set] The declared set includes the controller's read-only inspection actions and its request for a further page of its paged context, each declared with the information that action needs.
- **FR-3**: [Declared action set] The set offered at any point contains only actions the controlling agent may take at that point: never an action owned by another role or stage, and never an action that alters, creates or removes work items or otherwise changes the work.
- **FR-4**: [Declared action set] Every declared action states in plain terms what it does and which information it needs, and its declaration carries only role, state, task and constraints — never a concrete case, incident, named service, credential or environment.
- **FR-5**: [Execution and evidence] The controlling agent carries out the structured calls the model returns in the order returned and feeds each call's result back into the same exchange, the way the coding agent does.
- **FR-6**: [Execution and evidence] An inspection action gives the controller real project evidence — a listing, the text of a file, matches for a search or the outcome of a read-only inspection — and the controller decides from that evidence exactly as it does when the evidence is already in its context.
- **FR-7**: [Execution and evidence] A request for a further page of context returns the requested page for the named context item and lets the model continue deciding, with no fixed number of pages and no counter governing how many pages may be requested.
- **FR-8**: [No re-ask cycling and no new limits] When the model service can call declared actions natively, a call-markup answer in free text no longer causes the controller to re-ask the model for a corrected answer: the decision is taken from the structured call. A markup answer arriving from a service without that capability is still asked again as before.
- **FR-9**: [No re-ask cycling and no new limits] No hard limit and no counter of repeated actions, repeated attempts or repeated re-asks is introduced that ends the controller's work early; the development loop continues until a decision is reached or a cause the owner already accepts for stopping applies.
- **FR-10**: [Fallback and equivalence] When the model service cannot call declared actions natively, the controlling agent keeps its current free-text answer path with the same decisions, the same inspection actions and the same context-page requests, and reaches the same outcomes as on the native path.
- **FR-11**: [Fallback and equivalence] The same decision expressed as a structured call and as the equivalent free-text answer produces the same controller outcome, including the same follow-up work on the affected task or release.
- **FR-12**: [Preservation] Existing controller behaviour stays in force: every operation and its alias keeps its current meaning, the stop and handover rules are unchanged, recorded product decisions are honoured, instructions given to roles carry no concrete case, and the coding agent behaves as it does today.
- **FR-13**: [Preservation] All existing tests of the controlling agent and of the coding agent continue to pass.

## User Stories

- As the owner I want the controlling agent to act on structured calls so it stops asking the model again and again to reformat its answer instead of moving the release forward.
- As the owner I want the controlling agent to inspect the project and ask for further pages of its context through the same declared actions, so its decisions rest on real evidence.
- As the owner I want work to continue until a result without a new counter stopping it early.
- As the owner I want a model service without the native capability to keep working exactly as it does today.

## Acceptance Criteria

- **AC-1**: [Declared action set] A model service that can call declared actions natively is offered each decision action the controller may take at the current stop, and its structured choice of that action produces that decision.
- **AC-2**: [Declared action set] The same model service is offered the controller's read-only inspection actions and its request for a further page of context, each with the information it needs, and a structured call to any of them is carried out.
- **AC-3**: [Declared action set] No declared action at any controller stop belongs to another role or stage or changes the work, judged by test and by review of the declared sets.
- **AC-4**: [Execution and evidence] A model service that returns a structured call for a decision makes the controller take that decision with no free-text answer from the model interpreted as the decision.
- **AC-5**: [Execution and evidence] A structured inspection call returns real project evidence into the exchange and the controller decides from it; a structured context-page call returns the requested page and the model continues deciding.
- **AC-6**: [No re-ask cycling and no new limits] With a capable model service, a markup-formatted free-text answer yields the action from the structured call and no repeated re-ask occurs; with a service without the native capability the existing re-ask on markup is unchanged.
- **AC-7**: [No re-ask cycling and no new limits] The controller's behaviour is unchanged by any new cap: repeated inspection calls, repeated context pages and repeated decisions continue to be honoured as long as the exchange runs, judged by test and by review of the change.
- **AC-8**: [Fallback and equivalence] A model service without the native capability drives every controller outcome the way it does today, and the same decision expressed as a structured call or as the equivalent free-text answer yields the same controller outcome.
- **AC-9**: [Preservation] The existing controlling-agent and coding-agent test suite passes without any test being removed, skipped or weakened.
- **AC-10**: [Preservation] Existing operations, aliases, stop conditions and handover rules keep their current meaning, and no instruction given to a role gains a concrete case, incident, named service, credential or environment, judged by review.

## Work Packages

### 1. Declared action set of the controlling agent
- [Declared action set] When the model service in use can call declared actions natively, the controlling agent offers the model its decision actions as natively declared callable actions — one per action the controller may choose at the current stop — instead of asking the model to write one free-text answer naming an operation.
- [Declared action set] The declared set includes the controller's read-only inspection actions and its request for a further page of its paged context, each declared with the information that action needs.
- [Declared action set] The set offered at any point contains only actions the controlling agent may take at that point: never an action owned by another role or stage, and never an action that alters, creates or removes work items or otherwise changes the work.
- [Declared action set] Every declared action states in plain terms what it does and which information it needs, and its declaration carries only role, state, task and constraints — never a concrete case, incident, named service, credential or environment.
- [Declared action set] A model service that can call declared actions natively is offered each decision action the controller may take at the current stop, and its structured choice of that action produces that decision.
- [Declared action set] The same model service is offered the controller's read-only inspection actions and its request for a further page of context, each with the information it needs, and a structured call to any of them is carried out.
- [Declared action set] No declared action at any controller stop belongs to another role or stage or changes the work, judged by test and by review of the declared sets.

### 2. Execution of structured calls and evidence from inspection
- [Execution and evidence] The controlling agent carries out the structured calls the model returns in the order returned and feeds each call's result back into the same exchange, the way the coding agent does.
- [Execution and evidence] An inspection action gives the controller real project evidence — a listing, the text of a file, matches for a search or the outcome of a read-only inspection — and the controller decides from that evidence exactly as it does when the evidence is already in its context.
- [Execution and evidence] A request for a further page of context returns the requested page for the named context item and lets the model continue deciding, with no fixed number of pages and no counter governing how many pages may be requested.
- [Execution and evidence] A model service that returns a structured call for a decision makes the controller take that decision with no free-text answer from the model interpreted as the decision.
- [Execution and evidence] A structured inspection call returns real project evidence into the exchange and the controller decides from it; a structured context-page call returns the requested page and the model continues deciding.

### 3. No re-ask cycling and no new limit on repetition
- [No re-ask cycling and no new limits] When the model service can call declared actions natively, a call-markup answer in free text no longer causes the controller to re-ask the model for a corrected answer: the decision is taken from the structured call. A markup answer arriving from a service without that capability is still asked again as before.
- [No re-ask cycling and no new limits] No hard limit and no counter of repeated actions, repeated attempts or repeated re-asks is introduced that ends the controller's work early; the development loop continues until a decision is reached or a cause the owner already accepts for stopping applies.
- [No re-ask cycling and no new limits] With a capable model service, a markup-formatted free-text answer yields the action from the structured call and no repeated re-ask occurs; with a service without the native capability the existing re-ask on markup is unchanged.
- [No re-ask cycling and no new limits] The controller's behaviour is unchanged by any new cap: repeated inspection calls, repeated context pages and repeated decisions continue to be honoured as long as the exchange runs, judged by test and by review of the change.

### 4. Fallback path and equivalence of outcomes
- [Fallback and equivalence] When the model service cannot call declared actions natively, the controlling agent keeps its current free-text answer path with the same decisions, the same inspection actions and the same context-page requests, and reaches the same outcomes as on the native path.
- [Fallback and equivalence] The same decision expressed as a structured call and as the equivalent free-text answer produces the same controller outcome, including the same follow-up work on the affected task or release.
- [Fallback and equivalence] A model service without the native capability drives every controller outcome the way it does today, and the same decision expressed as a structured call or as the equivalent free-text answer yields the same controller outcome.

### 5. Preservation of existing controller and coding-agent behaviour
- [Preservation] Existing controller behaviour stays in force: every operation and its alias keeps its current meaning, the stop and handover rules are unchanged, recorded product decisions are honoured, instructions given to roles carry no concrete case, and the coding agent behaves as it does today.
- [Preservation] All existing tests of the controlling agent and of the coding agent continue to pass.
- [Preservation] The existing controlling-agent and coding-agent test suite passes without any test being removed, skipped or weakened.
- [Preservation] Existing operations, aliases, stop conditions and handover rules keep their current meaning, and no instruction given to a role gains a concrete case, incident, named service, credential or environment, judged by review.

## End-to-end Scope

—

## Scope Boundaries

- The controlling agent's decision actions declared to the model through the provider's native callable-action capability on the shared foundation.
- The controlling agent's read-only inspection actions and its request for a further page of its paged context, declared and executed the same way.
- Execution of the structured calls the model returns, with each result returned to the same exchange.
- Removal of the re-ask cycle the controller performs when a capable model answers in call markup.
- The existing free-text answer path kept as the fallback for a model service without that capability.
- Unit tests of the controlling agent's decisions, its inspection and context-page requests, the absence of re-ask cycling when native calls are available, and the fallback path.
- Moving the chat agent, the planner, the requirements writer, the auditor, the reviewer, the quality check or any other role onto native declared actions; the chat agent is a separate task on the same foundation and the remaining roles belong to later releases.
- Building or changing the shared foundation itself; it is delivered by its own task and this task consumes it.
- Changing the coding agent's behaviour.
- Removing the free-text answer path for a model service without the native capability.
- Introducing any hard limit or counter of repeated attempts that interrupts the development loop.
- Changing pipeline stages, their owners, the stop conditions, the handover rules or the release policy.
- Real-run proof that no role falls back to markup when native calls are available; that verification belongs to a later release.

## Risks

- This task depends on the shared foundation of the same release being in place; if its contract for declared actions differs, the controlling agent cannot be moved onto it without rework.
- A declared set that is too broad would offer the controller an action another stage owns or an action that changes the work; reviewing each declared set at each stop is the safeguard.
- Making the native path carry every decision could silence the ordinary reply path: the controller's final report and its question to the owner still have to arrive as an ordinary answer.
- The model services used by local and automated runs do not support native declared actions, so those runs exercise the fallback path rather than the native one; the absence of markup fallback with a capable model service can only be confirmed by the later real-run verification.
- If any part of the controller still reads a free-text answer as the decision while the model service can call declared actions, the markup re-ask cycle the owner reported would persist.
- The scripted runs that drive both user surfaces cannot show the native path end to end; the native path is confirmed by unit tests in this task and by real-run verification in a later release.

## Open Questions

- None.

## Assumptions

- The shared foundation for declaring and executing actions per role — already used by the coding agent — is in place before this change, and the controlling agent only extends its use; the capability of the model service is not extended here.
- The controlling agent's existing operation set, its aliases, its paged-context mechanism and its stop and handover rules stay as they are; only how its decision is obtained and executed changes.
- The model services used by local and automated runs in this project do not support native declared actions, so those runs stay on the free-text path.
- The controlling agent only ever reads; it never changes work, so its declared set holds decision actions, read-only inspection actions and context-page requests only.
- Declared action descriptions are written from the controller's role and state alone, so they name no concrete case or service.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — Initial specification of the controlling agent's move onto native declared actions on the shared foundation, for the first release of the three-release work.
- 1.1.0 — Regrouped requirements and acceptance criteria into cohesive work packages, each covering at most four acceptance criteria, and removed implementation wording from the behavioural sections.
- 1.2.0 — Titled every work package and removed remaining implementation wording from requirements, acceptance and constraints.


## Summary

Moved the controlling agent onto native tool calling on the shared action-declaration foundation. The controller now declares its decision actions for the current stop, its read-only inspection actions (list_files, read_file, search_files, run) and its context-page request, offers them to model services that support native tool calling, executes returned calls in order with results fed back into the exchange, and takes its decision from the structured call without parsing free text or re-asking on markup. Model services without native capability keep the existing free-text path unchanged, and both paths build the same controller decision through one shared helper. No new attempt, repetition or re-ask limit was introduced.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/controller.py`
- `tests/test_controller_native.py`

## Commands

- `["git", "status", "--short"]` → exit 0
- `["tail", "-c", "6000", "docs/program/agent/20261215193637_move-the-controlling-agent-onto-native-t.transcript.jsonl"]` → exit 0
- `["git", "log", "--oneline", "-10"]` → exit 0
- `["git", "show", "--stat", "2d45ca0"]` → exit 0
- `["ls", "docs/program/releases"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program/releases/20261215193637_native-tool-calling-for-the-controlling-"]` → exit 1
- `["ls", "docs/program/releases/20261215193040356661_give-every-model-using-agent-native-tool-calling"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller_native", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_controller_native", "tests.test_controller", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller_native"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "--", "src/forgel/controller.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller_native", "tests.test_controller"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller_native"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller_native", "tests.test_controller"]` → exit 0

## Final Test Output

```
.........................................
----------------------------------------------------------------------
Ran 41 tests in 1.248s

OK

```

## Actions

- run: ['git', 'status', '--short'] — see what files the previous attempt changed
- run: ['tail', '-c', '6000', 'docs/program/agent/20261215193637_move-the-controlling-agent-onto-native-t.transcript.jsonl'] — see the last steps of the previous attempt
- bash: grep -c . docs/program/agent/20261215193637_move-the-controlling-agent-onto-native-t.transcript.jsonl; python3 - <<'EOF'
import json
path='docs/program/agent/20261215193637_move-the-controlling-agent-onto-native-t.transcript.jsonl'
for line in open(path):
    try:
        o=json.loads(line)
    except Exception:
        continue
    if o.get('action') in ('edit_file','write_file','done','fail'):
        print(o.get('action'), o.get('path') or o.get('target'))
EOF — check whether the previous attempt made any code edits
- run: ['git', 'log', '--oneline', '-10'] — see recent commits including foundation work
- read_file: src/forgel/native_tools.py
- read_file: src/forgel/controller.py
- read_file: src/forgel/model.py
- read_file: src/forgel/context_window.py
- read_file: src/forgel/repo_tools.py
- read_file: src/forgel/conversation.py
- search_files: complete_with_tools|supports_tools|run_role @ src/forgel
- search_files: context_page|page_request|decide\(|SYSTEM_PROMPT|looks_like_tool_markup @ tests
- read_file: tests/test_controller.py
- read_file: tests/test_native_tools.py
- read_file: src/forgel/coding_agent.py
- search_files: ^TOOL_SPECS|^NATIVE_SYSTEM_PROMPT|def _tool_action|def _tool_specs|^SYSTEM_PROMPT @ src/forgel/coding_agent.py
- search_files: TOOL_SPECS|NATIVE_SYSTEM_PROMPT @ src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_tools.py
- search_files: CONTROLLER_OPERATIONS @ src/forgel
- search_files: STAGE_NOTES|task_failure|release_failed_task|task_progress|stage ==|stage in @ src/forgel/controller.py
- read_file: src/forgel/control_flow.py
- search_files: controller\.decide|from \.controller import|decide\( @ src/forgel
- search_files: def _apply|decision\.operation|decision\.args @ src/forgel
- read_file: src/forgel/planner.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/daemon.py
- search_files: _dependency_decision @ src/forgel/planner.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/release_train.py
- run: ['git', 'show', '--stat', '2d45ca0'] — see the foundation commit contents
- search_files: native_tools|NATIVE_TOOL_INSTRUCTION|run_role\( @ .
- run: ['ls', 'docs/program/releases'] — find the current release plan for context
- search_files: native tool|tool-calling|foundation @ docs/program *.md
- run: ["ls", "docs/program/releases/20261215193040356661_give-every-model-using-agent-native-tool-calling"] — list current release artifacts
- run: ['ls', 'docs/program/specs'] — list specs for this release
- read_file: docs/program/specs/20261215193637_move-the-chat-agent-onto-native-tool-cal.md
- read_file: docs/program/specs/20261215193637_add-a-shared-native-tool-calling-foundat.md
- run: ['ls', 'docs/program/releases/20261215193637_native-tool-calling-for-the-controlling-'] — list release docs
- bash: ls docs/program/releases | tail -5 — list latest release directories
- run: ['ls', 'docs/program/releases/20261215193040356661_give-every-model-using-agent-native-tool-calling'] — list current release artifacts
- read_file: docs/program/releases/20261215193040356661_give-every-model-using-agent-native-tool-calling/plan.md
- read_file: src/forgel/release_train.py
- search_files: if action ==|action in \{ @ src/forgel/release_train.py
- read_file: src/forgel/watchdog.py
- read_file: src/forgel/watchdog.py
- search_files: def repo_path|def detect|def artifact @ src/forgel/layout.py
- read_file: src/forgel/layout.py
- read_file: src/forgel/program_manifest.py
- search_files: def create_project @ src/forgel/projects.py
- read_file: src/forgel/projects.py
- search_files: supports_tools|complete_with_tools @ tests
- read_file: tests/test_coding_agent.py
- edit_file: src/forgel/controller.py — import the shared action declaration foundation
- edit_file: src/forgel/controller.py — add the native-path system prompt for the controller
- edit_file: src/forgel/controller.py — declare controller decision, inspection and context-page actions on the shared foundation
- edit_file: src/forgel/controller.py — give the native path a prompt that asks for a declared action call
- search_files: ^def decide|^def _prompt @ src/forgel/controller.py
- read_file: src/forgel/controller.py
- edit_file: src/forgel/controller.py — add native execution of declared calls and route capable clients onto it
- edit_file: src/forgel/controller.py — build both outcomes through the same decision builder and recorder
- run: ['python3', '-m', 'unittest', 'tests.test_controller'] — verify existing controller tests still pass
- read_file: src/forgel/layout.py
- write_file: tests/test_controller_native.py — add unit tests for the controller's native action declarations, execution, evidence, no re-ask cycling and fallback
- run: ['python3', '-m', 'unittest', 'tests.test_controller_native', '-v'] — run the new controller native tests
- edit_file: tests/test_controller_native.py — allow the shared read-only inspection names while forbidding coder write and control tools
- edit_file: tests/test_controller_native.py — make the stage-ownership assertion clear and direct
- run: ['python3', '-m', 'unittest', 'tests.test_controller_native', 'tests.test_controller', '-v'] — run new and existing controller tests
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent'] — confirm the coding agent's behaviour and tests stay unchanged
- edit_file: tests/test_controller_native.py — verify the native prompt asks for declared action calls instead of free-text JSON
- read_file: Makefile
- run: ['python3', '-m', 'unittest', 'tests.test_controller_native'] — run new controller native tests after adding the prompt test
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — verify the edited modules compile cleanly
- read_file: src/forgel/conversation.py
- run: ['git', 'diff', '--stat'] — check changed file set
- run: ['git', 'diff', '--', 'src/forgel/controller.py'] — review the controller diff for correctness
- edit_file: src/forgel/controller.py — make the completed decision explicit after the loop
- edit_file: tests/test_controller_native.py — keep the test file readable within the project line style
- run: ['python3', '-m', 'unittest', 'tests.test_controller_native', 'tests.test_controller'] — final verification of new and existing controller tests
- edit_file: src/forgel/controller.py — state correctly that only inspection actions are read-only while decision actions are carried out by the runtime
- run: ['python3', '-m', 'unittest', 'tests.test_controller_native'] — final run of the new controller native tests
