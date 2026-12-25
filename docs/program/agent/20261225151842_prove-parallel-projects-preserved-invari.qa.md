# Task QA: Prove parallel projects, preserved invariants and the SQLite version check in a declared end-to-end run

- Task: `20261225151842_prove-parallel-projects-preserved-invari`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-25T20:54:23+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=parallel_projects,parallel_invariants python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_daemon_api_e2e.py::parallel_projects ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::parallel_projects", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::parallel_projects ... passed in 6.700s
SCENARIO run_daemon_api_e2e.py::parallel_invariants ... started
FORGEL_TEST_EVENT {"duration": 6.700041, "status": "passed", "test": "run_daemon_api_e2e.py::parallel_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::parallel_invariants", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::parallel_invariants ... passed in 15.983s
FORGEL_TEST_EVENT {"duration": 15.983444, "status": "passed", "test": "run_daemon_api_e2e.py::parallel_invariants", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::parallel_invariants", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::parallel_invariants ... started
SCENARIO run_daemon_api_e2e.py::parallel_invariants ... passed in 16.819s
SCENARIO run_daemon_api_e2e.py::parallel_projects ... started
FORGEL_TEST_EVENT {"duration": 16.819156, "status": "passed", "test": "run_daemon_api_e2e.py::parallel_invariants", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::parallel_projects", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::parallel_projects ... passed in 6.513s
FORGEL_TEST_EVENT {"duration": 6.513093, "status": "passed", "test": "run_daemon_api_e2e.py::parallel_projects", "type": "test_finish"}
=== DAEMON API E2E ===
PASS two projects work at the same time in one daemon while the held command and the preserved guarantees hold
PASS owner questions of every supported form, their recorded answers and the continuation hold under concurrent project work
PASS an in-flight request is interrupted with the part already delivered recorded while the other project continues
PASS an owner message preempts background work after one completed step in its own project while the other project continues
PASS the deterministic provider answered every expected model role
PASS owner questions of every supported form, their recorded answers and the continuation hold under concurrent project work
PASS an in-flight request is interrupted with the part already delivered recorded while the other project continues
PASS an owner message preempts background work after one completed step in its own project while the other project continues
PASS the deterministic provider answered every expected model role
PASS two projects work at the same time in one daemon while the held command and the preserved guarantees hold
PASS parallel_projects: repeated in another order gives the same outcome [first run: {'facts': {'two projects run at the same time under the shipped default settings': True, 'a long-running command held in one project does not block the other project': True, 'project list, status, project selection and sessions are answered while the held command is still running': True, 'one event stream attributes every event to its project and delivers events in order': True, 'operations of one project execute one at a time in the order they were accepted while operations of two projects overlap in time': True, 'an invalid request and an unsupported protocol version receive their clear statements while the daemon keeps serving both projects': True, 'the held command ends only when the scenario releases it and both projects reach their own outcome': True, 'the deterministic provider answered every expected model role': True}}; repeated run: {'facts': {'two projects run at the same time under the shipped default settings': True, 'a long-running command held in one project does not block the other project': True, 'project list, status, project selection and sessions are answered while the held command is still running': True, 'one event stream attributes every event to its project and delivers events in order': True, 'operations of one project execute one at a time in the order they were accepted while operations of two projects overlap in time': True, 'an invalid request and an unsupported protocol version receive their clear statements while the daemon keeps serving both projects': True, 'the held command ends only when the scenario releases it and both projects reach their own outcome': True, 'the deterministic provider answered every expected model role': True}}]
PASS parallel_invariants: repeated in another order gives the same outcome [first run: {'facts': {"owner questions of every supported form reach the addressed project while the other project's work runs": True, "the recorded answers are applied and the agent continues with them while the other project's work continues undisturbed": True, 'an in-flight request in one project is interrupted and the part already delivered is recorded': True, "the interruption leaves the other project's work undisturbed to its own outcome": True, 'an owner message preempts background work in its own project after one completed step and the task resumes from the step it reached': True, "the owner message leaves the other project's work undisturbed to its own outcome": True}}; repeated run: {'facts': {"owner questions of every supported form reach the addressed project while the other project's work runs": True, "the recorded answers are applied and the agent continues with them while the other project's work continues undisturbed": True, 'an in-flight request in one project is interrupted and the part already delivered is recorded': True, "the interruption leaves the other project's work undisturbed to its own outcome": True, 'an owner message preempts background work in its own project after one completed step and the task resumes from the step it reached': True, "the owner message leaves the other project's work undisturbed to its own outcome": True}}]
PASS state reset: every scenario starts from a fresh engine home and the reset stays proportionate [the scenarios ran 2 time(s) in two orders taking 46.0s and their fresh-state reset took 2.91s (limit 34.51s)]
PASS structured progress events were produced for every scenario and none was lost
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 4, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_daemon_api_e2e tests.test_image_sqlite
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
FORGEL_TEST_EVENT {"duration": 0.001278, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.080s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
FORGEL_TEST_EVENT {"duration": 0.079532, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002864, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
FORGEL_TEST_EVENT {"duration": 0.001476, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.004s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.003528, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002469, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002316, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002026, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002062, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001999, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.00213, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.003s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002868, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002258, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate
FORGEL_TEST_EVENT {"duration": 0.002356, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003234, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002092, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002164, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression (0.010s)
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions
FORGEL_TEST_EVENT {"duration": 0.010162, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002061, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001844, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001912, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003077, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract (0.048s)
FORGEL_TEST_EVENT {"duration": 0.048464, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.003s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
FORGEL_TEST_EVENT {"duration": 0.002852, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.002s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
FORGEL_TEST_EVENT {"duration": 0.00209, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.006s)
FORGEL_TEST_EVENT {"duration": 0.00591, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001738, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.002s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.001711, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.003s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
FORGEL_TEST_EVENT {"duration": 0.002524, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.002s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
FORGEL_TEST_EVENT {"duration": 0.00162, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.003s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
FORGEL_TEST_EVENT {"duration": 0.002919, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.006s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.006035, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.002s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
FORGEL_TEST_EVENT {"duration": 0.002168, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001766, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.DeployContextTest.test_the_deploy_build_context_carries_every_image_copy_source", "type": "test_start"}
running tests.test_image_sqlite.DeployContextTest.test_the_deploy_build_context_carries_every_image_copy_source
passed tests.test_image_sqlite.DeployContextTest.test_the_deploy_build_context_carries_every_image_copy_source (0.098s)
FORGEL_TEST_EVENT {"duration": 0.097744, "status": "passed", "test": "tests.test_image_sqlite.DeployContextTest.test_the_deploy_build_context_carries_every_image_copy_source", "type": "test_finish"}
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000804, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000413, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image", "type": "test_finish"}
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000299, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version", "type": "test_finish"}
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000306, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads", "type": "test_finish"}
running tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000313, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000337, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release", "type": "test_finish"}
running tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000274, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000427, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library", "type": "test_finish"}
running tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000289, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040015, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three (0.117s)
FORGEL_TEST_EVENT {"duration": 0.117267, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version (0.192s)
FORGEL_TEST_EVENT {"duration": 0.191918, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076318, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected (0.000s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected
FORGEL_TEST_EVENT {"duration": 0.000408, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected (0.000s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected
FORGEL_TEST_EVENT {"duration": 0.000252, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected (0.000s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected
FORGEL_TEST_EVENT {"duration": 0.000204, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected (0.000s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected
FORGEL_TEST_EVENT {"duration": 0.000251, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected (0.000s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted
FORGEL_TEST_EVENT {"duration": 0.000207, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted (0.000s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering
FORGEL_TEST_EVENT {"duration": 0.000193, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000193, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000263, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000198, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000186, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000205, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering", "type": "test_finish"}

----------------------------------------------------------------------
Ran 59 tests in 0.748s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 59, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
