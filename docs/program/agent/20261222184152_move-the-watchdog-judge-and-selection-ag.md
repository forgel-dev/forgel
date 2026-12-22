# Agent Run: Move the watchdog judge and selection agent onto native tool calling

- Task: `20261222184152_move-the-watchdog-judge-and-selection-ag`
- Status: `done`
- Repository: `main`
- Steps: 116
- Finished: 2026-12-22T20:59:53+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A selection answer must name an offered candidate and one of the four recorded criteria; an answer with an unoffered candidate or an unrecognisable criterion is answered back and asked again.
- The declared verdict action requires both the alive-or-hung outcome and one reason; the free-text fallback keeps its existing JSON reading.
- The judge's re-ask on an answer without a usable verdict stays at the watch check level with fresh evidence, as documented, rather than looping inside one judge call; the bounded lifetime of one judge call is unchanged and is not a repeat counter.
- The live real-model run evidence across the converted roles is owned by the final proof task of the release, as stated in that sibling specification; this task's proof is the deterministic native-protocol scenario and the unit checks.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 116
- Estimated input tokens (all calls): 20442405
- Provider input/output tokens: 25660981 / 102405
- Provider cache hit/miss tokens: 25364608 / 296373
- Estimated prompt at the end: 304869 tokens
- State: not needed

## Specification (`docs/program/specs/20261222184152_move-the-watchdog-judge-and-selection-ag.md`)

# Task Spec: Move the watchdog judge and selection agent onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the watchdog judge and selection agent onto native tool calling |
| Project | — |
| Task | `20261222184152_move-the-watchdog-judge-and-selection-ag` |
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

The next-release selection agent and the liveness judge still obtain their decisions from a free-text answer that must carry a fixed-form description of the choice. With a model that can act through declared actions this degrades into unstructured action text or a guessed fixed-form answer, and the roles keep re-asking. Both roles must declare the actions allowed at their stage and act on the structured actions the model returns, keeping the free-text path for a model that cannot act through declared actions, while the selection ranking stays exactly as the owner recorded it.

**Outcome:** The selection agent and the liveness judge act through the actions they declare when the model can use declared actions, and reach the same decisions from the free-text answer when it cannot. The selection agent still chooses by dependencies, then direct continuation, then importance of the affected functionality, and finally by the existing queue order, using only the information already recorded on the offered candidates. The judge's alive-or-hung meaning, its re-ask on an answer without a usable verdict and its existing stop after consecutive checks with no answer at all are unchanged. No hard limit or repeat counter is introduced, the existing behaviour of the coding agent, the running controller and the chat agent is untouched, and the declared next-release selection behaviour is demonstrated end to end and fails on a regression to unstructured action text or a fixed-form answer.

## Product Intent

Forgel should speak native tool calling to every model-using role so the model acts through declared, stage-bounded actions instead of inventing markup in prose, while a model without tool support still reaches the same result through the free-text path (D-100, D-102, D-104, D-085). The selection ranking is a recorded owner decision: only what releases and roadmap entries already carry is used, a criterion that cannot be judged does not decide, the next criterion applies, and queue order decides when none applies.

## User Experience

When no release is active and several candidates exist, the selection agent decides through the actions declared to it and the runtime records the chosen candidate and the criterion that decided it, exactly as before. When the liveness judge is asked whether a long call can finish by itself, its verdict arrives as a declared action rather than a fixed-form sentence, and the runtime reacts as before: hung stops the call, alive lets it continue, an answer without a usable verdict is asked again. With a model that cannot use declared actions both roles still reach the same outcomes from a plain answer.

## Roadmap

—

## Goals

- Both the liveness judge and the selection agent declare their stage-valid actions and act on structured actions when the model supports them.
- The free-text path remains a working fallback for both roles.
- The selection ranking stays exactly as the owner recorded it, using only what planned releases and roadmap entries already carry.
- The judge's verdict meaning, its re-ask on a verdict that is not usable and its existing stop for consecutive checks with no answer at all remain unchanged.
- No hard limit or repeat counter is introduced, and the existing behaviour of the coding agent, the running controller and the chat agent stays in force.
- The two roles are demonstrated, including failure when either falls back to unstructured action text or a fixed-form answer while declared actions are available.

## Non-Goals

- Introducing any hard limit, attempt limit or repeat counter that interrupts the development loop.
- Changing the existing declared-action behaviour of the coding agent, the running controller or the chat agent.
- Adding information to planned releases or roadmap entries so a criterion becomes judgeable when the recorded information cannot decide it.
- Changing which candidates the selection stage offers, what happens to a roadmap entry that becomes the active release, or when the planned version is calculated.
- Changing the watchdog's verdict meaning, its re-ask behaviour or the count of consecutive answers with no answer at all beyond moving the judge onto declared actions.
- Converting any other model-using role in this work.
- Requiring any check that reads a documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Native tool calling must cover every remaining model-using role by analogy with the coding agent: each role declares the actions allowed at its stage through the native tool API and executes structured calls, with the free-text fallback kept; the watchdog judge and the selection agent are named among those roles; a real run and an end-to-end check must prove no role falls back to tool markup or fixed text when native tools are available and fail on regression; no hard limit or retry counter that interrupts the development loop may be introduced; the existing native paths of the coding agent, controller and chat agent stay in force. | D-104, docs/program/decisions.md |
| — | Every model-using agent uses native tool calling by analogy with the coding agent: roles declare their tools through the native tool-calling capability and execute structured tool calls instead of text markup, and no hard limit or counter of repeated attempts that interrupts the development loop may be introduced. | D-102 and D-100, docs/program/decisions.md |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085, docs/program/decisions.md |
| — | Next-release selection: when no release is active inspect pending planned releases and never-planned roadmap entries, do nothing when there are none, select a single candidate automatically, and for several candidates let the selection agent choose by dependency-free first, direct continuation second, importance of the affected functionality third, otherwise the existing queue order; the chosen candidate and the criterion that decided it are recorded. | D-089, docs/program/decisions.md |
| — | Owner answer to recorded question q-f651bc460810, option 'Only what is already recorded (fall back when unrecorded)': the selection criteria use only the dependencies, continuation and importance information that releases and roadmap entries already carry; a criterion that cannot be evaluated from that recorded information does not decide and the next criterion in the order decides; if none applies, the existing queue order decides. | Recorded question q-f651bc460810 and the owner's recorded answer, plan notes of this task |
| — | Watchdog: an invalid answer without a valid verdict is re-asked until a correct verdict is obtained; only a total absence of an answer is counted, and after five consecutive calls without an answer the process stops; the behaviour is identical whichever path performs the check. | D-133, D-134, D-135, docs/program/decisions.md |
| — | End-to-end rules are binding: every scenario has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios or related groups, a disproportionate reset cost being a reason to change the approach. | D-122, docs/program/decisions.md |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123, docs/program/decisions.md |

