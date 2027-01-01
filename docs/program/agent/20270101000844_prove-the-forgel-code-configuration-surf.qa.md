# Task QA: Prove the Forgel Code configuration surfaces on the full stack

- Task: `20270101000844_prove-the-forgel-code-configuration-surf`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2027-01-01T10:21:10+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_client_terminal_configuration
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000576, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome", "type": "test_finish"}
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009823, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle", "type": "test_start"}
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order (0.000s)
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle (0.000s)
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenario_manages_its_daemon_lifecycle", "type": "test_finish"}
running tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005221, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate", "type": "test_finish"}
running tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000365, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order", "type": "test_finish"}
running tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts", "type": "test_start"}
passed tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001713, "status": "passed", "test": "tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only", "type": "test_start"}
running tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only
passed tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000173, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only", "type": "test_finish"}
running tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source", "type": "test_start"}
passed tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000171, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list", "type": "test_start"}
running tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list
passed tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000172, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list", "type": "test_finish"}
running tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by", "type": "test_start"}
passed tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000271, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by", "type": "test_finish"}
running tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group", "type": "test_start"}
passed tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000149, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group", "type": "test_finish"}
running tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused", "type": "test_start"}
passed tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused (0.000s)
running tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws
FORGEL_TEST_EVENT {"duration": 0.000287, "status": "passed", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws", "type": "test_start"}
passed tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000724, "status": "passed", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws", "type": "test_finish"}
running tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized", "type": "test_start"}
passed tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized (0.742s)
FORGEL_TEST_EVENT {"duration": 0.74154, "status": "passed", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting", "type": "test_start"}
running tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting
passed tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting (0.000s)
FORGEL_TEST_EVENT {"duration": 8e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting", "type": "test_finish"}

----------------------------------------------------------------------
Ran 16 tests in 0.764s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 16, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
