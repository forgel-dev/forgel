# Agent Run: Make the engine unit suite pass again

- Task: `20261221160935_make-the-engine-unit-suite-pass-again`
- Status: `done`
- Repository: `main`
- Steps: 26
- Finished: 2026-12-21T18:30:51+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The declared named-scenario list is the only declaration that disagreed with the implemented scenario set; the driver and its scenario order are unchanged.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 26
- Estimated input tokens (all calls): 2306544
- Provider input/output tokens: 2679790 / 11032
- Provider cache hit/miss tokens: 2482816 / 196974
- Estimated prompt at the end: 62106 tokens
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
| Created | 2026-12-21T18:29:36+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine repository's own unit suite is red because the announcement of daemon API end-to-end scenarios omits one scenario that the daemon API acceptance scenarios already implement and run. The release's repository gate must be green without removing, skipping, renaming or weakening any test, and without removing an implemented scenario or changing what the existing end-to-end command executes.

**Outcome:** The engine unit suite completes with every test passing. The announced named-scenario list for the daemon API end-to-end surface names exactly the scenarios that are implemented and run, including the previously omitted already-implemented scenario. No test is removed, skipped, renamed, weakened or edited; no implemented scenario or existing declared end-to-end command changes.

## Product Intent

Keep the engine repository gate trustworthy while the daemon API contract release is in flight: the announced end-to-end scenario set must reflect the scenarios actually implemented and run, without changing product behavior or reducing coverage.

## User Experience

No user-facing product behavior changes. The owner sees the release continue because the engine repository's test gate is green, while the daemon API end-to-end scenarios and their coverage remain intact.

## Roadmap

—

## Goals

- Make the engine repository's own unit suite pass completely.
- Bring the announced daemon API end-to-end scenario list into exact agreement with the scenarios already implemented and run.
- Preserve all existing tests, assertions, implemented scenarios and declared end-to-end commands.
- Keep the release moving by restoring a green repository test gate without changing product behavior.

## Non-Goals

- Adding a new daemon API capability or changing daemon API behavior, protocol versioning, event streaming, user questions and answers, or request interruption.
- Adding, removing, renaming or changing any implemented end-to-end scenario, or changing what the existing declared end-to-end commands execute.
- Changing the announced scenario list for any purpose other than naming scenarios that are already implemented and run.
- Removing the already implemented daemon API scenario from the implementation to match an older announcement.
- Removing, skipping, renaming, weakening, loosening or editing any test or assertion.
- Adding automated checks that read documentation files; documentation correctness remains established by review.
- Changing the release process, roadmap or other tasks.
- Changing the single test-progress wrapper or introducing test-environment presets.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-122: End-to-end rules are binding: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a proportionate reset cost. | User decision log, D-122 |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, D-123 |
| — | D-129: Any test at any stage runs only through one internal test-progress wrapper that emits structured real-time progress events suitable for the watchdog. | User decision log, D-129 |
| — | D-130: Test environment setup begins with an adapter for the wrapper; tests expose progress as it happens without buffered accumulation, and no presets are created. | User decision log, D-130 |
| — | D-131: A single wrapper invokes any tests at any stage, and the project's own test environment is reconfigured to an adapter for it. | User decision log, D-131 |

## Functional Requirements

- **FR-1**: The engine repository's own unit suite must complete with every test passing, with no failure or error remaining.
- **FR-2**: The announced named-scenario list for the daemon API end-to-end surface must name exactly the scenarios that the daemon API acceptance scenarios implement and run: every implemented scenario is named, and no scenario is named that is not implemented.
- **FR-3**: Bringing the announcement into agreement must include the already implemented and already run daemon API scenario that the announcement omitted; it must not add a new scenario, remove an implemented scenario, rename a scenario, or change what the existing declared end-to-end command executes.
- **FR-4**: No existing test may be removed, skipped, renamed, weakened or edited; all existing assertions must remain in force.

## User Stories

- As a maintainer, I want the engine repository's own unit suite to pass so that the release's repository test gate is green.
- As a reviewer, I want the announced daemon API end-to-end scenario names to match the scenarios actually implemented and run so that the declaration is trustworthy.
- As the owner, I want no test or implemented scenario removed, skipped or weakened so that restoring the gate does not reduce coverage.