## Functional Requirements

- **FR-1**: When the model can act through actions declared to it, the selection agent declares only the actions valid at its stage — choosing exactly one of the offered candidates and stating the criterion that decided the choice — and acts on the structured choice it receives instead of requiring a choice written in a fixed form in free text.
- **FR-2**: The selection agent never offers itself an action that invents, adds, removes or alters a candidate; an action naming anything other than one of the offered candidates is answered back as a failed action and no choice is recorded from it.
- **FR-3**: When the model cannot act through declared actions, the selection agent reaches the same choice, criterion and reason from its free-text answer, and an answer carrying no usable choice is asked again.
- **FR-4**: The selection choice is decided only from the dependency, continuation and importance information already recorded on the offered candidates; a criterion that cannot be judged from that recorded information does not decide and the next criterion in the order applies; when no criterion applies, the existing queue order decides.
- **FR-5**: A recorded selection names the chosen candidate and the criterion that decided it, and a choice made through a declared action is recorded exactly as a choice made from a free-text answer, including the order in which the candidates were offered.
- **FR-6**: When the model can act through actions declared to it, the liveness judge declares only the actions valid at its stage — reading the evidence it was given and stating its single verdict — and acts on the structured actions it receives instead of requiring the verdict written in a fixed form in free text.
- **FR-7**: The judge's verdict arrives as a declared verdict action carrying the alive-or-hung outcome and one reason; both outcomes keep the meaning they have today and the runtime's reaction to each is unchanged.
- **FR-8**: An action the judge did not declare is answered back as a failed action and never executed, and a reply that carries unstructured action text instead of a declared action is asked again instead of being accepted as a verdict.
- **FR-9**: When the model cannot act through declared actions, the judge reaches the same verdict from its free-text answer; an answer carrying no usable verdict is asked again and never counted as a failure of the judgement, and only consecutive checks with no answer at all end the watch under the existing behaviour.
- **FR-10**: Neither role introduces a hard limit, attempt limit or repeat counter that interrupts the development loop.
- **FR-11**: The existing behaviour of the coding agent, the running controller and the chat agent is unchanged.
- **FR-12**: Each of the two roles is demonstrated for the declared-action path, the free-text path, the rejection of an action or candidate that was not offered, and the stage-bounded declaration of actions.
- **FR-13**: The next-release selection behaviour is demonstrated end to end and chooses the same candidate by the same criterion on the declared-action path, and a run in which either role falls back to unstructured action text or to a choice written in a fixed form in free text while declared actions are available fails the check.

## User Stories

- As the owner I want the selection agent to decide through the actions declared to it and still pick by dependencies, continuation, importance and finally queue order from what the candidates already record, so a model cannot silently invent a different ranking.
- As the owner I want the liveness judge to give its alive-or-hung verdict as a declared action while a model without that support still reaches the same verdict in free text, so long calls are stopped or kept for the same reasons as today.
- As the owner I want any regression that returns either role to unstructured action text or a fixed-form answer, while declared actions are available, to fail the checks, so this conversion cannot quietly rot.

## Acceptance Criteria

- **AC-1**: With a model that can act through declared actions, the selection agent's choice arrives as a declared action and the recorded selection names the chosen candidate and the deciding criterion; no fixed-form answer in free text is required or accepted.
- **AC-2**: An action naming a candidate that was never offered is answered back as a failed action, the offered candidates are unchanged, and no selection is recorded from that action.
- **AC-3**: With a model that cannot act through declared actions, the same candidate, criterion and reason are recorded from the free-text answer, and an answer carrying no usable choice is asked again instead of accepted.
- **AC-4**: A recorded selection names the criterion that decided it: dependency, continuation or importance when the recorded information decided it, the next criterion when the earlier one could not be judged from that information, and queue order together with the first candidate in queue order when no criterion applied.
- **AC-5**: The recorded selection is the same whether the choice arrived as a declared action or as a free-text answer, including the chosen candidate, the deciding criterion and the offered order of the candidates.
- **AC-6**: With a model that can act through declared actions the judge states its verdict as a declared verdict action, and the alive-or-hung outcome with its reason reaches the runtime unchanged.
- **AC-7**: Only the actions valid at the judge's stage are offered to it; an action it did not declare is answered back as a failed action and never executed, and unstructured action text instead of a declared action is asked again.
- **AC-8**: With a model that cannot act through declared actions the judge's verdict is read from the free-text answer with the same meaning, and an answer without a usable verdict is asked again and never recorded as a verdict.
- **AC-9**: Neither role adds a hard limit or repeat counter, the existing re-ask on an answer without a usable verdict stays in force, and only consecutive checks with no answer at all still end the watch after the existing number of such checks.
- **AC-10**: The coding agent, the running controller and the chat agent keep their existing behaviour, shown by that behaviour remaining unchanged.
- **AC-11**: Both roles are shown to work on the declared-action path, on the free-text path, against an action or candidate that was not offered, and to offer only the actions valid at their stage.
- **AC-12**: The declared next-release selection behaviour passes and records the same chosen candidate and criterion as before; a run in which either role falls back to unstructured action text or a fixed-form answer while declared actions are available turns the check red.

## Work Packages

### 1. Selection agent acts through declared stage-bounded actions
- When the model can act through actions declared to it, the selection agent declares only the actions valid at its stage — choosing exactly one of the offered candidates and stating the criterion that decided the choice — and acts on the structured choice it receives instead of requiring a choice written in a fixed form in free text.
- The selection agent never offers itself an action that invents, adds, removes or alters a candidate; an action naming anything other than one of the offered candidates is answered back as a failed action and no choice is recorded from it.
- With a model that can act through declared actions, the selection agent's choice arrives as a declared action and the recorded selection names the chosen candidate and the deciding criterion; no fixed-form answer in free text is required or accepted.
- An action naming a candidate that was never offered is answered back as a failed action, the offered candidates are unchanged, and no selection is recorded from that action.

