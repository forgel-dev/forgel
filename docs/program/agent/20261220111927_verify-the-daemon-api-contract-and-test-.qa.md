# Task QA: Verify the daemon API contract and test-progress reporting in a real end-to-end run

- Task: `20261220111927_verify-the-daemon-api-contract-and-test-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-20T13:42:30+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_daemon_api_e2e tests.test_e2e tests.test_project_test_environment tests.test_test_progress
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000472, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008493, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.003s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
FORGEL_TEST_EVENT {"duration": 0.003105, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003813, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003174, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.004s)
FORGEL_TEST_EVENT {"duration": 0.00448, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004307, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002073, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002397, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00246, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005403, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.002s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
FORGEL_TEST_EVENT {"duration": 0.002005, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002124, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002315, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002337, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002427, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003657, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002262, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001999, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.002s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.001759, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002035, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002073, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}
running tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present", "type": "test_start"}
passed tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present (0.005s)
running tests.test_e2e.EndToEndTest.test_pipeline_reaches_done
FORGEL_TEST_EVENT {"duration": 0.005345, "status": "passed", "test": "tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_pipeline_reaches_done", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_pipeline_reaches_done (1.541s)
[intake] running
running tests.test_e2e.EndToEndTest.test_resume_is_idempotent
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
FORGEL_TEST_EVENT {"duration": 1.541378, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_pipeline_reaches_done", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_resume_is_idempotent", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_resume_is_idempotent (1.390s)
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
running tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change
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
FORGEL_TEST_EVENT {"duration": 1.390381, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_resume_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change (2.930s)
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
running tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit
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
FORGEL_TEST_EVENT {"duration": 2.929564, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit (2.785s)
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
FORGEL_TEST_EVENT {"duration": 2.785011, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit", "type": "test_finish"}
running tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps", "type": "test_start"}
passed tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps (0.390s)
FORGEL_TEST_EVENT {"duration": 0.39028, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order", "type": "test_start"}
running tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order
FORGEL_TEST_EVENT {"duration": 0.001433, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps", "type": "test_start"}
passed tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order (0.001s)
running tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps
passed tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps (0.133s)
FORGEL_TEST_EVENT {"duration": 0.133316, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed", "type": "test_start"}
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001286, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed", "type": "test_start"}
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001086, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step", "type": "test_start"}
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step (0.001s)
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed
FORGEL_TEST_EVENT {"duration": 0.001337, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed (0.001s)
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed
FORGEL_TEST_EVENT {"duration": 0.000826, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed (0.001s)
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed
FORGEL_TEST_EVENT {"duration": 0.000786, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000668, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step", "type": "test_start"}
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00072, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy (3.285s)
FORGEL_TEST_EVENT {"duration": 3.285099, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy (0.434s)
FORGEL_TEST_EVENT {"duration": 0.433958, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting", "type": "test_start"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting (0.235s)
FORGEL_TEST_EVENT {"duration": 0.234956, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003774, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work", "type": "test_start"}
running tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work
passed tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work (0.002s)
running tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen
FORGEL_TEST_EVENT {"duration": 0.002449, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen (0.003s)
running tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion
FORGEL_TEST_EVENT {"duration": 0.002769, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004196, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red (0.003s)
running tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red
FORGEL_TEST_EVENT {"duration": 0.002528, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002187, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed", "type": "test_start"}
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed (0.003s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.003178, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour
FORGEL_TEST_EVENT {"duration": 0.002005, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00248, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out", "type": "test_start"}
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00852, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red
FORGEL_TEST_EVENT {"duration": 0.002208, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red (0.002s)
running tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first
FORGEL_TEST_EVENT {"duration": 0.002064, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first (0.002s)
running tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold
FORGEL_TEST_EVENT {"duration": 0.002151, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold (0.002s)
running tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold
FORGEL_TEST_EVENT {"duration": 0.002329, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004445, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit", "type": "test_start"}
running tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit
passed tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002326, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it", "type": "test_start"}
running tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it
passed tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008659, "status": "passed", "test": "tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_start"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run (0.000s)
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child
FORGEL_TEST_EVENT {"duration": 0.00024, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059639, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_start"}
running tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter
passed tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter (0.000s)
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_start"}
running tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter
passed tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter (0.004s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.003588, "status": "passed", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper (0.509s)
FORGEL_TEST_EVENT {"duration": 0.509199, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper (1.314s)
FORGEL_TEST_EVENT {"duration": 1.313626, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000647, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end (1.946s)
FORGEL_TEST_EVENT {"duration": 1.94563, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated (0.174s)
FORGEL_TEST_EVENT {"duration": 0.173768, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none (1.688s)
FORGEL_TEST_EVENT {"duration": 1.688252, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events (0.931s)
FORGEL_TEST_EVENT {"duration": 0.930993, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00334, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003316, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own (0.188s)
FORGEL_TEST_EVENT {"duration": 0.188003, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail (0.198s)
FORGEL_TEST_EVENT {"duration": 0.198296, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress (1.045s)
FORGEL_TEST_EVENT {"duration": 1.045122, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner (0.264s)
FORGEL_TEST_EVENT {"duration": 0.264396, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary (1.075s)
FORGEL_TEST_EVENT {"duration": 1.074936, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result (0.275s)
FORGEL_TEST_EVENT {"duration": 0.275366, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_finish"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule (0.006s)
FORGEL_TEST_EVENT {"duration": 0.00606, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_start"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016552, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_finish"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example (0.000s)
running tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_start"}
passed tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002156, "status": "passed", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper (0.291s)
FORGEL_TEST_EVENT {"duration": 0.291476, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper (0.264s)
FORGEL_TEST_EVENT {"duration": 0.264426, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper (0.271s)
FORGEL_TEST_EVENT {"duration": 0.27092, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper (0.261s)
FORGEL_TEST_EVENT {"duration": 0.261281, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper (0.268s)
FORGEL_TEST_EVENT {"duration": 0.268356, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test (0.248s)
FORGEL_TEST_EVENT {"duration": 0.247573, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status
passed tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status (0.722s)
FORGEL_TEST_EVENT {"duration": 0.721614, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going
passed tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going (1.456s)
FORGEL_TEST_EVENT {"duration": 1.456138, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape
passed tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape (0.485s)
FORGEL_TEST_EVENT {"duration": 0.485314, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end (2.276s)
FORGEL_TEST_EVENT {"duration": 2.276268, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue (0.718s)
FORGEL_TEST_EVENT {"duration": 0.718016, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained
passed tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained (0.210s)
FORGEL_TEST_EVENT {"duration": 0.21, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue
passed tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue (1.549s)
FORGEL_TEST_EVENT {"duration": 1.548686, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_finish"}

----------------------------------------------------------------------
Ran 93 tests in 31.997s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 93, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