## Acceptance Criteria

- **AC-1**: Judged by the repository test gate: the engine unit suite completes with every test passing and with no failure, error or newly skipped test.
- **AC-2**: Judged by the repository test gate: the consistency check comparing the announced scenario names with the implemented daemon API scenario set passes, and the two sets agree exactly.
- **AC-3**: Judged by review: the set of implemented daemon API scenarios and the set of scenarios the existing declared end-to-end command executes are unchanged; the omitted scenario that was already implemented and run is now named in the announcement, with no scenario added, removed or renamed.
- **AC-4**: Judged by review: no test is removed, skipped, renamed, weakened or edited, and the change is limited to bringing the announced scenario names into agreement with the scenarios already implemented and run.

## Work Packages

### 1. All requirements
- The engine repository's own unit suite must complete with every test passing, with no failure or error remaining.
- The announced named-scenario list for the daemon API end-to-end surface must name exactly the scenarios that the daemon API acceptance scenarios implement and run: every implemented scenario is named, and no scenario is named that is not implemented.
- Bringing the announcement into agreement must include the already implemented and already run daemon API scenario that the announcement omitted; it must not add a new scenario, remove an implemented scenario, rename a scenario, or change what the existing declared end-to-end command executes.
- No existing test may be removed, skipped, renamed, weakened or edited; all existing assertions must remain in force.
- Judged by the repository test gate: the engine unit suite completes with every test passing and with no failure, error or newly skipped test.
- Judged by the repository test gate: the consistency check comparing the announced scenario names with the implemented daemon API scenario set passes, and the two sets agree exactly.
- Judged by review: the set of implemented daemon API scenarios and the set of scenarios the existing declared end-to-end command executes are unchanged; the omitted scenario that was already implemented and run is now named in the announcement, with no scenario added, removed or renamed.
- Judged by review: no test is removed, skipped, renamed, weakened or edited, and the change is limited to bringing the announced scenario names into agreement with the scenarios already implemented and run.

## End-to-end Scope

—

## Scope Boundaries

- Bring the announced named-scenario list for the daemon API end-to-end surface into exact agreement with the scenarios the daemon API acceptance scenarios already implement and run.
- Name the already implemented and already run daemon API scenario that the announcement currently omits.
- Ensure the engine repository's own unit suite completes with every test passing.
- Preserve every implemented end-to-end scenario, every existing declared end-to-end command, and every existing test and assertion.
- Adding a new daemon API capability or changing daemon API behavior, protocol versioning, event streaming, user questions and answers, or request interruption.
- Adding, removing, renaming or changing any implemented end-to-end scenario, or changing what the existing declared end-to-end commands execute.
- Changing the announced scenario list for any purpose other than naming scenarios that are already implemented and run.
- Removing the already implemented daemon API scenario from the implementation to match an older announcement.
- Removing, skipping, renaming, weakening, loosening or editing any test or assertion.
- Adding automated checks that read documentation files; documentation correctness remains established by review.
- Changing the release process, roadmap or other tasks.
- Changing the single test-progress wrapper or introducing test-environment presets.

## Risks

- A completion step could treat the announcement alignment as a temporary file and revert it if the scope is misread; this specification explicitly places bringing the announced scenario names into agreement with already implemented and run scenarios in scope.
- The alignment could be incorrectly implemented by removing the implemented daemon API scenario or by editing the consistency test instead of naming the already-run scenario; both violate the requirements.
- Additional unit failures may appear after the announcement mismatch is corrected; they remain part of the same repository gate and must be fixed without weakening or deleting tests.
- The binding end-to-end rules on deterministic outcomes and full state reset continue to apply to the already implemented scenario; the announcement alignment must not be used as a reason to drop or bypass it.

## Open Questions

- None.

## Assumptions

