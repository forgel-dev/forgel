# Agent Run: Make the engine unit suite pass again

- Task: `20261221160935_make-the-engine-unit-suite-pass-again`
- Status: `done`
- Repository: `main`
- Steps: 19
- Finished: 2026-12-21T18:27:21+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The defect was the incomplete declaration, not the implemented scenario: removing endpoint_rule from the driver would have dropped an implemented end-to-end scenario and changed the declared end-to-end set, which the task forbids, so the declaration was completed instead.
- No documentation text was changed: tests/e2e/README.md does not enumerate daemon API scenario names and the endpoint rule it covers is already described as product behaviour in docs/daemon-api.md.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 19
- Estimated input tokens (all calls): 1972313
- Provider input/output tokens: 2305682 / 9613
- Provider cache hit/miss tokens: 2166656 / 139026
- Estimated prompt at the end: 133333 tokens
- State: not needed

## Specification (`docs/program/specs/20261221160935_make-the-engine-unit-suite-pass-again.md`)

# Task Spec: Make the engine unit suite pass again

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the engine unit suite pass again |
| Project | — |
| Task | `20261221160935_make-the-engine-unit-suite-pass-again` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-21T17:27:27+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine's own unit suite does not finish green, so the release gate that relies on it cannot pass and the release cannot be trusted or completed.

**Outcome:** The engine's declared unit suite finishes successfully with every executed test passing, and no existing test has been deleted, skipped, disabled or weakened to reach that result.

## Product Intent

Unit tests are the gate that states product health for each repository and are run once for a release, so a failing suite must be corrected rather than hidden.

## User Experience

The owner and the release audit see a green unit gate for the engine; the failures were corrected in product behaviour and no manual step or relaxed test was needed.

## Roadmap

—

## Goals

- The engine's declared unit suite finishes successfully with no failing or errored test.
- The full existing test set stays present, enabled and unweakened.
- The release unit gate is green and the result is reproducible from a fresh run.

## Non-Goals

- Changing the declared end-to-end set, its scenarios or its commands.
- Delivering new daemon API capability or any other work of the release.
- Changing any part of the product outside the engine being corrected.
- Deleting, skipping, disabling or loosening tests to obtain a passing suite.
- Adding an automated check that reads documentation.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-125: Unit tests belong to the repository gate; the environment contract declares build, setup and end-to-end gates only, and the release audit runs each repository's unit suite once. | Recorded user decisions D-125 |
| — | D-123: Automated tests that read documentation are forbidden; documentation correctness is established by review of the text. | Recorded user decisions D-123 |
| — | D-085/D-087: No hard limits or retry counters that interrupt the development loop may be introduced. | Recorded user decisions D-085 and D-087 |
| — | D-122: End-to-end rules stay binding, including deterministic verifiable outcomes and full state reset; this task does not alter the declared end-to-end set. | Recorded user decisions D-122 |

## Functional Requirements

- **FR-1**: The engine's declared unit suite completes successfully and reports no failing, errored or skipped test.
- **FR-2**: Every test present in the declared unit suite before the change is still present, enabled and unweakened, and every executed test passes.
- **FR-3**: Any genuine defect exposed by the suite is corrected in product behaviour, so the passing result comes from fixed behaviour rather than from relaxed expectations.

## User Stories

- As the project owner, I want the engine's unit suite to pass without weakened tests, so that the release gate reflects real product health.

## Acceptance Criteria

- **AC-1**: The engine's declared unit suite completes successfully and reports no failing, errored or skipped test.
- **AC-2**: No existing test is deleted, skipped, disabled or loosened, and the suite runs every test it ran before, all of them passing.
- **AC-3**: The declared unit suite passes again on a fresh, unaided run of the engine, with no manual step and no outside service involved.

## Work Packages

