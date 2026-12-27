# Task QA: Report the concrete task stage, release stage with counts, work actions and release history on the live work stream

- Task: `20261227174240_report-the-concrete-task-stage-release-s`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-27T18:32:53+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=live_delivery python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_daemon_api_e2e.py::live_delivery ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::live_delivery ... passed in 16.043s
FORGEL_TEST_EVENT {"duration": 16.043133, "status": "passed", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_finish"}
=== DAEMON API E2E ===
PASS the live event stream and the streamed reply reach the contract client while the work is still in progress
PASS structured progress events were produced for every scenario and none was lost
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 1, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_live_work_reporting tests.test_daemon_api_e2e
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_live_work_reporting.ActionsDuringAuditAndFinalizationTest.test_actions_begin_end_progress_and_failure_are_reported_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ActionsDuringAuditAndFinalizationTest.test_actions_begin_end_progress_and_failure_are_reported_live", "type": "test_start"}
passed tests.test_live_work_reporting.ActionsDuringAuditAndFinalizationTest.test_actions_begin_end_progress_and_failure_are_reported_live (0.253s)
FORGEL_TEST_EVENT {"duration": 0.253489, "status": "passed", "test": "tests.test_live_work_reporting.ActionsDuringAuditAndFinalizationTest.test_actions_begin_end_progress_and_failure_are_reported_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ConcreteTaskStageTest.test_task_stage_names_the_role_and_returns_after_rework", "type": "test_start"}
running tests.test_live_work_reporting.ConcreteTaskStageTest.test_task_stage_names_the_role_and_returns_after_rework
passed tests.test_live_work_reporting.ConcreteTaskStageTest.test_task_stage_names_the_role_and_returns_after_rework (0.231s)
FORGEL_TEST_EVENT {"duration": 0.231415, "status": "passed", "test": "tests.test_live_work_reporting.ConcreteTaskStageTest.test_task_stage_names_the_role_and_returns_after_rework", "type": "test_finish"}
running tests.test_live_work_reporting.ReleaseStageAndCountsTest.test_release_stage_and_counts_arrive_across_the_release_life
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ReleaseStageAndCountsTest.test_release_stage_and_counts_arrive_across_the_release_life", "type": "test_start"}
passed tests.test_live_work_reporting.ReleaseStageAndCountsTest.test_release_stage_and_counts_arrive_across_the_release_life (0.350s)
FORGEL_TEST_EVENT {"duration": 0.349725, "status": "passed", "test": "tests.test_live_work_reporting.ReleaseStageAndCountsTest.test_release_stage_and_counts_arrive_across_the_release_life", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.ResumedTaskStageTest.test_a_task_resumed_at_qa_or_review_is_reported_at_that_stage", "type": "test_start"}
running tests.test_live_work_reporting.ResumedTaskStageTest.test_a_task_resumed_at_qa_or_review_is_reported_at_that_stage
passed tests.test_live_work_reporting.ResumedTaskStageTest.test_a_task_resumed_at_qa_or_review_is_reported_at_that_stage (0.050s)
FORGEL_TEST_EVENT {"duration": 0.050092, "status": "passed", "test": "tests.test_live_work_reporting.ResumedTaskStageTest.test_a_task_resumed_at_qa_or_review_is_reported_at_that_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_a_session_stream_joining_midway_receives_release_history", "type": "test_start"}
running tests.test_live_work_reporting.SnapshotAndHistoryTest.test_a_session_stream_joining_midway_receives_release_history
passed tests.test_live_work_reporting.SnapshotAndHistoryTest.test_a_session_stream_joining_midway_receives_release_history (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025946, "status": "passed", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_a_session_stream_joining_midway_receives_release_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_joining_midway_receives_current_state_counts_and_history", "type": "test_start"}
running tests.test_live_work_reporting.SnapshotAndHistoryTest.test_joining_midway_receives_current_state_counts_and_history
passed tests.test_live_work_reporting.SnapshotAndHistoryTest.test_joining_midway_receives_current_state_counts_and_history (0.035s)
FORGEL_TEST_EVENT {"duration": 0.035165, "status": "passed", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_joining_midway_receives_current_state_counts_and_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_one_projects_snapshot_carries_no_other_projects_work", "type": "test_start"}
running tests.test_live_work_reporting.SnapshotAndHistoryTest.test_one_projects_snapshot_carries_no_other_projects_work
passed tests.test_live_work_reporting.SnapshotAndHistoryTest.test_one_projects_snapshot_carries_no_other_projects_work (0.044s)
FORGEL_TEST_EVENT {"duration": 0.044033, "status": "passed", "test": "tests.test_live_work_reporting.SnapshotAndHistoryTest.test_one_projects_snapshot_carries_no_other_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000889, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.171s)
FORGEL_TEST_EVENT {"duration": 0.171114, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005186, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001961, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.005s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.004668, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.003s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002839, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003598, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.004s)
FORGEL_TEST_EVENT {"duration": 0.00361, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.004s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.003676, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002963, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002878, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003576, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.00378, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.004s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.013883, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression (0.014s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004682, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003222, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression (0.003s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002595, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004872, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions (0.003s)
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions
FORGEL_TEST_EVENT {"duration": 0.003436, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions (0.007s)
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions
FORGEL_TEST_EVENT {"duration": 0.006833, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003133, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005979, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run (0.007s)
=== DAEMON API E2E ===
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered
PASS ok
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"duration": 0.006544, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered (0.009s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract
FORGEL_TEST_EVENT {"duration": 0.009402, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract (0.064s)
FORGEL_TEST_EVENT {"duration": 0.06381, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_finish"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006973, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005957, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006701, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003984, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.004s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
FORGEL_TEST_EVENT {"duration": 0.003971, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.003s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.003488, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.004861, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.005s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003516, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.004s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
FORGEL_TEST_EVENT {"duration": 0.003529, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.003s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
FORGEL_TEST_EVENT {"duration": 0.003262, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007404, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006079, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.004s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
FORGEL_TEST_EVENT {"duration": 0.00415, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004483, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red (0.006s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red
FORGEL_TEST_EVENT {"duration": 0.005893, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008362, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red (0.005s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources
FORGEL_TEST_EVENT {"duration": 0.005067, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources (0.004s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk
FORGEL_TEST_EVENT {"duration": 0.003755, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk (0.041s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone
FORGEL_TEST_EVENT {"duration": 0.04137, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone (0.008s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation
FORGEL_TEST_EVENT {"duration": 0.008172, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004332, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation", "type": "test_finish"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006868, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared", "type": "test_finish"}

----------------------------------------------------------------------
Ran 54 tests in 1.486s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 54, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