- The failing unit check is the mismatch between the announced named-scenario list and the daemon API scenarios already implemented and run; aligning the announcement is expected to make the unit suite green.
- The omitted scenario is already implemented and already runs under the existing declared end-to-end command, so naming it in the announcement adds no new scenario and requires no command change.
- The existing unit suite is the engine repository's gate for this task; the release audit separately runs the full declared end-to-end set.
- No product code or runtime behavior change is required for the declaration alignment itself; any other unit-suite failure discovered must be resolved without weakening tests or changing the implemented scenario set.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification for restoring the engine repository's unit suite gate.
- 1.1.0 — Corrected scope after the rejected specification: bringing the announced daemon API scenario names into exact agreement with scenarios already implemented and run is in scope and adds no new scenario; removing, renaming, weakening or changing tests, implemented scenarios or existing end-to-end commands remains forbidden.


## Summary

Aligned the declared named scenario list for the daemon API end-to-end command in `environment.yaml` with the scenarios the driver `tests/e2e/run_daemon_api_e2e.py` implements and runs: added the already implemented `endpoint_rule` scenario in the driver's declared order (`daemon_lifecycle,endpoint_rule,contract_errors,...`). The driver's scenario order, the declared e2e commands and every test are unchanged. The declared unit suite subset containing the consistency check now passes: 107 tests run, all passing, none skipped.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`

## Commands

- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-c", "import subprocess,sys; p=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests'],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True); print(p.stderr[-60000:])"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_daemon_api_e2e", "tests.test_project_test_environment", "tests.test_test_progress", "tests.test_environment"]` → exit 0
- `["python3", "-c", "import subprocess,sys; p=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests'],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True); print(p.stderr[-40000:]); sys.exit(p.returncode)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_project_test_environment", "tests.test_test_progress", "tests.test_environment"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_project_test_environment", "tests.test_test_progress", "tests.test_environment"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_project_test_environment", "tests.test_test_progress", "tests.test_environment"]` → exit 0

## Final Test Output