### 1. Green engine unit gate
- The engine's declared unit suite completes successfully and reports no failing, errored or skipped test.
- Every test present in the declared unit suite before the change is still present, enabled and unweakened, and every executed test passes.
- Any genuine defect exposed by the suite is corrected in product behaviour, so the passing result comes from fixed behaviour rather than from relaxed expectations.
- The engine's declared unit suite completes successfully and reports no failing, errored or skipped test.
- No existing test is deleted, skipped, disabled or loosened, and the suite runs every test it ran before, all of them passing.
- The declared unit suite passes again on a fresh, unaided run of the engine, with no manual step and no outside service involved.

## End-to-end Scope

—

## Scope Boundaries

- Find and correct every failing or erroring case in the engine's declared unit suite.
- Make the complete unit suite finish successfully with no failing, errored or skipped test.
- Keep the whole existing test set so the passing result reflects real product health.
- Changing the declared end-to-end set, its scenarios or its commands.
- Delivering new daemon API capability or any other work of the release.
- Changing any part of the product outside the engine being corrected.
- Deleting, skipping, disabling or loosening tests to obtain a passing suite.
- Adding an automated check that reads documentation.

## Risks

- A real defect behind a failing test may be larger than expected and demand more product change than a superficial correction.
- The wish for a green suite can tempt removing, skipping or loosening tests; that is forbidden and must be rejected at review.
- A flaky test could pass once while the underlying defect stays; determinism has to be shown.
- Concurrent work on the same product can interact with this correction and has to be reconciled.
- A failing test that asserts on documentation text would collide with the rule that no existing test may be removed; such a case must be resolved without weakening coverage and without adding a check that reads documentation.

## Open Questions

- None.

## Assumptions

- The failing suite is the engine's own unit suite, and its failures come either from current product behaviour or from a test premise that can be corrected without reducing what the test asserts.
- Correcting product behaviour is permitted and expected wherever a test exposes a genuine defect.
- The suite can be run and its result observed without outside services.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-12-21 — Initial specification for making the engine unit suite pass again.
- 1.1.0 — 2026-12-21 — Reworded to keep functional requirements only and grouped them into one work package.
- 1.2.0 — 2026-12-21 — Work package given an explicit title.


## Summary

The declared unit suite was red because of one genuine product defect in the environment contract: `environment.yaml` declared the named scenarios of the daemon API end-to-end command without `endpoint_rule`, while the daemon API driver implements that scenario (its facts, runner and position in the scenario order) and already runs it in the declared e2e command. Selecting the declared named set therefore silently skipped one scenario of the gate, and `DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared` failed on the mismatch.

Fix: added `endpoint_rule` to the `e2e_scenarios` entry for `run_daemon_api_e2e.py` in `environment.yaml`, in the order the driver declares its scenarios.

Verification: a fresh, unaided run of the declared unit suite (`python3 -m unittest discover -s tests`) finished with `Ran 2128 tests ... OK` — the same 2128 tests as before the change, with no failing, errored or skipped test. The affected modules (`tests.test_daemon_api_e2e`, `tests.test_project_test_environment`, `tests.test_test_progress`, `tests.test_environment`) also pass on their own. No test was deleted, skipped, disabled or loosened; no test or e2e command was changed.; reverted temporary files: environment.yaml

## Files Changed

This task's own work only; work another task recorded is not part of it.

No change of this task's own work: this task has no change of its own.

## Commands

- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-c", "import subprocess,sys; p=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests'],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True); print(p.stderr[-60000:])"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_daemon_api_e2e", "tests.test_project_test_environment", "tests.test_test_progress", "tests.test_environment"]` → exit 0
- `["python3", "-c", "import subprocess,sys; p=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests'],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True); print(p.stderr[-40000:]); sys.exit(p.returncode)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_project_test_environment", "tests.test_test_progress", "tests.test_environment"]` → exit 0

## Final Test Output