### 2. Selection agent fallback, recorded ranking and recorded choice
- When the model cannot act through declared actions, the selection agent reaches the same choice, criterion and reason from its free-text answer, and an answer carrying no usable choice is asked again.
- The selection choice is decided only from the dependency, continuation and importance information already recorded on the offered candidates; a criterion that cannot be judged from that recorded information does not decide and the next criterion in the order applies; when no criterion applies, the existing queue order decides.
- A recorded selection names the chosen candidate and the criterion that decided it, and a choice made through a declared action is recorded exactly as a choice made from a free-text answer, including the order in which the candidates were offered.
- With a model that cannot act through declared actions, the same candidate, criterion and reason are recorded from the free-text answer, and an answer carrying no usable choice is asked again instead of accepted.
- A recorded selection names the criterion that decided it: dependency, continuation or importance when the recorded information decided it, the next criterion when the earlier one could not be judged from that information, and queue order together with the first candidate in queue order when no criterion applied.
- The recorded selection is the same whether the choice arrived as a declared action or as a free-text answer, including the chosen candidate, the deciding criterion and the offered order of the candidates.

### 3. Liveness judge acts through declared stage-bounded actions
- When the model can act through actions declared to it, the liveness judge declares only the actions valid at its stage — reading the evidence it was given and stating its single verdict — and acts on the structured actions it receives instead of requiring the verdict written in a fixed form in free text.
- The judge's verdict arrives as a declared verdict action carrying the alive-or-hung outcome and one reason; both outcomes keep the meaning they have today and the runtime's reaction to each is unchanged.
- An action the judge did not declare is answered back as a failed action and never executed, and a reply that carries unstructured action text instead of a declared action is asked again instead of being accepted as a verdict.
- With a model that can act through declared actions the judge states its verdict as a declared verdict action, and the alive-or-hung outcome with its reason reaches the runtime unchanged.
- Only the actions valid at the judge's stage are offered to it; an action it did not declare is answered back as a failed action and never executed, and unstructured action text instead of a declared action is asked again.
- With a model that cannot act through declared actions the judge's verdict is read from the free-text answer with the same meaning, and an answer without a usable verdict is asked again and never recorded as a verdict.

### 4. Liveness judge fallback, unchanged limits and preserved existing roles
- When the model cannot act through declared actions, the judge reaches the same verdict from its free-text answer; an answer carrying no usable verdict is asked again and never counted as a failure of the judgement, and only consecutive checks with no answer at all end the watch under the existing behaviour.
- Neither role introduces a hard limit, attempt limit or repeat counter that interrupts the development loop.
- The existing behaviour of the coding agent, the running controller and the chat agent is unchanged.
- Neither role adds a hard limit or repeat counter, the existing re-ask on an answer without a usable verdict stays in force, and only consecutive checks with no answer at all still end the watch after the existing number of such checks.
- The coding agent, the running controller and the chat agent keep their existing behaviour, shown by that behaviour remaining unchanged.
- Both roles are shown to work on the declared-action path, on the free-text path, against an action or candidate that was not offered, and to offer only the actions valid at their stage.

### 5. Demonstration of both roles and of the selection choice
- Each of the two roles is demonstrated for the declared-action path, the free-text path, the rejection of an action or candidate that was not offered, and the stage-bounded declaration of actions.
- The next-release selection behaviour is demonstrated end to end and chooses the same candidate by the same criterion on the declared-action path, and a run in which either role falls back to unstructured action text or to a choice written in a fixed form in free text while declared actions are available fails the check.
- The declared next-release selection behaviour passes and records the same chosen candidate and criterion as before; a run in which either role falls back to unstructured action text or a fixed-form answer while declared actions are available turns the check red.

## End-to-end Scope

—

## Scope Boundaries

- Moving the liveness judge onto declared actions and structured verdicts, keeping the free-text path as fallback.
- Moving the next-release selection agent onto declared actions and structured choices, keeping the free-text path as fallback.
- Keeping the selection ranking (dependency, continuation, importance, then existing queue order) decided only from what planned releases and roadmap entries already record.
- Keeping the judge's verdict meaning, its re-ask on an answer without a usable verdict and the existing stop after consecutive checks with no answer at all.
- Demonstrating both roles, including failure on a regression to unstructured action text or a fixed-form answer when declared actions are available.
- Introducing any hard limit, attempt limit or repeat counter that interrupts the development loop.
- Changing the existing declared-action behaviour of the coding agent, the running controller or the chat agent.
- Adding information to planned releases or roadmap entries so a criterion becomes judgeable when the recorded information cannot decide it.
- Changing which candidates the selection stage offers, what happens to a roadmap entry that becomes the active release, or when the planned version is calculated.
- Changing the watchdog's verdict meaning, its re-ask behaviour or the count of consecutive answers with no answer at all beyond moving the judge onto declared actions.
- Converting any other model-using role in this work.
- Requiring any check that reads a documentation text.

## Risks

- The liveness judge has no end-to-end scenario of its own in the declared program set; its declared-action path is shown by its own checks and by the recorded real-model run, while the selection agent is shown end to end. The gap is recorded honestly rather than claimed as covered.
- A declared-action path could let the model weigh information the candidates do not carry, which would break the owner's recorded ranking; the declaration and the accepted arguments must keep the choice grounded in what the candidates already record.
- Another task of the same release reworks the watchdog's verdict and counter behaviour; changing how the judge reads its verdict in parallel risks conflicting edits or re-opening a settled decision.
- The selection end-to-end run drives the model through the offline setup; if that setup does not present a model supporting declared actions, the run would pass on the free-text path and would not prove the declared-action path.
- A model that keeps answering without a usable verdict could loop; the owner's decision excludes a counter for that case, so only the existing stop for consecutive checks with no answer at all ends it.
- Declaring more than the stage allows would invite actions the role must refuse; each such action must be answered back as failed without recording a decision.

## Open Questions

- None.

## Assumptions

- The foundation for declared actions and structured calls delivered by earlier releases is reused; no new foundation is built.
- A model that cannot act through declared actions is one that reports no support for them; the free-text path serves it.
- The information a selection criterion may use is what planned releases and roadmap entries already record — dependencies, continuation information and importance of the affected functionality; no new information is added to candidates.
- The role names in the request map to the existing liveness judge and the existing next-release selection agent of the engine.
- The proof that no role falls back to unstructured action text includes a run against the configured real model, recorded as evidence in the task report.
- The next-release selection end-to-end run drives the model through the engine's offline model setup, so its proof of the declared-action path depends on that setup presenting a model that supports declared actions.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification.
- 1.1.0 — split into work packages of at most four acceptance criteria and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — corrected the work package acceptance indices so every criterion is covered once and no index falls outside the acceptance list.
- 1.3.0 — reworded a user story to state the outcome without implementation wording.


