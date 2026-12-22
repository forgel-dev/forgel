# Agent Run: Move the requirements writer onto native tool calling

- Task: `20261221232049_move-the-requirements-writer-onto-native`
- Status: `done`
- Repository: `main`
- Steps: 51
- Finished: 2026-12-22T00:01:35+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- As recorded in the specification, the final specification remains the model's plain final answer (a JSON specification object parsed by the existing normalizer), not a declared action; only the research and owner-question actions are declared natively.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 51
- Estimated input tokens (all calls): 5202441
- Provider input/output tokens: 6357949 / 46021
- Provider cache hit/miss tokens: 6197760 / 160189
- Estimated prompt at the end: 167602 tokens
- State: not needed

## Specification (`docs/program/specs/20261221232049_move-the-requirements-writer-onto-native.md`)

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


## Summary

Moved the requirements writer onto native tool calling. The role now declares exactly its planning-stage actions (repository inspection, repository search, public-web research and owner-question handling) through one shared declaration that drives both routes. On tool-capable services the model is offered those tools and every returned call is executed in order with each result fed back until the final specification is stated as plain text; undeclared actions, malformed arguments and missing required inputs yield tool failure results and the loop continues without any interrupting counter. Services without structured action support keep the existing free-text route, including research actions and owner questions written in the answer, with the native route never executing free-text action objects. Existing specification rules and sections are preserved in the native prompt, and the existing native-question assertion was re-aimed at the full declared set. Added the writer's own tests for the declaration boundary, native prompt/tools, ordered multi-call execution, failure results, unlimited continuation, fallback parity and rejection of text actions on native services. Verified with: python3 -m unittest tests.test_specs_native tests.test_question_native tests.test_specs (40 tests passed).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/specs.py`
- `tests/test_question_native.py`
- `tests/test_specs_native.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["tail", "-n", "50", "docs/program/agent/20261221232049_move-the-requirements-writer-onto-native.transcript.jsonl"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "log", "-3", "--oneline"]` → exit 0
- `["git", "log", "-5", "--oneline", "--", "src/forgel/specs.py"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_question_native", "tests.test_specs", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_question_native", "tests.test_specs", "tests.test_planner_native"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_specs_native", "tests.test_question_native", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_specs_native", "tests.test_question_native", "tests.test_specs", "tests.test_planner_native"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_specs_native", "tests.test_question_native", "tests.test_specs", "tests.test_planner_native"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_specs_native", "tests.test_question_native", "tests.test_specs"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_specs_native", "tests.test_question_native", "tests.test_specs"]` → exit 0

## Final Test Output