```
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00119, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006171, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007587, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001949, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001619, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001951, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001854, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002269, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.001562, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001563, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001418, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.002s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
FORGEL_TEST_EVENT {"duration": 0.001549, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002456, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001562, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00193, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002459, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001969, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002219, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.004s)
FORGEL_TEST_EVENT {"duration": 0.00431, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.002s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.001814, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.002s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
FORGEL_TEST_EVENT {"duration": 0.001679, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001724, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_start"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run (0.000s)
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child
FORGEL_TEST_EVENT {"duration": 0.000253, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child (0.060s)
running tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter
FORGEL_TEST_EVENT {"duration": 0.059653, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_finish"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_start"}
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic (0.077s)
FORGEL_TEST_EVENT {"duration": 0.077468, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_start"}
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network (0.030s)
running tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter
FORGEL_TEST_EVENT {"duration": 0.029651, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_start"}
passed tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002556, "status": "passed", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper (0.390s)
FORGEL_TEST_EVENT {"duration": 0.389795, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper (3.636s)
FORGEL_TEST_EVENT {"duration": 3.636108, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000686, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end (1.924s)
FORGEL_TEST_EVENT {"duration": 1.924176, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated (0.127s)
FORGEL_TEST_EVENT {"duration": 0.126903, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none (1.618s)
FORGEL_TEST_EVENT {"duration": 1.617552, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events (0.917s)
FORGEL_TEST_EVENT {"duration": 0.91712, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario (0.012s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay
FORGEL_TEST_EVENT {"duration": 0.011581, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay (0.000s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own
FORGEL_TEST_EVENT {"duration": 0.000387, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own (0.117s)
FORGEL_TEST_EVENT {"duration": 0.116755, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail (0.172s)
FORGEL_TEST_EVENT {"duration": 0.172152, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress (0.966s)
FORGEL_TEST_EVENT {"duration": 0.966028, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner (0.173s)
FORGEL_TEST_EVENT {"duration": 0.173071, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary (0.981s)
FORGEL_TEST_EVENT {"duration": 0.980797, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result (0.171s)
FORGEL_TEST_EVENT {"duration": 0.170627, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_finish"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule (0.005s)
running tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role
FORGEL_TEST_EVENT {"duration": 0.005254, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009991, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000141, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_start"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example (0.000s)
running tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests
passed tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests (0.002s)
running tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.00199, "status": "passed", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper (0.192s)
FORGEL_TEST_EVENT {"duration": 0.192317, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper (0.194s)
FORGEL_TEST_EVENT {"duration": 0.194076, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper (0.192s)
FORGEL_TEST_EVENT {"duration": 0.191957, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper (0.186s)
FORGEL_TEST_EVENT {"duration": 0.186216, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper (0.189s)
FORGEL_TEST_EVENT {"duration": 0.188639, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test (0.169s)
FORGEL_TEST_EVENT {"duration": 0.169323, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status (0.461s)
FORGEL_TEST_EVENT {"duration": 0.460763, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going
passed tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going (1.348s)
FORGEL_TEST_EVENT {"duration": 1.347616, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape
passed tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape (0.406s)
FORGEL_TEST_EVENT {"duration": 0.406072, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end (2.215s)
FORGEL_TEST_EVENT {"duration": 2.214629, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue
passed tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue (0.517s)
FORGEL_TEST_EVENT {"duration": 0.517362, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained
passed tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained (0.173s)
FORGEL_TEST_EVENT {"duration": 0.173156, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue
passed tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue (1.535s)
FORGEL_TEST_EVENT {"duration": 1.534958, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_finish"}
running tests.test_environment.CommandArgvTest.test_a_shell_wrapped_command_finds_the_interpreter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.CommandArgvTest.test_a_shell_wrapped_command_finds_the_interpreter", "type": "test_start"}
passed tests.test_environment.CommandArgvTest.test_a_shell_wrapped_command_finds_the_interpreter (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054863, "status": "passed", "test": "tests.test_environment.CommandArgvTest.test_a_shell_wrapped_command_finds_the_interpreter", "type": "test_finish"}
running tests.test_environment.CommandArgvTest.test_empty_command_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.CommandArgvTest.test_empty_command_is_rejected", "type": "test_start"}
passed tests.test_environment.CommandArgvTest.test_empty_command_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000303, "status": "passed", "test": "tests.test_environment.CommandArgvTest.test_empty_command_is_rejected", "type": "test_finish"}
running tests.test_environment.CommandArgvTest.test_other_executables_are_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.CommandArgvTest.test_other_executables_are_kept", "type": "test_start"}
passed tests.test_environment.CommandArgvTest.test_other_executables_are_kept (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00015, "status": "passed", "test": "tests.test_environment.CommandArgvTest.test_other_executables_are_kept", "type": "test_finish"}
running tests.test_environment.CommandArgvTest.test_python_is_resolved_to_the_running_interpreter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.CommandArgvTest.test_python_is_resolved_to_the_running_interpreter", "type": "test_start"}
passed tests.test_environment.CommandArgvTest.test_python_is_resolved_to_the_running_interpreter (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000146, "status": "passed", "test": "tests.test_environment.CommandArgvTest.test_python_is_resolved_to_the_running_interpreter", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_a_linked_project_with_separate_control_finds_the_main_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_a_linked_project_with_separate_control_finds_the_main_contract", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_a_linked_project_with_separate_control_finds_the_main_contract (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003184, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_a_linked_project_with_separate_control_finds_the_main_contract", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_a_single_repository_contract_is_discovered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_a_single_repository_contract_is_discovered", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_a_single_repository_contract_is_discovered (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003196, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_a_single_repository_contract_is_discovered", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_explicit_repository_is_the_workdir
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_explicit_repository_is_the_workdir", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_explicit_repository_is_the_workdir (0.003s)
running tests.test_environment.LoadEnvironmentTest.test_legacy_contract_is_loaded_from_the_project_root
FORGEL_TEST_EVENT {"duration": 0.002717, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_explicit_repository_is_the_workdir", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_legacy_contract_is_loaded_from_the_project_root", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_legacy_contract_is_loaded_from_the_project_root (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001332, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_legacy_contract_is_loaded_from_the_project_root", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_malformed_contract_raises_instead_of_falling_back", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_malformed_contract_raises_instead_of_falling_back
passed tests.test_environment.LoadEnvironmentTest.test_malformed_contract_raises_instead_of_falling_back (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00121, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_malformed_contract_raises_instead_of_falling_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_missing_build_path_is_rejected", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_missing_build_path_is_rejected
passed tests.test_environment.LoadEnvironmentTest.test_missing_build_path_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000953, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_missing_build_path_is_rejected", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_missing_contract_returns_none
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_missing_contract_returns_none", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_missing_contract_returns_none (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000454, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_missing_contract_returns_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_several_repositories_default_to_the_project_root", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_several_repositories_default_to_the_project_root
passed tests.test_environment.LoadEnvironmentTest.test_several_repositories_default_to_the_project_root (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002468, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_several_repositories_default_to_the_project_root", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_sole_repository_is_the_default_workdir", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_sole_repository_is_the_default_workdir
passed tests.test_environment.LoadEnvironmentTest.test_sole_repository_is_the_default_workdir (0.003s)
running tests.test_environment.LoadEnvironmentTest.test_the_control_repository_contract_wins
FORGEL_TEST_EVENT {"duration": 0.002953, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_sole_repository_is_the_default_workdir", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_the_control_repository_contract_wins", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_the_control_repository_contract_wins (0.003s)
running tests.test_environment.LoadEnvironmentTest.test_unknown_mount_repository_is_rejected
FORGEL_TEST_EVENT {"duration": 0.002798, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_the_control_repository_contract_wins", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_unknown_mount_repository_is_rejected", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_unknown_mount_repository_is_rejected (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002104, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_unknown_mount_repository_is_rejected", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_unknown_repository_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_unknown_repository_is_rejected", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_unknown_repository_is_rejected (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001845, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_unknown_repository_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_absolute_build_path_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_absolute_build_path_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_absolute_build_path_is_rejected (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_an_unknown_e2e_requirement_is_rejected
FORGEL_TEST_EVENT {"duration": 0.000193, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_absolute_build_path_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_an_unknown_e2e_requirement_is_rejected", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_an_unknown_e2e_requirement_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000123, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_an_unknown_e2e_requirement_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_block_list_and_flow_list_are_equivalent", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_block_list_and_flow_list_are_equivalent
passed tests.test_environment.ParseEnvironmentTest.test_block_list_and_flow_list_are_equivalent (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000242, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_block_list_and_flow_list_are_equivalent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_build_is_an_alternative_to_image", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_build_is_an_alternative_to_image
passed tests.test_environment.ParseEnvironmentTest.test_build_is_an_alternative_to_image (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_build_is_an_alternative_to_image", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_comments_and_quotes", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_comments_and_quotes
passed tests.test_environment.ParseEnvironmentTest.test_comments_and_quotes (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000123, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_comments_and_quotes", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_duplicate_key_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_duplicate_key_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_duplicate_key_is_rejected", "type": "test_finish"}
passed tests.test_environment.ParseEnvironmentTest.test_duplicate_key_is_rejected (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_empty_contract_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_empty_contract_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_empty_contract_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_env_cannot_override_the_sandbox_home
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_empty_contract_is_rejected", "type": "test_finish"}
passed tests.test_environment.ParseEnvironmentTest.test_env_cannot_override_the_sandbox_home (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_env_mapping_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_env_cannot_override_the_sandbox_home", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_env_cannot_override_the_sandbox_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_env_mapping_is_parsed", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_env_mapping_is_parsed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_env_mapping_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_env_must_be_a_mapping", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_env_must_be_a_mapping
passed tests.test_environment.ParseEnvironmentTest.test_env_must_be_a_mapping (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000105, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_env_must_be_a_mapping", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_escaping_build_path_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_escaping_build_path_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_escaping_build_path_is_rejected (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_image_and_build_together_are_rejected
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_escaping_build_path_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_image_and_build_together_are_rejected", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_image_and_build_together_are_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_image_and_build_together_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_image_may_contain_a_colon", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_image_may_contain_a_colon
passed tests.test_environment.ParseEnvironmentTest.test_image_may_contain_a_colon (0.000s)
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_image_may_contain_a_colon", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_invalid_env_name_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_env_name_is_rejected", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_invalid_env_name_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_env_name_is_rejected", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_invalid_health_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_health_is_rejected", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_invalid_health_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 6.3e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_health_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_ports_are_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_invalid_ports_are_rejected
passed tests.test_environment.ParseEnvironmentTest.test_invalid_ports_are_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000207, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_ports_are_rejected", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_invalid_repo_name_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_invalid_repo_name_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_repo_name_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_repo_name_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_mounting_the_working_repository_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_mounting_the_working_repository_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_mounting_the_working_repository_is_rejected (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_parses_every_contract_field
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_mounting_the_working_repository_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_parses_every_contract_field", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_parses_every_contract_field (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000212, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_parses_every_contract_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_render_round_trips", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_render_round_trips
passed tests.test_environment.ParseEnvironmentTest.test_render_round_trips (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000276, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_render_round_trips", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_render_round_trips_named_scenarios_and_requirements
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_render_round_trips_named_scenarios_and_requirements", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_render_round_trips_named_scenarios_and_requirements (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000165, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_render_round_trips_named_scenarios_and_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_single_command_string_is_normalized", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_single_command_string_is_normalized
passed tests.test_environment.ParseEnvironmentTest.test_single_command_string_is_normalized (0.000s)
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_single_command_string_is_normalized", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_the_removed_test_command_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_the_removed_test_command_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_the_removed_test_command_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_the_removed_test_command_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_unexpected_indentation_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_unexpected_indentation_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_unexpected_indentation_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_unexpected_indentation_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_unknown_field_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_unknown_field_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_unknown_field_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_unknown_field_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_unterminated_flow_list_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_unterminated_flow_list_is_rejected", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_unterminated_flow_list_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_repository_declares_the_e2e_gates", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_unterminated_flow_list_is_rejected (0.000s)
running tests.test_environment.RepositoryEnvironmentTest.test_the_repository_declares_the_e2e_gates
passed tests.test_environment.RepositoryEnvironmentTest.test_the_repository_declares_the_e2e_gates (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001298, "status": "passed", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_repository_declares_the_e2e_gates", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_repository_environment_contract_is_valid", "type": "test_start"}
running tests.test_environment.RepositoryEnvironmentTest.test_the_repository_environment_contract_is_valid
passed tests.test_environment.RepositoryEnvironmentTest.test_the_repository_environment_contract_is_valid (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001103, "status": "passed", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_repository_environment_contract_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_terminal_gate_environment_carries_its_terminal", "type": "test_start"}
running tests.test_environment.RepositoryEnvironmentTest.test_the_terminal_gate_environment_carries_its_terminal
passed tests.test_environment.RepositoryEnvironmentTest.test_the_terminal_gate_environment_carries_its_terminal (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000899, "status": "passed", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_terminal_gate_environment_carries_its_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.TerminalGateDriverTest.test_a_machine_without_the_client_library_fails_and_names_it", "type": "test_start"}
running tests.test_environment.TerminalGateDriverTest.test_a_machine_without_the_client_library_fails_and_names_it
passed tests.test_environment.TerminalGateDriverTest.test_a_machine_without_the_client_library_fails_and_names_it (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013929, "status": "passed", "test": "tests.test_environment.TerminalGateDriverTest.test_a_machine_without_the_client_library_fails_and_names_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.TerminalGateDriverTest.test_the_client_library_and_its_input_extension_are_one_installation", "type": "test_start"}
running tests.test_environment.TerminalGateDriverTest.test_the_client_library_and_its_input_extension_are_one_installation
passed tests.test_environment.TerminalGateDriverTest.test_the_client_library_and_its_input_extension_are_one_installation (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00334, "status": "passed", "test": "tests.test_environment.TerminalGateDriverTest.test_the_client_library_and_its_input_extension_are_one_installation", "type": "test_finish"}

----------------------------------------------------------------------
Ran 107 tests in 19.334s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 107, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Find failing tests in the declared unit suite
- bash: python3 -m unittest discover -s tests 2>&1 | grep -E "^(FAIL|ERROR|OK|FAILED|Ran )" | head -100 — Get the summary of failing and erroring tests
- run: ['python3', '-c', "import subprocess,sys; p=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests'],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True); print(p.stderr[-60000:])"] — Capture only the unittest summary with failures and errors
- read_file: tests/test_daemon_api_e2e.py
- search_files: SCENARIO_ORDER @ .
- search_files: progress_reaches_watchdog @ .
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: environment.yaml
- search_files: def scenario_endpoint_rule @ .
- read_file: tests/test_daemon_api_e2e.py
- search_files: endpoint @ tests/test_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- search_files: e2e_scenarios @ .
- search_files: endpoint_rule|def .*_facts @ tests/e2e/run_daemon_api_e2e.py
- read_file: tests/test_daemon_api_e2e.py
- read_file: tests/test_daemon_api_e2e.py
- search_files: PROJECT_E2E_SCRIPTS|run_daemon_api_e2e @ .
- read_file: tests/test_project_test_environment.py
- read_file: tests/test_test_progress.py
- read_file: tests/e2e/README.md
- read_file: tests/e2e/README.md
- read_file: tests/e2e/README.md
- search_files: daemon_lifecycle @ .
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- search_files: progress_reaches_watchdog|protocol_version|interrupt_in_flight|questions_and_answers @ tests/e2e/README.md
- search_files: endpoint @ docs/daemon-api.md
- edit_file: environment.yaml — Declare the implemented endpoint_rule scenario in the environment contract so the named scenarios match the gate the command runs
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_daemon_api_e2e', 'tests.test_project_test_environment', 'tests.test_test_progress', 'tests.test_environment'] — Verify the previously failing test and the tests that read the environment's declared scenarios
- run: ['python3', '-c', "import subprocess,sys; p=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests'],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True); print(p.stderr[-40000:]); sys.exit(p.returncode)"] — Confirm the declared unit suite now completes with no failing, errored or skipped test