## Summary

Moved the next-release selection agent and the liveness judge onto native tool calling.

- Selection agent (`src/forgel/selection.py`): declares one stage-bounded `select` action (candidate, criterion, reason) and runs through the shared native decision foundation; returned calls are validated against the offered candidates and the canonical criteria, unoffered candidates and out-of-stage actions are answered back as failed actions, and markup or fixed-form answers are asked again while native calls are available. A model without native support reaches the same recorded selection from its free-text answer and is asked again on an unusable choice. Recorded selections are unchanged (chosen candidate, criterion, reason, offered order, source, activation).
- Liveness judge (`src/forgel/watchdog.py`): declares only its stage actions (the five evidence inspections plus the `verdict` decision action) through the shared declaration; the verdict and its one reason are read from the structured action, undeclared or malformed calls get a failed result and are never executed, and markup/fixed JSON text is not accepted as a verdict on the native path. The bounded-lifetime check remains, no round counter remains, and the text fallback and the existing watch-level re-ask / consecutive-no-answer counting are unchanged.
- Tests: added `tests/test_watchdog_selection_native.py` covering both roles on the native path, free-text fallback, rejected out-of-stage actions and unoffered candidates, no-counter repetition, preserved verdict meaning and existing role declarations, plus a regression check that a free-text fallback turns the selection e2e scenario red. Updated two existing selection tests to the required ask-again behaviour.
- End-to-end: added the declared `selection_declared_action` scenario to `tests/e2e/run_planner_gates_native_e2e.py` (real engine selection stage through the local native-protocol model stand-in, re-ask on markup/fixed text, refused foreign action and unoffered candidate, same record on native and free-text paths), declared it in `environment.yaml`, and updated the e2e README. Verified locally: the new scenario passes; the existing `selection_multi_releases` scenario still passes on the bridge text path.

Test command runs the new and affected unit modules (98 tests, all passing).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `src/forgel/selection.py`
- `src/forgel/watchdog.py`
- `tests/e2e/README.md`
- `tests/e2e/run_planner_gates_native_e2e.py`
- `tests/test_next_release_selection.py`
- `tests/test_watchdog_selection_native.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["ls", "tests/e2e"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_next_release_selection", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog_selection_native", "-q"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=selection_declared_action", "PYTHONPATH=src", "python3", "tests/e2e/run_planner_gates_native_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog_selection_native", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog", "tests.test_next_release_selection", "tests.test_release_selection_gate", "tests.test_watchdog_selection_native", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_native_tools", "tests.test_coding_agent", "tests.test_controller_native", "tests.test_agent_native", "-q"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=selection_multi_releases", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.DeclaredE2ETest", "tests.test_e2e.NativeGateScenarioTest", "-q"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=selection_declared_action", "PYTHONPATH=src", "python3", "tests/e2e/run_planner_gates_native_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog_selection_native", "tests.test_next_release_selection", "tests.test_watchdog", "tests.test_release_selection_gate", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog_selection_native", "tests.test_next_release_selection", "tests.test_watchdog", "tests.test_release_selection_gate"]` → exit 0

## Final Test Output

