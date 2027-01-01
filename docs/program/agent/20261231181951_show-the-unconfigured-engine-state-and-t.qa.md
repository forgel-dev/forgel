# Task QA: Show the unconfigured engine state and the broken key/endpoint explanation in Forgel Code

- Task: `20261231181951_show-the-unconfigured-engine-state-and-t`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2027-01-01T05:30:28+00:00

## Checks

- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ python3 -m unittest tests.test_unconfigured tests.test_config tests.test_slash
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.22571, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation", "type": "test_start"}
passed tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said (0.226s)
running tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation
passed tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation (0.949s)
FORGEL_TEST_EVENT {"duration": 0.948724, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation", "type": "test_finish"}
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation", "type": "test_start"}
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation (0.103s)
FORGEL_TEST_EVENT {"duration": 0.103385, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation", "type": "test_finish"}
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour", "type": "test_start"}
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour (0.145s)
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation
FORGEL_TEST_EVENT {"duration": 0.145422, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation", "type": "test_start"}
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation (0.250s)
FORGEL_TEST_EVENT {"duration": 0.250143, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation", "type": "test_finish"}
running tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_endpoint_is_shown_as_the_engine_reported_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_endpoint_is_shown_as_the_engine_reported_it", "type": "test_start"}
passed tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_endpoint_is_shown_as_the_engine_reported_it (0.543s)
FORGEL_TEST_EVENT {"duration": 0.543414, "status": "passed", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_endpoint_is_shown_as_the_engine_reported_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_model_name_keeps_its_report", "type": "test_start"}
running tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_model_name_keeps_its_report
passed tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_model_name_keeps_its_report (0.145s)
FORGEL_TEST_EVENT {"duration": 0.144881, "status": "passed", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_model_name_keeps_its_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_the_engine_report_decides_which_settings_are_named", "type": "test_start"}
running tests.test_unconfigured.ReportedMissingSettingTest.test_the_engine_report_decides_which_settings_are_named
passed tests.test_unconfigured.ReportedMissingSettingTest.test_the_engine_report_decides_which_settings_are_named (0.088s)
FORGEL_TEST_EVENT {"duration": 0.087946, "status": "passed", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_the_engine_report_decides_which_settings_are_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart (0.359s)
FORGEL_TEST_EVENT {"duration": 0.358977, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart", "type": "test_finish"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input (0.263s)
FORGEL_TEST_EVENT {"duration": 0.263464, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine (0.083s)
FORGEL_TEST_EVENT {"duration": 0.083429, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine", "type": "test_finish"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable (0.336s)
FORGEL_TEST_EVENT {"duration": 0.336055, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable", "type": "test_finish"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded (0.607s)
FORGEL_TEST_EVENT {"duration": 0.607224, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine (0.128s)
FORGEL_TEST_EVENT {"duration": 0.128218, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back (0.150s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking
FORGEL_TEST_EVENT {"duration": 0.150124, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking (3.252s)
FORGEL_TEST_EVENT {"duration": 3.252191, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking", "type": "test_finish"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session (0.434s)
FORGEL_TEST_EVENT {"duration": 0.434216, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine (0.106s)
FORGEL_TEST_EVENT {"duration": 0.106345, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language (0.139s)
FORGEL_TEST_EVENT {"duration": 0.138696, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language", "type": "test_finish"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured (1.053s)
FORGEL_TEST_EVENT {"duration": 1.052504, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064905, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured
passed tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured (0.056s)
running tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state
FORGEL_TEST_EVENT {"duration": 0.056263, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state (0.078s)
running tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly
FORGEL_TEST_EVENT {"duration": 0.078223, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly (0.964s)
FORGEL_TEST_EVENT {"duration": 0.963597, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state
passed tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059544, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state", "type": "test_finish"}
running tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report", "type": "test_start"}
passed tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000197, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_report_keeps_the_missing_settings_and_engine_explanation", "type": "test_start"}
running tests.test_unconfigured.WordingTest.test_the_report_keeps_the_missing_settings_and_engine_explanation
passed tests.test_unconfigured.WordingTest.test_the_report_keeps_the_missing_settings_and_engine_explanation (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_report_keeps_the_missing_settings_and_engine_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages", "type": "test_start"}
running tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages
passed tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000199, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_wording_names_any_setting_the_engine_reports_missing", "type": "test_start"}
running tests.test_unconfigured.WordingTest.test_the_wording_names_any_setting_the_engine_reports_missing
passed tests.test_unconfigured.WordingTest.test_the_wording_names_any_setting_the_engine_reports_missing (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000177, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_wording_names_any_setting_the_engine_reports_missing", "type": "test_finish"}
running tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added", "type": "test_start"}
passed tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added (0.907s)
FORGEL_TEST_EVENT {"duration": 0.906877, "status": "passed", "test": "tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added", "type": "test_finish"}
running tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report", "type": "test_start"}
passed tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report (1.249s)
FORGEL_TEST_EVENT {"duration": 1.249419, "status": "passed", "test": "tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer", "type": "test_start"}
running tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer
passed tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer (1.827s)
FORGEL_TEST_EVENT {"duration": 1.826818, "status": "passed", "test": "tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer", "type": "test_finish"}
running tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change", "type": "test_start"}
passed tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change (1.137s)
FORGEL_TEST_EVENT {"duration": 1.136793, "status": "passed", "test": "tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change", "type": "test_finish"}
running tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text", "type": "test_start"}
passed tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text (0.654s)
FORGEL_TEST_EVENT {"duration": 0.653627, "status": "passed", "test": "tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed", "type": "test_start"}
running tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed
passed tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed (2.033s)
FORGEL_TEST_EVENT {"duration": 2.033136, "status": "passed", "test": "tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed", "type": "test_finish"}
running tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read", "type": "test_start"}
passed tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read (0.405s)
FORGEL_TEST_EVENT {"duration": 0.404941, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable", "type": "test_start"}
running tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable
passed tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable (0.177s)
FORGEL_TEST_EVENT {"duration": 0.177263, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change", "type": "test_start"}
running tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change
passed tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change (0.282s)
FORGEL_TEST_EVENT {"duration": 0.281793, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting
passed tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting (0.190s)
FORGEL_TEST_EVENT {"duration": 0.189535, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model
passed tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model (0.535s)
FORGEL_TEST_EVENT {"duration": 0.535352, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting
FORGEL_TEST_EVENT {"duration": 0.087314, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting", "type": "test_finish"}
passed tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting (0.087s)
running tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine (0.119s)
FORGEL_TEST_EVENT {"duration": 0.119048, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine", "type": "test_finish"}
running tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session (0.157s)
FORGEL_TEST_EVENT {"duration": 0.157498, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it
passed tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it (0.243s)
FORGEL_TEST_EVENT {"duration": 0.243276, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it", "type": "test_finish"}
running tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured", "type": "test_start"}
passed tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured (0.453s)
FORGEL_TEST_EVENT {"duration": 0.453432, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured", "type": "test_finish"}
running tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored", "type": "test_start"}
passed tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored (0.116s)
FORGEL_TEST_EVENT {"duration": 0.115842, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information
passed tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084455, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect
passed tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect (0.098s)
FORGEL_TEST_EVENT {"duration": 0.098326, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer
passed tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer (0.105s)
running tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine
FORGEL_TEST_EVENT {"duration": 0.10459, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine", "type": "test_start"}
passed tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine (0.135s)
FORGEL_TEST_EVENT {"duration": 0.135213, "status": "passed", "test": "tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input", "type": "test_start"}
running tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input
passed tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input (0.229s)
FORGEL_TEST_EVENT {"duration": 0.228618, "status": "passed", "test": "tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind", "type": "test_start"}
running tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind
passed tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind (0.081s)
FORGEL_TEST_EVENT {"duration": 0.08086, "status": "passed", "test": "tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset", "type": "test_start"}
running tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset
passed tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset (0.141s)
FORGEL_TEST_EVENT {"duration": 0.140785, "status": "passed", "test": "tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset", "type": "test_finish"}
running tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine", "type": "test_start"}
passed tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine (0.118s)
FORGEL_TEST_EVENT {"duration": 0.117562, "status": "passed", "test": "tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine", "type": "test_start"}
running tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine
passed tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102634, "status": "passed", "test": "tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine", "type": "test_finish"}
running tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal", "type": "test_start"}
passed tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal (0.139s)
FORGEL_TEST_EVENT {"duration": 0.138955, "status": "passed", "test": "tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing", "type": "test_start"}
running tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing
passed tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing (0.109s)
running tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn
FORGEL_TEST_EVENT {"duration": 0.109423, "status": "passed", "test": "tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn", "type": "test_start"}
passed tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn (0.242s)
running tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked
FORGEL_TEST_EVENT {"duration": 0.24196, "status": "passed", "test": "tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked", "type": "test_start"}
passed tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked (0.250s)
FORGEL_TEST_EVENT {"duration": 0.24979, "status": "passed", "test": "tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value", "type": "test_start"}
running tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value
passed tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value (0.112s)
FORGEL_TEST_EVENT {"duration": 0.112031, "status": "passed", "test": "tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy", "type": "test_start"}
running tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy
passed tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy (0.168s)
FORGEL_TEST_EVENT {"duration": 0.168183, "status": "passed", "test": "tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052542, "status": "passed", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_start"}
running tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree
passed tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099064, "status": "passed", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_start"}
running tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing
passed tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052433, "status": "passed", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_start"}
running tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine
passed tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine (0.185s)
FORGEL_TEST_EVENT {"duration": 0.184908, "status": "passed", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command (0.404s)
FORGEL_TEST_EVENT {"duration": 0.404159, "status": "passed", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053982, "status": "passed", "test": "tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_start"}
running tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window
passed tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089076, "status": "passed", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_finish"}
running tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_start"}
passed tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000243, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again
FORGEL_TEST_EVENT {"duration": 0.000217, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_start"}
passed tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again (0.000s)
running tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why
passed tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000235, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000246, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_finish"}
running tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked
passed tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked (0.000s)
running tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language
passed tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language (0.000s)
running tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may
passed tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may (0.000s)
running tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000307, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00024, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_start"}
passed tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058789, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_start"}
running tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open
passed tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055132, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_start"}
running tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last
passed tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052851, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again
passed tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again (0.000s)
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name
passed tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing
passed tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries
passed tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries (0.000s)
running tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards
passed tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards (0.000s)
running tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered
FORGEL_TEST_EVENT {"duration": 0.00013, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.1e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.7e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_finish"}
passed tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered
passed tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry
passed tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical
passed tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart
passed tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart (0.000s)
running tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once
passed tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once (0.053s)
running tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads
FORGEL_TEST_EVENT {"duration": 0.052632, "status": "passed", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_start"}
passed tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052889, "status": "passed", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_start"}
running tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind
passed tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054341, "status": "passed", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_finish"}
running tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing (0.124s)
running tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text
FORGEL_TEST_EVENT {"duration": 0.124229, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text (0.173s)
FORGEL_TEST_EVENT {"duration": 0.173288, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_finish"}
running tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065941, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message (0.115s)
FORGEL_TEST_EVENT {"duration": 0.115249, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_finish"}

----------------------------------------------------------------------
Ran 94 tests in 25.268s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 94, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
