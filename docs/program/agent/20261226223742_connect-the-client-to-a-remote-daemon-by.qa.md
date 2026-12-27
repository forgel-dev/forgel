# Task QA: Connect the client to a remote daemon by explicit address and access token

- Task: `20261226223742_connect-the-client-to-a-remote-daemon-by`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-27T03:42:13+00:00

## Checks

- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ python3 -m unittest tests.test_remote_target tests.test_cli
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins (0.106s)
FORGEL_TEST_EVENT {"duration": 0.105593, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation
passed tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation (0.105s)
running tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon
FORGEL_TEST_EVENT {"duration": 0.105132, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104902, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token
passed tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token (0.156s)
FORGEL_TEST_EVENT {"duration": 0.155542, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly
passed tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly (0.156s)
FORGEL_TEST_EVENT {"duration": 0.15566, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token
passed tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token (0.157s)
FORGEL_TEST_EVENT {"duration": 0.157387, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged
passed tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged (0.414s)
FORGEL_TEST_EVENT {"duration": 0.413503, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named (0.208s)
FORGEL_TEST_EVENT {"duration": 0.208467, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon
passed tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103577, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent (0.108s)
FORGEL_TEST_EVENT {"duration": 0.107534, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement (0.463s)
FORGEL_TEST_EVENT {"duration": 0.462944, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target
passed tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target (0.461s)
FORGEL_TEST_EVENT {"duration": 0.461047, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target
passed tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target (0.412s)
FORGEL_TEST_EVENT {"duration": 0.411516, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks (0.207s)
running tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers
FORGEL_TEST_EVENT {"duration": 0.207428, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers (0.107s)
FORGEL_TEST_EVENT {"duration": 0.107458, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer (0.159s)
FORGEL_TEST_EVENT {"duration": 0.158903, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable
passed tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable (0.458s)
FORGEL_TEST_EVENT {"duration": 0.457862, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable", "type": "test_finish"}
running tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused", "type": "test_start"}
passed tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused (0.001s)
running tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request
FORGEL_TEST_EVENT {"duration": 0.000514, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request", "type": "test_start"}
passed tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request (0.017s)
running tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action
FORGEL_TEST_EVENT {"duration": 0.017487, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action", "type": "test_start"}
passed tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004005, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback", "type": "test_start"}
running tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback
passed tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00012, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback", "type": "test_finish"}
running tests.test_cli.AcceptReworkTest.test_accept_and_rework_report_engine_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.AcceptReworkTest.test_accept_and_rework_report_engine_errors", "type": "test_start"}
passed tests.test_cli.AcceptReworkTest.test_accept_and_rework_report_engine_errors (0.423s)
FORGEL_TEST_EVENT {"duration": 0.422858, "status": "passed", "test": "tests.test_cli.AcceptReworkTest.test_accept_and_rework_report_engine_errors", "type": "test_finish"}
running tests.test_cli.AcceptReworkTest.test_accept_reaches_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.AcceptReworkTest.test_accept_reaches_the_engine", "type": "test_start"}
passed tests.test_cli.AcceptReworkTest.test_accept_reaches_the_engine (0.382s)
FORGEL_TEST_EVENT {"duration": 0.38195, "status": "passed", "test": "tests.test_cli.AcceptReworkTest.test_accept_reaches_the_engine", "type": "test_finish"}
running tests.test_cli.AcceptReworkTest.test_rejected_use_does_not_change_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.AcceptReworkTest.test_rejected_use_does_not_change_the_session", "type": "test_start"}
passed tests.test_cli.AcceptReworkTest.test_rejected_use_does_not_change_the_session (0.357s)
FORGEL_TEST_EVENT {"duration": 0.357358, "status": "passed", "test": "tests.test_cli.AcceptReworkTest.test_rejected_use_does_not_change_the_session", "type": "test_finish"}
running tests.test_cli.AcceptReworkTest.test_rework_reaches_the_engine_and_carries_remarks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.AcceptReworkTest.test_rework_reaches_the_engine_and_carries_remarks", "type": "test_start"}
passed tests.test_cli.AcceptReworkTest.test_rework_reaches_the_engine_and_carries_remarks (0.416s)
FORGEL_TEST_EVENT {"duration": 0.415554, "status": "passed", "test": "tests.test_cli.AcceptReworkTest.test_rework_reaches_the_engine_and_carries_remarks", "type": "test_finish"}
running tests.test_cli.AcceptReworkTest.test_rework_requires_remarks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.AcceptReworkTest.test_rework_requires_remarks", "type": "test_start"}
passed tests.test_cli.AcceptReworkTest.test_rework_requires_remarks (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054219, "status": "passed", "test": "tests.test_cli.AcceptReworkTest.test_rework_requires_remarks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.AcceptReworkTest.test_selected_project_is_passed_to_the_engine", "type": "test_start"}
running tests.test_cli.AcceptReworkTest.test_selected_project_is_passed_to_the_engine
passed tests.test_cli.AcceptReworkTest.test_selected_project_is_passed_to_the_engine (0.418s)
FORGEL_TEST_EVENT {"duration": 0.417908, "status": "passed", "test": "tests.test_cli.AcceptReworkTest.test_selected_project_is_passed_to_the_engine", "type": "test_finish"}
running tests.test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object", "type": "test_start"}
passed tests.test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052548, "status": "passed", "test": "tests.test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object", "type": "test_finish"}
running tests.test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field", "type": "test_start"}
passed tests.test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051941, "status": "passed", "test": "tests.test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout", "type": "test_start"}
running tests.test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout
passed tests.test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052797, "status": "passed", "test": "tests.test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field", "type": "test_start"}
running tests.test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field
passed tests.test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053074, "status": "passed", "test": "tests.test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field", "type": "test_finish"}
running tests.test_cli.CliSmokeTests.test_command_help_exits_zero
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CliSmokeTests.test_command_help_exits_zero", "type": "test_start"}
passed tests.test_cli.CliSmokeTests.test_command_help_exits_zero (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005065, "status": "passed", "test": "tests.test_cli.CliSmokeTests.test_command_help_exits_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes", "type": "test_start"}
running tests.test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes
passed tests.test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes (0.244s)
FORGEL_TEST_EVENT {"duration": 0.244058, "status": "passed", "test": "tests.test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes", "type": "test_finish"}
running tests.test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_start"}
passed tests.test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004805, "status": "passed", "test": "tests.test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_finish"}
running tests.test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version", "type": "test_start"}
passed tests.test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version (0.000s)
running tests.test_cli.CommandTest.test_engine_is_always_called_with_json_flag
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "tests.test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_engine_is_always_called_with_json_flag", "type": "test_start"}
passed tests.test_cli.CommandTest.test_engine_is_always_called_with_json_flag (1.319s)
FORGEL_TEST_EVENT {"duration": 1.319344, "status": "passed", "test": "tests.test_cli.CommandTest.test_engine_is_always_called_with_json_flag", "type": "test_finish"}
running tests.test_cli.CommandTest.test_engine_option_is_parsed_not_scanned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_engine_option_is_parsed_not_scanned", "type": "test_start"}
passed tests.test_cli.CommandTest.test_engine_option_is_parsed_not_scanned (0.428s)
FORGEL_TEST_EVENT {"duration": 0.428018, "status": "passed", "test": "tests.test_cli.CommandTest.test_engine_option_is_parsed_not_scanned", "type": "test_finish"}
running tests.test_cli.CommandTest.test_json_flag_before_the_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_json_flag_before_the_command", "type": "test_start"}
passed tests.test_cli.CommandTest.test_json_flag_before_the_command (0.370s)
FORGEL_TEST_EVENT {"duration": 0.370496, "status": "passed", "test": "tests.test_cli.CommandTest.test_json_flag_before_the_command", "type": "test_finish"}
running tests.test_cli.CommandTest.test_json_output_with_flag
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_json_output_with_flag", "type": "test_start"}
passed tests.test_cli.CommandTest.test_json_output_with_flag (1.249s)
FORGEL_TEST_EVENT {"duration": 1.248508, "status": "passed", "test": "tests.test_cli.CommandTest.test_json_output_with_flag", "type": "test_finish"}
running tests.test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json", "type": "test_start"}
passed tests.test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json (0.364s)
FORGEL_TEST_EVENT {"duration": 0.36434, "status": "passed", "test": "tests.test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json", "type": "test_finish"}
running tests.test_cli.CommandTest.test_text_output_without_flag
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_text_output_without_flag", "type": "test_start"}
passed tests.test_cli.CommandTest.test_text_output_without_flag (1.223s)
FORGEL_TEST_EVENT {"duration": 1.222597, "status": "passed", "test": "tests.test_cli.CommandTest.test_text_output_without_flag", "type": "test_finish"}
running tests.test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin", "type": "test_start"}
passed tests.test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin (0.364s)
FORGEL_TEST_EVENT {"duration": 0.36438, "status": "passed", "test": "tests.test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin", "type": "test_finish"}
running tests.test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale", "type": "test_start"}
passed tests.test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale (0.489s)
FORGEL_TEST_EVENT {"duration": 0.488624, "status": "passed", "test": "tests.test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale", "type": "test_finish"}
running tests.test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero", "type": "test_start"}
passed tests.test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero (0.374s)
FORGEL_TEST_EVENT {"duration": 0.37389, "status": "passed", "test": "tests.test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero", "type": "test_finish"}
running tests.test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object", "type": "test_start"}
passed tests.test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object (0.367s)
FORGEL_TEST_EVENT {"duration": 0.366959, "status": "passed", "test": "tests.test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object", "type": "test_finish"}
running tests.test_cli.FailureTest.test_missing_engine_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.FailureTest.test_missing_engine_is_reported", "type": "test_start"}
passed tests.test_cli.FailureTest.test_missing_engine_is_reported (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054032, "status": "passed", "test": "tests.test_cli.FailureTest.test_missing_engine_is_reported", "type": "test_finish"}
running tests.test_cli.HelpTest.test_global_options_are_declared_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.HelpTest.test_global_options_are_declared_once", "type": "test_start"}
passed tests.test_cli.HelpTest.test_global_options_are_declared_once (0.001s)
running tests.test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else
FORGEL_TEST_EVENT {"duration": 0.000665, "status": "passed", "test": "tests.test_cli.HelpTest.test_global_options_are_declared_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else", "type": "test_start"}
passed tests.test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006239, "status": "passed", "test": "tests.test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "tests.test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer", "type": "test_start"}
running tests.test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set
passed tests.test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set (0.000s)
running tests.test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer
passed tests.test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer (0.374s)
FORGEL_TEST_EVENT {"duration": 0.374279, "status": "passed", "test": "tests.test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer", "type": "test_finish"}
running tests.test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt", "type": "test_start"}
passed tests.test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt (0.374s)
FORGEL_TEST_EVENT {"duration": 0.373684, "status": "passed", "test": "tests.test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command (0.368s)
FORGEL_TEST_EVENT {"duration": 0.368007, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_accept_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_accept_action", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_accept_action (0.368s)
FORGEL_TEST_EVENT {"duration": 0.368233, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_accept_action", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_engine_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_engine_command", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_engine_command (0.376s)
FORGEL_TEST_EVENT {"duration": 0.375931, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_engine_command", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language (0.393s)
FORGEL_TEST_EVENT {"duration": 0.39257, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object (0.390s)
FORGEL_TEST_EVENT {"duration": 0.390484, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged (0.436s)
FORGEL_TEST_EVENT {"duration": 0.436437, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command (0.368s)
FORGEL_TEST_EVENT {"duration": 0.368348, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054342, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers", "type": "test_finish"}
running tests.test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib", "type": "test_start"}
passed tests.test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib (0.197s)
FORGEL_TEST_EVENT {"duration": 0.1969, "status": "passed", "test": "tests.test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package", "type": "test_start"}
running tests.test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package
passed tests.test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003306, "status": "passed", "test": "tests.test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone", "type": "test_start"}
running tests.test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone
passed tests.test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone (0.376s)
FORGEL_TEST_EVENT {"duration": 0.376412, "status": "passed", "test": "tests.test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone", "type": "test_finish"}
running tests.test_cli.PlanShapeTest.test_free_text_is_the_goal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.PlanShapeTest.test_free_text_is_the_goal", "type": "test_start"}
passed tests.test_cli.PlanShapeTest.test_free_text_is_the_goal (0.389s)
FORGEL_TEST_EVENT {"duration": 0.389293, "status": "passed", "test": "tests.test_cli.PlanShapeTest.test_free_text_is_the_goal", "type": "test_finish"}
running tests.test_cli.PlanShapeTest.test_milestone_is_an_explicit_option
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.PlanShapeTest.test_milestone_is_an_explicit_option", "type": "test_start"}
passed tests.test_cli.PlanShapeTest.test_milestone_is_an_explicit_option (0.374s)
FORGEL_TEST_EVENT {"duration": 0.373812, "status": "passed", "test": "tests.test_cli.PlanShapeTest.test_milestone_is_an_explicit_option", "type": "test_finish"}
running tests.test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project", "type": "test_start"}
passed tests.test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project (0.661s)
FORGEL_TEST_EVENT {"duration": 0.66113, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project", "type": "test_finish"}
running tests.test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed", "type": "test_start"}
passed tests.test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed (0.514s)
FORGEL_TEST_EVENT {"duration": 0.513712, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed", "type": "test_finish"}
running tests.test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command", "type": "test_start"}
passed tests.test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command (0.998s)
FORGEL_TEST_EVENT {"duration": 0.998236, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command", "type": "test_finish"}
running tests.test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project", "type": "test_start"}
passed tests.test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053358, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project", "type": "test_finish"}
running tests.test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed", "type": "test_start"}
passed tests.test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed (1.165s)
FORGEL_TEST_EVENT {"duration": 1.165287, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed", "type": "test_finish"}
running tests.test_cli.SessionTest.test_default_project_is_not_selected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.SessionTest.test_default_project_is_not_selected", "type": "test_start"}
passed tests.test_cli.SessionTest.test_default_project_is_not_selected (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052899, "status": "passed", "test": "tests.test_cli.SessionTest.test_default_project_is_not_selected", "type": "test_finish"}
running tests.test_cli.SessionTest.test_projects_command_goes_to_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.SessionTest.test_projects_command_goes_to_the_engine", "type": "test_start"}
passed tests.test_cli.SessionTest.test_projects_command_goes_to_the_engine (0.369s)
FORGEL_TEST_EVENT {"duration": 0.368876, "status": "passed", "test": "tests.test_cli.SessionTest.test_projects_command_goes_to_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.SessionTest.test_use_persists_the_active_project", "type": "test_start"}
running tests.test_cli.SessionTest.test_use_persists_the_active_project
passed tests.test_cli.SessionTest.test_use_persists_the_active_project (0.374s)
FORGEL_TEST_EVENT {"duration": 0.373955, "status": "passed", "test": "tests.test_cli.SessionTest.test_use_persists_the_active_project", "type": "test_finish"}
running tests.test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_start"}
passed tests.test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure (0.378s)
FORGEL_TEST_EVENT {"duration": 0.377704, "status": "passed", "test": "tests.test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_finish"}
running tests.test_cli.StructuredErrorTest.test_string_error_is_carried_through
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StructuredErrorTest.test_string_error_is_carried_through", "type": "test_start"}
passed tests.test_cli.StructuredErrorTest.test_string_error_is_carried_through (0.369s)
FORGEL_TEST_EVENT {"duration": 0.369211, "status": "passed", "test": "tests.test_cli.StructuredErrorTest.test_string_error_is_carried_through", "type": "test_finish"}
running tests.test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object", "type": "test_start"}
passed tests.test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object (0.368s)
FORGEL_TEST_EVENT {"duration": 0.368144, "status": "passed", "test": "tests.test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object", "type": "test_finish"}
running tests.test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes", "type": "test_start"}
passed tests.test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes (0.513s)
FORGEL_TEST_EVENT {"duration": 0.512575, "status": "passed", "test": "tests.test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes", "type": "test_finish"}
running tests.test_cli.StubContractTest.test_stub_rejects_a_missing_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StubContractTest.test_stub_rejects_a_missing_action", "type": "test_start"}
passed tests.test_cli.StubContractTest.test_stub_rejects_a_missing_action (0.412s)
FORGEL_TEST_EVENT {"duration": 0.411869, "status": "passed", "test": "tests.test_cli.StubContractTest.test_stub_rejects_a_missing_action", "type": "test_finish"}
running tests.test_cli.StubContractTest.test_stub_rejects_an_unknown_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StubContractTest.test_stub_rejects_an_unknown_action", "type": "test_start"}
passed tests.test_cli.StubContractTest.test_stub_rejects_an_unknown_action (0.360s)
FORGEL_TEST_EVENT {"duration": 0.360335, "status": "passed", "test": "tests.test_cli.StubContractTest.test_stub_rejects_an_unknown_action", "type": "test_finish"}
running tests.test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send", "type": "test_start"}
passed tests.test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send (0.409s)
FORGEL_TEST_EVENT {"duration": 0.409214, "status": "passed", "test": "tests.test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send", "type": "test_finish"}
running tests.test_cli.TaskLookupTest.test_ambiguous_task_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_ambiguous_task_is_an_error", "type": "test_start"}
passed tests.test_cli.TaskLookupTest.test_ambiguous_task_is_an_error (0.363s)
FORGEL_TEST_EVENT {"duration": 0.362767, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_ambiguous_task_is_an_error", "type": "test_finish"}
running tests.test_cli.TaskLookupTest.test_only_top_level_entries_are_matched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_only_top_level_entries_are_matched", "type": "test_start"}
passed tests.test_cli.TaskLookupTest.test_only_top_level_entries_are_matched (0.377s)
FORGEL_TEST_EVENT {"duration": 0.376727, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_only_top_level_entries_are_matched", "type": "test_finish"}
running tests.test_cli.TaskLookupTest.test_task_id_field_is_understood
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_task_id_field_is_understood", "type": "test_start"}
passed tests.test_cli.TaskLookupTest.test_task_id_field_is_understood (0.366s)
FORGEL_TEST_EVENT {"duration": 0.366158, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_task_id_field_is_understood", "type": "test_finish"}
running tests.test_cli.TaskLookupTest.test_task_shows_only_the_requested_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_task_shows_only_the_requested_task", "type": "test_start"}
passed tests.test_cli.TaskLookupTest.test_task_shows_only_the_requested_task (0.379s)
FORGEL_TEST_EVENT {"duration": 0.378747, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_task_shows_only_the_requested_task", "type": "test_finish"}
running tests.test_cli.TaskLookupTest.test_unknown_task_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_unknown_task_is_reported", "type": "test_start"}
passed tests.test_cli.TaskLookupTest.test_unknown_task_is_reported (0.426s)
FORGEL_TEST_EVENT {"duration": 0.426496, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_unknown_task_is_reported", "type": "test_finish"}

----------------------------------------------------------------------
Ran 84 tests in 26.960s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 84, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