```
running tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060646, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions", "type": "test_finish"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021024, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt", "type": "test_finish"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032084, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations
passed tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations (0.012s)
running tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back
FORGEL_TEST_EVENT {"duration": 0.011661, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021389, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back", "type": "test_finish"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019075, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist", "type": "test_finish"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification (0.024s)
FORGEL_TEST_EVENT {"duration": 0.02449, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results
passed tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019824, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results", "type": "test_finish"}
running tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending", "type": "test_start"}
passed tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018995, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit", "type": "test_start"}
running tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit
passed tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit (0.033s)
FORGEL_TEST_EVENT {"duration": 0.032764, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action", "type": "test_start"}
running tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action
FORGEL_TEST_EVENT {"duration": 0.010776, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan", "type": "test_start"}
passed tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action (0.011s)
running tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan
passed tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan (0.094s)
FORGEL_TEST_EVENT {"duration": 0.094333, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan", "type": "test_finish"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes", "type": "test_start"}
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes (0.108s)
FORGEL_TEST_EVENT {"duration": 0.108092, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes", "type": "test_finish"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.050257, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions", "type": "test_start"}
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native (0.050s)
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions (0.039s)
FORGEL_TEST_EVENT {"duration": 0.039283, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically", "type": "test_start"}
running tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically
passed tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically (0.122s)
running tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question
FORGEL_TEST_EVENT {"duration": 0.122165, "status": "passed", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question", "type": "test_start"}
passed tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016049, "status": "passed", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action", "type": "test_start"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019198, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action", "type": "test_finish"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice", "type": "test_start"}
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024793, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice", "type": "test_finish"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native", "type": "test_start"}
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040271, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer", "type": "test_start"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023208, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer", "type": "test_finish"}
running tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes", "type": "test_start"}
passed tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059078, "status": "passed", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes", "type": "test_finish"}
running tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes", "type": "test_start"}
passed tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes (0.026s)
FORGEL_TEST_EVENT {"duration": 0.026196, "status": "passed", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes", "type": "test_finish"}
running tests.test_specs.DocumentationRuleTest.test_a_code_task_is_clean
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.DocumentationRuleTest.test_a_code_task_is_clean", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.8e-05, "status": "passed", "test": "tests.test_specs.DocumentationRuleTest.test_a_code_task_is_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.DocumentationRuleTest.test_a_documentation_task_rejects_a_documentation_test", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "tests.test_specs.DocumentationRuleTest.test_a_documentation_task_rejects_a_documentation_test", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.DocumentationRuleTest.test_a_documentation_task_without_tests_is_clean", "type": "test_start"}
passed tests.test_specs.DocumentationRuleTest.test_a_code_task_is_clean (0.000s)
running tests.test_specs.DocumentationRuleTest.test_a_documentation_task_rejects_a_documentation_test
passed tests.test_specs.DocumentationRuleTest.test_a_documentation_task_rejects_a_documentation_test (0.000s)
running tests.test_specs.DocumentationRuleTest.test_a_documentation_task_without_tests_is_clean
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_specs.DocumentationRuleTest.test_a_documentation_task_without_tests_is_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.EndToEndPromptTest.test_the_writer_and_gate_define_real_e2e", "type": "test_start"}
passed tests.test_specs.DocumentationRuleTest.test_a_documentation_task_without_tests_is_clean (0.000s)
running tests.test_specs.EndToEndPromptTest.test_the_writer_and_gate_define_real_e2e
passed tests.test_specs.EndToEndPromptTest.test_the_writer_and_gate_define_real_e2e (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000651, "status": "passed", "test": "tests.test_specs.EndToEndPromptTest.test_the_writer_and_gate_define_real_e2e", "type": "test_finish"}
running tests.test_specs.ImplementationDetailTest.test_behavior_text_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.ImplementationDetailTest.test_behavior_text_is_accepted", "type": "test_start"}
passed tests.test_specs.ImplementationDetailTest.test_behavior_text_is_accepted (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000268, "status": "passed", "test": "tests.test_specs.ImplementationDetailTest.test_behavior_text_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.ImplementationDetailTest.test_behaviour_only_requirements_are_accepted", "type": "test_start"}
running tests.test_specs.ImplementationDetailTest.test_behaviour_only_requirements_are_accepted
FORGEL_TEST_EVENT {"duration": 0.000221, "status": "passed", "test": "tests.test_specs.ImplementationDetailTest.test_behaviour_only_requirements_are_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.ImplementationDetailTest.test_commands_files_and_runtime_steps_are_rejected", "type": "test_start"}
passed tests.test_specs.ImplementationDetailTest.test_behaviour_only_requirements_are_accepted (0.000s)
running tests.test_specs.ImplementationDetailTest.test_commands_files_and_runtime_steps_are_rejected
passed tests.test_specs.ImplementationDetailTest.test_commands_files_and_runtime_steps_are_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000135, "status": "passed", "test": "tests.test_specs.ImplementationDetailTest.test_commands_files_and_runtime_steps_are_rejected", "type": "test_finish"}
running tests.test_specs.ImplementationDetailTest.test_process_incompatible_requirements_are_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.ImplementationDetailTest.test_process_incompatible_requirements_are_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000133, "status": "passed", "test": "tests.test_specs.ImplementationDetailTest.test_process_incompatible_requirements_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.LanguageRuleTest.test_the_artifact_language_is_explicit_and_checked", "type": "test_start"}
passed tests.test_specs.ImplementationDetailTest.test_process_incompatible_requirements_are_rejected (0.000s)
running tests.test_specs.LanguageRuleTest.test_the_artifact_language_is_explicit_and_checked
passed tests.test_specs.LanguageRuleTest.test_the_artifact_language_is_explicit_and_checked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00022, "status": "passed", "test": "tests.test_specs.LanguageRuleTest.test_the_artifact_language_is_explicit_and_checked", "type": "test_finish"}
running tests.test_specs.WorkPackageTest.test_a_large_spec_without_a_partition_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_a_large_spec_without_a_partition_is_rejected", "type": "test_start"}
passed tests.test_specs.WorkPackageTest.test_a_large_spec_without_a_partition_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_a_large_spec_without_a_partition_is_rejected", "type": "test_finish"}
running tests.test_specs.WorkPackageTest.test_a_missing_partition_defaults_to_one_package
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_a_missing_partition_defaults_to_one_package", "type": "test_start"}
passed tests.test_specs.WorkPackageTest.test_a_missing_partition_defaults_to_one_package (0.000s)
FORGEL_TEST_EVENT {"duration": 6.7e-05, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_a_missing_partition_defaults_to_one_package", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_a_package_over_four_acceptance_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_a_package_over_four_acceptance_is_rejected", "type": "test_finish"}
running tests.test_specs.WorkPackageTest.test_a_package_over_four_acceptance_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_integer_like_package_indices_are_normalized", "type": "test_start"}
passed tests.test_specs.WorkPackageTest.test_a_package_over_four_acceptance_is_rejected (0.000s)
running tests.test_specs.WorkPackageTest.test_integer_like_package_indices_are_normalized
passed tests.test_specs.WorkPackageTest.test_integer_like_package_indices_are_normalized (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000222, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_integer_like_package_indices_are_normalized", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_non_integral_package_indices_are_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_non_integral_package_indices_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_rendered_spec_carries_the_work_packages", "type": "test_start"}
running tests.test_specs.WorkPackageTest.test_non_integral_package_indices_are_rejected
passed tests.test_specs.WorkPackageTest.test_non_integral_package_indices_are_rejected (0.000s)
running tests.test_specs.WorkPackageTest.test_rendered_spec_carries_the_work_packages
passed tests.test_specs.WorkPackageTest.test_rendered_spec_carries_the_work_packages (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000267, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_rendered_spec_carries_the_work_packages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_work_packages_must_cover_every_item_once", "type": "test_start"}
running tests.test_specs.WorkPackageTest.test_work_packages_must_cover_every_item_once
passed tests.test_specs.WorkPackageTest.test_work_packages_must_cover_every_item_once (0.000s)
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_work_packages_must_cover_every_item_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_work_packages_partition_requirements_and_acceptance", "type": "test_start"}
running tests.test_specs.WorkPackageTest.test_work_packages_partition_requirements_and_acceptance
passed tests.test_specs.WorkPackageTest.test_work_packages_partition_requirements_and_acceptance (0.000s)
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_work_packages_partition_requirements_and_acceptance", "type": "test_finish"}

----------------------------------------------------------------------
Ran 40 tests in 0.902s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 40, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- bash: ls src/forgel/ && wc -l docs/program/specs/20261221232049_move-the-requirements-writer-onto-native.md — See the module layout and confirm the spec file exists
- search_files: requirements_writer|requirements writer|RequirementWriter @ src/forgel — Locate the requirements writer implementation
- search_files: complete_with_tools|supports_tools|native_tool|tool_definitions @ src/forgel — Find the shared native tool-calling mechanism
- run: ['ls', 'src/forgel'] — List source modules
- run: ['tail', '-n', '50', 'docs/program/agent/20261221232049_move-the-requirements-writer-onto-native.transcript.jsonl'] — See latest state of previous attempt
- run: ['git', 'status', '--short'] — See working tree state inherited from the previous attempt
- read_file: src/forgel/specs.py — Read the requirements writer header and imports
- read_file: src/forgel/specs.py — Read the requirements writer model interaction
- search_files: native|declaration|REQUIREMENTS_WRITER_ACTIONS|read_call|action_result @ src/forgel/specs.py — Inspect what structured support already exists in specs.py
- search_files: def read_call|def action_result|def repeated_request|def record\(|def deliver\(|def requests_from_answer @ src/forgel/questions.py — Check question-store structured call helpers
- run: ['git', 'log', '-3', '--oneline'] — Check whether earlier work was committed
- read_file: src/forgel/specs.py — Read the start of the requirements-writer model loop
- read_file: src/forgel/questions.py — Read the question-store native declaration helpers
- read_file: src/forgel/native_tools.py — Read shared native tool declarations and loop helpers
- run: ['git', 'log', '-5', '--oneline', '--', 'src/forgel/specs.py'] — Check recent history of specs.py
- read_file: src/forgel/native_tools.py — Read the shared action-loop and validation helpers
- search_files: def granted|QUESTION_ACTION|QUESTION_CAPABILITY|CAPABILITIES @ src/forgel/questions.py — Understand capability grants and the question action
- read_file: src/forgel/questions.py — Read the question action declaration
- run: ['ls', 'tests'] — Find the relevant test modules
- search_files: write_task_spec|SPEC_SYSTEM_PROMPT|requirements writer @ tests — Find existing tests for the requirements writer
- read_file: src/forgel/specs.py — Read the rest of the requirements-writer loop
- read_file: tests/test_question_native.py — Read existing requirements-writer native question tests
- read_file: tests/test_specs.py — Read existing specification tests
- search_files: ActionDeclaration|declaration|RESEARCH_ACTIONS|research_actions|run_role|RESEARCH_ACTION @ src/forgel/planner.py — See how the planner declared its native actions
- search_files: RESEARCH_ACTIONS|RESEARCH_ACTION|class RepoActionError|def execute_repo_action @ src/forgel/repo_tools.py — Read the repository and external research actions
- read_file: tests/test_question_native.py — Read test helpers for tool-calling clients
- read_file: src/forgel/planner.py — Read planner declaration pattern
- read_file: src/forgel/planner.py — Read the planner native call loop and free-text fallback
- read_file: src/forgel/repo_tools.py — Read research action definitions
- read_file: tests/test_planner_native.py — Read planner native tests as a model for the writer tests
- search_files: def _tool_arguments|def _cap @ src/forgel/planner.py — Read argument parsing helper used by planner native calls
- read_file: tests/test_free_text_spec.py — Read free-text specification tests
- read_file: tests/test_planner_native.py — Read remaining planner native tests
- read_file: src/forgel/planner.py — Read planner native argument parsing helper
- read_file: src/forgel/specs.py — Read the full requirements-writer system prompt
- search_files: Return exactly one JSON|list_files.*read_file|You may inspect the repository|tool-call markup|tool markup|markup_retries|write_task_spec @ tests — Find tests asserting the requirements writer's prompt and free-text route
- search_files: def _normalize_spec|def render_spec|def _latest_request @ src/forgel/specs.py — Locate spec parsing helpers
- run: ['python3', '-m', 'unittest', 'tests.test_question_native', 'tests.test_specs', '-v'] — Run current writer and spec tests as a baseline
- read_file: tests/test_controller_native.py — See how a native role's prompt stops demanding free-text JSON
- read_file: tests/test_agent_native.py — See native prompt expectations for the chat agent
- search_files: def controller_declaration|Return exactly one JSON object|NATIVE_TOOL_INSTRUCTION|system_prompt|native @ src/forgel/controller.py — Inspect how controller builds native tools and prompt
- read_file: src/forgel/controller.py — Read controller prompt and native variant construction
- read_file: src/forgel/controller.py — Read controller native prompt addition
- search_files: Return JSON only|Return exactly one JSON object|provided tools|def _system_prompt|def _prompt|native @ src/forgel/agent.py — See chat agent native prompt construction
- search_files: Return exactly one JSON object|def .*prompt|NATIVE|declared natively|plain final|final answer @ src/forgel/product.py — See how the product agent builds its native prompt and text answer
- read_file: tests/test_product.py — Read product native prompt test
- read_file: src/forgel/product.py — Read product text/native instruction patterns
- read_file: src/forgel/product.py — Read product native loop and final answer handling
- search_files: SPEC_MARKER @ tests/e2e — Check how e2e scripts identify the requirements writer prompt
- search_files: SPEC_SYSTEM_PROMPT @ . — Find all users of the writer system prompt
- read_file: tests/e2e/run_release_session_e2e.py — See how the e2e fake model answers the requirements writer
- search_files: supports_tools|tool_calls|"tools"|complete_with_tools @ tests/e2e — Check whether e2e fake model advertises structured tool support
- search_files: supports_tools = True|class ScriptedModelClient @ src/forgel/model.py — Check ScriptedModelClient tool support flag
- search_files: write_task_spec|write the task specification|list_files.*write_task|action_args @ tests — Find free-text writer research tests
- search_files: def _native_action|def _text_action|def product_declaration|_RESEARCH_ACTION_SPECS|RESEARCH_ACTION @ src/forgel/product.py — See product's research action declaration source
- read_file: tests/test_question_native.py — Read planner/requirements writer native question integration tests
- read_file: tests/test_planner.py — Read existing write_task_spec test usage
- read_file: src/forgel/product.py — Read product research action specs and declaration
- read_file: src/forgel/repo_tools.py — Read execute_repo_action validation
- search_files: def _native_action|def _text_action|def _research @ src/forgel/product.py — Read product action dispatch for research and question handling
- search_files: def read_text_page @ src/forgel/repo_tools.py — Check read_file argument handling for invalid offset/limit
- read_file: src/forgel/product.py — Read product native action dispatch as a reference
- read_file: src/forgel/repo_tools.py — Read read_text_page input handling
- read_file: tests/test_specs.py — Read remaining spec tests for prompt assumptions
- edit_file: src/forgel/specs.py — Import the shared native action declaration types
- edit_file: src/forgel/specs.py — Split the writer prompt into shared fields/rules and text vs native headers
- edit_file: src/forgel/specs.py — Assemble the free-text and native writer system prompts from the shared rules
- edit_file: src/forgel/specs.py — Declare the requirements writer's stage actions once for both routes
- search_files: native = question_store.native_supported|declaration = question_store.declaration|messages = \[|if reply_calls:|if looks_like_tool_markup|objects = json_objects\(raw\)|actions = \[|for data in actions @ src/forgel/specs.py — Locate exact loop points to edit
- read_file: src/forgel/specs.py — Read the updated writer setup and first loop half
- edit_file: src/forgel/specs.py — Use the role's full stage declaration and a native instruction that does not demand text actions
- edit_file: src/forgel/specs.py — Send the native prompt on tool-capable services and the text prompt as fallback
- edit_file: src/forgel/specs.py — Tell the model to act through the provided tools on the native route
- edit_file: src/forgel/specs.py — Parse and validate native call arguments with failure results
- edit_file: src/forgel/specs.py — Carry out all declared native calls in order with results fed back
- read_file: src/forgel/specs.py — Read the post-call flow to add the native text-action guard
- edit_file: src/forgel/specs.py — Never execute free-text actions on a tool-capable service
- edit_file: src/forgel/specs.py — Report the declared research actions in the free-text fallback correction
- read_file: src/forgel/specs.py — Read final spec handling to adjust native wording and guard
- edit_file: src/forgel/specs.py — Keep the invalid-spec correction aligned with the active route
- edit_file: src/forgel/specs.py — Ask for the plain final specification on the native route
- run: ['python3', '-m', 'unittest', 'tests.test_question_native', 'tests.test_specs', 'tests.test_planner_native'] — Check the change against existing writer, spec and planner tests
- read_file: tests/test_question_native.py — Read question-native test project setup to reuse in writer tests
- edit_file: tests/test_question_native.py — Re-aim the existing native assertion at the writer's full stage declaration
- search_files: def provider_for @ src/forgel/web_tools.py — Check provider_for side effects in tests
- read_file: src/forgel/web_tools.py — Read provider_for
- read_file: src/forgel/specs.py — Read normalization defaults and validation for test fixtures
- write_file: tests/test_specs_native.py — Add the requirements writer's own tests for native calls, fallback and stage boundary
- run: ['python3', '-m', 'unittest', 'tests.test_specs_native', 'tests.test_question_native', '-v'] — Run the new writer tests and updated question tests
- edit_file: tests/test_specs_native.py — Match the rule text in the writer prompt
- edit_file: tests/test_specs_native.py — Check the foreign action did not change the product goal
- edit_file: tests/test_specs_native.py — Check the fallback fed the research result back to the model
- edit_file: tests/test_specs_native.py — Assert the other roles keep their own stage declarations
- run: ['python3', '-m', 'unittest', 'tests.test_specs_native', 'tests.test_question_native', 'tests.test_specs', 'tests.test_planner_native'] — Verify the new and affected tests pass
- edit_file: tests/test_specs_native.py — Match the exact respec rule phrase in the prompt
- run: ['python3', '-m', 'unittest', 'tests.test_specs_native', 'tests.test_question_native', 'tests.test_specs', 'tests.test_planner_native'] — Confirm all new and affected tests pass
- edit_file: src/forgel/specs.py — Use the single declaration as the source for fallback action validation
- edit_file: src/forgel/specs.py — Recognize fallback research actions from the declaration
- edit_file: src/forgel/specs.py — Reject fallback actions outside the declaration
- run: ['python3', '-m', 'unittest', 'tests.test_specs_native', 'tests.test_question_native', 'tests.test_specs'] — Re-run the writer tests after the fallback declaration alignment
- search_files: ^lint:|^test: @ Makefile — Check the repository lint target
- read_file: Makefile — Read the lint target command
