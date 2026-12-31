# Task QA: Show the unconfigured engine state and the broken key/endpoint explanation in Forgel Code

- Task: `20261231181951_show-the-unconfigured-engine-state-and-t`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-31T21:49:30+00:00

## Checks

- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ python3 -m unittest tests.test_unconfigured tests.test_config tests.test_slash
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said", "type": "test_start"}
passed tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said (0.137s)
FORGEL_TEST_EVENT {"duration": 0.137378, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation", "type": "test_start"}
running tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation
passed tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation (0.387s)
FORGEL_TEST_EVENT {"duration": 0.386867, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation", "type": "test_finish"}
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation", "type": "test_start"}
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation (0.093s)
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour
FORGEL_TEST_EVENT {"duration": 0.093369, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour", "type": "test_start"}
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour (0.115s)
FORGEL_TEST_EVENT {"duration": 0.114938, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation", "type": "test_start"}
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061822, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart (0.083s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input
FORGEL_TEST_EVENT {"duration": 0.082636, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input (0.088s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine
FORGEL_TEST_EVENT {"duration": 0.088453, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine (0.066s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable
FORGEL_TEST_EVENT {"duration": 0.065861, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable (0.125s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded
FORGEL_TEST_EVENT {"duration": 0.124696, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104422, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine (0.101s)
FORGEL_TEST_EVENT {"duration": 0.100607, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back (0.097s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking
FORGEL_TEST_EVENT {"duration": 0.097019, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking (0.385s)
FORGEL_TEST_EVENT {"duration": 0.384718, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session (0.145s)
FORGEL_TEST_EVENT {"duration": 0.145095, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine (0.056s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language
FORGEL_TEST_EVENT {"duration": 0.055523, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language (0.070s)
FORGEL_TEST_EVENT {"duration": 0.0696, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured (0.386s)
FORGEL_TEST_EVENT {"duration": 0.386283, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060106, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured
passed tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured (0.053s)
running tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state
FORGEL_TEST_EVENT {"duration": 0.052881, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state (0.063s)
running tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly
FORGEL_TEST_EVENT {"duration": 0.063041, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.394675, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly (0.395s)
running tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state
passed tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056771, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report", "type": "test_start"}
running tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report
passed tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report (0.000s)
running tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages
FORGEL_TEST_EVENT {"duration": 0.000125, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages", "type": "test_start"}
passed tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000161, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added", "type": "test_start"}
running tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added
passed tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added (0.397s)
FORGEL_TEST_EVENT {"duration": 0.397197, "status": "passed", "test": "tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report", "type": "test_start"}
running tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report
passed tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report (0.533s)
running tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer
FORGEL_TEST_EVENT {"duration": 0.533287, "status": "passed", "test": "tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer", "type": "test_start"}
passed tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer (0.828s)
FORGEL_TEST_EVENT {"duration": 0.828193, "status": "passed", "test": "tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change", "type": "test_start"}
running tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change
passed tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change (0.598s)
running tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text
FORGEL_TEST_EVENT {"duration": 0.597802, "status": "passed", "test": "tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text", "type": "test_start"}
passed tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text (0.455s)
FORGEL_TEST_EVENT {"duration": 0.454779, "status": "passed", "test": "tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed", "type": "test_start"}
running tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed
passed tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed (0.677s)
FORGEL_TEST_EVENT {"duration": 0.676735, "status": "passed", "test": "tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed", "type": "test_finish"}
running tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read", "type": "test_start"}
passed tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read (0.139s)
running tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable
FORGEL_TEST_EVENT {"duration": 0.138916, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable", "type": "test_start"}
passed tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable (0.090s)
FORGEL_TEST_EVENT {"duration": 0.089982, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change", "type": "test_start"}
running tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change
passed tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change (0.169s)
FORGEL_TEST_EVENT {"duration": 0.168927, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting
passed tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070119, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model
passed tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model (0.154s)
FORGEL_TEST_EVENT {"duration": 0.154283, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting
passed tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066388, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine
passed tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine (0.071s)
running tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session
FORGEL_TEST_EVENT {"duration": 0.070874, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session (0.109s)
running tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it
FORGEL_TEST_EVENT {"duration": 0.108955, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069917, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured
passed tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured (0.110s)
running tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored
FORGEL_TEST_EVENT {"duration": 0.109873, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored", "type": "test_start"}
passed tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored (0.069s)
running tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information
FORGEL_TEST_EVENT {"duration": 0.069024, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information", "type": "test_start"}
passed tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064937, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect
passed tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect (0.068s)
running tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer
FORGEL_TEST_EVENT {"duration": 0.068005, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer", "type": "test_start"}
passed tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer (0.071s)
FORGEL_TEST_EVENT {"duration": 0.07107, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine", "type": "test_start"}
running tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine
passed tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine (0.096s)
FORGEL_TEST_EVENT {"duration": 0.095722, "status": "passed", "test": "tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input", "type": "test_start"}
running tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input
passed tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input (0.131s)
FORGEL_TEST_EVENT {"duration": 0.131151, "status": "passed", "test": "tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind", "type": "test_start"}
running tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind
passed tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind (0.066s)
running tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset
FORGEL_TEST_EVENT {"duration": 0.06554, "status": "passed", "test": "tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset", "type": "test_start"}
passed tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset (0.111s)
FORGEL_TEST_EVENT {"duration": 0.110952, "status": "passed", "test": "tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine", "type": "test_start"}
running tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine
passed tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine (0.083s)
running tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine
FORGEL_TEST_EVENT {"duration": 0.082947, "status": "passed", "test": "tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine", "type": "test_start"}
passed tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine (0.080s)
FORGEL_TEST_EVENT {"duration": 0.079892, "status": "passed", "test": "tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine", "type": "test_finish"}
running tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal", "type": "test_start"}
passed tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal (0.140s)
FORGEL_TEST_EVENT {"duration": 0.139536, "status": "passed", "test": "tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing", "type": "test_start"}
running tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing
passed tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing (0.090s)
running tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn
FORGEL_TEST_EVENT {"duration": 0.090243, "status": "passed", "test": "tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn", "type": "test_start"}
passed tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn (0.102s)
FORGEL_TEST_EVENT {"duration": 0.10183, "status": "passed", "test": "tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked", "type": "test_start"}
running tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked
passed tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked (0.093s)
FORGEL_TEST_EVENT {"duration": 0.092919, "status": "passed", "test": "tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value", "type": "test_start"}
running tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value
passed tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095241, "status": "passed", "test": "tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy", "type": "test_start"}
running tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy
passed tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy (0.127s)
FORGEL_TEST_EVENT {"duration": 0.126531, "status": "passed", "test": "tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_start"}
running tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays
passed tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052285, "status": "passed", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_start"}
running tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree
passed tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree (0.096s)
running tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing
FORGEL_TEST_EVENT {"duration": 0.096061, "status": "passed", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053974, "status": "passed", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_start"}
running tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine
passed tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine (0.067s)
running tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command
FORGEL_TEST_EVENT {"duration": 0.066755, "status": "passed", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command (0.210s)
FORGEL_TEST_EVENT {"duration": 0.209875, "status": "passed", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing", "type": "test_start"}
running tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing
passed tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052572, "status": "passed", "test": "tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_start"}
running tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window
passed tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068726, "status": "passed", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all
passed tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again
passed tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again (0.000s)
running tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why
passed tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why (0.000s)
running tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_start"}
passed tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked (0.000s)
running tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language
passed tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000101, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may
passed tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may (0.000s)
running tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else
FORGEL_TEST_EVENT {"duration": 0.00012, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_start"}
passed tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052553, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_start"}
running tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open
passed tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052987, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_start"}
running tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last
passed tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051909, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again
passed tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name
passed tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing
passed tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries (0.000s)
running tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards
passed tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000116, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.4e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered
passed tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered (0.000s)
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered
passed tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry
passed tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical
passed tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart
passed tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart (0.000s)
running tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once
passed tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051919, "status": "passed", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_finish"}
running tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_start"}
passed tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052498, "status": "passed", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_finish"}
running tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_start"}
passed tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind (0.054s)
running tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing
FORGEL_TEST_EVENT {"duration": 0.05372, "status": "passed", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing (0.074s)
FORGEL_TEST_EVENT {"duration": 0.073568, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text
passed tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text (0.092s)
running tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message
FORGEL_TEST_EVENT {"duration": 0.092237, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052115, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053505, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_finish"}

----------------------------------------------------------------------
Ran 89 tests in 10.518s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 89, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