```
running tests.test_watchdog_selection_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force", "type": "test_start"}
passed tests.test_watchdog_selection_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000511, "status": "passed", "test": "tests.test_watchdog_selection_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_a_fallback_to_free_text_while_native_is_available_is_red", "type": "test_start"}
running tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_a_fallback_to_free_text_while_native_is_available_is_red
passed tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_a_fallback_to_free_text_while_native_is_available_is_red (1.571s)
FORGEL_TEST_EVENT {"duration": 1.570714, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_a_fallback_to_free_text_while_native_is_available_is_red", "type": "test_finish"}
running tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_the_selection_scenario_is_declared_in_the_e2e_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_the_selection_scenario_is_declared_in_the_e2e_set", "type": "test_start"}
passed tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_the_selection_scenario_is_declared_in_the_e2e_set (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019843, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_the_selection_scenario_is_declared_in_the_e2e_set", "type": "test_finish"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_declaration_offers_only_selection_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_declaration_offers_only_selection_stage_actions", "type": "test_start"}
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_declaration_offers_only_selection_stage_actions (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014021, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_declaration_offers_only_selection_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_native_and_text_paths_record_the_same_selection", "type": "test_start"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_native_and_text_paths_record_the_same_selection
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_native_and_text_paths_record_the_same_selection (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040645, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_native_and_text_paths_record_the_same_selection", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_native_call_is_executed_and_free_text_is_ignored", "type": "test_start"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_native_call_is_executed_and_free_text_is_ignored
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_native_call_is_executed_and_free_text_is_ignored (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019227, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_native_call_is_executed_and_free_text_is_ignored", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_start"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017534, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_finish"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_no_counter_stops_repeated_unusable_native_answers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_start"}
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_no_counter_stops_repeated_unusable_native_answers (0.019s)
FORGEL_TEST_EVENT {"duration": 0.01943, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_finish"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_out_of_stage_action_is_answered_back_and_never_executed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_out_of_stage_action_is_answered_back_and_never_executed", "type": "test_start"}
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_out_of_stage_action_is_answered_back_and_never_executed (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019628, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_out_of_stage_action_is_answered_back_and_never_executed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_text_answers_without_a_usable_choice_are_asked_again", "type": "test_start"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_text_answers_without_a_usable_choice_are_asked_again
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_text_answers_without_a_usable_choice_are_asked_again (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018468, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_text_answers_without_a_usable_choice_are_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_start"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_text_path_for_a_service_without_native_support
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_text_path_for_a_service_without_native_support (0.017s)
FORGEL_TEST_EVENT {"duration": 0.01745, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_finish"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_declaration_offers_only_judge_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_declaration_offers_only_judge_stage_actions", "type": "test_start"}
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_declaration_offers_only_judge_stage_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000245, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_declaration_offers_only_judge_stage_actions", "type": "test_finish"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_alive_verdict_keeps_its_meaning
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_alive_verdict_keeps_its_meaning", "type": "test_start"}
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_alive_verdict_keeps_its_meaning (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000389, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_alive_verdict_keeps_its_meaning", "type": "test_finish"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_verdict_action_states_the_verdict_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_verdict_action_states_the_verdict_unchanged", "type": "test_start"}
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_verdict_action_states_the_verdict_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000316, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_verdict_action_states_the_verdict_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_no_counter_stops_repeated_unusable_native_replies", "type": "test_start"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_no_counter_stops_repeated_unusable_native_replies
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_no_counter_stops_repeated_unusable_native_replies (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002197, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_no_counter_stops_repeated_unusable_native_replies", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_out_of_stage_and_invalid_calls_are_answered_back", "type": "test_start"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_out_of_stage_and_invalid_calls_are_answered_back
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_out_of_stage_and_invalid_calls_are_answered_back (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000559, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_out_of_stage_and_invalid_calls_are_answered_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_repeated_text_answers_without_a_verdict_never_stop_a_command", "type": "test_start"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_repeated_text_answers_without_a_verdict_never_stop_a_command
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_repeated_text_answers_without_a_verdict_never_stop_a_command (0.910s)
FORGEL_TEST_EVENT {"duration": 0.910166, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_repeated_text_answers_without_a_verdict_never_stop_a_command", "type": "test_finish"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_markup_or_fixed_json_is_not_accepted_as_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_markup_or_fixed_json_is_not_accepted_as_a_verdict", "type": "test_start"}
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_markup_or_fixed_json_is_not_accepted_as_a_verdict (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000785, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_markup_or_fixed_json_is_not_accepted_as_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_start"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_path_for_a_service_without_native_support
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_path_for_a_service_without_native_support (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000293, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_finish"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_the_converted_judge_stopped_a_hung_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_the_converted_judge_stopped_a_hung_command", "type": "test_start"}
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_the_converted_judge_stopped_a_hung_command (0.417s)
FORGEL_TEST_EVENT {"duration": 0.416797, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_the_converted_judge_stopped_a_hung_command", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_a_choice_outside_the_offered_candidates_is_never_applied
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_a_choice_outside_the_offered_candidates_is_never_applied", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_a_choice_outside_the_offered_candidates_is_never_applied (0.022s)
FORGEL_TEST_EVENT {"duration": 0.02158, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_a_choice_outside_the_offered_candidates_is_never_applied", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_a_roadmap_entry_whose_planning_fails_stays_on_the_roadmap", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_a_roadmap_entry_whose_planning_fails_stays_on_the_roadmap
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_a_roadmap_entry_whose_planning_fails_stays_on_the_roadmap (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049505, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_a_roadmap_entry_whose_planning_fails_stays_on_the_roadmap", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_happens_once_and_survives_a_restart
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_happens_once_and_survives_a_restart", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_happens_once_and_survives_a_restart (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066121, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_happens_once_and_survives_a_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_keeps_other_entries_candidates_and_existing_tasks", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_keeps_other_entries_candidates_and_existing_tasks
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_keeps_other_entries_candidates_and_existing_tasks (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067213, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_keeps_other_entries_candidates_and_existing_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_activates_a_single_roadmap_entry_on_start", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_activates_a_single_roadmap_entry_on_start
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_activates_a_single_roadmap_entry_on_start (0.081s)
FORGEL_TEST_EVENT {"duration": 0.081152, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_activates_a_single_roadmap_entry_on_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selection_runs_after_an_active_release_reaches_its_end", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selection_runs_after_an_active_release_reaches_its_end
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selection_runs_after_an_active_release_reaches_its_end (0.026s)
running tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selects_a_single_planned_release_on_start
FORGEL_TEST_EVENT {"duration": 0.026287, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selection_runs_after_an_active_release_reaches_its_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selects_a_single_planned_release_on_start", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selects_a_single_planned_release_on_start (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024367, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selects_a_single_planned_release_on_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_start_selects_nothing_when_no_candidate_exists", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_start_selects_nothing_when_no_candidate_exists
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_start_selects_nothing_when_no_candidate_exists (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015136, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_start_selects_nothing_when_no_candidate_exists", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_starts_no_work_when_the_agent_names_no_offered_candidate", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_starts_no_work_when_the_agent_names_no_offered_candidate
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_starts_no_work_when_the_agent_names_no_offered_candidate (0.028s)
FORGEL_TEST_EVENT {"duration": 0.02839, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_starts_no_work_when_the_agent_names_no_offered_candidate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_no_candidates_selects_nothing_and_starts_no_work", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_no_candidates_selects_nothing_and_starts_no_work
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_no_candidates_selects_nothing_and_starts_no_work (0.016s)
running tests.test_next_release_selection.NextReleaseSelectionTest.test_only_pending_planned_releases_and_unplanned_roadmap_entries_are_candidates
FORGEL_TEST_EVENT {"duration": 0.015993, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_no_candidates_selects_nothing_and_starts_no_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_only_pending_planned_releases_and_unplanned_roadmap_entries_are_candidates", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_only_pending_planned_releases_and_unplanned_roadmap_entries_are_candidates (0.035s)
FORGEL_TEST_EVENT {"duration": 0.034689, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_only_pending_planned_releases_and_unplanned_roadmap_entries_are_candidates", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_process_model_names_the_selection_stage_runner_and_owner", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_process_model_names_the_selection_stage_runner_and_owner
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_process_model_names_the_selection_stage_runner_and_owner (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014556, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_process_model_names_the_selection_stage_runner_and_owner", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_recorded_selection_names_the_candidate_and_criterion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_recorded_selection_names_the_candidate_and_criterion", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_recorded_selection_names_the_candidate_and_criterion (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060405, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_recorded_selection_names_the_candidate_and_criterion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_several_candidates_use_the_selection_agent_in_priority_order", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_several_candidates_use_the_selection_agent_in_priority_order
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_several_candidates_use_the_selection_agent_in_priority_order (0.028s)
FORGEL_TEST_EVENT {"duration": 0.028362, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_several_candidates_use_the_selection_agent_in_priority_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_several_never_planned_roadmap_entries_use_the_selection_agent", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_several_never_planned_roadmap_entries_use_the_selection_agent
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_several_never_planned_roadmap_entries_use_the_selection_agent (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058087, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_several_never_planned_roadmap_entries_use_the_selection_agent", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_single_planned_release_is_selected_without_a_model
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_single_planned_release_is_selected_without_a_model", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_single_planned_release_is_selected_without_a_model (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019736, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_single_planned_release_is_selected_without_a_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_single_roadmap_entry_is_activated_and_consumed", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_single_roadmap_entry_is_activated_and_consumed
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_single_roadmap_entry_is_activated_and_consumed (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066272, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_single_roadmap_entry_is_activated_and_consumed", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_active
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_active", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_active (0.025s)
running tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_paused
FORGEL_TEST_EVENT {"duration": 0.024995, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_paused", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_paused (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022986, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_paused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_alone_select_nothing", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_alone_select_nothing
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_alone_select_nothing (0.016s)
running tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_do_not_select_and_are_retried
FORGEL_TEST_EVENT {"duration": 0.016386, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_alone_select_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_do_not_select_and_are_retried", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_do_not_select_and_are_retried (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018324, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_do_not_select_and_are_retried", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000491, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001168, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000436, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000344, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.177s)
FORGEL_TEST_EVENT {"duration": 0.176618, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.185s)
FORGEL_TEST_EVENT {"duration": 0.185152, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000666, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000301, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000451, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000323, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.264s)
FORGEL_TEST_EVENT {"duration": 0.264094, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.523s)
FORGEL_TEST_EVENT {"duration": 0.52281, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.745s)
FORGEL_TEST_EVENT {"duration": 0.745085, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.116s)
FORGEL_TEST_EVENT {"duration": 0.115764, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.414s)
FORGEL_TEST_EVENT {"duration": 0.413758, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.772s)
FORGEL_TEST_EVENT {"duration": 0.771784, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.627s)
FORGEL_TEST_EVENT {"duration": 0.627077, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked (0.235s)
FORGEL_TEST_EVENT {"duration": 0.235269, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (0.807s)
FORGEL_TEST_EVENT {"duration": 0.807207, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.733s)
FORGEL_TEST_EVENT {"duration": 0.732655, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.730s)
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
FORGEL_TEST_EVENT {"duration": 0.72961, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.674s)
FORGEL_TEST_EVENT {"duration": 0.674408, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.530s)
FORGEL_TEST_EVENT {"duration": 0.529946, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.092s)
FORGEL_TEST_EVENT {"duration": 1.092468, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.216s)
FORGEL_TEST_EVENT {"duration": 1.216217, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.258s)
FORGEL_TEST_EVENT {"duration": 0.257601, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.412s)
FORGEL_TEST_EVENT {"duration": 0.412003, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.731s)
FORGEL_TEST_EVENT {"duration": 0.730623, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.129s)
FORGEL_TEST_EVENT {"duration": 0.128869, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.416s)
FORGEL_TEST_EVENT {"duration": 0.416298, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.410s)
FORGEL_TEST_EVENT {"duration": 0.409956, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.410s)
FORGEL_TEST_EVENT {"duration": 0.409846, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.618s)
FORGEL_TEST_EVENT {"duration": 0.617804, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.406s)
FORGEL_TEST_EVENT {"duration": 0.405782, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.633s)
FORGEL_TEST_EVENT {"duration": 0.633088, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.426s)
FORGEL_TEST_EVENT {"duration": 0.425509, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.624s)
FORGEL_TEST_EVENT {"duration": 0.623783, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (0.983s)
FORGEL_TEST_EVENT {"duration": 0.982606, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.253s)
FORGEL_TEST_EVENT {"duration": 0.25343, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.119s)
FORGEL_TEST_EVENT {"duration": 0.118734, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt", "type": "test_start"}
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000117, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt", "type": "test_finish"}
running tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt", "type": "test_start"}
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000123, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description", "type": "test_start"}
running tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description (0.000s)
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate", "type": "test_start"}
running tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000116, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate", "type": "test_finish"}
running tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one", "type": "test_start"}
passed tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one (0.000s)
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one", "type": "test_finish"}
running tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first", "type": "test_finish"}
passed tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie", "type": "test_start"}
passed tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next
passed tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next (0.000s)
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie", "type": "test_finish"}
running tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie
passed tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie (0.000s)
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00026, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable", "type": "test_finish"}
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001564, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001027, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours", "type": "test_finish"}
running tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00011, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
running tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
running tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000132, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.000s)

----------------------------------------------------------------------
Ran 98 tests in 20.534s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 98, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: selection", "path": "src/forgel @ . — locate selection agent code
- search_files: watchdog @ src/forgel — locate watchdog judge code
- search_files: next_release|selection|select_candidate @ src/forgel *.py — locate selection agent
- run: ['ls', 'src/forgel'] — list engine modules
- read_file: src/forgel/native_tools.py — read native tool calling foundation
- read_file: src/forgel/selection.py — read selection agent implementation
- search_files: def |class |complete\(|verdict|Diagnoser @ src/forgel/watchdog.py — map watchdog judge structure
- read_file: src/forgel/watchdog.py — read watchdog verdict types and prompt
- read_file: src/forgel/watchdog.py — read Diagnoser implementation
- read_file: src/forgel/watchdog.py — read judge client wrapper
- read_file: src/forgel/watchdog.py — read watch_process loop
- read_file: src/forgel/watchdog.py — read guarded model call judge path
- run: ['ls', 'tests'] — list test modules
- search_files: run_decision|ActionDeclaration|DecisionRule @ src/forgel *.py — see existing migrated roles
- search_files: def test_|class  @ tests/test_next_release_selection.py — outline selection tests
- read_file: tests/test_next_release_selection.py — read test setup and helpers
- read_file: tests/test_release_selection_gate.py — read selection gate tests (likely e2e/regression check)
- read_file: tests/test_next_release_selection.py — read selection model-path tests
- search_files: def test_|class  @ tests/test_watchdog.py — outline watchdog tests
- search_files: supports_tools|complete_with_tools|class ScriptedModelClient|class ToolReply|tool_calls @ src/forgel/model.py — understand model client tool support
- search_files: _selection_response|offered_candidates|selection_multi_releases|def choose_offered|criterion @ tests/e2e/run_release_session_e2e.py — inspect e2e selection behaviour
- read_file: src/forgel/model.py — read complete_with_tools on client
- read_file: src/forgel/model.py — read ToolCall and ModelReply
- read_file: src/forgel/model.py — read ScriptedModelClient
- read_file: tests/e2e/run_release_session_e2e.py — read e2e model server bridge
- read_file: tests/e2e/run_release_session_e2e.py — read e2e selection response helpers
- read_file: src/forgel/model.py — read BridgeModelClient tool support
- read_file: tests/e2e/run_release_session_e2e.py — read selection scenario runner
- read_file: src/forgel/model.py — read bridge tool support and adapters
- search_files: tool_calls|supports_tools|tools @ tests/e2e/run_release_session_e2e.py — see how e2e drives native tool roles
- search_files: supports_tools|complete_with_tools|tool_calls @ tests/e2e *.py — find e2e tool-capable model setup
- read_file: environment.yaml — read declared e2e commands and scenarios
- run: ['ls', 'tests/e2e'] — list e2e scripts
- read_file: tests/e2e/run_planner_gates_native_e2e.py — read native gate e2e pattern
- search_files: planner_gates_native|run_planner_gates_native @ tests — find tests referencing native e2e script
- read_file: tests/e2e/run_planner_gates_native_e2e.py — read stub service and scenario checks
- read_file: tests/test_e2e.py — read e2e driver tests
- search_files: native|fallback|fixed-form|text_reply @ tests/test_native_tools.py — read native tools foundation tests
- read_file: tests/e2e/run_planner_gates_native_e2e.py — read main/report section of native e2e
- run: ['ls', 'docs/program/specs'] — list specs to see sibling tasks in this release
- read_file: docs/program/specs/20261222184152_prove-in-a-real-run-and-an-end-to-end-ch.md — read sibling proof task scope
- read_file: docs/program/specs/20261222184152_move-the-quality-check-and-completeness-.md — compare sibling conversion spec e2e expectations
- read_file: src/forgel/repo_init.py — read a migrated decision role pattern
- read_file: src/forgel/dependencies.py — read another decision declaration
- read_file: src/forgel/dependencies.py — read decision rule and invocation pattern
- run: ["git", "status", "--short"] — check whether previous attempt left changes
- search_files: run_decision|ActionDeclaration|complete_with_tools|supports_tools|DECLARATION|def .*declaration @ src/forgel/task_review.py — see converted reviewer role pattern
- search_files: run_decision|DecisionRule|from_call|from_text|complete\(|complete_with_tools @ src/forgel/verdict_gate.py — see verified single-decision conversion
- search_files: run_decision|DecisionRule|from_call|from_text @ src/forgel/adopt_layout.py — see adoption layout conversion
- read_file: src/forgel/adopt_layout.py — read adopt layout decision flow
- search_files: re-ask|asked again|again|fallback|unsupported|tool_calls|native @ tests/test_adoption_init_dependency_native.py — see tests for converted single-decision roles
- run: ['ls', 'tests'] — verify tests dir listing
- read_file: tests/test_adoption_init_dependency_native.py — read native role test conventions
- search_files: def looks_like_tool_markup|def json_objects|def first_object @ src/forgel/model_output.py — read markup detection helpers
- read_file: tests/test_watchdog.py — read watchdog test harness
- read_file: tests/test_watchdog.py — read Diagnoser tests
- read_file: src/forgel/model_output.py — read tool markup detection
- search_files: JUDGE_PROMPT|JUDGE_TOOLS|_with_tools|_tool_result|_verdict\( @ . — find references to judge internals
- read_file: src/forgel/watchdog.py — read watchdog constants and timings
- read_file: tests/test_adoption_init_dependency_native.py — read existing declarations test
- read_file: tests/test_watchdog.py — read re-ask and counter tests
- read_file: tests/e2e/run_release_session_e2e.py — read selection scenario setup/run
- search_files: def _child_environment|FORGEL_MODEL_MODE|bridge @ tests/e2e/run_release_session_e2e.py — see model mode used by selection e2e
- read_file: tests/e2e/run_release_session_e2e.py — read child environment helper and fixture
- read_file: tests/e2e/run_release_session_e2e.py — read release session markers/constants
- search_files: tool_choice|def _request @ src/forgel/model.py — see how native tool request is sent
- read_file: src/forgel/model.py — read request payload with tools
- read_file: src/forgel/daemon.py — read daemon selection stage wrapper
- search_files: choose_offered|depends_on|continues|importance @ src/forgel *.py — see if ranking is enforced in engine
- read_file: tests/test_next_release_selection.py — read daemon selection rejection test
- read_file: src/forgel/model.py — check model import graph for cycles
- search_files: JUDGE_PROMPT|liveness judge|Answer with one JSON|verdict.*alive @ tests — check tests depending on judge prompt text
- search_files: JSON|verdict|judge|tool @ docs/liveness.md — check liveness doc mentions verdict format
- read_file: docs/liveness.md — read documented liveness contract
- read_file: src/forgel/task_review.py — read converted reviewer native loop pattern
- read_file: src/forgel/verdict_gate.py — read public call parsing helper
- read_file: src/forgel/verdict_gate.py — check verdict_gate imports for cycle risk
- search_files: SELECTION_SYSTEM|selection_declaration|_model_choice @ . — find all references to selection prompt and model choice
- edit_file: src/forgel/selection.py — import the native tool-calling foundation for the selection agent
- edit_file: src/forgel/selection.py — declare the selection stage's bounded actions and native prompt
- edit_file: src/forgel/selection.py — run the selection agent through its declared action with a free-text fallback
- edit_file: src/forgel/selection.py — unpack the decision tuple returned by the foundation
- edit_file: src/forgel/watchdog.py — declare the judge's stage-bounded actions natively with a text prompt fallback
- edit_file: src/forgel/watchdog.py — import the action declaration foundation for the judge
- read_file: src/forgel/watchdog.py — read current Diagnoser region before editing
- read_file: src/forgel/watchdog.py — read start of Diagnoser.__call__
- edit_file: src/forgel/watchdog.py — route the judge to its declared native actions with the text answer as fallback
- edit_file: src/forgel/watchdog.py — carry out the judge's declared actions and read its verdict from the declared verdict action
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog'] — verify watchdog tests after conversion
- run: ['python3', '-m', 'unittest', 'tests.test_next_release_selection'] — verify selection tests and find expected re-ask updates
- search_files: def save_release|def list_releases|def load_release|def release_task_ids @ src/forgel/release_train.py — check release record helpers for e2e fixture
- read_file: src/forgel/release_train.py — read release storage helpers
- search_files: def render_plan @ src/forgel/release_train.py — check release plan rendering requirements
- read_file: src/forgel/release_train.py — read render_plan requirements
- search_files: def commit_control @ src/forgel/tasks.py — check selection commit requirement in fixture
- read_file: src/forgel/tasks.py — read commit_control implementation
- read_file: tests/e2e/run_planner_gates_native_e2e.py — read text-only client wrapper in native e2e
- search_files: quality_check_verdict|completeness_decision|planner_gates_native @ tests/e2e/README.md — see e2e README documentation for native scenario list
- read_file: tests/e2e/README.md — read e2e README native section
- edit_file: tests/test_next_release_selection.py — update selection tests to the ask-again behaviour required by the spec
- run: ['python3', '-m', 'unittest', 'tests.test_next_release_selection', '-q'] — confirm updated selection tests pass
- read_file: src/forgel/watchdog.py — check run_command signature for integration test
- read_file: src/forgel/watchdog.py — read run_command parameters
- write_file: tests/test_watchdog_selection_native.py — add comprehensive tests for the selection agent and watchdog judge on native tool calling
- read_file: Makefile — check lint/test commands
- edit_file: tests/test_watchdog_selection_native.py — use unittest.mock for environment patching
- edit_file: tests/test_watchdog_selection_native.py — fix the offered-candidate order assertion
- edit_file: tests/test_watchdog_selection_native.py — assert the offered candidates stay unchanged across the failed action
- edit_file: tests/test_watchdog_selection_native.py — use the standard environment patching context manager
- edit_file: tests/test_watchdog_selection_native.py — use the standard environment patching context manager
- edit_file: tests/test_watchdog_selection_native.py — remove the now unused helper class
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog_selection_native', '-q'] — run the new native-role tests
- search_files: def load\(|def save\( @ src/forgel/product.py — check product.load default when file missing
- read_file: src/forgel/product.py — read product.load defaults
- edit_file: tests/e2e/run_planner_gates_native_e2e.py — import the selection stage for the new native scenario
- edit_file: tests/e2e/run_planner_gates_native_e2e.py — declare the selection scenario in the native e2e gate
- edit_file: tests/e2e/run_planner_gates_native_e2e.py — add the declared-action selection scenario and its free-text comparison to the native e2e gate
- edit_file: environment.yaml — declare the new selection scenario in the product e2e set
- edit_file: environment.yaml — describe the added selection scenario in the environment contract comments
- bash: FORGEL_E2E_SCENARIOS=selection_declared_action PYTHONPATH=src python3 tests/e2e/run_planner_gates_native_e2e.py — verify the new selection native e2e scenario locally
- run: ['env', 'FORGEL_E2E_SCENARIOS=selection_declared_action', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_planner_gates_native_e2e.py'] — verify the new selection native e2e scenario
- edit_file: tests/test_watchdog_selection_native.py — load the e2e driver in-process for its declaration and regression tests
- edit_file: tests/test_watchdog_selection_native.py — prove the selection e2e declaration and that a fallback regression turns it red
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog_selection_native', '-q'] — run tests including the e2e declaration and regression proof
- edit_file: tests/e2e/README.md — document the new selection scenario in the e2e README
- search_files: "criterion":|criterion.*not stated|"criterion" @ tests — check other tests depending on selection criterion answers
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog', 'tests.test_next_release_selection', 'tests.test_release_selection_gate', 'tests.test_watchdog_selection_native', '-q'] — run the affected test modules together
- run: ['python3', '-m', 'unittest', 'tests.test_native_tools', 'tests.test_coding_agent', 'tests.test_controller_native', 'tests.test_agent_native', '-q'] — verify the existing native roles remain unchanged
- search_files: JUDGE_TOOLS|selection.*rejected|"rejected" @ tests — check for tests depending on removed JUDGE_TOOLS or old selection status
- search_files: JUDGE_TOOLS|_with_tools|selection_declared_action @ src — check for stale references in source
- run: ['env', 'FORGEL_E2E_SCENARIOS=selection_multi_releases', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — verify the existing declared selection scenario still passes with the free-text fallback
- search_files: selection agent|liveness judge|fixed JSON|tool call @ docs — find documentation describing the two converted roles
- read_file: docs/engine-behaviour.md — read engine behaviour documentation for converted roles
- search_files: ^\*\*.*declared actions|selection|watchdog|liveness @ docs/engine-behaviour.md — locate documentation sections where the new role behavior belongs
- search_files: next-release|next release|judge|watchdog|model service @ docs/engine-behaviour.md — find existing documentation of selection and watchdog
- read_file: docs/engine-behaviour.md — read existing watchdog behavior documentation
- search_files: next-release selection|selection stage|dependency-free|direct continuation|watchdog @ docs — find where selection stage and watchdog behavior are documented
- search_files: dependency scout|adoption|repository initialization|completeness decision|quality check @ docs/engine-behaviour.md — see whether other converted roles have behaviour paragraphs
- read_file: src/forgel/watchdog.py — check watched client complete_with_tools behavior for the judge and selection
- run: ['python3', '-m', 'unittest', 'tests.test_e2e.DeclaredE2ETest', 'tests.test_e2e.NativeGateScenarioTest', '-q'] — verify e2e declaration tests with the new scenario
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — run the repository lint compile check
- search_files: not stated @ . — check any test or code relying on the old not-stated criterion
- edit_file: tests/e2e/run_planner_gates_native_e2e.py — describe the selection scenario in the native e2e driver docstring
- read_file: src/forgel/selection.py — review the edited selection declaration and prompts
- read_file: src/forgel/selection.py — review the edited selection model choice
- read_file: src/forgel/watchdog.py — review the edited judge implementation
- search_files: declares its|declared action|native tool calling|native structured @ docs/engine-behaviour.md — see which converted roles are documented and where
- edit_file: tests/test_watchdog_selection_native.py — drop an unused test import
- read_file: docs/program/specs/20261217191009_add-the-next-release-selection-stage-whe.md — read the original selection stage spec to understand recorded ranking expectations
- read_file: environment.yaml — review environment contract edits
- edit_file: environment.yaml — tidy the environment contract comment wrapping
- edit_file: tests/e2e/run_planner_gates_native_e2e.py — assert the exact stage-bounded tool set in the selection e2e scenario
- run: ['env', 'FORGEL_E2E_SCENARIOS=selection_declared_action', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_planner_gates_native_e2e.py'] — re-verify the selection native e2e scenario after the assertion tightening
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog_selection_native', 'tests.test_next_release_selection', 'tests.test_watchdog', 'tests.test_release_selection_gate', '-q'] — final run of the added and affected unit tests
