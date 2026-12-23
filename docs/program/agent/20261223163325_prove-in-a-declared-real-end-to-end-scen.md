# Agent Run: Prove in a declared real end-to-end scenario that long command output reaches the reading roles

- Task: `20261223163325_prove-in-a-declared-real-end-to-end-scen`
- Status: `done`
- Repository: `main`
- Steps: 76
- Finished: 2026-12-23T18:23:39+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The quality-check role is the task quality-check stage (QA) and the release audit role is the release audit stage; both run through their real product functions with only the external model service answered deterministically.
- The same deterministic long failing command is declared as the task's test command and as the project repository check used by the release audit, so both roles receive the tail of the same output.
- The new scenario joins the control e2e gate because that gate is the declared entry exercising the release audit on a task, as recorded in the task's declared e2e scenario list.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 76
- Estimated input tokens (all calls): 15246961
- Provider input/output tokens: 17319135 / 55536
- Provider cache hit/miss tokens: 17024256 / 294879
- Estimated prompt at the end: 295762 tokens
- State: not needed

## Specification (`docs/program/specs/20261223163325_prove-in-a-declared-real-end-to-end-scen.md`)

# Task Spec: Prove in a declared real end-to-end scenario that long command output reaches the reading roles

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove in a declared real end-to-end scenario that long command output reaches the reading roles |
| Project | — |
| Task | `20261223163325_prove-in-a-declared-real-end-to-end-scen` |
| Plan | `20261223162001_user-messages-handled-inside-the-daemon-` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-23T16:33:25+00:00 |
| Source | Plan `20261223162001_user-messages-handled-inside-the-daemon-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Long command output is cut at a fixed character limit, so only the leading characters survive, the tail carrying the failure summary is lost, and neither the quality-check role nor the release audit can see why a run failed. The behaviour itself is corrected by the other tasks of this release; what is missing is a proof, inside a declared real end-to-end run, that the tail of a long command output actually arrives at the roles that read it, and that a regression cutting output again turns that run red.

**Outcome:** The declared end-to-end set contains a scenario that drives a real run through a task whose command fails with output far longer than any former character limit, and observes the failure summary at the tail of that output reaching both the quality-check role and the release audit role, in full or through the pages each role can request. The scenario is deterministic, starts from fully reset state so run order cannot change its result, can be selected on its own, leaves the existing declared set and its outcomes intact, and fails instead of passing or skipping when the tail does not arrive. The place that describes the declared end-to-end set names the new scenario and what it proves.

## Product Intent

Command output reaches every role that reads it completely, so the failure summary at the tail of a long run is never lost; the release proves this in a real run, not only in unit-level checks, and guards it against regression in the project's declared end-to-end set.

## User Experience

A reviewer looking at the declared end-to-end set sees one more scenario whose reported observations state, for the quality-check role and for the release audit role, the failure summary each of them actually received from the tail of a long failing command. Running that scenario alone proves the delivery on the current engine. If a later change cuts command output again, the scenario is reported as failed with the missing tail named, never as passed or skipped.

## Roadmap

—

## Goals

- Prove in a declared real end-to-end run that the tail of a long failing command output reaches the quality-check role and the release audit role.
- Make the proof deterministic, order-independent and selectable on its own.
- Guard against regression: cutting command output again makes the declared scenario fail.
- Keep the existing declared end-to-end set and its recorded outcomes intact.
- Describe the new scenario and what it proves where the declared end-to-end set is described.

## Non-Goals

- Removing character-based limits from command execution, from the roles that read command output and from failure-context building, and rewriting the checks that assert those limits; those are delivered by other tasks of this release.
- Correcting project documentation beyond describing the new end-to-end scenario and what it proves; the wider documentation correction — including the statement that cutting command output is not normal behaviour — is a separate later task of this release.
- Removing, replacing or changing the outcome of any existing declared end-to-end command or scenario.
- Any change on the client side of the project.
- Changing release audit rules, review rules, verdict gates or the planning process.
- Introducing a new character limit, cap or bounded excerpt anywhere in order to make the scenario pass.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current release is replanned with all existing requirements and tasks unchanged; only the requirement to remove hard character-based truncation of command output is added. | D-154, owner message replanning the current release |
| — | Hard character-based truncation of command output is removed: full output reaches every role that reads it (quality check, release auditor, coding agent, failure-context builders, reviewer) in full or paged with the tail reachable; a failed command's full output is preserved as an artifact; checks verify the tail reaches audit, quality check and failure context and do not lock in truncation; documentation does not describe truncation as normal behaviour. | D-155, same owner message |
| — | Every end-to-end scenario has a deterministic, verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal; a scenario that cannot be verified reliably is changed or removed with recorded justification. | D-122 / D-142, owner message introducing the binding end-to-end rules |
| — | Automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | D-143 / D-023, owner messages |
| — | Verification is a real end-to-end run of the real product path; user behaviour is never replaced by a stand-in, fake screen, recorded transcript or simulated input, and stand-ins are allowed only for genuinely external calls. | D-019 / D-020 / D-071, owner messages and binding end-to-end rules |
| — | The engine may be changed where that is required to reach the agreed behaviour. | D-141 / D-121, earlier owner messages |

## Functional Requirements

- **FR-1**: The declared end-to-end set includes a scenario that drives the real product through one task in which a command run for that task fails with a non-zero exit status and produces output far longer than any character limit previously applied to command output, ending with a distinctive failure summary at its tail.
- **FR-2**: In that scenario the quality-check role and the release audit role each receive the failed command's output so that the distinctive tail failure summary is available to each of them, either delivered in full or reachable through the pages each role can request, and the scenario records what each of them actually received.
- **FR-3**: The scenario is red whenever the tail failure summary does not reach either of those two roles, and it is never reported as passed or skipped in that case.
- **FR-4**: The scenario exercises the product's own command execution, task quality checking and release audit behaviour; only the genuinely external model service is answered deterministically, and no stage under test is replaced by a stand-in, a faked result, a recorded transcript or simulated input.
- **FR-5**: The scenario has a deterministic outcome that can be verified reliably; where any part of its outcome cannot be verified reliably, its criterion is changed to one that can be, and where that is not possible the scenario is removed from the declared end-to-end set with the reason recorded instead of being dropped silently.
- **FR-6**: The scenario starts from fully reset state, so neither state left by another scenario nor the order in which the declared scenarios run can change its outcome, at a reset cost proportionate to what it proves.
- **FR-7**: The scenario is declared in the declared end-to-end set and can be selected on its own by its name, while a name the set does not declare is refused with a clear statement instead of being silently skipped.
- **FR-8**: Every previously declared end-to-end scenario keeps its declared presence and its outcome, no existing check or unit-level check is removed or weakened, and no check asserts that command output is cut.
- **FR-9**: Where the declared end-to-end set is described, the new scenario is described together with what it proves about the tail of a long failing command output reaching the quality-check and release audit roles.

## User Stories

- As the owner I want a declared real-run scenario proving that the tail of a long failing command output reaches the quality check and the release audit, so that a regression cutting command output is caught before a release is published.
- As a reviewer I want the scenario to state what each role actually received, so that the proof is evidence rather than an assumption.

## Acceptance Criteria

- **AC-1**: Running the new scenario against the current product finishes successfully, and its reported observations state the distinctive tail failure summary as received by the quality-check role and as received by the release audit role.
- **AC-2**: Review confirms that the scenario records what each role actually received, that the recorded tail text is exact and distinguishable from cut output, and that a missing tail makes the scenario fail rather than pass or be skipped.
- **AC-3**: Review confirms that the product's own command execution, task quality checking and release audit run inside the scenario, with only the external model service answered deterministically and no stage replaced by a stand-in, a transcript or simulated input.
- **AC-4**: Running the scenario on its own passes, and running the declared set with the scenarios in a different order produces the same result for this scenario.
- **AC-5**: A run that asks for a scenario name the declared set does not contain fails with a clear refusal naming the unknown scenario.
- **AC-6**: Review confirms that the scenario depends on no state produced by another scenario and that the cost of its reset is proportionate to what it proves.
- **AC-7**: Every previously declared end-to-end scenario is still declared and keeps its recorded outcome, and the project's unit-level checks pass with no check removed or weakened.
- **AC-8**: Review of the end-to-end description confirms that the new scenario and what it proves are described where the declared end-to-end set is described; no other documentation statement is judged by this criterion, because the wider documentation correction belongs to a separate later task of this release.

## Work Packages

### 1. The tail of a long failing command output reaches both reading roles in a real run
- The declared end-to-end set includes a scenario that drives the real product through one task in which a command run for that task fails with a non-zero exit status and produces output far longer than any character limit previously applied to command output, ending with a distinctive failure summary at its tail.
- In that scenario the quality-check role and the release audit role each receive the failed command's output so that the distinctive tail failure summary is available to each of them, either delivered in full or reachable through the pages each role can request, and the scenario records what each of them actually received.
- The scenario is red whenever the tail failure summary does not reach either of those two roles, and it is never reported as passed or skipped in that case.
- The scenario exercises the product's own command execution, task quality checking and release audit behaviour; only the genuinely external model service is answered deterministically, and no stage under test is replaced by a stand-in, a faked result, a recorded transcript or simulated input.
- Running the new scenario against the current product finishes successfully, and its reported observations state the distinctive tail failure summary as received by the quality-check role and as received by the release audit role.
- Review confirms that the scenario records what each role actually received, that the recorded tail text is exact and distinguishable from cut output, and that a missing tail makes the scenario fail rather than pass or be skipped.
- Review confirms that the product's own command execution, task quality checking and release audit run inside the scenario, with only the external model service answered deterministically and no stage replaced by a stand-in, a transcript or simulated input.

### 2. The proof is deterministic, order-independent and selectable on its own
- The scenario has a deterministic outcome that can be verified reliably; where any part of its outcome cannot be verified reliably, its criterion is changed to one that can be, and where that is not possible the scenario is removed from the declared end-to-end set with the reason recorded instead of being dropped silently.
- The scenario starts from fully reset state, so neither state left by another scenario nor the order in which the declared scenarios run can change its outcome, at a reset cost proportionate to what it proves.
- The scenario is declared in the declared end-to-end set and can be selected on its own by its name, while a name the set does not declare is refused with a clear statement instead of being silently skipped.
- Running the scenario on its own passes, and running the declared set with the scenarios in a different order produces the same result for this scenario.
- A run that asks for a scenario name the declared set does not contain fails with a clear refusal naming the unknown scenario.
- Review confirms that the scenario depends on no state produced by another scenario and that the cost of its reset is proportionate to what it proves.

### 3. The declared set stays intact and the end-to-end description names the proof
- Every previously declared end-to-end scenario keeps its declared presence and its outcome, no existing check or unit-level check is removed or weakened, and no check asserts that command output is cut.
- Where the declared end-to-end set is described, the new scenario is described together with what it proves about the tail of a long failing command output reaching the quality-check and release audit roles.
- Every previously declared end-to-end scenario is still declared and keeps its recorded outcome, and the project's unit-level checks pass with no check removed or weakened.
- Review of the end-to-end description confirms that the new scenario and what it proves are described where the declared end-to-end set is described; no other documentation statement is judged by this criterion, because the wider documentation correction belongs to a separate later task of this release.

## End-to-end Scope

—

## Scope Boundaries

- A new declared end-to-end scenario that drives a real run through task quality checking and the release audit with a long failing command output.
- Recording, inside that scenario's observations, what the quality-check role and the release audit role actually received from the tail of that output.
- Making the scenario order-independent through a full reset of its state, and selectable on its own from the declared end-to-end set.
- Adding the scenario to the declared end-to-end set and describing the new scenario and what it proves where that set is described.
- Removing character-based limits from command execution, from the roles that read command output and from failure-context building, and rewriting the checks that assert those limits; those are delivered by other tasks of this release.
- Correcting project documentation beyond describing the new end-to-end scenario and what it proves; the wider documentation correction — including the statement that cutting command output is not normal behaviour — is a separate later task of this release.
- Removing, replacing or changing the outcome of any existing declared end-to-end command or scenario.
- Any change on the client side of the project.
- Changing release audit rules, review rules, verdict gates or the planning process.
- Introducing a new character limit, cap or bounded excerpt anywhere in order to make the scenario pass.

## Risks

- The scenario depends on the truncation removal landing from the earlier tasks of this release; if that work is incomplete the scenario is red, which is the intended signal but blocks acceptance here.
- A scenario that only inspects stored artifacts instead of the input each role actually received would not prove delivery to the roles; acceptance requires the observation in the roles' own received input.
- A tail summary that is not unique or not deterministic could let the scenario pass while output is still cut.
- Making the whole long output part of what a role reads at once can exceed what the model can take in; the proof relies on paged access and a preserved artifact rather than a hidden cap.
- The deterministic stand-in for the external model service must tolerate a role asking for further pages, otherwise the scenario measures the stand-in rather than the product.
- Adding a scenario to an existing declared gate lengthens the full declared run; a heavy reset strategy would grow the run out of proportion and must be replaced.
- Documentation or checks elsewhere in the project may still describe cutting output as expected until the neighbouring tasks of this release land; the release audit runs the full declared set once and treats leftovers as release defects.

## Open Questions

- None.

## Assumptions

- The correction itself — command output and observations no longer cut by character limits, full or paged delivery with the tail reachable, the failed command's full output kept as an artifact, and the roles that read it updated — is delivered by the other tasks of this release; this task adds the declared real-run proof and nothing of that correction, including no documentation correction beyond describing the new scenario.
- The proof joins the existing declared end-to-end gate that already drives a release through its release audit and publication, because that is the declared entry exercising the release audit in a real run; how the scenario is structured inside that gate is left to the developer.
- The external model service is answered by the project's existing deterministic stand-in for offline runs, exactly as the other declared gates do; everything inside the product is real.
- The distinct tail failure summary is an end-of-output line chosen by the scenario and kept unique, so output that was cut cannot be mistaken for complete output.
- When a role reads a long output page by page, the pages it can request are part of the product's own delivery; the scenario follows that path and adds no cap of its own.
- The documentation change of this task is limited to the place that describes the declared end-to-end set and the new scenario; the broader documentation correction belongs to another task of the same release.

## Related Documents

- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification of the declared real end-to-end scenario proving the tail of long command output reaches the quality check and the release audit.
- 1.1.0 — split into three cohesive work packages of at most four acceptance criteria each; implementation details removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — work packages given titles as required by review.
- 1.3.0 — implementation wording removed from the constraints; the declared set is described as scenarios only.
- 1.4.0 — the documentation acceptance and its matching requirement are narrowed to declaring that the new scenario and what it proves are described where the declared end-to-end set is described; the wider documentation correction, including the statement that cutting command output is not normal behaviour, is left to the separate later documentation task.


## Summary

Added the declared real end-to-end scenario `long_output_reaches_reading_roles` to the control e2e gate (`tests/e2e/run_control_e2e.py`) and declared it in `environment.yaml` and the end-to-end description. The scenario starts from its own fresh home, project and repository, runs a real task check command that exits non-zero with >300k characters of output ending in a distinctive failure summary, drives the real task quality check and the real release audit, and records the exact tail summary each role actually received (the release auditor receives it through the last page it requests of the recorded output). Missing tail makes the checks fail, never pass or skip. Updated the declaration/selection tests for the new scenario and the unknown-scenario refusal check. Verified the scenario alone through the declared wrapper command, verified the declared control scenario set in reverse order gives the same passing outcome, and ran the affected unit tests (80 tests, all passing).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_control_e2e.py`
- `tests/test_e2e.py`
- `tests/test_e2e_layout.py`