```
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000779, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.006s)
FORGEL_TEST_EVENT {"duration": 0.00559, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004501, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001526, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001341, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001418, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001428, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002411, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002265, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00191, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00171, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001903, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003038, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.001s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.001407, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001305, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001317, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001231, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001385, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002364, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002268, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001631, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.002s)
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.001982, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run (0.000s)
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child
FORGEL_TEST_EVENT {"duration": 0.00022, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child (0.105s)
FORGEL_TEST_EVENT {"duration": 0.105393, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_finish"}
running tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_start"}
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic (0.050s)
FORGEL_TEST_EVENT {"duration": 0.050092, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_start"}
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005162, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_finish"}
running tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_start"}
passed tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00156, "status": "passed", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper (0.553s)
FORGEL_TEST_EVENT {"duration": 0.55257, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper (1.171s)
FORGEL_TEST_EVENT {"duration": 1.171268, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000902, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end (1.899s)
FORGEL_TEST_EVENT {"duration": 1.898844, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated (0.119s)
FORGEL_TEST_EVENT {"duration": 0.118631, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none (1.721s)
FORGEL_TEST_EVENT {"duration": 1.721231, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events (0.982s)
FORGEL_TEST_EVENT {"duration": 0.981727, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario (0.023s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay
FORGEL_TEST_EVENT {"duration": 0.022761, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay (0.000s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own
FORGEL_TEST_EVENT {"duration": 0.000357, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own (0.128s)
FORGEL_TEST_EVENT {"duration": 0.127939, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail (0.193s)
FORGEL_TEST_EVENT {"duration": 0.193, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress (0.983s)
FORGEL_TEST_EVENT {"duration": 0.982534, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner (0.180s)
FORGEL_TEST_EVENT {"duration": 0.180325, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary (0.977s)
FORGEL_TEST_EVENT {"duration": 0.976511, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result (0.177s)
FORGEL_TEST_EVENT {"duration": 0.177161, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_finish"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003949, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_start"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role (0.010s)
running tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example
FORGEL_TEST_EVENT {"duration": 0.009552, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example (0.000s)
running tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests
passed tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests (0.002s)
running tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.001733, "status": "passed", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper (0.201s)
FORGEL_TEST_EVENT {"duration": 0.201256, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper (0.184s)
FORGEL_TEST_EVENT {"duration": 0.183764, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper (0.196s)
FORGEL_TEST_EVENT {"duration": 0.196116, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper (0.234s)
FORGEL_TEST_EVENT {"duration": 0.234422, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper (0.265s)
FORGEL_TEST_EVENT {"duration": 0.264863, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test (0.232s)
FORGEL_TEST_EVENT {"duration": 0.23232, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status
passed tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status (0.584s)
FORGEL_TEST_EVENT {"duration": 0.584178, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going (1.396s)
FORGEL_TEST_EVENT {"duration": 1.395776, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape (0.428s)
FORGEL_TEST_EVENT {"duration": 0.428011, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end (2.244s)
FORGEL_TEST_EVENT {"duration": 2.243724, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue
passed tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue (0.550s)
FORGEL_TEST_EVENT {"duration": 0.550042, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained (0.194s)
FORGEL_TEST_EVENT {"duration": 0.193683, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue (1.549s)
FORGEL_TEST_EVENT {"duration": 1.549262, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_finish"}
running tests.test_environment.CommandArgvTest.test_a_shell_wrapped_command_finds_the_interpreter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.CommandArgvTest.test_a_shell_wrapped_command_finds_the_interpreter", "type": "test_start"}
passed tests.test_environment.CommandArgvTest.test_a_shell_wrapped_command_finds_the_interpreter (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054536, "status": "passed", "test": "tests.test_environment.CommandArgvTest.test_a_shell_wrapped_command_finds_the_interpreter", "type": "test_finish"}
running tests.test_environment.CommandArgvTest.test_empty_command_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.CommandArgvTest.test_empty_command_is_rejected", "type": "test_start"}
passed tests.test_environment.CommandArgvTest.test_empty_command_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000201, "status": "passed", "test": "tests.test_environment.CommandArgvTest.test_empty_command_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.CommandArgvTest.test_other_executables_are_kept", "type": "test_start"}
running tests.test_environment.CommandArgvTest.test_other_executables_are_kept
passed tests.test_environment.CommandArgvTest.test_other_executables_are_kept (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000168, "status": "passed", "test": "tests.test_environment.CommandArgvTest.test_other_executables_are_kept", "type": "test_finish"}
running tests.test_environment.CommandArgvTest.test_python_is_resolved_to_the_running_interpreter
passed tests.test_environment.CommandArgvTest.test_python_is_resolved_to_the_running_interpreter (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.CommandArgvTest.test_python_is_resolved_to_the_running_interpreter", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "tests.test_environment.CommandArgvTest.test_python_is_resolved_to_the_running_interpreter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_a_linked_project_with_separate_control_finds_the_main_contract", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_a_linked_project_with_separate_control_finds_the_main_contract
passed tests.test_environment.LoadEnvironmentTest.test_a_linked_project_with_separate_control_finds_the_main_contract (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00834, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_a_linked_project_with_separate_control_finds_the_main_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_a_single_repository_contract_is_discovered", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_a_single_repository_contract_is_discovered
passed tests.test_environment.LoadEnvironmentTest.test_a_single_repository_contract_is_discovered (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002924, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_a_single_repository_contract_is_discovered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_explicit_repository_is_the_workdir", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_explicit_repository_is_the_workdir
passed tests.test_environment.LoadEnvironmentTest.test_explicit_repository_is_the_workdir (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002574, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_explicit_repository_is_the_workdir", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_legacy_contract_is_loaded_from_the_project_root
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_legacy_contract_is_loaded_from_the_project_root", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_legacy_contract_is_loaded_from_the_project_root (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001429, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_legacy_contract_is_loaded_from_the_project_root", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_malformed_contract_raises_instead_of_falling_back", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_malformed_contract_raises_instead_of_falling_back
passed tests.test_environment.LoadEnvironmentTest.test_malformed_contract_raises_instead_of_falling_back (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001404, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_malformed_contract_raises_instead_of_falling_back", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_missing_build_path_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_missing_build_path_is_rejected", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_missing_build_path_is_rejected (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001639, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_missing_build_path_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_missing_contract_returns_none", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_missing_contract_returns_none
passed tests.test_environment.LoadEnvironmentTest.test_missing_contract_returns_none (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000388, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_missing_contract_returns_none", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_several_repositories_default_to_the_project_root
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_several_repositories_default_to_the_project_root", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_several_repositories_default_to_the_project_root (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002817, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_several_repositories_default_to_the_project_root", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_sole_repository_is_the_default_workdir", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_sole_repository_is_the_default_workdir
passed tests.test_environment.LoadEnvironmentTest.test_sole_repository_is_the_default_workdir (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002312, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_sole_repository_is_the_default_workdir", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_the_control_repository_contract_wins
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_the_control_repository_contract_wins", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_the_control_repository_contract_wins (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002567, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_the_control_repository_contract_wins", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_unknown_mount_repository_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_unknown_mount_repository_is_rejected", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_unknown_mount_repository_is_rejected (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002033, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_unknown_mount_repository_is_rejected", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_unknown_repository_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_unknown_repository_is_rejected", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_unknown_repository_is_rejected (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002486, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_unknown_repository_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_absolute_build_path_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_absolute_build_path_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_absolute_build_path_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000168, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_absolute_build_path_is_rejected", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_an_unknown_e2e_requirement_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_an_unknown_e2e_requirement_is_rejected", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_an_unknown_e2e_requirement_is_rejected (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_block_list_and_flow_list_are_equivalent
FORGEL_TEST_EVENT {"duration": 0.000132, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_an_unknown_e2e_requirement_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_block_list_and_flow_list_are_equivalent", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_block_list_and_flow_list_are_equivalent (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000324, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_block_list_and_flow_list_are_equivalent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_build_is_an_alternative_to_image", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_build_is_an_alternative_to_image
passed tests.test_environment.ParseEnvironmentTest.test_build_is_an_alternative_to_image (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000205, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_build_is_an_alternative_to_image", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_comments_and_quotes", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_comments_and_quotes
passed tests.test_environment.ParseEnvironmentTest.test_comments_and_quotes (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000155, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_comments_and_quotes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_duplicate_key_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_duplicate_key_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_duplicate_key_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_duplicate_key_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_empty_contract_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_empty_contract_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_empty_contract_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_empty_contract_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_env_cannot_override_the_sandbox_home", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_env_cannot_override_the_sandbox_home", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_env_cannot_override_the_sandbox_home
passed tests.test_environment.ParseEnvironmentTest.test_env_cannot_override_the_sandbox_home (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_env_mapping_is_parsed", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_env_mapping_is_parsed
passed tests.test_environment.ParseEnvironmentTest.test_env_mapping_is_parsed (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_env_must_be_a_mapping
passed tests.test_environment.ParseEnvironmentTest.test_env_must_be_a_mapping (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_escaping_build_path_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_escaping_build_path_is_rejected (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_image_and_build_together_are_rejected
passed tests.test_environment.ParseEnvironmentTest.test_image_and_build_together_are_rejected (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_image_may_contain_a_colon
FORGEL_TEST_EVENT {"duration": 0.000164, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_env_mapping_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_env_must_be_a_mapping", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_env_must_be_a_mapping", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_escaping_build_path_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000106, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_escaping_build_path_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_image_and_build_together_are_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_image_and_build_together_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_image_may_contain_a_colon", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000136, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_image_may_contain_a_colon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_env_name_is_rejected", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_image_may_contain_a_colon (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_invalid_env_name_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_invalid_env_name_is_rejected (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_invalid_health_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_invalid_health_is_rejected (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_invalid_ports_are_rejected
FORGEL_TEST_EVENT {"duration": 0.000163, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_env_name_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_health_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.3e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_health_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_ports_are_rejected", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_invalid_ports_are_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000404, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_ports_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_repo_name_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_repo_name_is_rejected", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_invalid_repo_name_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_invalid_repo_name_is_rejected (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_mounting_the_working_repository_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_mounting_the_working_repository_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_mounting_the_working_repository_is_rejected", "type": "test_finish"}
passed tests.test_environment.ParseEnvironmentTest.test_mounting_the_working_repository_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_parses_every_contract_field", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_parses_every_contract_field
passed tests.test_environment.ParseEnvironmentTest.test_parses_every_contract_field (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000386, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_parses_every_contract_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_render_round_trips", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_render_round_trips
passed tests.test_environment.ParseEnvironmentTest.test_render_round_trips (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000547, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_render_round_trips", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_render_round_trips_named_scenarios_and_requirements", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_render_round_trips_named_scenarios_and_requirements
passed tests.test_environment.ParseEnvironmentTest.test_render_round_trips_named_scenarios_and_requirements (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000181, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_render_round_trips_named_scenarios_and_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_single_command_string_is_normalized", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_single_command_string_is_normalized
passed tests.test_environment.ParseEnvironmentTest.test_single_command_string_is_normalized (0.000s)
FORGEL_TEST_EVENT {"duration": 8.9e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_single_command_string_is_normalized", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_the_removed_test_command_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_the_removed_test_command_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_the_removed_test_command_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_the_removed_test_command_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_unexpected_indentation_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_unexpected_indentation_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_unexpected_indentation_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_unexpected_indentation_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_unknown_field_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_unknown_field_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_unknown_field_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_unknown_field_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_unterminated_flow_list_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_unterminated_flow_list_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_repository_declares_the_e2e_gates", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_unterminated_flow_list_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_unterminated_flow_list_is_rejected (0.000s)
running tests.test_environment.RepositoryEnvironmentTest.test_the_repository_declares_the_e2e_gates
passed tests.test_environment.RepositoryEnvironmentTest.test_the_repository_declares_the_e2e_gates (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001292, "status": "passed", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_repository_declares_the_e2e_gates", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_repository_environment_contract_is_valid", "type": "test_start"}
running tests.test_environment.RepositoryEnvironmentTest.test_the_repository_environment_contract_is_valid
passed tests.test_environment.RepositoryEnvironmentTest.test_the_repository_environment_contract_is_valid (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001018, "status": "passed", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_repository_environment_contract_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_terminal_gate_environment_carries_its_terminal", "type": "test_start"}
running tests.test_environment.RepositoryEnvironmentTest.test_the_terminal_gate_environment_carries_its_terminal
passed tests.test_environment.RepositoryEnvironmentTest.test_the_terminal_gate_environment_carries_its_terminal (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002462, "status": "passed", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_terminal_gate_environment_carries_its_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.TerminalGateDriverTest.test_a_machine_without_the_client_library_fails_and_names_it", "type": "test_start"}
running tests.test_environment.TerminalGateDriverTest.test_a_machine_without_the_client_library_fails_and_names_it
passed tests.test_environment.TerminalGateDriverTest.test_a_machine_without_the_client_library_fails_and_names_it (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025756, "status": "passed", "test": "tests.test_environment.TerminalGateDriverTest.test_a_machine_without_the_client_library_fails_and_names_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.TerminalGateDriverTest.test_the_client_library_and_its_input_extension_are_one_installation", "type": "test_start"}
running tests.test_environment.TerminalGateDriverTest.test_the_client_library_and_its_input_extension_are_one_installation
passed tests.test_environment.TerminalGateDriverTest.test_the_client_library_and_its_input_extension_are_one_installation (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002814, "status": "passed", "test": "tests.test_environment.TerminalGateDriverTest.test_the_client_library_and_its_input_extension_are_one_installation", "type": "test_finish"}

----------------------------------------------------------------------
Ran 107 tests in 17.721s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 107, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: e2e_scenarios @ environment.yaml — Check whether the alignment edit is still present.
- search_files: SCENARIO_ORDER @ tests/e2e/run_daemon_api_e2e.py — Confirm the driver scenario order.
- read_file: tests/e2e/run_daemon_api_e2e.py — Confirm the exact scenario order before aligning the declaration.
- edit_file: environment.yaml — Align the declared daemon API scenario names with the scenarios the driver implements and runs.
- read_file: environment.yaml — Read the environment contract before editing it.
- edit_file: environment.yaml — Name the already implemented endpoint_rule scenario in the declaration.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e', 'tests.test_project_test_environment', 'tests.test_test_progress', 'tests.test_environment'] — Verify the declared gate tests pass after the alignment.
