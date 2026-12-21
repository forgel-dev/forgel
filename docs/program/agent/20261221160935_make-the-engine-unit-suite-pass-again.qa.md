# Task QA: Make the engine unit suite pass again

- Task: `20261221160935_make-the-engine-unit-suite-pass-again`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2026-12-21T18:27:38+00:00

## Checks

- task test command: fail (exit 1) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_daemon_api_e2e tests.test_project_test_environment tests.test_test_progress tests.test_environment
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000662, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
failed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.006s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
FORGEL_TEST_EVENT {"duration": 0.006144, "status": "failed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003798, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001649, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001356, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001324, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001238, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001719, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001198, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001187, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001153, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001489, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002007, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001144, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00107, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001021, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001149, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001245, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001896, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001047, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00108, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001021, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000204, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_finish"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060165, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_start"}
running tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter
passed tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_finish"}
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_start"}
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049946, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_start"}
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004688, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_start"}
running tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter
passed tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001568, "status": "passed", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper (0.330s)
FORGEL_TEST_EVENT {"duration": 0.329768, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper (1.133s)
FORGEL_TEST_EVENT {"duration": 1.132607, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00046, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end (1.901s)
FORGEL_TEST_EVENT {"duration": 1.90101, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated (0.121s)
FORGEL_TEST_EVENT {"duration": 0.121057, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none (1.651s)
FORGEL_TEST_EVENT {"duration": 1.651289, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events (0.928s)
FORGEL_TEST_EVENT {"duration": 0.928494, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012715, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000296, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own (0.118s)
FORGEL_TEST_EVENT {"duration": 0.117512, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail (0.195s)
FORGEL_TEST_EVENT {"duration": 0.195045, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress (0.970s)
FORGEL_TEST_EVENT {"duration": 0.970385, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner (0.169s)
FORGEL_TEST_EVENT {"duration": 0.169227, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary (0.967s)
FORGEL_TEST_EVENT {"duration": 0.967167, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result (0.242s)
FORGEL_TEST_EVENT {"duration": 0.241579, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_finish"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule (0.003s)
running tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role
FORGEL_TEST_EVENT {"duration": 0.002772, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role (0.008s)
running tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example
FORGEL_TEST_EVENT {"duration": 0.008308, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000108, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example (0.000s)
running tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests
passed tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests (0.002s)
running tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.001533, "status": "passed", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper (0.205s)
FORGEL_TEST_EVENT {"duration": 0.204718, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper (0.192s)
FORGEL_TEST_EVENT {"duration": 0.191872, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper (0.193s)
FORGEL_TEST_EVENT {"duration": 0.192893, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper (0.186s)
FORGEL_TEST_EVENT {"duration": 0.185996, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper (0.180s)
FORGEL_TEST_EVENT {"duration": 0.17967, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test (0.172s)
FORGEL_TEST_EVENT {"duration": 0.171793, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status (0.464s)
FORGEL_TEST_EVENT {"duration": 0.463601, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going
passed tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going (1.348s)
FORGEL_TEST_EVENT {"duration": 1.347796, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape
passed tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape (0.398s)
FORGEL_TEST_EVENT {"duration": 0.397862, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end (2.221s)
FORGEL_TEST_EVENT {"duration": 2.220595, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue
passed tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue (0.543s)
FORGEL_TEST_EVENT {"duration": 0.542521, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained
passed tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained (0.202s)
FORGEL_TEST_EVENT {"duration": 0.202469, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue
passed tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue (1.482s)
FORGEL_TEST_EVENT {"duration": 1.481725, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_finish"}
running tests.test_environment.CommandArgvTest.test_a_shell_wrapped_command_finds_the_interpreter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.CommandArgvTest.test_a_shell_wrapped_command_finds_the_interpreter", "type": "test_start"}
passed tests.test_environment.CommandArgvTest.test_a_shell_wrapped_command_finds_the_interpreter (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055542, "status": "passed", "test": "tests.test_environment.CommandArgvTest.test_a_shell_wrapped_command_finds_the_interpreter", "type": "test_finish"}
running tests.test_environment.CommandArgvTest.test_empty_command_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.CommandArgvTest.test_empty_command_is_rejected", "type": "test_start"}
passed tests.test_environment.CommandArgvTest.test_empty_command_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000302, "status": "passed", "test": "tests.test_environment.CommandArgvTest.test_empty_command_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.CommandArgvTest.test_other_executables_are_kept", "type": "test_start"}
running tests.test_environment.CommandArgvTest.test_other_executables_are_kept
passed tests.test_environment.CommandArgvTest.test_other_executables_are_kept (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000206, "status": "passed", "test": "tests.test_environment.CommandArgvTest.test_other_executables_are_kept", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.CommandArgvTest.test_python_is_resolved_to_the_running_interpreter", "type": "test_start"}
running tests.test_environment.CommandArgvTest.test_python_is_resolved_to_the_running_interpreter
passed tests.test_environment.CommandArgvTest.test_python_is_resolved_to_the_running_interpreter (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000127, "status": "passed", "test": "tests.test_environment.CommandArgvTest.test_python_is_resolved_to_the_running_interpreter", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_a_linked_project_with_separate_control_finds_the_main_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_a_linked_project_with_separate_control_finds_the_main_contract", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_a_linked_project_with_separate_control_finds_the_main_contract (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00288, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_a_linked_project_with_separate_control_finds_the_main_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_a_single_repository_contract_is_discovered", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_a_single_repository_contract_is_discovered
passed tests.test_environment.LoadEnvironmentTest.test_a_single_repository_contract_is_discovered (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003071, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_a_single_repository_contract_is_discovered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_explicit_repository_is_the_workdir", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_explicit_repository_is_the_workdir
passed tests.test_environment.LoadEnvironmentTest.test_explicit_repository_is_the_workdir (0.002s)
running tests.test_environment.LoadEnvironmentTest.test_legacy_contract_is_loaded_from_the_project_root
FORGEL_TEST_EVENT {"duration": 0.002325, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_explicit_repository_is_the_workdir", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_legacy_contract_is_loaded_from_the_project_root", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_legacy_contract_is_loaded_from_the_project_root (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000964, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_legacy_contract_is_loaded_from_the_project_root", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_malformed_contract_raises_instead_of_falling_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_malformed_contract_raises_instead_of_falling_back", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_malformed_contract_raises_instead_of_falling_back (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000658, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_malformed_contract_raises_instead_of_falling_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_missing_build_path_is_rejected", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_missing_build_path_is_rejected
passed tests.test_environment.LoadEnvironmentTest.test_missing_build_path_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001031, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_missing_build_path_is_rejected", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_missing_contract_returns_none
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_missing_contract_returns_none", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_missing_contract_returns_none (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000472, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_missing_contract_returns_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_several_repositories_default_to_the_project_root", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_several_repositories_default_to_the_project_root
passed tests.test_environment.LoadEnvironmentTest.test_several_repositories_default_to_the_project_root (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002381, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_several_repositories_default_to_the_project_root", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_sole_repository_is_the_default_workdir
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_sole_repository_is_the_default_workdir", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_sole_repository_is_the_default_workdir (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002256, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_sole_repository_is_the_default_workdir", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_the_control_repository_contract_wins", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_the_control_repository_contract_wins
passed tests.test_environment.LoadEnvironmentTest.test_the_control_repository_contract_wins (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002185, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_the_control_repository_contract_wins", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_unknown_mount_repository_is_rejected", "type": "test_start"}
running tests.test_environment.LoadEnvironmentTest.test_unknown_mount_repository_is_rejected
passed tests.test_environment.LoadEnvironmentTest.test_unknown_mount_repository_is_rejected (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001809, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_unknown_mount_repository_is_rejected", "type": "test_finish"}
running tests.test_environment.LoadEnvironmentTest.test_unknown_repository_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.LoadEnvironmentTest.test_unknown_repository_is_rejected", "type": "test_start"}
passed tests.test_environment.LoadEnvironmentTest.test_unknown_repository_is_rejected (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00194, "status": "passed", "test": "tests.test_environment.LoadEnvironmentTest.test_unknown_repository_is_rejected", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_absolute_build_path_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_absolute_build_path_is_rejected", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_absolute_build_path_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000121, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_absolute_build_path_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_an_unknown_e2e_requirement_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_an_unknown_e2e_requirement_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_an_unknown_e2e_requirement_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_an_unknown_e2e_requirement_is_rejected", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_block_list_and_flow_list_are_equivalent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_block_list_and_flow_list_are_equivalent", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_block_list_and_flow_list_are_equivalent (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000169, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_block_list_and_flow_list_are_equivalent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_build_is_an_alternative_to_image", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_build_is_an_alternative_to_image
passed tests.test_environment.ParseEnvironmentTest.test_build_is_an_alternative_to_image (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000121, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_build_is_an_alternative_to_image", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_comments_and_quotes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_comments_and_quotes", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_comments_and_quotes (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000157, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_comments_and_quotes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_duplicate_key_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000128, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_duplicate_key_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_empty_contract_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_duplicate_key_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_duplicate_key_is_rejected (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_empty_contract_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_empty_contract_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_empty_contract_is_rejected", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_env_cannot_override_the_sandbox_home
passed tests.test_environment.ParseEnvironmentTest.test_env_cannot_override_the_sandbox_home (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_env_cannot_override_the_sandbox_home", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_env_mapping_is_parsed
FORGEL_TEST_EVENT {"duration": 0.000117, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_env_cannot_override_the_sandbox_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_env_mapping_is_parsed", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_env_mapping_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_env_must_be_a_mapping", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_env_mapping_is_parsed (0.000s)
running tests.test_environment.ParseEnvironmentTest.test_env_must_be_a_mapping
passed tests.test_environment.ParseEnvironmentTest.test_env_must_be_a_mapping (0.000s)
FORGEL_TEST_EVENT {"duration": 6.3e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_env_must_be_a_mapping", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_escaping_build_path_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_escaping_build_path_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_escaping_build_path_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 6.3e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_escaping_build_path_is_rejected", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_image_and_build_together_are_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_image_and_build_together_are_rejected", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_image_and_build_together_are_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_image_and_build_together_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_image_may_contain_a_colon", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_image_may_contain_a_colon
passed tests.test_environment.ParseEnvironmentTest.test_image_may_contain_a_colon (0.000s)
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_image_may_contain_a_colon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_env_name_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_invalid_env_name_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_invalid_env_name_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_env_name_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_health_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_invalid_health_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_invalid_health_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_health_is_rejected", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_invalid_ports_are_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_ports_are_rejected", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_invalid_ports_are_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000216, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_ports_are_rejected", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_invalid_repo_name_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_repo_name_is_rejected", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_invalid_repo_name_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_invalid_repo_name_is_rejected", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_mounting_the_working_repository_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_mounting_the_working_repository_is_rejected", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_mounting_the_working_repository_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_mounting_the_working_repository_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_parses_every_contract_field", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_parses_every_contract_field
passed tests.test_environment.ParseEnvironmentTest.test_parses_every_contract_field (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00024, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_parses_every_contract_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_render_round_trips", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_render_round_trips
passed tests.test_environment.ParseEnvironmentTest.test_render_round_trips (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000232, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_render_round_trips", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_render_round_trips_named_scenarios_and_requirements", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_render_round_trips_named_scenarios_and_requirements
passed tests.test_environment.ParseEnvironmentTest.test_render_round_trips_named_scenarios_and_requirements (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000153, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_render_round_trips_named_scenarios_and_requirements", "type": "test_finish"}
running tests.test_environment.ParseEnvironmentTest.test_single_command_string_is_normalized
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_single_command_string_is_normalized", "type": "test_start"}
passed tests.test_environment.ParseEnvironmentTest.test_single_command_string_is_normalized (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000149, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_single_command_string_is_normalized", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_the_removed_test_command_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_the_removed_test_command_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_the_removed_test_command_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_the_removed_test_command_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_unexpected_indentation_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_unexpected_indentation_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_unexpected_indentation_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_unexpected_indentation_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_unknown_field_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_unknown_field_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_unknown_field_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_unknown_field_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.ParseEnvironmentTest.test_unterminated_flow_list_is_rejected", "type": "test_start"}
running tests.test_environment.ParseEnvironmentTest.test_unterminated_flow_list_is_rejected
passed tests.test_environment.ParseEnvironmentTest.test_unterminated_flow_list_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "tests.test_environment.ParseEnvironmentTest.test_unterminated_flow_list_is_rejected", "type": "test_finish"}
running tests.test_environment.RepositoryEnvironmentTest.test_the_repository_declares_the_e2e_gates
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_repository_declares_the_e2e_gates", "type": "test_start"}
passed tests.test_environment.RepositoryEnvironmentTest.test_the_repository_declares_the_e2e_gates (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001235, "status": "passed", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_repository_declares_the_e2e_gates", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_repository_environment_contract_is_valid", "type": "test_start"}
running tests.test_environment.RepositoryEnvironmentTest.test_the_repository_environment_contract_is_valid
passed tests.test_environment.RepositoryEnvironmentTest.test_the_repository_environment_contract_is_valid (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001043, "status": "passed", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_repository_environment_contract_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_terminal_gate_environment_carries_its_terminal", "type": "test_start"}
running tests.test_environment.RepositoryEnvironmentTest.test_the_terminal_gate_environment_carries_its_terminal
passed tests.test_environment.RepositoryEnvironmentTest.test_the_terminal_gate_environment_carries_its_terminal (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000558, "status": "passed", "test": "tests.test_environment.RepositoryEnvironmentTest.test_the_terminal_gate_environment_carries_its_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.TerminalGateDriverTest.test_a_machine_without_the_client_library_fails_and_names_it", "type": "test_start"}
running tests.test_environment.TerminalGateDriverTest.test_a_machine_without_the_client_library_fails_and_names_it
passed tests.test_environment.TerminalGateDriverTest.test_a_machine_without_the_client_library_fails_and_names_it (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011713, "status": "passed", "test": "tests.test_environment.TerminalGateDriverTest.test_a_machine_without_the_client_library_fails_and_names_it", "type": "test_finish"}
running tests.test_environment.TerminalGateDriverTest.test_the_client_library_and_its_input_extension_are_one_installation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_environment.TerminalGateDriverTest.test_the_client_library_and_its_input_extension_are_one_installation", "type": "test_start"}
passed tests.test_environment.TerminalGateDriverTest.test_the_client_library_and_its_input_extension_are_one_installation (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002356, "status": "passed", "test": "tests.test_environment.TerminalGateDriverTest.test_the_client_library_and_its_input_extension_are_one_installation", "type": "test_finish"}

======================================================================
FAIL: test_the_entry_and_its_scenarios_are_declared (tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/tests/test_daemon_api_e2e.py", line 399, in test_the_entry_and_its_scenarios_are_declared
    self.assertEqual(
    ~~~~~~~~~~~~~~~~^
        list(scenarios), list(driver.SCENARIO_ORDER)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
AssertionError: Lists differ: ['daemon_lifecycle', 'contract_errors', 'live_delivery', 'quest[85 chars]dog'] != ['daemon_lifecycle', 'endpoint_rule', 'contract_errors', 'live_[102 chars]dog']

First differing element 1:
'contract_errors'
'endpoint_rule'

Second list contains 1 additional elements.
First extra element 7:
'progress_reaches_watchdog'

  ['daemon_lifecycle',
+  'endpoint_rule',
   'contract_errors',
   'live_delivery',
   'questions_and_answers',
   'interrupt_in_flight',
   'protocol_version',
   'progress_reaches_watchdog']

----------------------------------------------------------------------
Ran 107 tests in 16.795s

FAILED (failures=1)
FORGEL_TEST_EVENT {"failed": 1, "passed": 106, "skipped": 0, "status": "failed", "terminated": 0, "type": "summary"}

```