## Commands

- `["ls", "tests/e2e"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["ls", "docs/program/plans"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=long_output_reaches_reading_roles", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e", "tests.test_e2e_layout", "tests.test_project_test_environment"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=long_output_reaches_reading_roles", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=long_output_reaches_reading_roles,acceptance_e2e,control_extraction", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e", "tests.test_e2e_layout", "tests.test_project_test_environment"]` → exit 0

## Final Test Output

```
running tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present", "type": "test_start"}
passed tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001976, "status": "passed", "test": "tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_pipeline_reaches_done", "type": "test_start"}
running tests.test_e2e.EndToEndTest.test_pipeline_reaches_done
passed tests.test_e2e.EndToEndTest.test_pipeline_reaches_done (1.150s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.149536, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_pipeline_reaches_done", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_resume_is_idempotent", "type": "test_start"}
running tests.test_e2e.EndToEndTest.test_resume_is_idempotent
passed tests.test_e2e.EndToEndTest.test_resume_is_idempotent (1.139s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
running tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.139285, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_resume_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change (2.266s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
running tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 2.26603, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit (2.266s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
running tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 2.266155, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order (0.016s)
running tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract
FORGEL_TEST_EVENT {"duration": 0.016422, "status": "passed", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract", "type": "test_start"}
passed tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract (0.001s)
running tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps
FORGEL_TEST_EVENT {"duration": 0.001152, "status": "passed", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps", "type": "test_start"}
passed tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps (0.161s)
FORGEL_TEST_EVENT {"duration": 0.161409, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order", "type": "test_start"}
running tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order
passed tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001095, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order", "type": "test_finish"}
running tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps", "type": "test_start"}
passed tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps (0.089s)
FORGEL_TEST_EVENT {"duration": 0.088576, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps", "type": "test_finish"}
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001084, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed", "type": "test_start"}
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000642, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step", "type": "test_start"}
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000602, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step", "type": "test_finish"}
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000675, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed", "type": "test_finish"}
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000496, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed", "type": "test_finish"}
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000569, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step", "type": "test_start"}
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000526, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy (0.359s)
FORGEL_TEST_EVENT {"duration": 0.359347, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy", "type": "test_start"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy (0.170s)
FORGEL_TEST_EVENT {"duration": 0.169872, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting", "type": "test_start"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting (0.168s)
FORGEL_TEST_EVENT {"duration": 0.167504, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for (0.003s)
running tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work
FORGEL_TEST_EVENT {"duration": 0.002604, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001885, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_owner_message_bridge_answers_the_review_verdict_gate", "type": "test_start"}
running tests.test_e2e.ReleaseSessionPlanTest.test_the_owner_message_bridge_answers_the_review_verdict_gate
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_owner_message_bridge_answers_the_review_verdict_gate (0.002s)
running tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen
FORGEL_TEST_EVENT {"duration": 0.002315, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_owner_message_bridge_answers_the_review_verdict_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen (0.002s)
running tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion
FORGEL_TEST_EVENT {"duration": 0.00198, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion (0.002s)
running tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_gate_agrees_with_the_returned_verdict
FORGEL_TEST_EVENT {"duration": 0.002068, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_gate_agrees_with_the_returned_verdict", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_gate_agrees_with_the_returned_verdict (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002129, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_gate_agrees_with_the_returned_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red", "type": "test_start"}
running tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red
passed tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red
FORGEL_TEST_EVENT {"duration": 0.002006, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed
FORGEL_TEST_EVENT {"duration": 0.001845, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed (0.010s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.010184, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour
FORGEL_TEST_EVENT {"duration": 0.001804, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out
FORGEL_TEST_EVENT {"duration": 0.001518, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report
FORGEL_TEST_EVENT {"duration": 0.001509, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red
FORGEL_TEST_EVENT {"duration": 0.001649, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red (0.002s)
running tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first
FORGEL_TEST_EVENT {"duration": 0.001513, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first (0.002s)
running tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold
FORGEL_TEST_EVENT {"duration": 0.001582, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002273, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold", "type": "test_start"}
running tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold
passed tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold (0.005s)
running tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit
FORGEL_TEST_EVENT {"duration": 0.004886, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit (0.002s)
running tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it
FORGEL_TEST_EVENT {"duration": 0.001687, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007024, "status": "passed", "test": "tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository
passed tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068668, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration (0.114s)
FORGEL_TEST_EVENT {"duration": 0.114359, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067759, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066932, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified (0.146s)
FORGEL_TEST_EVENT {"duration": 0.145904, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00935, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance
passed tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance (0.084s)
FORGEL_TEST_EVENT {"duration": 0.083842, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration (0.283s)
FORGEL_TEST_EVENT {"duration": 0.282808, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066177, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository (0.234s)
FORGEL_TEST_EVENT {"duration": 0.234177, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085809, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093415, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration (0.458s)
FORGEL_TEST_EVENT {"duration": 0.457959, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder (0.239s)
FORGEL_TEST_EVENT {"duration": 0.239326, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository
passed tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository (0.452s)
FORGEL_TEST_EVENT {"duration": 0.451585, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location
passed tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location (0.065s)
FORGEL_TEST_EVENT {"duration": 0.06529, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration (0.286s)
FORGEL_TEST_EVENT {"duration": 0.286054, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration (0.505s)
FORGEL_TEST_EVENT {"duration": 0.504805, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios (0.006s)
running tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified
FORGEL_TEST_EVENT {"duration": 0.006404, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005697, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified", "type": "test_finish"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000219, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_start"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child (0.059s)
FORGEL_TEST_EVENT {"duration": 0.05896, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_finish"}
running tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_finish"}
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_start"}
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic (0.010s)
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network
FORGEL_TEST_EVENT {"duration": 0.009961, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_start"}
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network (0.004s)
running tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter
FORGEL_TEST_EVENT {"duration": 0.00436, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_start"}
passed tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter (0.002s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.001598, "status": "passed", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper (0.331s)
FORGEL_TEST_EVENT {"duration": 0.331129, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper (1.118s)
FORGEL_TEST_EVENT {"duration": 1.118415, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation (0.000s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.000287, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end (1.852s)
FORGEL_TEST_EVENT {"duration": 1.852369, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated (0.119s)
FORGEL_TEST_EVENT {"duration": 0.119364, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none (1.633s)
FORGEL_TEST_EVENT {"duration": 1.632758, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events (0.914s)
FORGEL_TEST_EVENT {"duration": 0.914025, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario (0.002s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay
FORGEL_TEST_EVENT {"duration": 0.002192, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay (0.000s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own
FORGEL_TEST_EVENT {"duration": 0.000295, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own (0.116s)
FORGEL_TEST_EVENT {"duration": 0.115564, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail (0.182s)
FORGEL_TEST_EVENT {"duration": 0.182025, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress (0.958s)
FORGEL_TEST_EVENT {"duration": 0.958042, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner (0.166s)
FORGEL_TEST_EVENT {"duration": 0.16627, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary (0.952s)
FORGEL_TEST_EVENT {"duration": 0.951952, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result (0.171s)
FORGEL_TEST_EVENT {"duration": 0.170938, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_finish"}

----------------------------------------------------------------------
Ran 80 tests in 19.780s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 80, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- list_files — Locate the declared end-to-end scenarios
- search_files: scenario @ tests *.py — Find how e2e scenarios are declared and selected
- run: ['ls', 'tests/e2e'] — List the e2e directory contents
- read_file: environment.yaml — See the declared end-to-end gates
- search_files: truncat|MAX_OUTPUT|output_limit|\[:\s*\d+\] @ src/forgel — Find command output truncation code
- read_file: tests/e2e/README.md — Read the e2e README describing the declared set
- search_files: output\[:|output_truncated|MAX_COMMAND|command_output|_truncate|excerpt @ src/forgel — Find command output truncation and command execution code
- read_file: src/forgel/command_output.py — Read command output store and any limits
- search_files: def run_release_audit|release_audit|def audit @ src/forgel — Find release audit implementation
- read_file: src/forgel/task_qa.py — Read quality check implementation
- read_file: tests/e2e/run_control_e2e.py — Read the control e2e gate structure
- read_file: tests/e2e/run_planner_gates_native_e2e.py — Read the planner gates e2e gate structure
- search_files: def audit_release|def quality_check|def run_quality_check|def _quality|quality_check @ src/forgel — Locate the release audit and quality check functions
- search_files: quality @ src/forgel — Find the quality-check role implementation
- read_file: tests/e2e/run_control_e2e.py — Read the control e2e fixture and scenarios
- read_file: tests/e2e/run_control_e2e.py — Read acceptance scenario and main runner
- read_file: src/forgel/release_train.py — Read the release audit implementation
- search_files: quality check|quality_check|Quality check|Quality Check @ src/forgel — Find the quality check role
- search_files: quality check|quality-check|QUALITY_CHECK @ src — Find quality check role references
- search_files: quality check|quality-check|quality_check @ docs — Find quality check term in docs/specs
- search_files: quality check|quality-check|quality_check @ . — Find quality check across repo
- search_files: quality_check_verdict|QUALITY_CHECK|completeness_decision @ tests — Find the quality check verdict test scenario
- search_files: QUALITY_CHECK_DECLARATION|quality.*declaration|completeness_declaration|judge_verdict @ src/forgel — Locate quality check gate and completeness decision
- search_files: quality|checks_gate|check_verdict|checks verdict|task checks @ src/forgel/task_review.py — Find the quality check role in task_review
- search_files: quality|CHECK_VERDICT|checks_verdict|completeness @ src/forgel/verdict_gate.py — Find quality check verdict gate definitions
- read_file: tests/e2e/run_planner_gates_native_e2e.py — Read the quality check verdict scenario to identify product function
- search_files: truncat|\[:4000\]|\[:2000\]|\[:8000\]|tail|command_output @ tests — Find existing tests for command output truncation and paging
- search_files: def _review_verdict_gate|def _review_evidence|evidence =|review_evidence @ src/forgel/task_review.py — Find how QA evidence reaches the quality check role
- search_files: def _audit_observation|def _run_program_units|def _run_program_e2e|def _recorded_runs @ src/forgel/release_train.py — Find how audit runs and observation are built
- read_file: src/forgel/task_review.py — Read how review evidence is built from QA checks
- read_file: src/forgel/release_train.py — Read audit observation builder
- read_file: src/forgel/release_train.py — Read program unit/e2e run and recorded runs
- read_file: src/forgel/verdict_gate.py — Read verdict gate evidence building and paging
- search_files: command-output|command_output|preserved|artifact @ src/forgel — Find where preserved output artifacts are exposed to roles
- read_file: src/forgel/verdict_gate.py — Read evidence_record and judge_verdict
- search_files: def evidence_record|def _context_page_text|def _context_page @ . — Find evidence_record and context paging helpers
- run: ['ls', 'docs/program/specs'] — List release specs to understand sibling work
- search_files: quality check|quality-check|reading role|reading roles @ docs/program — Find sibling specs naming the reading roles
- read_file: docs/program/specs/20261223163325_stop-cutting-command-output-by-character.md — Read sibling spec about removing truncation
- read_file: docs/program/specs/20261223163325_deliver-full-command-output-tail-include.md — Read sibling spec about delivering full command output
- read_file: docs/program/specs/20261223163325_describe-complete-command-output-in-the-.md — Read sibling docs spec
- search_files: command_output|preserved|tail @ tests test_*.py — Find existing unit tests for command output delivery
- search_files: command-output|CommandOutputStore|preserved_output|output_artifact @ src/forgel — Find references to preserved output in role paths
- read_file: tests/test_command_output.py — Read unit tests for command output delivery
- search_files: TAIL-MARKER|tail marker|failure summary|complete output|quality check @ tests — Find tests asserting tail reaches roles
- read_file: tests/test_task_review.py — Read tests showing tail reaching reviewer/quality check
- read_file: tests/test_task_qa.py — Read tests showing tail reaching QA
- read_file: tests/test_release_train.py — Read tests showing tail reaching release audit
- search_files: qa_report|_review_prompt|ContextWindow|context_page @ src/forgel/task_review.py — Inspect how reviewer receives QA report and pages
- search_files: QA_OUTPUT|COMMAND_OUTPUT|command-output|preserved|qa.md|qa_output @ src/forgel/task_qa.py — Inspect QA report writing and preserved output references
- search_files: quality|reviewer|release audit|command output @ docs/engine-behaviour.md — See how docs name reading roles
- search_files: quality|QA|reviewer|command output @ docs/agent-context.md — See how agent-context names reading roles
- read_file: src/forgel/task_review.py — Read review context window and prompt building
- read_file: src/forgel/task_review.py — Read review run flow and quality check gate invocation
- read_file: src/forgel/task_review.py — Read review run flow and quality check gate invocation
- read_file: src/forgel/task_review.py — Read _qa_materials implementation
- search_files: prove-in-a-declared-real-end-to-end|quality-check role|quality check role|reading roles @ docs/program — Find plan language about the scenario
- search_files: quality|reviewer|release audit|end-to-end @ docs/program/plans — Find release plan details
- run: ['ls', 'docs/program'] — List control program directories
- search_files: prove-in-a-declared-real-end-to-end|long command output|quality-check @ docs/program/agent — Find agent report or transcript for sibling tasks
- run: ['ls', 'docs/program/plans'] — List plans directory
- run: ['ls', 'docs/program/tasks'] — List task records of current release
- read_file: docs/program/tasks/20261223163325_prove-in-a-declared-real-end-to-end-scen.json — Read task record for scope and state
- read_file: docs/program/tasks/20261223163325_deliver-full-command-output-tail-include.json — Read sibling task record for implemented work
- read_file: docs/program/tasks/20261223163325_stop-cutting-command-output-by-character.json — Read sibling task record
- read_file: docs/program/plans/20261223162001_user-messages-handled-inside-the-daemon-.md — Read release plan description for the scenario
- search_files: class ScriptedModelClient @ src/forgel/model.py — Find the scripted model client
- read_file: tests/test_e2e.py — Read unit tests describing declared e2e gates
- read_file: src/forgel/context_window.py — Read ContextWindow rendering and paging
- search_files: def manifest_entries|"test":|entry.get\("test"\)|test_commands|test: @ src/forgel — Understand how repository unit commands are declared in program manifest
- read_file: src/forgel/model.py — Read ScriptedModelClient
- search_files: 4000|8_000|8000|2000|10000|10_000|character|chars @ docs/agent-context.md — See former output limits mentioned in docs
- search_files: 4000|8000|2000|32000|16_000|MAX_|OUTPUT_LIMIT|bounded|characters @ tests — Find test fixtures referencing former limits
- read_file: docs/agent-context.md — Read described former command output limits
- read_file: src/forgel/release_train.py — Read audit prompt construction and context page handling
- search_files: run_control_e2e|scenario_selection|control_extraction|acceptance_e2e @ tests — Find existing tests for control e2e scenario selection
- search_files: control_extraction|acceptance_e2e|run_control_e2e @ . — Find all references to control e2e scenarios
- read_file: tests/test_e2e.py — Read declared control scenario tests
- read_file: tests/test_e2e_layout.py — Read control scenario declaration assertion
- read_file: tests/test_project_test_environment.py — Read scenario progress test referencing control scenario list
- search_files: control_extraction|acceptance_e2e|run_control_e2e|control repository @ tests/e2e/README.md — Find where the control gate is described in e2e README
- search_files: run_control_e2e|control_extraction|acceptance_e2e @ docs — Find documentation describing declared e2e set
- search_files: run_control_e2e|control_extraction|acceptance_e2e @ README.md — Check README mention of scenario set
- search_files: e2e_scenarios|scenarios\( @ tests — Find tests validating declared scenario lists
- search_files: SCENARIOS|long_output_reaches_reading_roles @ tests — Check if new scenario name already referenced anywhere
- read_file: tests/test_project_test_environment.py — Read environment contract scenario count test
- search_files: def wrap_local|def wrap_|adapter @ src/forgel/test_wrapper.py — Inspect test wrapper wrapping of command output
- read_file: src/forgel/test_wrapper.py — Read wrap_local implementation
- read_file: src/forgel/test_wrapper.py — Read wrap_local details
- read_file: src/forgel/test_wrapper.py — Read wrapper run loop to ensure long output passes through
- read_file: src/forgel/watchdog.py — Read watchdog.run_command output capture and preserve
- search_files: def _audit_evidence|def _audit_validity_errors|def _audit_findings_problem|def _audit_with_results @ src/forgel/release_train.py — Find audit evidence and validity checks
- read_file: tests/test_release_train.py — Read release audit test helpers and fixtures
- search_files: def _release\(|def _audit_with_results @ tests/test_release_train.py — Locate release audit test helpers
- read_file: src/forgel/release_train.py — Read audit evidence and validity checks
- read_file: tests/test_release_train.py — Read _release and _audit_with_results helpers
- read_file: src/forgel/release_train.py — Read audit_release result handling after verdict
- read_file: tests/test_release_train.py — Read release train test project fixture setup
- read_file: tests/e2e/run_control_e2e.py — Re-check imports and helpers in control e2e driver
- read_file: src/forgel/program_manifest.py — Read program manifest entries format and write_program
- read_file: src/forgel/adopt.py — Read how test commands are initialized in manifest
- search_files: def plan_release\( @ src/forgel/release_train.py — Locate plan_release function
- read_file: src/forgel/release_train.py — Read plan_release implementation and requirements
- read_file: src/forgel/release_train.py — Read plan_release parameters and behaviour
- search_files: def create_project @ src/forgel/projects.py — Read create_project signature
- read_file: src/forgel/projects.py — Read create_project implementation
- search_files: def create_task\( @ src/forgel/tasks.py — Read create_task signature
- read_file: src/forgel/tasks.py — Read create_task implementation
- read_file: src/forgel/tasks.py — Read create_task parameters
- search_files: def _audit_diff_fits|def _audit_chunk_tokens|def _audit_window @ src/forgel/release_train.py — Read audit diff fitting check
- read_file: src/forgel/release_train.py — Read audit diff fitting helper
- read_file: src/forgel/release_train.py — Read audit window and diff fitting logic
- search_files: class EventStream|def emit @ src/forgel/test_wrapper.py — Check wrapper event stream destination
- read_file: src/forgel/test_wrapper.py — Read EventStream
- read_file: tests/test_test_progress.py — Check scenario declaration references in test progress test
- read_file: tests/test_e2e.py — Check end of e2e tests
- edit_file: tests/e2e/run_control_e2e.py — Declare the new named scenario and import the real product paths it drives
- edit_file: tests/e2e/run_control_e2e.py — Define the long failing output fixture and audit answer of the new scenario
- edit_file: tests/e2e/run_control_e2e.py — Add the recording model stand-in and helpers for the scenario observations
- edit_file: tests/e2e/run_control_e2e.py — Add the real long-output scenario driving task quality check and release audit
- read_file: environment.yaml — Read environment contract header comments for update
- read_file: environment.yaml — Read declared scenario list for update
- edit_file: environment.yaml — Describe the new scenario and what it proves in the declared set
- edit_file: environment.yaml — Declare the new scenario in the declared end-to-end scenario list
- read_file: environment.yaml — Verify environment comment flows correctly
- edit_file: environment.yaml — Keep the environment comment readable
- edit_file: tests/e2e/README.md — List the control driver where the e2e drivers are described
- edit_file: tests/e2e/README.md — Describe the new scenario and what it proves where the declared set is described
- edit_file: tests/test_e2e.py — Update the declared control scenario selection test for the new scenario
- edit_file: tests/test_e2e_layout.py — Update the declared scenario list assertion for the control e2e command
- bash: cd /Users/okalistratov/Documents/sites/metaharness && FORGEL_E2E_SCENARIOS=long_output_reaches_reading_roles PYTHONPATH=src python3 tests/e2e/run_control_e2e.py — Verify the new scenario runs and reports the received tails
- run: ['env', 'FORGEL_E2E_SCENARIOS=long_output_reaches_reading_roles', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Run the new scenario on its own to verify its outcome and reported observations
- run: ['python3', '-m', 'unittest', 'tests.test_e2e', 'tests.test_e2e_layout', 'tests.test_project_test_environment'] — Verify the updated declaration and selection checks pass
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=long_output_reaches_reading_roles', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Run the new scenario through the declared wrapper command
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=long_output_reaches_reading_roles,acceptance_e2e,control_extraction', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Verify the scenario gives the same outcome when the declared set runs in another order
- search_files: declared end-to-end|e2e_scenarios|control_extraction|acceptance_e2e|long_output @ docs — Check for any other documentation describing the declared e2e set
- search_files: declared end-to-end|e2e_scenarios|control_extraction @ README.md — Check root README for declared set description
- read_file: docs/engine-behaviour.md — Read the declared end-to-end description in engine behaviour docs
- edit_file: tests/e2e/README.md — Keep the driver count consistent with the added control driver entry
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Check modified Python files compile cleanly
