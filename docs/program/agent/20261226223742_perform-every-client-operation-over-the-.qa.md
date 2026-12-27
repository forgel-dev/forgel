# Task QA: Perform every client operation over the daemon HTTP API through the SDK

- Task: `20261226223742_perform-every-client-operation-over-the-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-27T02:02:37+00:00

## Checks

- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ python3 -m unittest discover -s tests
# cwd: /Users/okalistratov/Documents/sites/code
running test_actions.EntryTest.test_a_long_target_is_shortened_and_stays_reachable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_a_long_target_is_shortened_and_stays_reachable", "type": "test_start"}
passed test_actions.EntryTest.test_a_long_target_is_shortened_and_stays_reachable (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000459, "status": "passed", "test": "test_actions.EntryTest.test_a_long_target_is_shortened_and_stays_reachable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_a_request_without_actions_shows_no_entry", "type": "test_start"}
running test_actions.EntryTest.test_a_request_without_actions_shows_no_entry
passed test_actions.EntryTest.test_a_request_without_actions_shows_no_entry (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "test_actions.EntryTest.test_a_request_without_actions_shows_no_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_a_started_entry_never_stays_started_for_ever", "type": "test_start"}
running test_actions.EntryTest.test_a_started_entry_never_stays_started_for_ever
passed test_actions.EntryTest.test_a_started_entry_never_stays_started_for_ever (0.000s)
FORGEL_TEST_EVENT {"duration": 8.9e-05, "status": "passed", "test": "test_actions.EntryTest.test_a_started_entry_never_stays_started_for_ever", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_a_started_entry_settles_in_place", "type": "test_start"}
running test_actions.EntryTest.test_a_started_entry_settles_in_place
passed test_actions.EntryTest.test_a_started_entry_settles_in_place (0.000s)
running test_actions.EntryTest.test_an_entry_reads_as_its_own_kind_of_content
FORGEL_TEST_EVENT {"duration": 0.000152, "status": "passed", "test": "test_actions.EntryTest.test_a_started_entry_settles_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_an_entry_reads_as_its_own_kind_of_content", "type": "test_start"}
passed test_actions.EntryTest.test_an_entry_reads_as_its_own_kind_of_content (0.000s)
running test_actions.EntryTest.test_an_incoming_entry_does_not_move_a_scrolled_back_view
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "test_actions.EntryTest.test_an_entry_reads_as_its_own_kind_of_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_an_incoming_entry_does_not_move_a_scrolled_back_view", "type": "test_start"}
passed test_actions.EntryTest.test_an_incoming_entry_does_not_move_a_scrolled_back_view (0.000s)
running test_actions.EntryTest.test_each_action_is_one_entry_in_the_order_it_happened
FORGEL_TEST_EVENT {"duration": 0.000269, "status": "passed", "test": "test_actions.EntryTest.test_an_incoming_entry_does_not_move_a_scrolled_back_view", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_each_action_is_one_entry_in_the_order_it_happened", "type": "test_start"}
passed test_actions.EntryTest.test_each_action_is_one_entry_in_the_order_it_happened (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000132, "status": "passed", "test": "test_actions.EntryTest.test_each_action_is_one_entry_in_the_order_it_happened", "type": "test_finish"}
running test_actions.EntryTest.test_the_session_labelling_follows_the_owner_language
passed test_actions.EntryTest.test_the_session_labelling_follows_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.EntryTest.test_the_session_labelling_follows_the_owner_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "test_actions.EntryTest.test_the_session_labelling_follows_the_owner_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.LiveActionTest.test_a_failed_action_leaves_the_session_usable", "type": "test_start"}
running test_actions.LiveActionTest.test_a_failed_action_leaves_the_session_usable
passed test_actions.LiveActionTest.test_a_failed_action_leaves_the_session_usable (0.074s)
FORGEL_TEST_EVENT {"duration": 0.0744, "status": "passed", "test": "test_actions.LiveActionTest.test_a_failed_action_leaves_the_session_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.LiveActionTest.test_a_request_of_many_actions_shows_all_of_them_in_order", "type": "test_start"}
running test_actions.LiveActionTest.test_a_request_of_many_actions_shows_all_of_them_in_order
passed test_actions.LiveActionTest.test_a_request_of_many_actions_shows_all_of_them_in_order (0.060s)
running test_actions.LiveActionTest.test_a_request_without_actions_shows_no_entry
FORGEL_TEST_EVENT {"duration": 0.060096, "status": "passed", "test": "test_actions.LiveActionTest.test_a_request_of_many_actions_shows_all_of_them_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.LiveActionTest.test_a_request_without_actions_shows_no_entry", "type": "test_start"}
passed test_actions.LiveActionTest.test_a_request_without_actions_shows_no_entry (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060089, "status": "passed", "test": "test_actions.LiveActionTest.test_a_request_without_actions_shows_no_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.LiveActionTest.test_a_started_action_shows_before_the_request_ends", "type": "test_start"}
running test_actions.LiveActionTest.test_a_started_action_shows_before_the_request_ends
passed test_actions.LiveActionTest.test_a_started_action_shows_before_the_request_ends (1.568s)
FORGEL_TEST_EVENT {"duration": 1.567841, "status": "passed", "test": "test_actions.LiveActionTest.test_a_started_action_shows_before_the_request_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome", "type": "test_start"}
running test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome
passed test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061305, "status": "passed", "test": "test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.LiveActionTest.test_the_entries_stay_with_their_turn", "type": "test_start"}
running test_actions.LiveActionTest.test_the_entries_stay_with_their_turn
passed test_actions.LiveActionTest.test_the_entries_stay_with_their_turn (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076449, "status": "passed", "test": "test_actions.LiveActionTest.test_the_entries_stay_with_their_turn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.NonInterferenceTest.test_entries_arrive_without_touching_the_input_or_the_scroll", "type": "test_start"}
running test_actions.NonInterferenceTest.test_entries_arrive_without_touching_the_input_or_the_scroll
passed test_actions.NonInterferenceTest.test_entries_arrive_without_touching_the_input_or_the_scroll (1.069s)
running test_actions.NonInterferenceTest.test_the_whole_target_is_one_key_away
FORGEL_TEST_EVENT {"duration": 1.069003, "status": "passed", "test": "test_actions.NonInterferenceTest.test_entries_arrive_without_touching_the_input_or_the_scroll", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.NonInterferenceTest.test_the_whole_target_is_one_key_away", "type": "test_start"}
passed test_actions.NonInterferenceTest.test_the_whole_target_is_one_key_away (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062931, "status": "passed", "test": "test_actions.NonInterferenceTest.test_the_whole_target_is_one_key_away", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.StreamEventTest.test_a_final_report_of_an_action_carries_its_outcome", "type": "test_start"}
running test_actions.StreamEventTest.test_a_final_report_of_an_action_carries_its_outcome
passed test_actions.StreamEventTest.test_a_final_report_of_an_action_carries_its_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000111, "status": "passed", "test": "test_actions.StreamEventTest.test_a_final_report_of_an_action_carries_its_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.StreamEventTest.test_a_single_report_is_the_final_outcome", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.3e-05, "status": "passed", "test": "test_actions.StreamEventTest.test_a_single_report_is_the_final_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.StreamEventTest.test_a_started_action_is_an_event_of_its_own", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "test_actions.StreamEventTest.test_a_started_action_is_an_event_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.StreamEventTest.test_the_answer_text_is_still_text", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "test_actions.StreamEventTest.test_the_answer_text_is_still_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.StreamEventTest.test_the_closing_envelope_is_not_an_event", "type": "test_start"}
running test_actions.StreamEventTest.test_a_single_report_is_the_final_outcome
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "test_actions.StreamEventTest.test_the_closing_envelope_is_not_an_event", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.UnfinishedActionTest.test_an_engine_failure_marks_its_actions_not_completed", "type": "test_start"}
passed test_actions.StreamEventTest.test_a_single_report_is_the_final_outcome (0.000s)
running test_actions.StreamEventTest.test_a_started_action_is_an_event_of_its_own
passed test_actions.StreamEventTest.test_a_started_action_is_an_event_of_its_own (0.000s)
running test_actions.StreamEventTest.test_the_answer_text_is_still_text
passed test_actions.StreamEventTest.test_the_answer_text_is_still_text (0.000s)
running test_actions.StreamEventTest.test_the_closing_envelope_is_not_an_event
passed test_actions.StreamEventTest.test_the_closing_envelope_is_not_an_event (0.000s)
running test_actions.UnfinishedActionTest.test_an_engine_failure_marks_its_actions_not_completed
passed test_actions.UnfinishedActionTest.test_an_engine_failure_marks_its_actions_not_completed (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062261, "status": "passed", "test": "test_actions.UnfinishedActionTest.test_an_engine_failure_marks_its_actions_not_completed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_actions.UnfinishedActionTest.test_an_interrupted_request_marks_its_actions_not_completed", "type": "test_start"}
running test_actions.UnfinishedActionTest.test_an_interrupted_request_marks_its_actions_not_completed
passed test_actions.UnfinishedActionTest.test_an_interrupted_request_marks_its_actions_not_completed (0.103s)
FORGEL_TEST_EVENT {"duration": 0.103243, "status": "passed", "test": "test_actions.UnfinishedActionTest.test_an_interrupted_request_marks_its_actions_not_completed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_check_cleanup.CheckCleanupTest.test_successful_check_stops_its_background_process", "type": "test_start"}
running test_check_cleanup.CheckCleanupTest.test_successful_check_stops_its_background_process
passed test_check_cleanup.CheckCleanupTest.test_successful_check_stops_its_background_process (3.490s)
FORGEL_TEST_EVENT {"duration": 3.489819, "status": "passed", "test": "test_check_cleanup.CheckCleanupTest.test_successful_check_stops_its_background_process", "type": "test_finish"}
running test_check_cleanup.CheckCleanupTest.test_timed_out_check_stops_its_background_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_check_cleanup.CheckCleanupTest.test_timed_out_check_stops_its_background_process", "type": "test_start"}
passed test_check_cleanup.CheckCleanupTest.test_timed_out_check_stops_its_background_process (5.846s)
FORGEL_TEST_EVENT {"duration": 5.84553, "status": "passed", "test": "test_check_cleanup.CheckCleanupTest.test_timed_out_check_stops_its_background_process", "type": "test_finish"}
running test_cli.AcceptReworkTest.test_accept_and_rework_report_engine_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.AcceptReworkTest.test_accept_and_rework_report_engine_errors", "type": "test_start"}
passed test_cli.AcceptReworkTest.test_accept_and_rework_report_engine_errors (0.385s)
FORGEL_TEST_EVENT {"duration": 0.385228, "status": "passed", "test": "test_cli.AcceptReworkTest.test_accept_and_rework_report_engine_errors", "type": "test_finish"}
running test_cli.AcceptReworkTest.test_accept_reaches_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.AcceptReworkTest.test_accept_reaches_the_engine", "type": "test_start"}
passed test_cli.AcceptReworkTest.test_accept_reaches_the_engine (0.336s)
FORGEL_TEST_EVENT {"duration": 0.336071, "status": "passed", "test": "test_cli.AcceptReworkTest.test_accept_reaches_the_engine", "type": "test_finish"}
running test_cli.AcceptReworkTest.test_rejected_use_does_not_change_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.AcceptReworkTest.test_rejected_use_does_not_change_the_session", "type": "test_start"}
passed test_cli.AcceptReworkTest.test_rejected_use_does_not_change_the_session (0.336s)
FORGEL_TEST_EVENT {"duration": 0.336004, "status": "passed", "test": "test_cli.AcceptReworkTest.test_rejected_use_does_not_change_the_session", "type": "test_finish"}
running test_cli.AcceptReworkTest.test_rework_reaches_the_engine_and_carries_remarks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.AcceptReworkTest.test_rework_reaches_the_engine_and_carries_remarks", "type": "test_start"}
passed test_cli.AcceptReworkTest.test_rework_reaches_the_engine_and_carries_remarks (0.335s)
FORGEL_TEST_EVENT {"duration": 0.335498, "status": "passed", "test": "test_cli.AcceptReworkTest.test_rework_reaches_the_engine_and_carries_remarks", "type": "test_finish"}
running test_cli.AcceptReworkTest.test_rework_requires_remarks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.AcceptReworkTest.test_rework_requires_remarks", "type": "test_start"}
passed test_cli.AcceptReworkTest.test_rework_requires_remarks (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052984, "status": "passed", "test": "test_cli.AcceptReworkTest.test_rework_requires_remarks", "type": "test_finish"}
running test_cli.AcceptReworkTest.test_selected_project_is_passed_to_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.AcceptReworkTest.test_selected_project_is_passed_to_the_engine", "type": "test_start"}
passed test_cli.AcceptReworkTest.test_selected_project_is_passed_to_the_engine (0.391s)
FORGEL_TEST_EVENT {"duration": 0.391416, "status": "passed", "test": "test_cli.AcceptReworkTest.test_selected_project_is_passed_to_the_engine", "type": "test_finish"}
running test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object", "type": "test_start"}
passed test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054639, "status": "passed", "test": "test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field", "type": "test_start"}
running test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field
passed test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field (0.053s)
running test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout
FORGEL_TEST_EVENT {"duration": 0.052621, "status": "passed", "test": "test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout", "type": "test_start"}
passed test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054265, "status": "passed", "test": "test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field", "type": "test_start"}
running test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field
passed test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field (0.055s)
FORGEL_TEST_EVENT {"duration": 0.05498, "status": "passed", "test": "test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CliSmokeTests.test_command_help_exits_zero", "type": "test_start"}
running test_cli.CliSmokeTests.test_command_help_exits_zero
passed test_cli.CliSmokeTests.test_command_help_exits_zero (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004517, "status": "passed", "test": "test_cli.CliSmokeTests.test_command_help_exits_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes", "type": "test_start"}
running test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes
passed test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes (0.205s)
FORGEL_TEST_EVENT {"duration": 0.204581, "status": "passed", "test": "test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_start"}
running test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands
passed test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands (0.004s)
running test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version
FORGEL_TEST_EVENT {"duration": 0.004054, "status": "passed", "test": "test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version", "type": "test_start"}
passed test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version (0.000s)
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version", "type": "test_finish"}
running test_cli.CommandTest.test_engine_is_always_called_with_json_flag
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CommandTest.test_engine_is_always_called_with_json_flag", "type": "test_start"}
passed test_cli.CommandTest.test_engine_is_always_called_with_json_flag (1.090s)
FORGEL_TEST_EVENT {"duration": 1.089974, "status": "passed", "test": "test_cli.CommandTest.test_engine_is_always_called_with_json_flag", "type": "test_finish"}
running test_cli.CommandTest.test_engine_option_is_parsed_not_scanned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CommandTest.test_engine_option_is_parsed_not_scanned", "type": "test_start"}
passed test_cli.CommandTest.test_engine_option_is_parsed_not_scanned (0.384s)
FORGEL_TEST_EVENT {"duration": 0.383638, "status": "passed", "test": "test_cli.CommandTest.test_engine_option_is_parsed_not_scanned", "type": "test_finish"}
running test_cli.CommandTest.test_json_flag_before_the_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CommandTest.test_json_flag_before_the_command", "type": "test_start"}
passed test_cli.CommandTest.test_json_flag_before_the_command (0.452s)
FORGEL_TEST_EVENT {"duration": 0.452076, "status": "passed", "test": "test_cli.CommandTest.test_json_flag_before_the_command", "type": "test_finish"}
running test_cli.CommandTest.test_json_output_with_flag
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CommandTest.test_json_output_with_flag", "type": "test_start"}
passed test_cli.CommandTest.test_json_output_with_flag (1.112s)
FORGEL_TEST_EVENT {"duration": 1.112367, "status": "passed", "test": "test_cli.CommandTest.test_json_output_with_flag", "type": "test_finish"}
running test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json", "type": "test_start"}
passed test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json (0.358s)
FORGEL_TEST_EVENT {"duration": 0.357617, "status": "passed", "test": "test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json", "type": "test_finish"}
running test_cli.CommandTest.test_text_output_without_flag
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.CommandTest.test_text_output_without_flag", "type": "test_start"}
passed test_cli.CommandTest.test_text_output_without_flag (1.130s)
FORGEL_TEST_EVENT {"duration": 1.12966, "status": "passed", "test": "test_cli.CommandTest.test_text_output_without_flag", "type": "test_finish"}
running test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin", "type": "test_start"}
passed test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin (0.331s)
FORGEL_TEST_EVENT {"duration": 0.330788, "status": "passed", "test": "test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin", "type": "test_finish"}
running test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale", "type": "test_start"}
passed test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale (0.442s)
FORGEL_TEST_EVENT {"duration": 0.442353, "status": "passed", "test": "test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale", "type": "test_finish"}
running test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero", "type": "test_start"}
passed test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero (0.339s)
FORGEL_TEST_EVENT {"duration": 0.33944, "status": "passed", "test": "test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero", "type": "test_finish"}
running test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object", "type": "test_start"}
passed test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object (0.330s)
FORGEL_TEST_EVENT {"duration": 0.329907, "status": "passed", "test": "test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object", "type": "test_finish"}
running test_cli.FailureTest.test_missing_engine_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.FailureTest.test_missing_engine_is_reported", "type": "test_start"}
passed test_cli.FailureTest.test_missing_engine_is_reported (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054993, "status": "passed", "test": "test_cli.FailureTest.test_missing_engine_is_reported", "type": "test_finish"}
running test_cli.HelpTest.test_global_options_are_declared_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.HelpTest.test_global_options_are_declared_once", "type": "test_start"}
passed test_cli.HelpTest.test_global_options_are_declared_once (0.000s)
running test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else
FORGEL_TEST_EVENT {"duration": 0.000494, "status": "passed", "test": "test_cli.HelpTest.test_global_options_are_declared_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else", "type": "test_start"}
passed test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004247, "status": "passed", "test": "test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer", "type": "test_start"}
running test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set
passed test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set (0.000s)
running test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer
passed test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer (0.339s)
FORGEL_TEST_EVENT {"duration": 0.338685, "status": "passed", "test": "test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer", "type": "test_finish"}
running test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt", "type": "test_start"}
passed test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt (0.331s)
FORGEL_TEST_EVENT {"duration": 0.330534, "status": "passed", "test": "test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command (0.338s)
FORGEL_TEST_EVENT {"duration": 0.338132, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_accept_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_accept_action", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_accept_action (0.334s)
FORGEL_TEST_EVENT {"duration": 0.334339, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_accept_action", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_engine_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_engine_command", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_engine_command (0.332s)
FORGEL_TEST_EVENT {"duration": 0.33223, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_accept_reports_a_missing_engine_command", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language (0.333s)
FORGEL_TEST_EVENT {"duration": 0.332985, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object (0.337s)
FORGEL_TEST_EVENT {"duration": 0.337366, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged (0.331s)
FORGEL_TEST_EVENT {"duration": 0.331408, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command (0.333s)
FORGEL_TEST_EVENT {"duration": 0.33332, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command", "type": "test_finish"}
running test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers", "type": "test_start"}
passed test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053018, "status": "passed", "test": "test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers", "type": "test_finish"}
running test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib", "type": "test_start"}
passed test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib (0.151s)
FORGEL_TEST_EVENT {"duration": 0.151117, "status": "passed", "test": "test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package", "type": "test_start"}
running test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package
passed test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package (0.002s)
running test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone
FORGEL_TEST_EVENT {"duration": 0.002497, "status": "passed", "test": "test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone", "type": "test_start"}
passed test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone (0.341s)
FORGEL_TEST_EVENT {"duration": 0.340926, "status": "passed", "test": "test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone", "type": "test_finish"}
running test_cli.PlanShapeTest.test_free_text_is_the_goal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.PlanShapeTest.test_free_text_is_the_goal", "type": "test_start"}
passed test_cli.PlanShapeTest.test_free_text_is_the_goal (0.348s)
FORGEL_TEST_EVENT {"duration": 0.347927, "status": "passed", "test": "test_cli.PlanShapeTest.test_free_text_is_the_goal", "type": "test_finish"}
running test_cli.PlanShapeTest.test_milestone_is_an_explicit_option
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.PlanShapeTest.test_milestone_is_an_explicit_option", "type": "test_start"}
passed test_cli.PlanShapeTest.test_milestone_is_an_explicit_option (0.338s)
FORGEL_TEST_EVENT {"duration": 0.337998, "status": "passed", "test": "test_cli.PlanShapeTest.test_milestone_is_an_explicit_option", "type": "test_finish"}
running test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project", "type": "test_start"}
passed test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project (0.559s)
FORGEL_TEST_EVENT {"duration": 0.558701, "status": "passed", "test": "test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project", "type": "test_finish"}
running test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed", "type": "test_start"}
passed test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed (0.443s)
FORGEL_TEST_EVENT {"duration": 0.443465, "status": "passed", "test": "test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed", "type": "test_finish"}
running test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command", "type": "test_start"}
passed test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command (0.888s)
FORGEL_TEST_EVENT {"duration": 0.887666, "status": "passed", "test": "test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command", "type": "test_finish"}
running test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project", "type": "test_start"}
passed test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055292, "status": "passed", "test": "test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed", "type": "test_start"}
running test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed
passed test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed (1.063s)
FORGEL_TEST_EVENT {"duration": 1.063451, "status": "passed", "test": "test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed", "type": "test_finish"}
running test_cli.SessionTest.test_default_project_is_not_selected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.SessionTest.test_default_project_is_not_selected", "type": "test_start"}
passed test_cli.SessionTest.test_default_project_is_not_selected (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054374, "status": "passed", "test": "test_cli.SessionTest.test_default_project_is_not_selected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.SessionTest.test_projects_command_goes_to_the_engine", "type": "test_start"}
running test_cli.SessionTest.test_projects_command_goes_to_the_engine
passed test_cli.SessionTest.test_projects_command_goes_to_the_engine (0.338s)
FORGEL_TEST_EVENT {"duration": 0.338455, "status": "passed", "test": "test_cli.SessionTest.test_projects_command_goes_to_the_engine", "type": "test_finish"}
running test_cli.SessionTest.test_use_persists_the_active_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.SessionTest.test_use_persists_the_active_project", "type": "test_start"}
passed test_cli.SessionTest.test_use_persists_the_active_project (0.345s)
FORGEL_TEST_EVENT {"duration": 0.345379, "status": "passed", "test": "test_cli.SessionTest.test_use_persists_the_active_project", "type": "test_finish"}
running test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_start"}
passed test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure (0.355s)
FORGEL_TEST_EVENT {"duration": 0.355063, "status": "passed", "test": "test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_finish"}
running test_cli.StructuredErrorTest.test_string_error_is_carried_through
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StructuredErrorTest.test_string_error_is_carried_through", "type": "test_start"}
passed test_cli.StructuredErrorTest.test_string_error_is_carried_through (0.361s)
FORGEL_TEST_EVENT {"duration": 0.360897, "status": "passed", "test": "test_cli.StructuredErrorTest.test_string_error_is_carried_through", "type": "test_finish"}
running test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object", "type": "test_start"}
passed test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object (0.347s)
FORGEL_TEST_EVENT {"duration": 0.346684, "status": "passed", "test": "test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object", "type": "test_finish"}
running test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes", "type": "test_start"}
passed test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes (0.463s)
FORGEL_TEST_EVENT {"duration": 0.462802, "status": "passed", "test": "test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes", "type": "test_finish"}
running test_cli.StubContractTest.test_stub_rejects_a_missing_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StubContractTest.test_stub_rejects_a_missing_action", "type": "test_start"}
passed test_cli.StubContractTest.test_stub_rejects_a_missing_action (0.363s)
FORGEL_TEST_EVENT {"duration": 0.362973, "status": "passed", "test": "test_cli.StubContractTest.test_stub_rejects_a_missing_action", "type": "test_finish"}
running test_cli.StubContractTest.test_stub_rejects_an_unknown_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StubContractTest.test_stub_rejects_an_unknown_action", "type": "test_start"}
passed test_cli.StubContractTest.test_stub_rejects_an_unknown_action (0.312s)
FORGEL_TEST_EVENT {"duration": 0.312115, "status": "passed", "test": "test_cli.StubContractTest.test_stub_rejects_an_unknown_action", "type": "test_finish"}
running test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send", "type": "test_start"}
passed test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send (0.363s)
FORGEL_TEST_EVENT {"duration": 0.363237, "status": "passed", "test": "test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send", "type": "test_finish"}
running test_cli.TaskLookupTest.test_ambiguous_task_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.TaskLookupTest.test_ambiguous_task_is_an_error", "type": "test_start"}
passed test_cli.TaskLookupTest.test_ambiguous_task_is_an_error (0.340s)
FORGEL_TEST_EVENT {"duration": 0.339588, "status": "passed", "test": "test_cli.TaskLookupTest.test_ambiguous_task_is_an_error", "type": "test_finish"}
running test_cli.TaskLookupTest.test_only_top_level_entries_are_matched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.TaskLookupTest.test_only_top_level_entries_are_matched", "type": "test_start"}
passed test_cli.TaskLookupTest.test_only_top_level_entries_are_matched (0.333s)
FORGEL_TEST_EVENT {"duration": 0.333331, "status": "passed", "test": "test_cli.TaskLookupTest.test_only_top_level_entries_are_matched", "type": "test_finish"}
running test_cli.TaskLookupTest.test_task_id_field_is_understood
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.TaskLookupTest.test_task_id_field_is_understood", "type": "test_start"}
passed test_cli.TaskLookupTest.test_task_id_field_is_understood (0.334s)
FORGEL_TEST_EVENT {"duration": 0.333718, "status": "passed", "test": "test_cli.TaskLookupTest.test_task_id_field_is_understood", "type": "test_finish"}
running test_cli.TaskLookupTest.test_task_shows_only_the_requested_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.TaskLookupTest.test_task_shows_only_the_requested_task", "type": "test_start"}
passed test_cli.TaskLookupTest.test_task_shows_only_the_requested_task (0.335s)
FORGEL_TEST_EVENT {"duration": 0.334573, "status": "passed", "test": "test_cli.TaskLookupTest.test_task_shows_only_the_requested_task", "type": "test_finish"}
running test_cli.TaskLookupTest.test_unknown_task_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli.TaskLookupTest.test_unknown_task_is_reported", "type": "test_start"}
passed test_cli.TaskLookupTest.test_unknown_task_is_reported (0.398s)
FORGEL_TEST_EVENT {"duration": 0.398097, "status": "passed", "test": "test_cli.TaskLookupTest.test_unknown_task_is_reported", "type": "test_finish"}
running test_cli_extra.CliSmokeTests.test_help_exits_zero_and_lists_the_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_start"}
passed test_cli_extra.CliSmokeTests.test_help_exits_zero_and_lists_the_commands (0.156s)
FORGEL_TEST_EVENT {"duration": 0.155789, "status": "passed", "test": "test_cli_extra.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_finish"}
running test_cli_extra.CliSmokeTests.test_version_exits_zero
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.CliSmokeTests.test_version_exits_zero", "type": "test_start"}
passed test_cli_extra.CliSmokeTests.test_version_exits_zero (0.105s)
FORGEL_TEST_EVENT {"duration": 0.105372, "status": "passed", "test": "test_cli_extra.CliSmokeTests.test_version_exits_zero", "type": "test_finish"}
running test_cli_extra.EngineIdentityTest.test_failure_names_the_engine_that_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.EngineIdentityTest.test_failure_names_the_engine_that_answered", "type": "test_start"}
passed test_cli_extra.EngineIdentityTest.test_failure_names_the_engine_that_answered (0.434s)
FORGEL_TEST_EVENT {"duration": 0.43394, "status": "passed", "test": "test_cli_extra.EngineIdentityTest.test_failure_names_the_engine_that_answered", "type": "test_finish"}
running test_cli_extra.ExactPhraseTest.test_a_remark_that_starts_with_a_hyphen_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.ExactPhraseTest.test_a_remark_that_starts_with_a_hyphen_is_kept", "type": "test_start"}
passed test_cli_extra.ExactPhraseTest.test_a_remark_that_starts_with_a_hyphen_is_kept (0.430s)
FORGEL_TEST_EVENT {"duration": 0.429843, "status": "passed", "test": "test_cli_extra.ExactPhraseTest.test_a_remark_that_starts_with_a_hyphen_is_kept", "type": "test_finish"}
running test_cli_extra.ExactPhraseTest.test_the_task_example_phrase_reaches_the_engine_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.ExactPhraseTest.test_the_task_example_phrase_reaches_the_engine_unchanged", "type": "test_start"}
passed test_cli_extra.ExactPhraseTest.test_the_task_example_phrase_reaches_the_engine_unchanged (0.440s)
FORGEL_TEST_EVENT {"duration": 0.439815, "status": "passed", "test": "test_cli_extra.ExactPhraseTest.test_the_task_example_phrase_reaches_the_engine_unchanged", "type": "test_finish"}
running test_cli_extra.StructuredErrorPassthroughTest.test_non_zero_exit_error_object_fields_are_delivered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.StructuredErrorPassthroughTest.test_non_zero_exit_error_object_fields_are_delivered", "type": "test_start"}
passed test_cli_extra.StructuredErrorPassthroughTest.test_non_zero_exit_error_object_fields_are_delivered (0.436s)
FORGEL_TEST_EVENT {"duration": 0.436142, "status": "passed", "test": "test_cli_extra.StructuredErrorPassthroughTest.test_non_zero_exit_error_object_fields_are_delivered", "type": "test_finish"}
running test_cli_extra.StructuredErrorPassthroughTest.test_the_human_channel_shows_the_same_fields
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_extra.StructuredErrorPassthroughTest.test_the_human_channel_shows_the_same_fields", "type": "test_start"}
passed test_cli_extra.StructuredErrorPassthroughTest.test_the_human_channel_shows_the_same_fields (0.432s)
FORGEL_TEST_EVENT {"duration": 0.431745, "status": "passed", "test": "test_cli_extra.StructuredErrorPassthroughTest.test_the_human_channel_shows_the_same_fields", "type": "test_finish"}
running test_cli_help_description.HelpDescriptionTest.test_help_printed_as_a_process_carries_the_released_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_help_description.HelpDescriptionTest.test_help_printed_as_a_process_carries_the_released_text", "type": "test_start"}
passed test_cli_help_description.HelpDescriptionTest.test_help_printed_as_a_process_carries_the_released_text (0.116s)
FORGEL_TEST_EVENT {"duration": 0.115686, "status": "passed", "test": "test_cli_help_description.HelpDescriptionTest.test_help_printed_as_a_process_carries_the_released_text", "type": "test_finish"}
running test_cli_help_description.HelpDescriptionTest.test_the_help_output_carries_the_released_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_help_description.HelpDescriptionTest.test_the_help_output_carries_the_released_text", "type": "test_start"}
passed test_cli_help_description.HelpDescriptionTest.test_the_help_output_carries_the_released_text (0.004s)
running test_cli_help_description.HelpDescriptionTest.test_the_help_output_does_not_advertise_the_interactive_session
FORGEL_TEST_EVENT {"duration": 0.004105, "status": "passed", "test": "test_cli_help_description.HelpDescriptionTest.test_the_help_output_carries_the_released_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_help_description.HelpDescriptionTest.test_the_help_output_does_not_advertise_the_interactive_session", "type": "test_start"}
passed test_cli_help_description.HelpDescriptionTest.test_the_help_output_does_not_advertise_the_interactive_session (0.004s)
running test_cli_help_description.HelpDescriptionTest.test_the_parser_description_is_the_released_text
FORGEL_TEST_EVENT {"duration": 0.003606, "status": "passed", "test": "test_cli_help_description.HelpDescriptionTest.test_the_help_output_does_not_advertise_the_interactive_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_cli_help_description.HelpDescriptionTest.test_the_parser_description_is_the_released_text", "type": "test_start"}
passed test_cli_help_description.HelpDescriptionTest.test_the_parser_description_is_the_released_text (0.004s)
FORGEL_TEST_EVENT {"duration": 0.00366, "status": "passed", "test": "test_cli_help_description.HelpDescriptionTest.test_the_parser_description_is_the_released_text", "type": "test_finish"}
running test_conversation.AppearanceTest.test_a_restored_reply_is_shown_as_it_was_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.AppearanceTest.test_a_restored_reply_is_shown_as_it_was_live", "type": "test_start"}
passed test_conversation.AppearanceTest.test_a_restored_reply_is_shown_as_it_was_live (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054461, "status": "passed", "test": "test_conversation.AppearanceTest.test_a_restored_reply_is_shown_as_it_was_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.AppearanceTest.test_an_answer_that_arrived_in_pieces_comes_back_whole", "type": "test_start"}
running test_conversation.AppearanceTest.test_an_answer_that_arrived_in_pieces_comes_back_whole
passed test_conversation.AppearanceTest.test_an_answer_that_arrived_in_pieces_comes_back_whole (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063631, "status": "passed", "test": "test_conversation.AppearanceTest.test_an_answer_that_arrived_in_pieces_comes_back_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.AppearanceTest.test_owner_and_agent_turns_stay_distinguishable", "type": "test_start"}
running test_conversation.AppearanceTest.test_owner_and_agent_turns_stay_distinguishable
passed test_conversation.AppearanceTest.test_owner_and_agent_turns_stay_distinguishable (0.054s)
running test_conversation.AppearanceTest.test_the_whole_history_scrolls_back_past_the_screen
FORGEL_TEST_EVENT {"duration": 0.053962, "status": "passed", "test": "test_conversation.AppearanceTest.test_owner_and_agent_turns_stay_distinguishable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.AppearanceTest.test_the_whole_history_scrolls_back_past_the_screen", "type": "test_start"}
passed test_conversation.AppearanceTest.test_the_whole_history_scrolls_back_past_the_screen (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054433, "status": "passed", "test": "test_conversation.AppearanceTest.test_the_whole_history_scrolls_back_past_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_a_decision_taken_in_the_session_travels_with_the_next_message", "type": "test_start"}
running test_conversation.ContinuityTest.test_a_decision_taken_in_the_session_travels_with_the_next_message
passed test_conversation.ContinuityTest.test_a_decision_taken_in_the_session_travels_with_the_next_message (0.095s)
FORGEL_TEST_EVENT {"duration": 0.094798, "status": "passed", "test": "test_conversation.ContinuityTest.test_a_decision_taken_in_the_session_travels_with_the_next_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_a_kept_conversation_carries_no_secret", "type": "test_start"}
running test_conversation.ContinuityTest.test_a_kept_conversation_carries_no_secret
passed test_conversation.ContinuityTest.test_a_kept_conversation_carries_no_secret (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060885, "status": "passed", "test": "test_conversation.ContinuityTest.test_a_kept_conversation_carries_no_secret", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_a_large_message_travels_whole_before_the_earlier_turns", "type": "test_start"}
running test_conversation.ContinuityTest.test_a_large_message_travels_whole_before_the_earlier_turns
passed test_conversation.ContinuityTest.test_a_large_message_travels_whole_before_the_earlier_turns (0.138s)
FORGEL_TEST_EVENT {"duration": 0.137685, "status": "passed", "test": "test_conversation.ContinuityTest.test_a_large_message_travels_whole_before_the_earlier_turns", "type": "test_finish"}
running test_conversation.ContinuityTest.test_a_long_conversation_still_travels_in_one_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_a_long_conversation_still_travels_in_one_request", "type": "test_start"}
passed test_conversation.ContinuityTest.test_a_long_conversation_still_travels_in_one_request (0.120s)
FORGEL_TEST_EVENT {"duration": 0.120243, "status": "passed", "test": "test_conversation.ContinuityTest.test_a_long_conversation_still_travels_in_one_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_a_message_too_large_for_the_turns_is_whole_and_still_counted", "type": "test_start"}
running test_conversation.ContinuityTest.test_a_message_too_large_for_the_turns_is_whole_and_still_counted
passed test_conversation.ContinuityTest.test_a_message_too_large_for_the_turns_is_whole_and_still_counted (0.255s)
FORGEL_TEST_EVENT {"duration": 0.25476, "status": "passed", "test": "test_conversation.ContinuityTest.test_a_message_too_large_for_the_turns_is_whole_and_still_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_a_second_message_in_one_session_continues_the_first_exchange", "type": "test_start"}
running test_conversation.ContinuityTest.test_a_second_message_in_one_session_continues_the_first_exchange
passed test_conversation.ContinuityTest.test_a_second_message_in_one_session_continues_the_first_exchange (0.075s)
FORGEL_TEST_EVENT {"duration": 0.075271, "status": "passed", "test": "test_conversation.ContinuityTest.test_a_second_message_in_one_session_continues_the_first_exchange", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_an_action_of_an_earlier_answer_travels_within_the_same_session", "type": "test_start"}
running test_conversation.ContinuityTest.test_an_action_of_an_earlier_answer_travels_within_the_same_session
passed test_conversation.ContinuityTest.test_an_action_of_an_earlier_answer_travels_within_the_same_session (0.074s)
FORGEL_TEST_EVENT {"duration": 0.074192, "status": "passed", "test": "test_conversation.ContinuityTest.test_an_action_of_an_earlier_answer_travels_within_the_same_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_the_actions_and_decisions_of_the_conversation_travel_with_it", "type": "test_start"}
running test_conversation.ContinuityTest.test_the_actions_and_decisions_of_the_conversation_travel_with_it
passed test_conversation.ContinuityTest.test_the_actions_and_decisions_of_the_conversation_travel_with_it (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060687, "status": "passed", "test": "test_conversation.ContinuityTest.test_the_actions_and_decisions_of_the_conversation_travel_with_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_the_next_message_carries_the_earlier_dialogue_in_order", "type": "test_start"}
running test_conversation.ContinuityTest.test_the_next_message_carries_the_earlier_dialogue_in_order
passed test_conversation.ContinuityTest.test_the_next_message_carries_the_earlier_dialogue_in_order (0.073s)
running test_conversation.ContinuityTest.test_the_owner_is_told_how_many_earlier_turns_were_left_out
FORGEL_TEST_EVENT {"duration": 0.073203, "status": "passed", "test": "test_conversation.ContinuityTest.test_the_next_message_carries_the_earlier_dialogue_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_the_owner_is_told_how_many_earlier_turns_were_left_out", "type": "test_start"}
passed test_conversation.ContinuityTest.test_the_owner_is_told_how_many_earlier_turns_were_left_out (0.128s)
FORGEL_TEST_EVENT {"duration": 0.127821, "status": "passed", "test": "test_conversation.ContinuityTest.test_the_owner_is_told_how_many_earlier_turns_were_left_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_the_owner_text_is_carried_and_restored_unaltered", "type": "test_start"}
running test_conversation.ContinuityTest.test_the_owner_text_is_carried_and_restored_unaltered
passed test_conversation.ContinuityTest.test_the_owner_text_is_carried_and_restored_unaltered (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089008, "status": "passed", "test": "test_conversation.ContinuityTest.test_the_owner_text_is_carried_and_restored_unaltered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.ContinuityTest.test_turns_of_another_working_place_never_take_part", "type": "test_start"}
running test_conversation.ContinuityTest.test_turns_of_another_working_place_never_take_part
passed test_conversation.ContinuityTest.test_turns_of_another_working_place_never_take_part (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061214, "status": "passed", "test": "test_conversation.ContinuityTest.test_turns_of_another_working_place_never_take_part", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.InterruptionTest.test_an_interrupted_reply_is_kept_and_marked", "type": "test_start"}
running test_conversation.InterruptionTest.test_an_interrupted_reply_is_kept_and_marked
passed test_conversation.InterruptionTest.test_an_interrupted_reply_is_kept_and_marked (0.073s)
running test_conversation.InterruptionTest.test_the_following_message_continues_from_the_part_that_arrived
FORGEL_TEST_EVENT {"duration": 0.073437, "status": "passed", "test": "test_conversation.InterruptionTest.test_an_interrupted_reply_is_kept_and_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.InterruptionTest.test_the_following_message_continues_from_the_part_that_arrived", "type": "test_start"}
passed test_conversation.InterruptionTest.test_the_following_message_continues_from_the_part_that_arrived (0.090s)
FORGEL_TEST_EVENT {"duration": 0.090177, "status": "passed", "test": "test_conversation.InterruptionTest.test_the_following_message_continues_from_the_part_that_arrived", "type": "test_finish"}
running test_conversation.InterruptionTest.test_the_interruption_survives_a_restart_and_the_conversation_goes_on
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.InterruptionTest.test_the_interruption_survives_a_restart_and_the_conversation_goes_on", "type": "test_start"}
passed test_conversation.InterruptionTest.test_the_interruption_survives_a_restart_and_the_conversation_goes_on (0.091s)
FORGEL_TEST_EVENT {"duration": 0.09096, "status": "passed", "test": "test_conversation.InterruptionTest.test_the_interruption_survives_a_restart_and_the_conversation_goes_on", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.RestoreTest.test_an_abrupt_end_keeps_every_completed_exchange", "type": "test_start"}
running test_conversation.RestoreTest.test_an_abrupt_end_keeps_every_completed_exchange
passed test_conversation.RestoreTest.test_an_abrupt_end_keeps_every_completed_exchange (0.094s)
FORGEL_TEST_EVENT {"duration": 0.093966, "status": "passed", "test": "test_conversation.RestoreTest.test_an_abrupt_end_keeps_every_completed_exchange", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.RestoreTest.test_keeping_the_conversation_never_duplicates_a_turn", "type": "test_start"}
running test_conversation.RestoreTest.test_keeping_the_conversation_never_duplicates_a_turn
passed test_conversation.RestoreTest.test_keeping_the_conversation_never_duplicates_a_turn (0.060s)
running test_conversation.RestoreTest.test_the_client_start_shows_the_conversation_without_being_asked
FORGEL_TEST_EVENT {"duration": 0.060314, "status": "passed", "test": "test_conversation.RestoreTest.test_keeping_the_conversation_never_duplicates_a_turn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.RestoreTest.test_the_client_start_shows_the_conversation_without_being_asked", "type": "test_start"}
passed test_conversation.RestoreTest.test_the_client_start_shows_the_conversation_without_being_asked (0.347s)
FORGEL_TEST_EVENT {"duration": 0.346986, "status": "passed", "test": "test_conversation.RestoreTest.test_the_client_start_shows_the_conversation_without_being_asked", "type": "test_finish"}
running test_conversation.RestoreTest.test_the_earlier_exchanges_come_back_in_order_and_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.RestoreTest.test_the_earlier_exchanges_come_back_in_order_and_once", "type": "test_start"}
passed test_conversation.RestoreTest.test_the_earlier_exchanges_come_back_in_order_and_once (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084084, "status": "passed", "test": "test_conversation.RestoreTest.test_the_earlier_exchanges_come_back_in_order_and_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_conversation.RestoreTest.test_the_session_opens_the_conversation_of_its_own_working_place", "type": "test_start"}
running test_conversation.RestoreTest.test_the_session_opens_the_conversation_of_its_own_working_place
passed test_conversation.RestoreTest.test_the_session_opens_the_conversation_of_its_own_working_place (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060444, "status": "passed", "test": "test_conversation.RestoreTest.test_the_session_opens_the_conversation_of_its_own_working_place", "type": "test_finish"}
running test_display.SplitSequenceTest.test_a_hat_that_starts_no_control_sequence_is_passed_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_display.SplitSequenceTest.test_a_hat_that_starts_no_control_sequence_is_passed_over", "type": "test_start"}
passed test_display.SplitSequenceTest.test_a_hat_that_starts_no_control_sequence_is_passed_over (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000111, "status": "passed", "test": "test_display.SplitSequenceTest.test_a_hat_that_starts_no_control_sequence_is_passed_over", "type": "test_finish"}
running test_display.SplitSequenceTest.test_a_split_sequence_moves_the_cursor_as_one_write_would
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_display.SplitSequenceTest.test_a_split_sequence_moves_the_cursor_as_one_write_would", "type": "test_start"}
passed test_display.SplitSequenceTest.test_a_split_sequence_moves_the_cursor_as_one_write_would (0.000s)
FORGEL_TEST_EVENT {"duration": 9.3e-05, "status": "passed", "test": "test_display.SplitSequenceTest.test_a_split_sequence_moves_the_cursor_as_one_write_would", "type": "test_finish"}
running test_display.SplitSequenceTest.test_an_erase_split_across_writes_still_erases
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_display.SplitSequenceTest.test_an_erase_split_across_writes_still_erases", "type": "test_start"}
passed test_display.SplitSequenceTest.test_an_erase_split_across_writes_still_erases (0.000s)
running test_display.SplitSequenceTest.test_the_bytes_of_a_split_sequence_are_never_shown
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "test_display.SplitSequenceTest.test_an_erase_split_across_writes_still_erases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_display.SplitSequenceTest.test_the_bytes_of_a_split_sequence_are_never_shown", "type": "test_start"}
passed test_display.SplitSequenceTest.test_the_bytes_of_a_split_sequence_are_never_shown (0.000s)
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "test_display.SplitSequenceTest.test_the_bytes_of_a_split_sequence_are_never_shown", "type": "test_finish"}
running test_engine_confirmation.EngineReportReaderTest.test_a_refusal_reports_no_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.EngineReportReaderTest.test_a_refusal_reports_no_version", "type": "test_start"}
passed test_engine_confirmation.EngineReportReaderTest.test_a_refusal_reports_no_version (0.000s)
FORGEL_TEST_EVENT {"duration": 4.1e-05, "status": "passed", "test": "test_engine_confirmation.EngineReportReaderTest.test_a_refusal_reports_no_version", "type": "test_finish"}
running test_engine_confirmation.EngineReportReaderTest.test_a_version_nested_in_another_object_is_not_permitted
passed test_engine_confirmation.EngineReportReaderTest.test_a_version_nested_in_another_object_is_not_permitted (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.EngineReportReaderTest.test_a_version_nested_in_another_object_is_not_permitted", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.7e-05, "status": "passed", "test": "test_engine_confirmation.EngineReportReaderTest.test_a_version_nested_in_another_object_is_not_permitted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.EngineReportReaderTest.test_only_permitted_versions_are_ordered", "type": "test_start"}
running test_engine_confirmation.EngineReportReaderTest.test_only_permitted_versions_are_ordered
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "test_engine_confirmation.EngineReportReaderTest.test_only_permitted_versions_are_ordered", "type": "test_finish"}
passed test_engine_confirmation.EngineReportReaderTest.test_only_permitted_versions_are_ordered (0.000s)
running test_engine_confirmation.EngineReportReaderTest.test_the_top_level_version_is_the_reported_one
passed test_engine_confirmation.EngineReportReaderTest.test_the_top_level_version_is_the_reported_one (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.EngineReportReaderTest.test_the_top_level_version_is_the_reported_one", "type": "test_start"}
running test_engine_confirmation.MissingEngineJsonTest.test_the_json_answer_names_the_minimum_and_the_install
FORGEL_TEST_EVENT {"duration": 3.2e-05, "status": "passed", "test": "test_engine_confirmation.EngineReportReaderTest.test_the_top_level_version_is_the_reported_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.MissingEngineJsonTest.test_the_json_answer_names_the_minimum_and_the_install", "type": "test_start"}
passed test_engine_confirmation.MissingEngineJsonTest.test_the_json_answer_names_the_minimum_and_the_install (0.155s)
FORGEL_TEST_EVENT {"duration": 0.155, "status": "passed", "test": "test_engine_confirmation.MissingEngineJsonTest.test_the_json_answer_names_the_minimum_and_the_install", "type": "test_finish"}
running test_engine_confirmation.MissingEngineTest.test_the_message_names_the_minimum_and_the_install
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.MissingEngineTest.test_the_message_names_the_minimum_and_the_install", "type": "test_start"}
passed test_engine_confirmation.MissingEngineTest.test_the_message_names_the_minimum_and_the_install (0.157s)
FORGEL_TEST_EVENT {"duration": 0.157118, "status": "passed", "test": "test_engine_confirmation.MissingEngineTest.test_the_message_names_the_minimum_and_the_install", "type": "test_finish"}
running test_engine_confirmation.MissingEngineTest.test_the_minimum_is_the_one_the_version_answer_declares
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.MissingEngineTest.test_the_minimum_is_the_one_the_version_answer_declares", "type": "test_start"}
passed test_engine_confirmation.MissingEngineTest.test_the_minimum_is_the_one_the_version_answer_declares (0.258s)
FORGEL_TEST_EVENT {"duration": 0.25766, "status": "passed", "test": "test_engine_confirmation.MissingEngineTest.test_the_minimum_is_the_one_the_version_answer_declares", "type": "test_finish"}
running test_engine_confirmation.OutdatedEngineTest.test_the_json_failure_carries_the_same_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.OutdatedEngineTest.test_the_json_failure_carries_the_same_message", "type": "test_start"}
passed test_engine_confirmation.OutdatedEngineTest.test_the_json_failure_carries_the_same_message (0.409s)
FORGEL_TEST_EVENT {"duration": 0.409069, "status": "passed", "test": "test_engine_confirmation.OutdatedEngineTest.test_the_json_failure_carries_the_same_message", "type": "test_finish"}
running test_engine_confirmation.OutdatedEngineTest.test_the_message_names_both_versions_and_no_work_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.OutdatedEngineTest.test_the_message_names_both_versions_and_no_work_runs", "type": "test_start"}
passed test_engine_confirmation.OutdatedEngineTest.test_the_message_names_both_versions_and_no_work_runs (0.411s)
FORGEL_TEST_EVENT {"duration": 0.411022, "status": "passed", "test": "test_engine_confirmation.OutdatedEngineTest.test_the_message_names_both_versions_and_no_work_runs", "type": "test_finish"}
running test_engine_confirmation.PermittedReportFormTest.test_a_leading_version_marker_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PermittedReportFormTest.test_a_leading_version_marker_changes_nothing", "type": "test_start"}
passed test_engine_confirmation.PermittedReportFormTest.test_a_leading_version_marker_changes_nothing (0.457s)
FORGEL_TEST_EVENT {"duration": 0.456901, "status": "passed", "test": "test_engine_confirmation.PermittedReportFormTest.test_a_leading_version_marker_changes_nothing", "type": "test_finish"}
running test_engine_confirmation.PermittedReportFormTest.test_a_report_among_other_lines_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PermittedReportFormTest.test_a_report_among_other_lines_is_accepted", "type": "test_start"}
passed test_engine_confirmation.PermittedReportFormTest.test_a_report_among_other_lines_is_accepted (0.458s)
FORGEL_TEST_EVENT {"duration": 0.457931, "status": "passed", "test": "test_engine_confirmation.PermittedReportFormTest.test_a_report_among_other_lines_is_accepted", "type": "test_finish"}
running test_engine_confirmation.PermittedReportFormTest.test_an_internal_prerelease_above_the_minimum_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PermittedReportFormTest.test_an_internal_prerelease_above_the_minimum_is_accepted", "type": "test_start"}
passed test_engine_confirmation.PermittedReportFormTest.test_an_internal_prerelease_above_the_minimum_is_accepted (0.438s)
FORGEL_TEST_EVENT {"duration": 0.438433, "status": "passed", "test": "test_engine_confirmation.PermittedReportFormTest.test_an_internal_prerelease_above_the_minimum_is_accepted", "type": "test_finish"}
running test_engine_confirmation.PermittedReportFormTest.test_the_guaranteed_report_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PermittedReportFormTest.test_the_guaranteed_report_is_accepted", "type": "test_start"}
passed test_engine_confirmation.PermittedReportFormTest.test_the_guaranteed_report_is_accepted (0.431s)
FORGEL_TEST_EVENT {"duration": 0.431015, "status": "passed", "test": "test_engine_confirmation.PermittedReportFormTest.test_the_guaranteed_report_is_accepted", "type": "test_finish"}
running test_engine_confirmation.PermittedReportFormTest.test_trailing_zero_components_change_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PermittedReportFormTest.test_trailing_zero_components_change_nothing", "type": "test_start"}
passed test_engine_confirmation.PermittedReportFormTest.test_trailing_zero_components_change_nothing (0.606s)
FORGEL_TEST_EVENT {"duration": 0.605541, "status": "passed", "test": "test_engine_confirmation.PermittedReportFormTest.test_trailing_zero_components_change_nothing", "type": "test_finish"}
running test_engine_confirmation.PreReleaseOrderingTest.test_a_prerelease_below_the_minimum_is_not_supported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_a_prerelease_below_the_minimum_is_not_supported", "type": "test_start"}
passed test_engine_confirmation.PreReleaseOrderingTest.test_a_prerelease_below_the_minimum_is_not_supported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000196, "status": "passed", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_a_prerelease_below_the_minimum_is_not_supported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_prerelease_numbers_order_numerically", "type": "test_start"}
running test_engine_confirmation.PreReleaseOrderingTest.test_prerelease_numbers_order_numerically
passed test_engine_confirmation.PreReleaseOrderingTest.test_prerelease_numbers_order_numerically (0.000s)
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_prerelease_numbers_order_numerically", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_the_pep_440_spellings_are_the_same_versions", "type": "test_start"}
running test_engine_confirmation.PreReleaseOrderingTest.test_the_pep_440_spellings_are_the_same_versions
passed test_engine_confirmation.PreReleaseOrderingTest.test_the_pep_440_spellings_are_the_same_versions (0.000s)
running test_engine_confirmation.PreReleaseOrderingTest.test_the_stages_order_alpha_beta_rc_final
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_the_pep_440_spellings_are_the_same_versions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_the_stages_order_alpha_beta_rc_final", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "test_engine_confirmation.PreReleaseOrderingTest.test_the_stages_order_alpha_beta_rc_final", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.UnconfirmedEngineTest.test_the_message_names_the_declared_minimum", "type": "test_start"}
passed test_engine_confirmation.PreReleaseOrderingTest.test_the_stages_order_alpha_beta_rc_final (0.000s)
running test_engine_confirmation.UnconfirmedEngineTest.test_the_message_names_the_declared_minimum
passed test_engine_confirmation.UnconfirmedEngineTest.test_the_message_names_the_declared_minimum (0.413s)
FORGEL_TEST_EVENT {"duration": 0.412961, "status": "passed", "test": "test_engine_confirmation.UnconfirmedEngineTest.test_the_message_names_the_declared_minimum", "type": "test_finish"}
running test_engine_confirmation.UnreadableReportTest.test_the_human_answer_names_the_minimum_and_the_upgrade
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.UnreadableReportTest.test_the_human_answer_names_the_minimum_and_the_upgrade", "type": "test_start"}
passed test_engine_confirmation.UnreadableReportTest.test_the_human_answer_names_the_minimum_and_the_upgrade (0.413s)
FORGEL_TEST_EVENT {"duration": 0.413405, "status": "passed", "test": "test_engine_confirmation.UnreadableReportTest.test_the_human_answer_names_the_minimum_and_the_upgrade", "type": "test_finish"}
running test_engine_confirmation.UnreadableReportTest.test_the_json_answer_carries_the_same_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.UnreadableReportTest.test_the_json_answer_carries_the_same_message", "type": "test_start"}
passed test_engine_confirmation.UnreadableReportTest.test_the_json_answer_carries_the_same_message (0.413s)
FORGEL_TEST_EVENT {"duration": 0.413037, "status": "passed", "test": "test_engine_confirmation.UnreadableReportTest.test_the_json_answer_carries_the_same_message", "type": "test_finish"}
running test_engine_confirmation.UnusableVersionTest.test_a_non_numeric_version_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.UnusableVersionTest.test_a_non_numeric_version_is_refused", "type": "test_start"}
passed test_engine_confirmation.UnusableVersionTest.test_a_non_numeric_version_is_refused (0.404s)
FORGEL_TEST_EVENT {"duration": 0.403525, "status": "passed", "test": "test_engine_confirmation.UnusableVersionTest.test_a_non_numeric_version_is_refused", "type": "test_finish"}
running test_engine_confirmation.UnusableVersionTest.test_a_prerelease_below_the_minimum_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.UnusableVersionTest.test_a_prerelease_below_the_minimum_is_refused", "type": "test_start"}
passed test_engine_confirmation.UnusableVersionTest.test_a_prerelease_below_the_minimum_is_refused (0.416s)
FORGEL_TEST_EVENT {"duration": 0.415854, "status": "passed", "test": "test_engine_confirmation.UnusableVersionTest.test_a_prerelease_below_the_minimum_is_refused", "type": "test_finish"}
running test_engine_confirmation.UnusableVersionTest.test_an_answer_without_a_version_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_engine_confirmation.UnusableVersionTest.test_an_answer_without_a_version_is_refused", "type": "test_start"}
passed test_engine_confirmation.UnusableVersionTest.test_an_answer_without_a_version_is_refused (0.413s)
FORGEL_TEST_EVENT {"duration": 0.413138, "status": "passed", "test": "test_engine_confirmation.UnusableVersionTest.test_an_answer_without_a_version_is_refused", "type": "test_finish"}
running test_enter_send.EnterSendTest.test_arrows_and_in_line_editing_work_on_the_message_over_the_task_list
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_enter_send.EnterSendTest.test_arrows_and_in_line_editing_work_on_the_message_over_the_task_list", "type": "test_start"}
passed test_enter_send.EnterSendTest.test_arrows_and_in_line_editing_work_on_the_message_over_the_task_list (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064661, "status": "passed", "test": "test_enter_send.EnterSendTest.test_arrows_and_in_line_editing_work_on_the_message_over_the_task_list", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_enter_send.EnterSendTest.test_enter_accepts_a_slash_suggestion_instead_of_sending_raw_text", "type": "test_start"}
running test_enter_send.EnterSendTest.test_enter_accepts_a_slash_suggestion_instead_of_sending_raw_text
passed test_enter_send.EnterSendTest.test_enter_accepts_a_slash_suggestion_instead_of_sending_raw_text (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063168, "status": "passed", "test": "test_enter_send.EnterSendTest.test_enter_accepts_a_slash_suggestion_instead_of_sending_raw_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_a_task_detail_is_open", "type": "test_start"}
running test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_a_task_detail_is_open
passed test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_a_task_detail_is_open (0.097s)
FORGEL_TEST_EVENT {"duration": 0.097369, "status": "passed", "test": "test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_a_task_detail_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_the_task_list_is_open", "type": "test_start"}
running test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_the_task_list_is_open
passed test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_the_task_list_is_open (0.087s)
FORGEL_TEST_EVENT {"duration": 0.087164, "status": "passed", "test": "test_enter_send.EnterSendTest.test_enter_sends_the_typed_message_while_the_task_list_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_enter_send.EnterSendTest.test_enter_with_an_empty_input_window_still_opens_the_task_detail", "type": "test_start"}
running test_enter_send.EnterSendTest.test_enter_with_an_empty_input_window_still_opens_the_task_detail
passed test_enter_send.EnterSendTest.test_enter_with_an_empty_input_window_still_opens_the_task_detail (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065076, "status": "passed", "test": "test_enter_send.EnterSendTest.test_enter_with_an_empty_input_window_still_opens_the_task_detail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_enter_send.EnterSendTest.test_pasting_lines_only_fills_the_input_and_a_later_enter_sends_it", "type": "test_start"}
running test_enter_send.EnterSendTest.test_pasting_lines_only_fills_the_input_and_a_later_enter_sends_it
passed test_enter_send.EnterSendTest.test_pasting_lines_only_fills_the_input_and_a_later_enter_sends_it (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060967, "status": "passed", "test": "test_enter_send.EnterSendTest.test_pasting_lines_only_fills_the_input_and_a_later_enter_sends_it", "type": "test_finish"}
running test_extras.FallbackParserTest.test_the_fallback_agrees_with_tomllib_on_the_sample
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.FallbackParserTest.test_the_fallback_agrees_with_tomllib_on_the_sample", "type": "test_start"}
passed test_extras.FallbackParserTest.test_the_fallback_agrees_with_tomllib_on_the_sample (0.084s)
running test_extras.FallbackParserTest.test_the_fallback_declares_no_build_requirement
FORGEL_TEST_EVENT {"duration": 0.084493, "status": "passed", "test": "test_extras.FallbackParserTest.test_the_fallback_agrees_with_tomllib_on_the_sample", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.FallbackParserTest.test_the_fallback_declares_no_build_requirement", "type": "test_start"}
passed test_extras.FallbackParserTest.test_the_fallback_declares_no_build_requirement (0.082s)
running test_extras.FallbackParserTest.test_the_fallback_handles_comments_and_quote_styles
FORGEL_TEST_EVENT {"duration": 0.081534, "status": "passed", "test": "test_extras.FallbackParserTest.test_the_fallback_declares_no_build_requirement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.FallbackParserTest.test_the_fallback_handles_comments_and_quote_styles", "type": "test_start"}
passed test_extras.FallbackParserTest.test_the_fallback_handles_comments_and_quote_styles (0.086s)
FORGEL_TEST_EVENT {"duration": 0.086025, "status": "passed", "test": "test_extras.FallbackParserTest.test_the_fallback_handles_comments_and_quote_styles", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.FallbackParserTest.test_the_fallback_handles_the_empty_table", "type": "test_start"}
running test_extras.FallbackParserTest.test_the_fallback_handles_the_empty_table
passed test_extras.FallbackParserTest.test_the_fallback_handles_the_empty_table (0.084s)
running test_extras.FallbackParserTest.test_the_fallback_metadata_is_byte_identical
FORGEL_TEST_EVENT {"duration": 0.083716, "status": "passed", "test": "test_extras.FallbackParserTest.test_the_fallback_handles_the_empty_table", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.FallbackParserTest.test_the_fallback_metadata_is_byte_identical", "type": "test_start"}
passed test_extras.FallbackParserTest.test_the_fallback_metadata_is_byte_identical (0.085s)
running test_extras.FallbackParserTest.test_the_fallback_returns_the_real_table
FORGEL_TEST_EVENT {"duration": 0.084658, "status": "passed", "test": "test_extras.FallbackParserTest.test_the_fallback_metadata_is_byte_identical", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.FallbackParserTest.test_the_fallback_returns_the_real_table", "type": "test_start"}
passed test_extras.FallbackParserTest.test_the_fallback_returns_the_real_table (0.118s)
FORGEL_TEST_EVENT {"duration": 0.118211, "status": "passed", "test": "test_extras.FallbackParserTest.test_the_fallback_returns_the_real_table", "type": "test_finish"}
running test_extras.OfflineExtraInstallTest.test_offline_install_exits_zero
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.OfflineExtraInstallTest.test_offline_install_exits_zero", "type": "test_start"}
passed test_extras.OfflineExtraInstallTest.test_offline_install_exits_zero (0.000s)
running test_extras.OfflineExtraInstallTest.test_offline_install_metadata_declares_the_extra
FORGEL_TEST_EVENT {"duration": 0.0002, "status": "passed", "test": "test_extras.OfflineExtraInstallTest.test_offline_install_exits_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.OfflineExtraInstallTest.test_offline_install_metadata_declares_the_extra", "type": "test_start"}
passed test_extras.OfflineExtraInstallTest.test_offline_install_metadata_declares_the_extra (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00131, "status": "passed", "test": "test_extras.OfflineExtraInstallTest.test_offline_install_metadata_declares_the_extra", "type": "test_finish"}
running test_extras.PyprojectExtrasTest.test_pyproject_declares_exactly_one_extra_named_test
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.PyprojectExtrasTest.test_pyproject_declares_exactly_one_extra_named_test", "type": "test_start"}
passed test_extras.PyprojectExtrasTest.test_pyproject_declares_exactly_one_extra_named_test (0.000s)
running test_extras.PyprojectExtrasTest.test_the_backend_does_not_restate_the_requirement
FORGEL_TEST_EVENT {"duration": 0.000475, "status": "passed", "test": "test_extras.PyprojectExtrasTest.test_pyproject_declares_exactly_one_extra_named_test", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.PyprojectExtrasTest.test_the_backend_does_not_restate_the_requirement", "type": "test_start"}
passed test_extras.PyprojectExtrasTest.test_the_backend_does_not_restate_the_requirement (0.000s)
running test_extras.PyprojectExtrasTest.test_the_extra_declares_one_requirement
FORGEL_TEST_EVENT {"duration": 0.000425, "status": "passed", "test": "test_extras.PyprojectExtrasTest.test_the_backend_does_not_restate_the_requirement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.PyprojectExtrasTest.test_the_extra_declares_one_requirement", "type": "test_start"}
passed test_extras.PyprojectExtrasTest.test_the_extra_declares_one_requirement (0.000s)
running test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library
FORGEL_TEST_EVENT {"duration": 0.000475, "status": "passed", "test": "test_extras.PyprojectExtrasTest.test_the_extra_declares_one_requirement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library", "type": "test_start"}
passed test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library (0.002s)
running test_extras.PyprojectExtrasTest.test_the_requirement_is_pytest_with_a_lower_bound_only
FORGEL_TEST_EVENT {"duration": 0.001743, "status": "passed", "test": "test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.PyprojectExtrasTest.test_the_requirement_is_pytest_with_a_lower_bound_only", "type": "test_start"}
passed test_extras.PyprojectExtrasTest.test_the_requirement_is_pytest_with_a_lower_bound_only (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000442, "status": "passed", "test": "test_extras.PyprojectExtrasTest.test_the_requirement_is_pytest_with_a_lower_bound_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.SdistExtrasTest.test_sdist_pkg_info_matches_the_wheel_metadata", "type": "test_start"}
running test_extras.SdistExtrasTest.test_sdist_pkg_info_matches_the_wheel_metadata
passed test_extras.SdistExtrasTest.test_sdist_pkg_info_matches_the_wheel_metadata (0.176s)
FORGEL_TEST_EVENT {"duration": 0.176451, "status": "passed", "test": "test_extras.SdistExtrasTest.test_sdist_pkg_info_matches_the_wheel_metadata", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_metadata", "type": "test_start"}
running test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_metadata
passed test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_metadata (0.107s)
running test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_sdist
FORGEL_TEST_EVENT {"duration": 0.107136, "status": "passed", "test": "test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_metadata", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_sdist", "type": "test_start"}
passed test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_sdist (0.154s)
FORGEL_TEST_EVENT {"duration": 0.153988, "status": "passed", "test": "test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_sdist", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_no_drift_between_pyproject_and_wheel_metadata", "type": "test_start"}
running test_extras.WheelExtrasTest.test_no_drift_between_pyproject_and_wheel_metadata
passed test_extras.WheelExtrasTest.test_no_drift_between_pyproject_and_wheel_metadata (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103751, "status": "passed", "test": "test_extras.WheelExtrasTest.test_no_drift_between_pyproject_and_wheel_metadata", "type": "test_finish"}
running test_extras.WheelExtrasTest.test_prepared_metadata_matches_the_wheel
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_prepared_metadata_matches_the_wheel", "type": "test_start"}
passed test_extras.WheelExtrasTest.test_prepared_metadata_matches_the_wheel (0.107s)
FORGEL_TEST_EVENT {"duration": 0.107424, "status": "passed", "test": "test_extras.WheelExtrasTest.test_prepared_metadata_matches_the_wheel", "type": "test_finish"}
running test_extras.WheelExtrasTest.test_the_build_needs_no_requirements
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_the_build_needs_no_requirements", "type": "test_start"}
passed test_extras.WheelExtrasTest.test_the_build_needs_no_requirements (0.084s)
FORGEL_TEST_EVENT {"duration": 0.083928, "status": "passed", "test": "test_extras.WheelExtrasTest.test_the_build_needs_no_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency", "type": "test_start"}
running test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency
passed test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency (0.107s)
running test_extras.WheelExtrasTest.test_wheel_metadata_provides_the_test_extra
FORGEL_TEST_EVENT {"duration": 0.106706, "status": "passed", "test": "test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_wheel_metadata_provides_the_test_extra", "type": "test_start"}
passed test_extras.WheelExtrasTest.test_wheel_metadata_provides_the_test_extra (0.103s)
running test_extras.WheelExtrasTest.test_wheel_metadata_requires_pytest_behind_the_marker
FORGEL_TEST_EVENT {"duration": 0.103096, "status": "passed", "test": "test_extras.WheelExtrasTest.test_wheel_metadata_provides_the_test_extra", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_wheel_metadata_requires_pytest_behind_the_marker", "type": "test_start"}
passed test_extras.WheelExtrasTest.test_wheel_metadata_requires_pytest_behind_the_marker (0.119s)
running test_extras.WheelExtrasTest.test_wheel_requirement_equals_the_pyproject_requirement
FORGEL_TEST_EVENT {"duration": 0.119316, "status": "passed", "test": "test_extras.WheelExtrasTest.test_wheel_metadata_requires_pytest_behind_the_marker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_extras.WheelExtrasTest.test_wheel_requirement_equals_the_pyproject_requirement", "type": "test_start"}
passed test_extras.WheelExtrasTest.test_wheel_requirement_equals_the_pyproject_requirement (0.132s)
FORGEL_TEST_EVENT {"duration": 0.132276, "status": "passed", "test": "test_extras.WheelExtrasTest.test_wheel_requirement_equals_the_pyproject_requirement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.QuestionStateWaitTest.test_an_empty_or_missing_state_is_not_taken_as_the_expected_state", "type": "test_start"}
running test_harness_isolation.QuestionStateWaitTest.test_an_empty_or_missing_state_is_not_taken_as_the_expected_state
passed test_harness_isolation.QuestionStateWaitTest.test_an_empty_or_missing_state_is_not_taken_as_the_expected_state (0.635s)
FORGEL_TEST_EVENT {"duration": 0.635212, "status": "passed", "test": "test_harness_isolation.QuestionStateWaitTest.test_an_empty_or_missing_state_is_not_taken_as_the_expected_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_empty_at_first_read", "type": "test_start"}
running test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_empty_at_first_read
passed test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_empty_at_first_read (0.235s)
FORGEL_TEST_EVENT {"duration": 0.235096, "status": "passed", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_empty_at_first_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_not_yet_written", "type": "test_start"}
running test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_not_yet_written
passed test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_not_yet_written (0.232s)
FORGEL_TEST_EVENT {"duration": 0.232417, "status": "passed", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_is_observed_when_the_file_is_not_yet_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_that_arrives_after_a_delay_is_observed", "type": "test_start"}
running test_harness_isolation.QuestionStateWaitTest.test_the_state_that_arrives_after_a_delay_is_observed
passed test_harness_isolation.QuestionStateWaitTest.test_the_state_that_arrives_after_a_delay_is_observed (0.214s)
running test_harness_isolation.QuestionStateWaitTest.test_the_state_that_is_already_there_is_taken_without_a_wait
FORGEL_TEST_EVENT {"duration": 0.214236, "status": "passed", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_that_arrives_after_a_delay_is_observed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_that_is_already_there_is_taken_without_a_wait", "type": "test_start"}
passed test_harness_isolation.QuestionStateWaitTest.test_the_state_that_is_already_there_is_taken_without_a_wait (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001504, "status": "passed", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_that_is_already_there_is_taken_without_a_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_that_never_appears_fails_at_the_limit_with_both_states", "type": "test_start"}
running test_harness_isolation.QuestionStateWaitTest.test_the_state_that_never_appears_fails_at_the_limit_with_both_states
passed test_harness_isolation.QuestionStateWaitTest.test_the_state_that_never_appears_fails_at_the_limit_with_both_states (0.320s)
FORGEL_TEST_EVENT {"duration": 0.319647, "status": "passed", "test": "test_harness_isolation.QuestionStateWaitTest.test_the_state_that_never_appears_fails_at_the_limit_with_both_states", "type": "test_finish"}
running test_harness_isolation.SlashSuiteIsolationTest.test_a_check_that_fails_partway_ends_what_it_started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.SlashSuiteIsolationTest.test_a_check_that_fails_partway_ends_what_it_started", "type": "test_start"}
passed test_harness_isolation.SlashSuiteIsolationTest.test_a_check_that_fails_partway_ends_what_it_started (3.780s)
running test_harness_isolation.SlashSuiteIsolationTest.test_the_checks_reach_the_same_outcomes_in_another_order_and_again
FORGEL_TEST_EVENT {"duration": 3.78011, "status": "passed", "test": "test_harness_isolation.SlashSuiteIsolationTest.test_a_check_that_fails_partway_ends_what_it_started", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_harness_isolation.SlashSuiteIsolationTest.test_the_checks_reach_the_same_outcomes_in_another_order_and_again", "type": "test_start"}
passed test_harness_isolation.SlashSuiteIsolationTest.test_the_checks_reach_the_same_outcomes_in_another_order_and_again (2.349s)
FORGEL_TEST_EVENT {"duration": 2.349207, "status": "passed", "test": "test_harness_isolation.SlashSuiteIsolationTest.test_the_checks_reach_the_same_outcomes_in_another_order_and_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.ConfirmedEngineTest.test_a_missing_engine_names_no_version", "type": "test_start"}
running test_identity_block.ConfirmedEngineTest.test_a_missing_engine_names_no_version
passed test_identity_block.ConfirmedEngineTest.test_a_missing_engine_names_no_version (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004766, "status": "passed", "test": "test_identity_block.ConfirmedEngineTest.test_a_missing_engine_names_no_version", "type": "test_finish"}
running test_identity_block.ConfirmedEngineTest.test_a_supported_engine_names_the_version_it_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.ConfirmedEngineTest.test_a_supported_engine_names_the_version_it_reported", "type": "test_start"}
passed test_identity_block.ConfirmedEngineTest.test_a_supported_engine_names_the_version_it_reported (0.269s)
FORGEL_TEST_EVENT {"duration": 0.269031, "status": "passed", "test": "test_identity_block.ConfirmedEngineTest.test_a_supported_engine_names_the_version_it_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.ConfirmedEngineTest.test_an_engine_that_reports_no_version_names_none", "type": "test_start"}
running test_identity_block.ConfirmedEngineTest.test_an_engine_that_reports_no_version_names_none
passed test_identity_block.ConfirmedEngineTest.test_an_engine_that_reports_no_version_names_none (0.271s)
FORGEL_TEST_EVENT {"duration": 0.271123, "status": "passed", "test": "test_identity_block.ConfirmedEngineTest.test_an_engine_that_reports_no_version_names_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.ConfirmedEngineTest.test_an_outdated_engine_still_names_the_version_it_reported", "type": "test_start"}
running test_identity_block.ConfirmedEngineTest.test_an_outdated_engine_still_names_the_version_it_reported
passed test_identity_block.ConfirmedEngineTest.test_an_outdated_engine_still_names_the_version_it_reported (0.280s)
FORGEL_TEST_EVENT {"duration": 0.279621, "status": "passed", "test": "test_identity_block.ConfirmedEngineTest.test_an_outdated_engine_still_names_the_version_it_reported", "type": "test_finish"}
running test_identity_block.IdentityTextTest.test_an_unreported_engine_version_is_stated_plainly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.IdentityTextTest.test_an_unreported_engine_version_is_stated_plainly", "type": "test_start"}
passed test_identity_block.IdentityTextTest.test_an_unreported_engine_version_is_stated_plainly (0.000s)
running test_identity_block.IdentityTextTest.test_the_block_fits_every_display_it_is_drawn_on
FORGEL_TEST_EVENT {"duration": 0.000219, "status": "passed", "test": "test_identity_block.IdentityTextTest.test_an_unreported_engine_version_is_stated_plainly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.IdentityTextTest.test_the_block_fits_every_display_it_is_drawn_on", "type": "test_start"}
passed test_identity_block.IdentityTextTest.test_the_block_fits_every_display_it_is_drawn_on (0.000s)
running test_identity_block.IdentityTextTest.test_the_block_is_an_ascii_logo_with_both_versions
FORGEL_TEST_EVENT {"duration": 0.000336, "status": "passed", "test": "test_identity_block.IdentityTextTest.test_the_block_fits_every_display_it_is_drawn_on", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.IdentityTextTest.test_the_block_is_an_ascii_logo_with_both_versions", "type": "test_start"}
passed test_identity_block.IdentityTextTest.test_the_block_is_an_ascii_logo_with_both_versions (0.000s)
running test_identity_block.IdentityTextTest.test_the_engine_version_is_the_one_reported_and_nothing_else
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "test_identity_block.IdentityTextTest.test_the_block_is_an_ascii_logo_with_both_versions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.IdentityTextTest.test_the_engine_version_is_the_one_reported_and_nothing_else", "type": "test_start"}
passed test_identity_block.IdentityTextTest.test_the_engine_version_is_the_one_reported_and_nothing_else (0.000s)
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "test_identity_block.IdentityTextTest.test_the_engine_version_is_the_one_reported_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.PainterOnceTest.test_a_window_resize_does_not_write_the_block_again", "type": "test_start"}
running test_identity_block.PainterOnceTest.test_a_window_resize_does_not_write_the_block_again
passed test_identity_block.PainterOnceTest.test_a_window_resize_does_not_write_the_block_again (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000586, "status": "passed", "test": "test_identity_block.PainterOnceTest.test_a_window_resize_does_not_write_the_block_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.PainterOnceTest.test_typing_and_journal_growth_never_write_the_block_twice", "type": "test_start"}
running test_identity_block.PainterOnceTest.test_typing_and_journal_growth_never_write_the_block_twice
passed test_identity_block.PainterOnceTest.test_typing_and_journal_growth_never_write_the_block_twice (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001081, "status": "passed", "test": "test_identity_block.PainterOnceTest.test_typing_and_journal_growth_never_write_the_block_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.SessionIdentityTest.test_a_captured_stream_keeps_its_plain_output", "type": "test_start"}
running test_identity_block.SessionIdentityTest.test_a_captured_stream_keeps_its_plain_output
passed test_identity_block.SessionIdentityTest.test_a_captured_stream_keeps_its_plain_output (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000869, "status": "passed", "test": "test_identity_block.SessionIdentityTest.test_a_captured_stream_keeps_its_plain_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.SessionIdentityTest.test_an_engine_without_a_version_states_it_unavailable", "type": "test_start"}
running test_identity_block.SessionIdentityTest.test_an_engine_without_a_version_states_it_unavailable
passed test_identity_block.SessionIdentityTest.test_an_engine_without_a_version_states_it_unavailable (0.001s)
running test_identity_block.SessionIdentityTest.test_markdown_and_a_diff_are_still_drawn_with_the_block_present
FORGEL_TEST_EVENT {"duration": 0.001153, "status": "passed", "test": "test_identity_block.SessionIdentityTest.test_an_engine_without_a_version_states_it_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.SessionIdentityTest.test_markdown_and_a_diff_are_still_drawn_with_the_block_present", "type": "test_start"}
passed test_identity_block.SessionIdentityTest.test_markdown_and_a_diff_are_still_drawn_with_the_block_present (0.002s)
running test_identity_block.SessionIdentityTest.test_resizing_the_window_and_refreshing_another_region_write_it_once
FORGEL_TEST_EVENT {"duration": 0.001575, "status": "passed", "test": "test_identity_block.SessionIdentityTest.test_markdown_and_a_diff_are_still_drawn_with_the_block_present", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.SessionIdentityTest.test_resizing_the_window_and_refreshing_another_region_write_it_once", "type": "test_start"}
passed test_identity_block.SessionIdentityTest.test_resizing_the_window_and_refreshing_another_region_write_it_once (0.001s)
running test_identity_block.SessionIdentityTest.test_the_first_screen_shows_the_logo_and_both_versions_above_the_input
FORGEL_TEST_EVENT {"duration": 0.001093, "status": "passed", "test": "test_identity_block.SessionIdentityTest.test_resizing_the_window_and_refreshing_another_region_write_it_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.SessionIdentityTest.test_the_first_screen_shows_the_logo_and_both_versions_above_the_input", "type": "test_start"}
passed test_identity_block.SessionIdentityTest.test_the_first_screen_shows_the_logo_and_both_versions_above_the_input (0.001s)
running test_identity_block.SessionIdentityTest.test_typing_scrolling_and_redrawing_write_the_block_once
FORGEL_TEST_EVENT {"duration": 0.000824, "status": "passed", "test": "test_identity_block.SessionIdentityTest.test_the_first_screen_shows_the_logo_and_both_versions_above_the_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_identity_block.SessionIdentityTest.test_typing_scrolling_and_redrawing_write_the_block_once", "type": "test_start"}
passed test_identity_block.SessionIdentityTest.test_typing_scrolling_and_redrawing_write_the_block_once (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001539, "status": "passed", "test": "test_identity_block.SessionIdentityTest.test_typing_scrolling_and_redrawing_write_the_block_once", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_change_made_elsewhere_appears_with_the_next_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_change_made_elsewhere_appears_with_the_next_request", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_change_made_elsewhere_appears_with_the_next_request (1.408s)
FORGEL_TEST_EVENT {"duration": 1.407746, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_change_made_elsewhere_appears_with_the_next_request", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_change_of_one_projects_work_keeps_the_other_projects_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_change_of_one_projects_work_keeps_the_other_projects_message", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_change_of_one_projects_work_keeps_the_other_projects_message (1.403s)
FORGEL_TEST_EVENT {"duration": 1.402664, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_change_of_one_projects_work_keeps_the_other_projects_message", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_failure_is_stated_when_the_owner_asks_and_the_session_goes_on
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_failure_is_stated_when_the_owner_asks_and_the_session_goes_on", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_failure_is_stated_when_the_owner_asks_and_the_session_goes_on (1.132s)
FORGEL_TEST_EVENT {"duration": 1.13215, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_failure_is_stated_when_the_owner_asks_and_the_session_goes_on", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_half_written_sentence_is_kept_and_sent_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_half_written_sentence_is_kept_and_sent_whole", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_half_written_sentence_is_kept_and_sent_whole (1.465s)
FORGEL_TEST_EVENT {"duration": 1.465394, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_half_written_sentence_is_kept_and_sent_whole", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_listing_states_its_projects_only_when_it_states_their_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_listing_states_its_projects_only_when_it_states_their_work", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_listing_states_its_projects_only_when_it_states_their_work (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053425, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_listing_states_its_projects_only_when_it_states_their_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_listing_summary_keeps_every_projects_own_work_and_changes", "type": "test_start"}
running test_idle_session.IdleSessionTest.test_a_listing_summary_keeps_every_projects_own_work_and_changes
passed test_idle_session.IdleSessionTest.test_a_listing_summary_keeps_every_projects_own_work_and_changes (1.459s)
FORGEL_TEST_EVENT {"duration": 1.458973, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_listing_summary_keeps_every_projects_own_work_and_changes", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_listing_that_only_names_its_projects_shows_their_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_listing_that_only_names_its_projects_shows_their_work", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_listing_that_only_names_its_projects_shows_their_work (1.464s)
FORGEL_TEST_EVENT {"duration": 1.46356, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_listing_that_only_names_its_projects_shows_their_work", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_listing_that_states_every_project_is_shown_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_listing_that_states_every_project_is_shown_once", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_listing_that_states_every_project_is_shown_once (0.331s)
FORGEL_TEST_EVENT {"duration": 0.330916, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_listing_that_states_every_project_is_shown_once", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_project_that_states_its_work_in_its_own_words_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_project_that_states_its_work_in_its_own_words_is_shown", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_project_that_states_its_work_in_its_own_words_is_shown (0.390s)
FORGEL_TEST_EVENT {"duration": 0.389902, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_project_that_states_its_work_in_its_own_words_is_shown", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_projects_identity_stays_whole_on_a_narrow_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_projects_identity_stays_whole_on_a_narrow_screen", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_projects_identity_stays_whole_on_a_narrow_screen (0.334s)
FORGEL_TEST_EVENT {"duration": 0.333569, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_projects_identity_stays_whole_on_a_narrow_screen", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_question_keeps_its_place_when_the_state_cannot_be_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_question_keeps_its_place_when_the_state_cannot_be_read", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_question_keeps_its_place_when_the_state_cannot_be_read (3.412s)
FORGEL_TEST_EVENT {"duration": 3.412475, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_question_keeps_its_place_when_the_state_cannot_be_read", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_question_naming_its_project_is_answered_on_that_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_question_naming_its_project_is_answered_on_that_project", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_question_naming_its_project_is_answered_on_that_project (0.441s)
FORGEL_TEST_EVENT {"duration": 0.440651, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_question_naming_its_project_is_answered_on_that_project", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_question_that_arrives_while_the_owner_waits_is_shown_and_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_question_that_arrives_while_the_owner_waits_is_shown_and_answered", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_question_that_arrives_while_the_owner_waits_is_shown_and_answered (1.465s)
FORGEL_TEST_EVENT {"duration": 1.464694, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_question_that_arrives_while_the_owner_waits_is_shown_and_answered", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_question_the_session_reports_is_answered_on_its_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_question_the_session_reports_is_answered_on_its_project", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_question_the_session_reports_is_answered_on_its_project (0.452s)
FORGEL_TEST_EVENT {"duration": 0.451925, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_question_the_session_reports_is_answered_on_its_project", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_a_report_that_states_a_projects_work_is_shown_as_it_gave_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_a_report_that_states_a_projects_work_is_shown_as_it_gave_it", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_a_report_that_states_a_projects_work_is_shown_as_it_gave_it (0.401s)
FORGEL_TEST_EVENT {"duration": 0.400901, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_a_report_that_states_a_projects_work_is_shown_as_it_gave_it", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_an_answer_never_runs_beside_a_read_of_the_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_an_answer_never_runs_beside_a_read_of_the_state", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_an_answer_never_runs_beside_a_read_of_the_state (10.556s)
FORGEL_TEST_EVENT {"duration": 10.556058, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_an_answer_never_runs_beside_a_read_of_the_state", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_an_idle_session_reads_only_what_the_owner_waits_for
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_an_idle_session_reads_only_what_the_owner_waits_for", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_an_idle_session_reads_only_what_the_owner_waits_for (3.388s)
FORGEL_TEST_EVENT {"duration": 3.388237, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_an_idle_session_reads_only_what_the_owner_waits_for", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_each_projects_stage_transition_reaches_a_no_project_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_each_projects_stage_transition_reaches_a_no_project_session", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_each_projects_stage_transition_reaches_a_no_project_session (1.402s)
FORGEL_TEST_EVENT {"duration": 1.401901, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_each_projects_stage_transition_reaches_a_no_project_session", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_every_project_the_daemon_holds_is_shown_with_its_own_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_every_project_the_daemon_holds_is_shown_with_its_own_work", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_every_project_the_daemon_holds_is_shown_with_its_own_work (0.390s)
FORGEL_TEST_EVENT {"duration": 0.389869, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_every_project_the_daemon_holds_is_shown_with_its_own_work", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_input_that_ends_at_once_still_prompts_and_ends_cleanly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_input_that_ends_at_once_still_prompts_and_ends_cleanly", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_input_that_ends_at_once_still_prompts_and_ends_cleanly (0.336s)
FORGEL_TEST_EVENT {"duration": 0.336487, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_input_that_ends_at_once_still_prompts_and_ends_cleanly", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_projects_the_daemon_holds_are_shown_from_their_own_keys
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_projects_the_daemon_holds_are_shown_from_their_own_keys", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_projects_the_daemon_holds_are_shown_from_their_own_keys (0.340s)
FORGEL_TEST_EVENT {"duration": 0.339537, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_projects_the_daemon_holds_are_shown_from_their_own_keys", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_the_state_is_shown_when_the_session_opens
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_the_state_is_shown_when_the_session_opens", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_the_state_is_shown_when_the_session_opens (0.362s)
FORGEL_TEST_EVENT {"duration": 0.361634, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_the_state_is_shown_when_the_session_opens", "type": "test_finish"}
running test_idle_session.IdleSessionTest.test_work_that_moved_past_the_reports_text_still_appears
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.IdleSessionTest.test_work_that_moved_past_the_reports_text_still_appears", "type": "test_start"}
passed test_idle_session.IdleSessionTest.test_work_that_moved_past_the_reports_text_still_appears (1.416s)
FORGEL_TEST_EVENT {"duration": 1.416077, "status": "passed", "test": "test_idle_session.IdleSessionTest.test_work_that_moved_past_the_reports_text_still_appears", "type": "test_finish"}
running test_idle_session.LeavingSessionTest.test_a_request_that_ended_unexpectedly_holds_no_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.LeavingSessionTest.test_a_request_that_ended_unexpectedly_holds_no_session", "type": "test_start"}
passed test_idle_session.LeavingSessionTest.test_a_request_that_ended_unexpectedly_holds_no_session (0.359s)
FORGEL_TEST_EVENT {"duration": 0.358559, "status": "passed", "test": "test_idle_session.LeavingSessionTest.test_a_request_that_ended_unexpectedly_holds_no_session", "type": "test_finish"}
running test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_after_a_command_the_engine_refuses
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_after_a_command_the_engine_refuses", "type": "test_start"}
passed test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_after_a_command_the_engine_refuses (0.454s)
FORGEL_TEST_EVENT {"duration": 0.454425, "status": "passed", "test": "test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_after_a_command_the_engine_refuses", "type": "test_finish"}
running test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_while_an_answer_is_arriving
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_while_an_answer_is_arriving", "type": "test_start"}
passed test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_while_an_answer_is_arriving (2.449s)
FORGEL_TEST_EVENT {"duration": 2.448599, "status": "passed", "test": "test_idle_session.LeavingSessionTest.test_leaving_ends_the_session_while_an_answer_is_arriving", "type": "test_finish"}
running test_idle_session.LeavingSessionTest.test_leaving_the_session_ends_it_though_a_command_still_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_idle_session.LeavingSessionTest.test_leaving_the_session_ends_it_though_a_command_still_runs", "type": "test_start"}
passed test_idle_session.LeavingSessionTest.test_leaving_the_session_ends_it_though_a_command_still_runs (2.449s)
FORGEL_TEST_EVENT {"duration": 2.449421, "status": "passed", "test": "test_idle_session.LeavingSessionTest.test_leaving_the_session_ends_it_though_a_command_still_runs", "type": "test_finish"}
running test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean", "type": "test_start"}
passed test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean (1.682s)
FORGEL_TEST_EVENT {"duration": 1.682399, "status": "passed", "test": "test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown", "type": "test_start"}
running test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown
passed test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown (4.096s)
FORGEL_TEST_EVENT {"duration": 4.096073, "status": "passed", "test": "test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row", "type": "test_start"}
running test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row
passed test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row (0.003s)
running test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action
FORGEL_TEST_EVENT {"duration": 0.002596, "status": "passed", "test": "test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action", "type": "test_start"}
passed test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action (0.478s)
FORGEL_TEST_EVENT {"duration": 0.477982, "status": "passed", "test": "test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action", "type": "test_finish"}
running test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place", "type": "test_start"}
passed test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place (1.586s)
FORGEL_TEST_EVENT {"duration": 1.585909, "status": "passed", "test": "test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator", "type": "test_start"}
running test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator
passed test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator (0.096s)
FORGEL_TEST_EVENT {"duration": 0.095674, "status": "passed", "test": "test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator", "type": "test_start"}
running test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator
passed test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator (0.678s)
FORGEL_TEST_EVENT {"duration": 0.677906, "status": "passed", "test": "test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator", "type": "test_finish"}
running test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves", "type": "test_start"}
passed test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves (1.076s)
FORGEL_TEST_EVENT {"duration": 1.075626, "status": "passed", "test": "test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves", "type": "test_finish"}
running test_input.DrawnRowsTest.test_a_message_drawn_as_one_row_still_recalls_the_history
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_a_message_drawn_as_one_row_still_recalls_the_history", "type": "test_start"}
passed test_input.DrawnRowsTest.test_a_message_drawn_as_one_row_still_recalls_the_history (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000134, "status": "passed", "test": "test_input.DrawnRowsTest.test_a_message_drawn_as_one_row_still_recalls_the_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_a_redrawn_window_is_followed_at_once", "type": "test_start"}
running test_input.DrawnRowsTest.test_a_redrawn_window_is_followed_at_once
passed test_input.DrawnRowsTest.test_a_redrawn_window_is_followed_at_once (0.000s)
running test_input.DrawnRowsTest.test_a_wide_character_is_never_split_by_the_caret
FORGEL_TEST_EVENT {"duration": 0.000296, "status": "passed", "test": "test_input.DrawnRowsTest.test_a_redrawn_window_is_followed_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_a_wide_character_is_never_split_by_the_caret", "type": "test_start"}
passed test_input.DrawnRowsTest.test_a_wide_character_is_never_split_by_the_caret (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000156, "status": "passed", "test": "test_input.DrawnRowsTest.test_a_wide_character_is_never_split_by_the_caret", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_down_on_the_last_row_reaches_the_end_and_typing_appends_there", "type": "test_start"}
running test_input.DrawnRowsTest.test_down_on_the_last_row_reaches_the_end_and_typing_appends_there
passed test_input.DrawnRowsTest.test_down_on_the_last_row_reaches_the_end_and_typing_appends_there (0.000s)
running test_input.DrawnRowsTest.test_down_walks_every_drawn_row_and_reaches_the_end
FORGEL_TEST_EVENT {"duration": 9.9e-05, "status": "passed", "test": "test_input.DrawnRowsTest.test_down_on_the_last_row_reaches_the_end_and_typing_appends_there", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_down_walks_every_drawn_row_and_reaches_the_end", "type": "test_start"}
passed test_input.DrawnRowsTest.test_down_walks_every_drawn_row_and_reaches_the_end (0.000s)
running test_input.DrawnRowsTest.test_moving_inside_a_wrapped_message_never_recalls_a_message
FORGEL_TEST_EVENT {"duration": 0.000226, "status": "passed", "test": "test_input.DrawnRowsTest.test_down_walks_every_drawn_row_and_reaches_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_moving_inside_a_wrapped_message_never_recalls_a_message", "type": "test_start"}
passed test_input.DrawnRowsTest.test_moving_inside_a_wrapped_message_never_recalls_a_message (0.000s)
running test_input.DrawnRowsTest.test_the_horizontal_place_is_kept_and_clamped_to_a_shorter_row
FORGEL_TEST_EVENT {"duration": 0.000379, "status": "passed", "test": "test_input.DrawnRowsTest.test_moving_inside_a_wrapped_message_never_recalls_a_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_the_horizontal_place_is_kept_and_clamped_to_a_shorter_row", "type": "test_start"}
passed test_input.DrawnRowsTest.test_the_horizontal_place_is_kept_and_clamped_to_a_shorter_row (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000139, "status": "passed", "test": "test_input.DrawnRowsTest.test_the_horizontal_place_is_kept_and_clamped_to_a_shorter_row", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.DrawnRowsTest.test_the_text_past_the_wrap_can_be_reached_and_edited", "type": "test_start"}
running test_input.DrawnRowsTest.test_the_text_past_the_wrap_can_be_reached_and_edited
passed test_input.DrawnRowsTest.test_the_text_past_the_wrap_can_be_reached_and_edited (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "test_input.DrawnRowsTest.test_the_text_past_the_wrap_can_be_reached_and_edited", "type": "test_finish"}
running test_input.EditorTest.test_a_paste_of_several_thousand_characters_survives_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.EditorTest.test_a_paste_of_several_thousand_characters_survives_whole", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000107, "status": "passed", "test": "test_input.EditorTest.test_a_paste_of_several_thousand_characters_survives_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.EditorTest.test_history_is_recalled_and_the_draft_returns", "type": "test_start"}
passed test_input.EditorTest.test_a_paste_of_several_thousand_characters_survives_whole (0.000s)
running test_input.EditorTest.test_history_is_recalled_and_the_draft_returns
passed test_input.EditorTest.test_history_is_recalled_and_the_draft_returns (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000173, "status": "passed", "test": "test_input.EditorTest.test_history_is_recalled_and_the_draft_returns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.EditorTest.test_multiline_entry_keeps_its_line_breaks", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "test_input.EditorTest.test_multiline_entry_keeps_its_line_breaks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.EditorTest.test_typing_and_arrows_edit_in_the_middle_of_a_line", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "test_input.EditorTest.test_typing_and_arrows_edit_in_the_middle_of_a_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.EditorTest.test_wide_characters_are_edited_at_the_caret", "type": "test_start"}
running test_input.EditorTest.test_multiline_entry_keeps_its_line_breaks
passed test_input.EditorTest.test_multiline_entry_keeps_its_line_breaks (0.000s)
running test_input.EditorTest.test_typing_and_arrows_edit_in_the_middle_of_a_line
passed test_input.EditorTest.test_typing_and_arrows_edit_in_the_middle_of_a_line (0.000s)
running test_input.EditorTest.test_wide_characters_are_edited_at_the_caret
passed test_input.EditorTest.test_wide_characters_are_edited_at_the_caret (0.000s)
running test_input.EditorTest.test_word_movement_and_editing_keep_the_rest
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "test_input.EditorTest.test_wide_characters_are_edited_at_the_caret", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.EditorTest.test_word_movement_and_editing_keep_the_rest", "type": "test_start"}
passed test_input.EditorTest.test_word_movement_and_editing_keep_the_rest (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "test_input.EditorTest.test_word_movement_and_editing_keep_the_rest", "type": "test_finish"}
running test_input.KeyTest.test_a_pasted_block_arrives_as_one_unchanged_key
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.KeyTest.test_a_pasted_block_arrives_as_one_unchanged_key", "type": "test_start"}
passed test_input.KeyTest.test_a_pasted_block_arrives_as_one_unchanged_key (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "test_input.KeyTest.test_a_pasted_block_arrives_as_one_unchanged_key", "type": "test_finish"}
running test_input.KeyTest.test_a_sequence_split_across_reads_is_decoded_once
passed test_input.KeyTest.test_a_sequence_split_across_reads_is_decoded_once (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.KeyTest.test_a_sequence_split_across_reads_is_decoded_once", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "test_input.KeyTest.test_a_sequence_split_across_reads_is_decoded_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.KeyTest.test_arrow_keys_carry_their_direction", "type": "test_start"}
running test_input.KeyTest.test_arrow_keys_carry_their_direction
passed test_input.KeyTest.test_arrow_keys_carry_their_direction (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000114, "status": "passed", "test": "test_input.KeyTest.test_arrow_keys_carry_their_direction", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.KeyTest.test_control_keys_stay_apart_from_text", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "test_input.KeyTest.test_control_keys_stay_apart_from_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.KeyTest.test_wide_characters_are_text_of_their_own", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "test_input.KeyTest.test_wide_characters_are_text_of_their_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.ScreenInputTest.test_a_multiline_message_keeps_its_caret_in_sight", "type": "test_start"}
running test_input.KeyTest.test_control_keys_stay_apart_from_text
passed test_input.KeyTest.test_control_keys_stay_apart_from_text (0.000s)
running test_input.KeyTest.test_wide_characters_are_text_of_their_own
passed test_input.KeyTest.test_wide_characters_are_text_of_their_own (0.000s)
running test_input.ScreenInputTest.test_a_multiline_message_keeps_its_caret_in_sight
passed test_input.ScreenInputTest.test_a_multiline_message_keeps_its_caret_in_sight (0.000s)
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "test_input.ScreenInputTest.test_a_multiline_message_keeps_its_caret_in_sight", "type": "test_finish"}
running test_input.ScreenInputTest.test_a_small_display_keeps_the_frame_and_the_caret_inside
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.ScreenInputTest.test_a_small_display_keeps_the_frame_and_the_caret_inside", "type": "test_start"}
passed test_input.ScreenInputTest.test_a_small_display_keeps_the_frame_and_the_caret_inside (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000231, "status": "passed", "test": "test_input.ScreenInputTest.test_a_small_display_keeps_the_frame_and_the_caret_inside", "type": "test_finish"}
running test_input.ScreenInputTest.test_a_wide_line_wraps_on_cell_boundaries
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.ScreenInputTest.test_a_wide_line_wraps_on_cell_boundaries", "type": "test_start"}
passed test_input.ScreenInputTest.test_a_wide_line_wraps_on_cell_boundaries (0.000s)
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "test_input.ScreenInputTest.test_a_wide_line_wraps_on_cell_boundaries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.ScreenInputTest.test_the_caret_column_counts_display_cells", "type": "test_start"}
running test_input.ScreenInputTest.test_the_caret_column_counts_display_cells
passed test_input.ScreenInputTest.test_the_caret_column_counts_display_cells (0.000s)
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "test_input.ScreenInputTest.test_the_caret_column_counts_display_cells", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.ScreenInputTest.test_the_drawn_rows_hold_the_width_the_window_gives_them", "type": "test_start"}
running test_input.ScreenInputTest.test_the_drawn_rows_hold_the_width_the_window_gives_them
passed test_input.ScreenInputTest.test_the_drawn_rows_hold_the_width_the_window_gives_them (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "test_input.ScreenInputTest.test_the_drawn_rows_hold_the_width_the_window_gives_them", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_input.ScreenInputTest.test_the_edited_text_survives_a_display_resize", "type": "test_start"}
running test_input.ScreenInputTest.test_the_edited_text_survives_a_display_resize
passed test_input.ScreenInputTest.test_the_edited_text_survives_a_display_resize (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "test_input.ScreenInputTest.test_the_edited_text_survives_a_display_resize", "type": "test_finish"}
running test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent", "type": "test_start"}
passed test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent (0.161s)
FORGEL_TEST_EVENT {"duration": 0.160827, "status": "passed", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent", "type": "test_finish"}
running test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker", "type": "test_start"}
passed test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker (0.044s)
FORGEL_TEST_EVENT {"duration": 0.043732, "status": "passed", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker", "type": "test_finish"}
running test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block", "type": "test_start"}
passed test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block (0.044s)
FORGEL_TEST_EVENT {"duration": 0.043964, "status": "passed", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block", "type": "test_finish"}
running test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged", "type": "test_start"}
passed test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged (0.036s)
FORGEL_TEST_EVENT {"duration": 0.03607, "status": "passed", "test": "test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged", "type": "test_finish"}
running test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed", "type": "test_start"}
passed test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed (3.492s)
FORGEL_TEST_EVENT {"duration": 3.492145, "status": "passed", "test": "test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed", "type": "test_finish"}
running test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry", "type": "test_start"}
passed test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry (2.644s)
FORGEL_TEST_EVENT {"duration": 2.644428, "status": "passed", "test": "test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry", "type": "test_finish"}
running test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded", "type": "test_start"}
passed test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded (5.825s)
FORGEL_TEST_EVENT {"duration": 5.825265, "status": "passed", "test": "test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded", "type": "test_finish"}
running test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry", "type": "test_start"}
passed test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry (3.083s)
FORGEL_TEST_EVENT {"duration": 3.082926, "status": "passed", "test": "test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry", "type": "test_finish"}
running test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success", "type": "test_start"}
passed test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success (3.736s)
FORGEL_TEST_EVENT {"duration": 3.735865, "status": "passed", "test": "test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success", "type": "test_finish"}
running test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success", "type": "test_start"}
passed test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success (3.789s)
FORGEL_TEST_EVENT {"duration": 3.789153, "status": "passed", "test": "test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success", "type": "test_finish"}
running test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout", "type": "test_start"}
passed test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout (0.006s)
FORGEL_TEST_EVENT {"duration": 0.0059, "status": "passed", "test": "test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path", "type": "test_start"}
running test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path
passed test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path (3.189s)
FORGEL_TEST_EVENT {"duration": 3.188579, "status": "passed", "test": "test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path", "type": "test_finish"}
running test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too", "type": "test_start"}
passed test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too (2.673s)
FORGEL_TEST_EVENT {"duration": 2.672846, "status": "passed", "test": "test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too", "type": "test_finish"}
running test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched", "type": "test_start"}
passed test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched (2.711s)
FORGEL_TEST_EVENT {"duration": 2.711437, "status": "passed", "test": "test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched", "type": "test_finish"}
running test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories", "type": "test_start"}
passed test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002154, "status": "passed", "test": "test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile", "type": "test_start"}
running test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile
passed test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile (5.502s)
FORGEL_TEST_EVENT {"duration": 5.502169, "status": "passed", "test": "test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile", "type": "test_finish"}
running test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable", "type": "test_start"}
passed test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable (5.605s)
FORGEL_TEST_EVENT {"duration": 5.605026, "status": "passed", "test": "test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable", "type": "test_finish"}
running test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable", "type": "test_start"}
passed test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable (5.538s)
FORGEL_TEST_EVENT {"duration": 5.537989, "status": "passed", "test": "test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable", "type": "test_finish"}
running test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines", "type": "test_start"}
passed test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines (5.446s)
FORGEL_TEST_EVENT {"duration": 5.445855, "status": "passed", "test": "test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once (0.044s)
FORGEL_TEST_EVENT {"duration": 0.04431, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019706, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left (2.739s)
FORGEL_TEST_EVENT {"duration": 2.739223, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045329, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed (3.068s)
FORGEL_TEST_EVENT {"duration": 3.06755, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016786, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile", "type": "test_finish"}
running test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile", "type": "test_start"}
passed test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038993, "status": "passed", "test": "test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile", "type": "test_finish"}
running test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists", "type": "test_start"}
passed test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists (2.991s)
FORGEL_TEST_EVENT {"duration": 2.990561, "status": "passed", "test": "test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists", "type": "test_finish"}
running test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile", "type": "test_start"}
passed test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile (3.105s)
FORGEL_TEST_EVENT {"duration": 3.105382, "status": "passed", "test": "test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile", "type": "test_finish"}
running test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns", "type": "test_start"}
passed test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns (2.978s)
FORGEL_TEST_EVENT {"duration": 2.978486, "status": "passed", "test": "test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns", "type": "test_finish"}
running test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc", "type": "test_start"}
passed test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc (3.297s)
FORGEL_TEST_EVENT {"duration": 3.296857, "status": "passed", "test": "test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc", "type": "test_finish"}
running test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc", "type": "test_start"}
passed test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc (3.516s)
FORGEL_TEST_EVENT {"duration": 3.516406, "status": "passed", "test": "test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc", "type": "test_finish"}
running test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path", "type": "test_start"}
passed test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path (2.625s)
FORGEL_TEST_EVENT {"duration": 2.62469, "status": "passed", "test": "test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path", "type": "test_finish"}
running test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced", "type": "test_start"}
passed test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced (2.972s)
FORGEL_TEST_EVENT {"duration": 2.971563, "status": "passed", "test": "test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced", "type": "test_finish"}
running test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory", "type": "test_start"}
passed test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory (3.288s)
FORGEL_TEST_EVENT {"duration": 3.288342, "status": "passed", "test": "test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory", "type": "test_finish"}
running test_install.InstallerTest.test_install_exits_zero_and_prints_the_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_install_exits_zero_and_prints_the_version", "type": "test_start"}
passed test_install.InstallerTest.test_install_exits_zero_and_prints_the_version (0.002s)
running test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check
FORGEL_TEST_EVENT {"duration": 0.001868, "status": "passed", "test": "test_install.InstallerTest.test_install_exits_zero_and_prints_the_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check", "type": "test_start"}
passed test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check (0.002s)
running test_install.InstallerTest.test_launcher_prints_the_installed_version
FORGEL_TEST_EVENT {"duration": 0.001531, "status": "passed", "test": "test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_launcher_prints_the_installed_version", "type": "test_start"}
passed test_install.InstallerTest.test_launcher_prints_the_installed_version (0.117s)
FORGEL_TEST_EVENT {"duration": 0.117436, "status": "passed", "test": "test_install.InstallerTest.test_launcher_prints_the_installed_version", "type": "test_finish"}
running test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install", "type": "test_start"}
passed test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018653, "status": "passed", "test": "test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install", "type": "test_finish"}
running test_install.InstallerTest.test_missing_interpreter_fails_with_a_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_missing_interpreter_fails_with_a_message", "type": "test_start"}
passed test_install.InstallerTest.test_missing_interpreter_fails_with_a_message (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018026, "status": "passed", "test": "test_install.InstallerTest.test_missing_interpreter_fails_with_a_message", "type": "test_finish"}
running test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin", "type": "test_start"}
passed test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin (3.360s)
FORGEL_TEST_EVENT {"duration": 3.359566, "status": "passed", "test": "test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin", "type": "test_finish"}
running test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin", "type": "test_start"}
passed test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin (3.661s)
FORGEL_TEST_EVENT {"duration": 3.661126, "status": "passed", "test": "test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin", "type": "test_finish"}
running test_install.InstallerTest.test_profile_gets_one_marked_path_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_profile_gets_one_marked_path_block", "type": "test_start"}
passed test_install.InstallerTest.test_profile_gets_one_marked_path_block (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001936, "status": "passed", "test": "test_install.InstallerTest.test_profile_gets_one_marked_path_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification", "type": "test_start"}
running test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification
passed test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification (3.084s)
FORGEL_TEST_EVENT {"duration": 3.083635, "status": "passed", "test": "test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification", "type": "test_finish"}
running test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry", "type": "test_start"}
passed test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry (7.118s)
FORGEL_TEST_EVENT {"duration": 7.118014, "status": "passed", "test": "test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry", "type": "test_finish"}
running test_install.InstallerTest.test_script_is_executable_and_parses_with_sh
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_script_is_executable_and_parses_with_sh", "type": "test_start"}
passed test_install.InstallerTest.test_script_is_executable_and_parses_with_sh (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015305, "status": "passed", "test": "test_install.InstallerTest.test_script_is_executable_and_parses_with_sh", "type": "test_finish"}
running test_install.InstallerTest.test_second_run_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerTest.test_second_run_is_idempotent", "type": "test_start"}
passed test_install.InstallerTest.test_second_run_is_idempotent (5.648s)
FORGEL_TEST_EVENT {"duration": 5.648281, "status": "passed", "test": "test_install.InstallerTest.test_second_run_is_idempotent", "type": "test_finish"}
running test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent", "type": "test_start"}
passed test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent (0.219s)
FORGEL_TEST_EVENT {"duration": 0.219065, "status": "passed", "test": "test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent", "type": "test_finish"}
running test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile", "type": "test_start"}
passed test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile (3.360s)
FORGEL_TEST_EVENT {"duration": 3.359709, "status": "passed", "test": "test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile", "type": "test_finish"}
running test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile", "type": "test_start"}
passed test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile (3.151s)
FORGEL_TEST_EVENT {"duration": 3.150735, "status": "passed", "test": "test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile", "type": "test_finish"}
running test_install.InstallerUninstallTest.test_uninstall_removes_everything
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerUninstallTest.test_uninstall_removes_everything", "type": "test_start"}
passed test_install.InstallerUninstallTest.test_uninstall_removes_everything (3.118s)
FORGEL_TEST_EVENT {"duration": 3.117921, "status": "passed", "test": "test_install.InstallerUninstallTest.test_uninstall_removes_everything", "type": "test_finish"}
running test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc", "type": "test_start"}
passed test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041791, "status": "passed", "test": "test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc", "type": "test_finish"}
running test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported", "type": "test_start"}
passed test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported (3.728s)
FORGEL_TEST_EVENT {"duration": 3.728322, "status": "passed", "test": "test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported", "type": "test_finish"}
running test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version", "type": "test_start"}
passed test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version (0.322s)
FORGEL_TEST_EVENT {"duration": 0.321728, "status": "passed", "test": "test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.PlainPipInstallTest.test_install_exits_zero", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "test_install.PlainPipInstallTest.test_install_exits_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements", "type": "test_start"}
running test_install.PlainPipInstallTest.test_install_exits_zero
passed test_install.PlainPipInstallTest.test_install_exits_zero (0.000s)
running test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements
passed test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements (0.001s)
running test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version
FORGEL_TEST_EVENT {"duration": 0.001052, "status": "passed", "test": "test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version", "type": "test_start"}
passed test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095017, "status": "passed", "test": "test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version", "type": "test_finish"}
running test_install_acquisition.ExistingEngineTest.test_a_newer_engine_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ExistingEngineTest.test_a_newer_engine_is_kept", "type": "test_start"}
passed test_install_acquisition.ExistingEngineTest.test_a_newer_engine_is_kept (3.531s)
FORGEL_TEST_EVENT {"duration": 3.531135, "status": "passed", "test": "test_install_acquisition.ExistingEngineTest.test_a_newer_engine_is_kept", "type": "test_finish"}
running test_install_acquisition.ExistingEngineTest.test_an_equal_engine_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ExistingEngineTest.test_an_equal_engine_is_kept", "type": "test_start"}
passed test_install_acquisition.ExistingEngineTest.test_an_equal_engine_is_kept (3.643s)
FORGEL_TEST_EVENT {"duration": 3.643451, "status": "passed", "test": "test_install_acquisition.ExistingEngineTest.test_an_equal_engine_is_kept", "type": "test_finish"}
running test_install_acquisition.ExistingEngineTest.test_an_older_engine_is_replaced_by_the_offered_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ExistingEngineTest.test_an_older_engine_is_replaced_by_the_offered_one", "type": "test_start"}
passed test_install_acquisition.ExistingEngineTest.test_an_older_engine_is_replaced_by_the_offered_one (4.577s)
FORGEL_TEST_EVENT {"duration": 4.577104, "status": "passed", "test": "test_install_acquisition.ExistingEngineTest.test_an_older_engine_is_replaced_by_the_offered_one", "type": "test_finish"}
running test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_install_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_install_fails_the_run", "type": "test_start"}
passed test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_install_fails_the_run (1.676s)
FORGEL_TEST_EVENT {"duration": 1.67615, "status": "passed", "test": "test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_install_fails_the_run", "type": "test_finish"}
running test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_report_a_version_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_report_a_version_fails_the_run", "type": "test_start"}
passed test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_report_a_version_fails_the_run (1.619s)
FORGEL_TEST_EVENT {"duration": 1.619441, "status": "passed", "test": "test_install_acquisition.InstallerAnswerTest.test_an_installer_that_cannot_report_a_version_fails_the_run", "type": "test_finish"}
running test_install_acquisition.ServedSourceTest.test_client_uses_the_engine_the_run_placed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceTest.test_client_uses_the_engine_the_run_placed", "type": "test_start"}
passed test_install_acquisition.ServedSourceTest.test_client_uses_the_engine_the_run_placed (3.677s)
FORGEL_TEST_EVENT {"duration": 3.677133, "status": "passed", "test": "test_install_acquisition.ServedSourceTest.test_client_uses_the_engine_the_run_placed", "type": "test_finish"}
running test_install_acquisition.ServedSourceTest.test_installer_receives_the_engine_published_inputs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceTest.test_installer_receives_the_engine_published_inputs", "type": "test_start"}
passed test_install_acquisition.ServedSourceTest.test_installer_receives_the_engine_published_inputs (3.131s)
FORGEL_TEST_EVENT {"duration": 3.131039, "status": "passed", "test": "test_install_acquisition.ServedSourceTest.test_installer_receives_the_engine_published_inputs", "type": "test_finish"}
running test_install_acquisition.ServedSourceTest.test_the_engine_comes_from_the_release_the_source_publishes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceTest.test_the_engine_comes_from_the_release_the_source_publishes", "type": "test_start"}
passed test_install_acquisition.ServedSourceTest.test_the_engine_comes_from_the_release_the_source_publishes (3.161s)
FORGEL_TEST_EVENT {"duration": 3.16123, "status": "passed", "test": "test_install_acquisition.ServedSourceTest.test_the_engine_comes_from_the_release_the_source_publishes", "type": "test_finish"}
running test_install_acquisition.ServedSourceTest.test_the_offered_version_is_the_installed_and_reported_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceTest.test_the_offered_version_is_the_installed_and_reported_one", "type": "test_start"}
passed test_install_acquisition.ServedSourceTest.test_the_offered_version_is_the_installed_and_reported_one (3.714s)
FORGEL_TEST_EVENT {"duration": 3.713717, "status": "passed", "test": "test_install_acquisition.ServedSourceTest.test_the_offered_version_is_the_installed_and_reported_one", "type": "test_finish"}
running test_install_acquisition.ServedSourceTest.test_unexpected_top_level_directory_yields_a_working_pair
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceTest.test_unexpected_top_level_directory_yields_a_working_pair", "type": "test_start"}
passed test_install_acquisition.ServedSourceTest.test_unexpected_top_level_directory_yields_a_working_pair (3.623s)
FORGEL_TEST_EVENT {"duration": 3.622755, "status": "passed", "test": "test_install_acquisition.ServedSourceTest.test_unexpected_top_level_directory_yields_a_working_pair", "type": "test_finish"}
running test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_fault_in_locating_the_installer_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_fault_in_locating_the_installer_fails_the_run", "type": "test_start"}
passed test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_fault_in_locating_the_installer_fails_the_run (1.657s)
FORGEL_TEST_EVENT {"duration": 1.656739, "status": "passed", "test": "test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_fault_in_locating_the_installer_fails_the_run", "type": "test_finish"}
running test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_tree_without_an_installer_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_tree_without_an_installer_fails_the_run", "type": "test_start"}
passed test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_tree_without_an_installer_fails_the_run (1.632s)
FORGEL_TEST_EVENT {"duration": 1.632281, "status": "passed", "test": "test_install_acquisition.ServedSourceWithoutInstallerTest.test_a_tree_without_an_installer_fails_the_run", "type": "test_finish"}
running test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_release_the_source_does_not_serve_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_release_the_source_does_not_serve_fails_the_run", "type": "test_start"}
passed test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_release_the_source_does_not_serve_fails_the_run (1.614s)
FORGEL_TEST_EVENT {"duration": 1.614005, "status": "passed", "test": "test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_release_the_source_does_not_serve_fails_the_run", "type": "test_finish"}
running test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_source_that_names_no_release_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_source_that_names_no_release_fails_the_run", "type": "test_start"}
passed test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_source_that_names_no_release_fails_the_run (1.686s)
FORGEL_TEST_EVENT {"duration": 1.685988, "status": "passed", "test": "test_install_acquisition.ServedSourceWithoutReleaseTest.test_a_source_that_names_no_release_fails_the_run", "type": "test_finish"}
running test_install_acquisition.UnreachableSourceTest.test_a_fault_in_fetching_the_source_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.UnreachableSourceTest.test_a_fault_in_fetching_the_source_fails_the_run", "type": "test_start"}
passed test_install_acquisition.UnreachableSourceTest.test_a_fault_in_fetching_the_source_fails_the_run (1.636s)
FORGEL_TEST_EVENT {"duration": 1.635576, "status": "passed", "test": "test_install_acquisition.UnreachableSourceTest.test_a_fault_in_fetching_the_source_fails_the_run", "type": "test_finish"}
running test_install_acquisition.UnreachableSourceTest.test_a_fault_in_unpacking_the_source_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.UnreachableSourceTest.test_a_fault_in_unpacking_the_source_fails_the_run", "type": "test_start"}
passed test_install_acquisition.UnreachableSourceTest.test_a_fault_in_unpacking_the_source_fails_the_run (1.651s)
FORGEL_TEST_EVENT {"duration": 1.650972, "status": "passed", "test": "test_install_acquisition.UnreachableSourceTest.test_a_fault_in_unpacking_the_source_fails_the_run", "type": "test_finish"}
running test_install_acquisition.UnreachableSourceTest.test_a_source_that_cannot_be_reached_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_acquisition.UnreachableSourceTest.test_a_source_that_cannot_be_reached_fails_the_run", "type": "test_start"}
passed test_install_acquisition.UnreachableSourceTest.test_a_source_that_cannot_be_reached_fails_the_run (1.158s)
FORGEL_TEST_EVENT {"duration": 1.157888, "status": "passed", "test": "test_install_acquisition.UnreachableSourceTest.test_a_source_that_cannot_be_reached_fails_the_run", "type": "test_finish"}
running test_install_bounded_stop.BoundedStopTest.test_a_session_leaving_no_usable_record_still_stops_what_it_started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_bounded_stop.BoundedStopTest.test_a_session_leaving_no_usable_record_still_stops_what_it_started", "type": "test_start"}
passed test_install_bounded_stop.BoundedStopTest.test_a_session_leaving_no_usable_record_still_stops_what_it_started (2.591s)
FORGEL_TEST_EVENT {"duration": 2.591222, "status": "passed", "test": "test_install_bounded_stop.BoundedStopTest.test_a_session_leaving_no_usable_record_still_stops_what_it_started", "type": "test_finish"}
running test_install_bounded_stop.BoundedStopTest.test_a_session_that_never_answers_ends_inside_the_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_bounded_stop.BoundedStopTest.test_a_session_that_never_answers_ends_inside_the_limit", "type": "test_start"}
passed test_install_bounded_stop.BoundedStopTest.test_a_session_that_never_answers_ends_inside_the_limit (5.536s)
FORGEL_TEST_EVENT {"duration": 5.535754, "status": "passed", "test": "test_install_bounded_stop.BoundedStopTest.test_a_session_that_never_answers_ends_inside_the_limit", "type": "test_finish"}
running test_install_bounded_stop.BoundedStopTest.test_a_session_that_refuses_the_stop_but_answers_keeps_its_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_bounded_stop.BoundedStopTest.test_a_session_that_refuses_the_stop_but_answers_keeps_its_outcome", "type": "test_start"}
passed test_install_bounded_stop.BoundedStopTest.test_a_session_that_refuses_the_stop_but_answers_keeps_its_outcome (2.579s)
FORGEL_TEST_EVENT {"duration": 2.578503, "status": "passed", "test": "test_install_bounded_stop.BoundedStopTest.test_a_session_that_refuses_the_stop_but_answers_keeps_its_outcome", "type": "test_finish"}
running test_install_bounded_stop.BoundedStopTest.test_an_unsuccessful_answer_leaves_nothing_the_step_started_running
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_bounded_stop.BoundedStopTest.test_an_unsuccessful_answer_leaves_nothing_the_step_started_running", "type": "test_start"}
passed test_install_bounded_stop.BoundedStopTest.test_an_unsuccessful_answer_leaves_nothing_the_step_started_running (2.531s)
FORGEL_TEST_EVENT {"duration": 2.531452, "status": "passed", "test": "test_install_bounded_stop.BoundedStopTest.test_an_unsuccessful_answer_leaves_nothing_the_step_started_running", "type": "test_finish"}
running test_install_engine.ClientOnlyTest.test_client_only_queries_and_changes_no_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.ClientOnlyTest.test_client_only_queries_and_changes_no_engine", "type": "test_start"}
passed test_install_engine.ClientOnlyTest.test_client_only_queries_and_changes_no_engine (3.200s)
FORGEL_TEST_EVENT {"duration": 3.200215, "status": "passed", "test": "test_install_engine.ClientOnlyTest.test_client_only_queries_and_changes_no_engine", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_a_version_that_cannot_be_ordered_never_satisfies_the_minimum
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_a_version_that_cannot_be_ordered_never_satisfies_the_minimum", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_a_version_that_cannot_be_ordered_never_satisfies_the_minimum (1.204s)
FORGEL_TEST_EVENT {"duration": 1.203953, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_a_version_that_cannot_be_ordered_never_satisfies_the_minimum", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_an_unorderable_present_engine_is_replaced_by_a_supported_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_an_unorderable_present_engine_is_replaced_by_a_supported_one", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_an_unorderable_present_engine_is_replaced_by_a_supported_one (4.046s)
FORGEL_TEST_EVENT {"duration": 4.046287, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_an_unorderable_present_engine_is_replaced_by_a_supported_one", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_engine_below_the_minimum_never_satisfies_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_engine_below_the_minimum_never_satisfies_it", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_engine_below_the_minimum_never_satisfies_it (2.215s)
FORGEL_TEST_EVENT {"duration": 2.214928, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_engine_below_the_minimum_never_satisfies_it", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_failing_engine_installation_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_failing_engine_installation_fails_the_run", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_failing_engine_installation_fails_the_run (1.265s)
FORGEL_TEST_EVENT {"duration": 1.26486, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_failing_engine_installation_fails_the_run", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_offered_version_below_the_minimum_and_no_engine_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_offered_version_below_the_minimum_and_no_engine_fails", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_offered_version_below_the_minimum_and_no_engine_fails (1.228s)
FORGEL_TEST_EVENT {"duration": 1.227981, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_offered_version_below_the_minimum_and_no_engine_fails", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_unreachable_engine_source_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_unreachable_engine_source_fails_the_run", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_unreachable_engine_source_fails_the_run (1.146s)
FORGEL_TEST_EVENT {"duration": 1.146087, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_unreachable_engine_source_fails_the_run", "type": "test_finish"}
running test_install_engine.EngineFailureTest.test_unreadable_source_still_names_the_engine_found
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineFailureTest.test_unreadable_source_still_names_the_engine_found", "type": "test_start"}
passed test_install_engine.EngineFailureTest.test_unreadable_source_still_names_the_engine_found (2.132s)
FORGEL_TEST_EVENT {"duration": 2.13213, "status": "passed", "test": "test_install_engine.EngineFailureTest.test_unreadable_source_still_names_the_engine_found", "type": "test_finish"}
running test_install_engine.EngineKeptTest.test_a_prefix_or_trailing_zeros_do_not_make_a_newer_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineKeptTest.test_a_prefix_or_trailing_zeros_do_not_make_a_newer_version", "type": "test_start"}
passed test_install_engine.EngineKeptTest.test_a_prefix_or_trailing_zeros_do_not_make_a_newer_version (3.337s)
FORGEL_TEST_EVENT {"duration": 3.337017, "status": "passed", "test": "test_install_engine.EngineKeptTest.test_a_prefix_or_trailing_zeros_do_not_make_a_newer_version", "type": "test_finish"}
running test_install_engine.EngineKeptTest.test_a_supported_engine_answering_its_report_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineKeptTest.test_a_supported_engine_answering_its_report_is_kept", "type": "test_start"}
passed test_install_engine.EngineKeptTest.test_a_supported_engine_answering_its_report_is_kept (2.890s)
FORGEL_TEST_EVENT {"duration": 2.88975, "status": "passed", "test": "test_install_engine.EngineKeptTest.test_a_supported_engine_answering_its_report_is_kept", "type": "test_finish"}
running test_install_engine.EngineKeptTest.test_engine_above_the_offered_version_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineKeptTest.test_engine_above_the_offered_version_is_kept", "type": "test_start"}
passed test_install_engine.EngineKeptTest.test_engine_above_the_offered_version_is_kept (3.399s)
FORGEL_TEST_EVENT {"duration": 3.398796, "status": "passed", "test": "test_install_engine.EngineKeptTest.test_engine_above_the_offered_version_is_kept", "type": "test_finish"}
running test_install_engine.EngineKeptTest.test_engine_at_the_offered_version_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineKeptTest.test_engine_at_the_offered_version_is_kept", "type": "test_start"}
passed test_install_engine.EngineKeptTest.test_engine_at_the_offered_version_is_kept (3.275s)
FORGEL_TEST_EVENT {"duration": 3.275171, "status": "passed", "test": "test_install_engine.EngineKeptTest.test_engine_at_the_offered_version_is_kept", "type": "test_finish"}
running test_install_engine.EngineObtainedTest.test_absent_engine_is_installed_and_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineObtainedTest.test_absent_engine_is_installed_and_reported", "type": "test_start"}
passed test_install_engine.EngineObtainedTest.test_absent_engine_is_installed_and_reported (3.107s)
FORGEL_TEST_EVENT {"duration": 3.107353, "status": "passed", "test": "test_install_engine.EngineObtainedTest.test_absent_engine_is_installed_and_reported", "type": "test_finish"}
running test_install_engine.EngineObtainedTest.test_installed_engine_is_at_or_above_the_declared_minimum
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineObtainedTest.test_installed_engine_is_at_or_above_the_declared_minimum", "type": "test_start"}
passed test_install_engine.EngineObtainedTest.test_installed_engine_is_at_or_above_the_declared_minimum (3.125s)
FORGEL_TEST_EVENT {"duration": 3.125372, "status": "passed", "test": "test_install_engine.EngineObtainedTest.test_installed_engine_is_at_or_above_the_declared_minimum", "type": "test_finish"}
running test_install_engine.EngineReplacedTest.test_replaced_engine_is_never_older_than_the_present_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineReplacedTest.test_replaced_engine_is_never_older_than_the_present_one", "type": "test_start"}
passed test_install_engine.EngineReplacedTest.test_replaced_engine_is_never_older_than_the_present_one (3.308s)
FORGEL_TEST_EVENT {"duration": 3.30778, "status": "passed", "test": "test_install_engine.EngineReplacedTest.test_replaced_engine_is_never_older_than_the_present_one", "type": "test_finish"}
running test_install_engine.EngineReplacedTest.test_strictly_newer_offered_engine_replaces_the_present_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.EngineReplacedTest.test_strictly_newer_offered_engine_replaces_the_present_one", "type": "test_start"}
passed test_install_engine.EngineReplacedTest.test_strictly_newer_offered_engine_replaces_the_present_one (4.070s)
FORGEL_TEST_EVENT {"duration": 4.070325, "status": "passed", "test": "test_install_engine.EngineReplacedTest.test_strictly_newer_offered_engine_replaces_the_present_one", "type": "test_finish"}
running test_install_engine.ProfileOptOutTest.test_opt_out_still_installs_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.ProfileOptOutTest.test_opt_out_still_installs_the_engine", "type": "test_start"}
passed test_install_engine.ProfileOptOutTest.test_opt_out_still_installs_the_engine (2.859s)
FORGEL_TEST_EVENT {"duration": 2.858978, "status": "passed", "test": "test_install_engine.ProfileOptOutTest.test_opt_out_still_installs_the_engine", "type": "test_finish"}
running test_install_engine.PublishedEntryPointTest.test_a_strictly_newer_offered_engine_replaces_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.PublishedEntryPointTest.test_a_strictly_newer_offered_engine_replaces_it", "type": "test_start"}
passed test_install_engine.PublishedEntryPointTest.test_a_strictly_newer_offered_engine_replaces_it (4.073s)
FORGEL_TEST_EVENT {"duration": 4.072783, "status": "passed", "test": "test_install_engine.PublishedEntryPointTest.test_a_strictly_newer_offered_engine_replaces_it", "type": "test_finish"}
running test_install_engine.PublishedEntryPointTest.test_the_engine_at_the_published_entry_point_is_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.PublishedEntryPointTest.test_the_engine_at_the_published_entry_point_is_kept", "type": "test_start"}
passed test_install_engine.PublishedEntryPointTest.test_the_engine_at_the_published_entry_point_is_kept (3.316s)
FORGEL_TEST_EVENT {"duration": 3.315881, "status": "passed", "test": "test_install_engine.PublishedEntryPointTest.test_the_engine_at_the_published_entry_point_is_kept", "type": "test_finish"}
running test_install_engine.RemovalTest.test_uninstall_keeps_the_engine_and_removes_the_client
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.RemovalTest.test_uninstall_keeps_the_engine_and_removes_the_client", "type": "test_start"}
passed test_install_engine.RemovalTest.test_uninstall_keeps_the_engine_and_removes_the_client (3.318s)
FORGEL_TEST_EVENT {"duration": 3.318273, "status": "passed", "test": "test_install_engine.RemovalTest.test_uninstall_keeps_the_engine_and_removes_the_client", "type": "test_finish"}
running test_install_engine.RepeatedInstallTest.test_repeating_the_default_installation_changes_no_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_engine.RepeatedInstallTest.test_repeating_the_default_installation_changes_no_engine", "type": "test_start"}
passed test_install_engine.RepeatedInstallTest.test_repeating_the_default_installation_changes_no_engine (5.570s)
FORGEL_TEST_EVENT {"duration": 5.570484, "status": "passed", "test": "test_install_engine.RepeatedInstallTest.test_repeating_the_default_installation_changes_no_engine", "type": "test_finish"}
running test_install_environment.ClientOnlyEnvironmentTest.test_client_only_creates_its_own_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.ClientOnlyEnvironmentTest.test_client_only_creates_its_own_environment", "type": "test_start"}
passed test_install_environment.ClientOnlyEnvironmentTest.test_client_only_creates_its_own_environment (2.427s)
FORGEL_TEST_EVENT {"duration": 2.427251, "status": "passed", "test": "test_install_environment.ClientOnlyEnvironmentTest.test_client_only_creates_its_own_environment", "type": "test_finish"}
running test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_is_usable_from_a_new_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_is_usable_from_a_new_terminal", "type": "test_start"}
passed test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_is_usable_from_a_new_terminal (2.549s)
FORGEL_TEST_EVENT {"duration": 2.548992, "status": "passed", "test": "test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_is_usable_from_a_new_terminal", "type": "test_finish"}
running test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_works_when_shared_package_locations_are_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_works_when_shared_package_locations_are_unavailable", "type": "test_start"}
passed test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_works_when_shared_package_locations_are_unavailable (2.420s)
FORGEL_TEST_EVENT {"duration": 2.42047, "status": "passed", "test": "test_install_environment.ClientOnlyEnvironmentTest.test_the_client_alone_works_when_shared_package_locations_are_unavailable", "type": "test_finish"}
running test_install_environment.CombinedEnvironmentTest.test_a_running_worker_moves_onto_the_new_copy_in_the_created_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.CombinedEnvironmentTest.test_a_running_worker_moves_onto_the_new_copy_in_the_created_environment", "type": "test_start"}
passed test_install_environment.CombinedEnvironmentTest.test_a_running_worker_moves_onto_the_new_copy_in_the_created_environment (5.004s)
FORGEL_TEST_EVENT {"duration": 5.003669, "status": "passed", "test": "test_install_environment.CombinedEnvironmentTest.test_a_running_worker_moves_onto_the_new_copy_in_the_created_environment", "type": "test_finish"}
running test_install_environment.CombinedEnvironmentTest.test_both_launchers_run_from_the_one_created_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.CombinedEnvironmentTest.test_both_launchers_run_from_the_one_created_environment", "type": "test_start"}
passed test_install_environment.CombinedEnvironmentTest.test_both_launchers_run_from_the_one_created_environment (3.334s)
FORGEL_TEST_EVENT {"duration": 3.33416, "status": "passed", "test": "test_install_environment.CombinedEnvironmentTest.test_both_launchers_run_from_the_one_created_environment", "type": "test_finish"}
running test_install_environment.FailureSafetyTest.test_a_dependency_that_cannot_be_prepared_leaves_the_previous_install
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.FailureSafetyTest.test_a_dependency_that_cannot_be_prepared_leaves_the_previous_install", "type": "test_start"}
passed test_install_environment.FailureSafetyTest.test_a_dependency_that_cannot_be_prepared_leaves_the_previous_install (4.074s)
FORGEL_TEST_EVENT {"duration": 4.074303, "status": "passed", "test": "test_install_environment.FailureSafetyTest.test_a_dependency_that_cannot_be_prepared_leaves_the_previous_install", "type": "test_finish"}
running test_install_environment.FailureSafetyTest.test_a_failed_engine_preparation_leaves_the_previous_pair_working
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.FailureSafetyTest.test_a_failed_engine_preparation_leaves_the_previous_pair_working", "type": "test_start"}
passed test_install_environment.FailureSafetyTest.test_a_failed_engine_preparation_leaves_the_previous_pair_working (4.798s)
FORGEL_TEST_EVENT {"duration": 4.798417, "status": "passed", "test": "test_install_environment.FailureSafetyTest.test_a_failed_engine_preparation_leaves_the_previous_pair_working", "type": "test_finish"}
running test_install_environment.FailureSafetyTest.test_a_failed_environment_leaves_the_previous_installation_working
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.FailureSafetyTest.test_a_failed_environment_leaves_the_previous_installation_working", "type": "test_start"}
passed test_install_environment.FailureSafetyTest.test_a_failed_environment_leaves_the_previous_installation_working (4.490s)
FORGEL_TEST_EVENT {"duration": 4.489626, "status": "passed", "test": "test_install_environment.FailureSafetyTest.test_a_failed_environment_leaves_the_previous_installation_working", "type": "test_finish"}
running test_install_environment.FailureSafetyTest.test_a_failed_first_environment_selects_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.FailureSafetyTest.test_a_failed_first_environment_selects_nothing", "type": "test_start"}
passed test_install_environment.FailureSafetyTest.test_a_failed_first_environment_selects_nothing (1.218s)
FORGEL_TEST_EVENT {"duration": 1.218188, "status": "passed", "test": "test_install_environment.FailureSafetyTest.test_a_failed_first_environment_selects_nothing", "type": "test_finish"}
running test_install_environment.RemovalEnvironmentTest.test_removing_a_client_installed_alone_removes_its_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.RemovalEnvironmentTest.test_removing_a_client_installed_alone_removes_its_environment", "type": "test_start"}
passed test_install_environment.RemovalEnvironmentTest.test_removing_a_client_installed_alone_removes_its_environment (2.393s)
FORGEL_TEST_EVENT {"duration": 2.393214, "status": "passed", "test": "test_install_environment.RemovalEnvironmentTest.test_removing_a_client_installed_alone_removes_its_environment", "type": "test_finish"}
running test_install_environment.RemovalEnvironmentTest.test_removing_a_combined_client_keeps_the_engine_in_its_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.RemovalEnvironmentTest.test_removing_a_combined_client_keeps_the_engine_in_its_environment", "type": "test_start"}
passed test_install_environment.RemovalEnvironmentTest.test_removing_a_combined_client_keeps_the_engine_in_its_environment (3.106s)
FORGEL_TEST_EVENT {"duration": 3.106068, "status": "passed", "test": "test_install_environment.RemovalEnvironmentTest.test_removing_a_combined_client_keeps_the_engine_in_its_environment", "type": "test_finish"}
running test_install_environment.RepeatAndReplaceTest.test_a_client_installed_alone_moves_into_the_shared_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.RepeatAndReplaceTest.test_a_client_installed_alone_moves_into_the_shared_environment", "type": "test_start"}
passed test_install_environment.RepeatAndReplaceTest.test_a_client_installed_alone_moves_into_the_shared_environment (5.553s)
FORGEL_TEST_EVENT {"duration": 5.5528, "status": "passed", "test": "test_install_environment.RepeatAndReplaceTest.test_a_client_installed_alone_moves_into_the_shared_environment", "type": "test_finish"}
running test_install_environment.RepeatAndReplaceTest.test_a_newer_client_version_replaces_the_installed_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.RepeatAndReplaceTest.test_a_newer_client_version_replaces_the_installed_one", "type": "test_start"}
passed test_install_environment.RepeatAndReplaceTest.test_a_newer_client_version_replaces_the_installed_one (5.737s)
FORGEL_TEST_EVENT {"duration": 5.737462, "status": "passed", "test": "test_install_environment.RepeatAndReplaceTest.test_a_newer_client_version_replaces_the_installed_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.RepeatAndReplaceTest.test_a_newer_engine_replaces_the_environment_and_keeps_one_client", "type": "test_start"}
running test_install_environment.RepeatAndReplaceTest.test_a_newer_engine_replaces_the_environment_and_keeps_one_client
passed test_install_environment.RepeatAndReplaceTest.test_a_newer_engine_replaces_the_environment_and_keeps_one_client (6.664s)
FORGEL_TEST_EVENT {"duration": 6.6644, "status": "passed", "test": "test_install_environment.RepeatAndReplaceTest.test_a_newer_engine_replaces_the_environment_and_keeps_one_client", "type": "test_finish"}
running test_install_environment.RepeatAndReplaceTest.test_repeating_the_installation_leaves_one_environment_and_one_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.RepeatAndReplaceTest.test_repeating_the_installation_leaves_one_environment_and_one_block", "type": "test_start"}
passed test_install_environment.RepeatAndReplaceTest.test_repeating_the_installation_leaves_one_environment_and_one_block (5.544s)
FORGEL_TEST_EVENT {"duration": 5.54372, "status": "passed", "test": "test_install_environment.RepeatAndReplaceTest.test_repeating_the_installation_leaves_one_environment_and_one_block", "type": "test_finish"}
running test_install_environment.SharedEnvironmentTest.test_a_new_terminal_runs_the_installed_client_with_no_environment_step
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.SharedEnvironmentTest.test_a_new_terminal_runs_the_installed_client_with_no_environment_step", "type": "test_start"}
passed test_install_environment.SharedEnvironmentTest.test_a_new_terminal_runs_the_installed_client_with_no_environment_step (3.088s)
FORGEL_TEST_EVENT {"duration": 3.087503, "status": "passed", "test": "test_install_environment.SharedEnvironmentTest.test_a_new_terminal_runs_the_installed_client_with_no_environment_step", "type": "test_finish"}
running test_install_environment.SharedEnvironmentTest.test_the_client_runs_from_the_dependency_environment_it_created
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.SharedEnvironmentTest.test_the_client_runs_from_the_dependency_environment_it_created", "type": "test_start"}
passed test_install_environment.SharedEnvironmentTest.test_the_client_runs_from_the_dependency_environment_it_created (3.078s)
FORGEL_TEST_EVENT {"duration": 3.078008, "status": "passed", "test": "test_install_environment.SharedEnvironmentTest.test_the_client_runs_from_the_dependency_environment_it_created", "type": "test_finish"}
running test_install_environment.SharedEnvironmentTest.test_the_client_works_when_shared_package_locations_are_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.SharedEnvironmentTest.test_the_client_works_when_shared_package_locations_are_unavailable", "type": "test_start"}
passed test_install_environment.SharedEnvironmentTest.test_the_client_works_when_shared_package_locations_are_unavailable (3.044s)
FORGEL_TEST_EVENT {"duration": 3.044009, "status": "passed", "test": "test_install_environment.SharedEnvironmentTest.test_the_client_works_when_shared_package_locations_are_unavailable", "type": "test_finish"}
running test_install_environment.SharedEnvironmentTest.test_the_engine_launcher_runs_from_the_same_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.SharedEnvironmentTest.test_the_engine_launcher_runs_from_the_same_environment", "type": "test_start"}
passed test_install_environment.SharedEnvironmentTest.test_the_engine_launcher_runs_from_the_same_environment (3.053s)
FORGEL_TEST_EVENT {"duration": 3.053361, "status": "passed", "test": "test_install_environment.SharedEnvironmentTest.test_the_engine_launcher_runs_from_the_same_environment", "type": "test_finish"}
running test_install_environment.SharedEnvironmentTest.test_the_engine_runs_only_from_the_created_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.SharedEnvironmentTest.test_the_engine_runs_only_from_the_created_environment", "type": "test_start"}
passed test_install_environment.SharedEnvironmentTest.test_the_engine_runs_only_from_the_created_environment (3.155s)
FORGEL_TEST_EVENT {"duration": 3.154844, "status": "passed", "test": "test_install_environment.SharedEnvironmentTest.test_the_engine_runs_only_from_the_created_environment", "type": "test_finish"}
running test_install_environment.SharedEnvironmentTest.test_the_engine_works_when_shared_package_locations_are_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_environment.SharedEnvironmentTest.test_the_engine_works_when_shared_package_locations_are_unavailable", "type": "test_start"}
passed test_install_environment.SharedEnvironmentTest.test_the_engine_works_when_shared_package_locations_are_unavailable (3.004s)
FORGEL_TEST_EVENT {"duration": 3.004367, "status": "passed", "test": "test_install_environment.SharedEnvironmentTest.test_the_engine_works_when_shared_package_locations_are_unavailable", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_clean_exit_without_a_resolution_is_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_clean_exit_without_a_resolution_is_not_a_pass", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_clean_exit_without_a_resolution_is_not_a_pass (2.264s)
FORGEL_TEST_EVENT {"duration": 2.26364, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_clean_exit_without_a_resolution_is_not_a_pass", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_failure_names_the_change_the_placement_and_the_next_step
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_failure_names_the_change_the_placement_and_the_next_step", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_failure_names_the_change_the_placement_and_the_next_step (2.373s)
FORGEL_TEST_EVENT {"duration": 2.373119, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_failure_names_the_change_the_placement_and_the_next_step", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_passing_run_is_repeatable_without_touching_the_rest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_passing_run_is_repeatable_without_touching_the_rest", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_passing_run_is_repeatable_without_touching_the_rest (4.183s)
FORGEL_TEST_EVENT {"duration": 4.182703, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_passing_run_is_repeatable_without_touching_the_rest", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_shell_that_never_answers_fails_at_the_bound
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_shell_that_never_answers_fails_at_the_bound", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_shell_that_never_answers_fails_at_the_bound (5.432s)
FORGEL_TEST_EVENT {"duration": 5.431884, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_shell_that_never_answers_fails_at_the_bound", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_slow_answer_is_waited_for_and_passes_on_its_own_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_slow_answer_is_waited_for_and_passes_on_its_own_answer", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_slow_answer_is_waited_for_and_passes_on_its_own_answer (6.328s)
FORGEL_TEST_EVENT {"duration": 6.327576, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_a_slow_answer_is_waited_for_and_passes_on_its_own_answer", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_naming_another_location_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_naming_another_location_is_a_failure", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_naming_another_location_is_a_failure (2.336s)
FORGEL_TEST_EVENT {"duration": 2.336378, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_naming_another_location_is_a_failure", "type": "test_finish"}
running test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_that_does_not_resolve_fails_with_its_own_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_that_does_not_resolve_fails_with_its_own_outcome", "type": "test_start"}
passed test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_that_does_not_resolve_fails_with_its_own_outcome (2.366s)
FORGEL_TEST_EVENT {"duration": 2.365832, "status": "passed", "test": "test_install_fresh_shell_answer.FreshShellAnswerTest.test_an_answer_that_does_not_resolve_fails_with_its_own_outcome", "type": "test_finish"}
running test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_overrun_that_ends_before_the_timeout_is_recorded_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_overrun_that_ends_before_the_timeout_is_recorded_is_a_failure", "type": "test_start"}
passed test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_overrun_that_ends_before_the_timeout_is_recorded_is_a_failure (3.088s)
FORGEL_TEST_EVENT {"duration": 3.087695, "status": "passed", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_overrun_that_ends_before_the_timeout_is_recorded_is_a_failure", "type": "test_finish"}
running test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_at_the_limit_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_at_the_limit_is_a_failure", "type": "test_start"}
passed test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_at_the_limit_is_a_failure (3.064s)
FORGEL_TEST_EVENT {"duration": 3.064475, "status": "passed", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_at_the_limit_is_a_failure", "type": "test_finish"}
running test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_just_after_the_limit_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_just_after_the_limit_is_a_failure", "type": "test_start"}
passed test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_just_after_the_limit_is_a_failure (3.090s)
FORGEL_TEST_EVENT {"duration": 3.089568, "status": "passed", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_ending_just_after_the_limit_is_a_failure", "type": "test_finish"}
running test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_inside_the_bound_keeps_its_own_nonzero_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_inside_the_bound_keeps_its_own_nonzero_outcome", "type": "test_start"}
passed test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_inside_the_bound_keeps_its_own_nonzero_outcome (3.105s)
FORGEL_TEST_EVENT {"duration": 3.105418, "status": "passed", "test": "test_install_timeout_verdict.TimeoutVerdictOrderingTest.test_step_inside_the_bound_keeps_its_own_nonzero_outcome", "type": "test_finish"}
running test_install_worker.ClientOnlyWorkerTest.test_client_only_leaves_the_worker_and_engine_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.ClientOnlyWorkerTest.test_client_only_leaves_the_worker_and_engine_unchanged", "type": "test_start"}
passed test_install_worker.ClientOnlyWorkerTest.test_client_only_leaves_the_worker_and_engine_unchanged (3.149s)
FORGEL_TEST_EVENT {"duration": 3.149303, "status": "passed", "test": "test_install_worker.ClientOnlyWorkerTest.test_client_only_leaves_the_worker_and_engine_unchanged", "type": "test_finish"}
running test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_report_its_worker_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_report_its_worker_fails_the_run", "type": "test_start"}
passed test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_report_its_worker_fails_the_run (3.955s)
FORGEL_TEST_EVENT {"duration": 3.955467, "status": "passed", "test": "test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_report_its_worker_fails_the_run", "type": "test_finish"}
running test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_start_the_replacement_worker_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_start_the_replacement_worker_fails_the_run", "type": "test_start"}
passed test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_start_the_replacement_worker_fails_the_run (4.786s)
FORGEL_TEST_EVENT {"duration": 4.786212, "status": "passed", "test": "test_install_worker.ImpossibleReplacementTest.test_an_engine_that_cannot_start_the_replacement_worker_fails_the_run", "type": "test_finish"}
running test_install_worker.NoWorkerTest.test_no_worker_running_leaves_none_and_reports_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.NoWorkerTest.test_no_worker_running_leaves_none_and_reports_it", "type": "test_start"}
passed test_install_worker.NoWorkerTest.test_no_worker_running_leaves_none_and_reports_it (3.003s)
FORGEL_TEST_EVENT {"duration": 3.002683, "status": "passed", "test": "test_install_worker.NoWorkerTest.test_no_worker_running_leaves_none_and_reports_it", "type": "test_finish"}
running test_install_worker.RepeatedWorkerTest.test_two_identical_runs_replace_the_worker_each_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.RepeatedWorkerTest.test_two_identical_runs_replace_the_worker_each_time", "type": "test_start"}
passed test_install_worker.RepeatedWorkerTest.test_two_identical_runs_replace_the_worker_each_time (7.219s)
FORGEL_TEST_EVENT {"duration": 7.218736, "status": "passed", "test": "test_install_worker.RepeatedWorkerTest.test_two_identical_runs_replace_the_worker_each_time", "type": "test_finish"}
running test_install_worker.RunningWorkerReplacedTest.test_a_kept_engine_still_replaces_the_worker_for_a_client_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.RunningWorkerReplacedTest.test_a_kept_engine_still_replaces_the_worker_for_a_client_change", "type": "test_start"}
passed test_install_worker.RunningWorkerReplacedTest.test_a_kept_engine_still_replaces_the_worker_for_a_client_change (3.971s)
FORGEL_TEST_EVENT {"duration": 3.971446, "status": "passed", "test": "test_install_worker.RunningWorkerReplacedTest.test_a_kept_engine_still_replaces_the_worker_for_a_client_change", "type": "test_finish"}
running test_install_worker.RunningWorkerReplacedTest.test_a_strictly_newer_engine_replaces_the_worker_on_the_new_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.RunningWorkerReplacedTest.test_a_strictly_newer_engine_replaces_the_worker_on_the_new_version", "type": "test_start"}
passed test_install_worker.RunningWorkerReplacedTest.test_a_strictly_newer_engine_replaces_the_worker_on_the_new_version (4.895s)
FORGEL_TEST_EVENT {"duration": 4.895058, "status": "passed", "test": "test_install_worker.RunningWorkerReplacedTest.test_a_strictly_newer_engine_replaces_the_worker_on_the_new_version", "type": "test_finish"}
running test_install_worker.RunningWorkerReplacedTest.test_an_absent_engine_still_replaces_the_earlier_workers_copy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.RunningWorkerReplacedTest.test_an_absent_engine_still_replaces_the_earlier_workers_copy", "type": "test_start"}
passed test_install_worker.RunningWorkerReplacedTest.test_an_absent_engine_still_replaces_the_earlier_workers_copy (4.698s)
FORGEL_TEST_EVENT {"duration": 4.698029, "status": "passed", "test": "test_install_worker.RunningWorkerReplacedTest.test_an_absent_engine_still_replaces_the_earlier_workers_copy", "type": "test_finish"}
running test_install_worker.StubbornWorkerTest.test_a_stop_that_leaves_the_worker_running_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.StubbornWorkerTest.test_a_stop_that_leaves_the_worker_running_fails_the_run", "type": "test_start"}
passed test_install_worker.StubbornWorkerTest.test_a_stop_that_leaves_the_worker_running_fails_the_run (4.570s)
FORGEL_TEST_EVENT {"duration": 4.569938, "status": "passed", "test": "test_install_worker.StubbornWorkerTest.test_a_stop_that_leaves_the_worker_running_fails_the_run", "type": "test_finish"}
running test_install_worker.StubbornWorkerTest.test_a_worker_that_cannot_be_ended_fails_with_the_next_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.StubbornWorkerTest.test_a_worker_that_cannot_be_ended_fails_with_the_next_action", "type": "test_start"}
passed test_install_worker.StubbornWorkerTest.test_a_worker_that_cannot_be_ended_fails_with_the_next_action (4.471s)
FORGEL_TEST_EVENT {"duration": 4.471215, "status": "passed", "test": "test_install_worker.StubbornWorkerTest.test_a_worker_that_cannot_be_ended_fails_with_the_next_action", "type": "test_finish"}
running test_install_worker.StubbornWorkerTest.test_a_worker_that_ignores_a_polite_stop_is_replaced_in_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_install_worker.StubbornWorkerTest.test_a_worker_that_ignores_a_polite_stop_is_replaced_in_time", "type": "test_start"}
passed test_install_worker.StubbornWorkerTest.test_a_worker_that_ignores_a_polite_stop_is_replaced_in_time (7.079s)
FORGEL_TEST_EVENT {"duration": 7.079469, "status": "passed", "test": "test_install_worker.StubbornWorkerTest.test_a_worker_that_ignores_a_polite_stop_is_replaced_in_time", "type": "test_finish"}
running test_interactive.BareStartTest.test_help_still_prints_help
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.BareStartTest.test_help_still_prints_help", "type": "test_start"}
passed test_interactive.BareStartTest.test_help_still_prints_help (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054298, "status": "passed", "test": "test_interactive.BareStartTest.test_help_still_prints_help", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.BareStartTest.test_no_arguments_shows_a_prompt_and_keeps_the_session_open", "type": "test_start"}
running test_interactive.BareStartTest.test_no_arguments_shows_a_prompt_and_keeps_the_session_open
passed test_interactive.BareStartTest.test_no_arguments_shows_a_prompt_and_keeps_the_session_open (0.384s)
FORGEL_TEST_EVENT {"duration": 0.384088, "status": "passed", "test": "test_interactive.BareStartTest.test_no_arguments_shows_a_prompt_and_keeps_the_session_open", "type": "test_finish"}
running test_interactive.EngineTroubleTest.test_a_missing_engine_keeps_the_session_open_and_accepting_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.EngineTroubleTest.test_a_missing_engine_keeps_the_session_open_and_accepting_input", "type": "test_start"}
passed test_interactive.EngineTroubleTest.test_a_missing_engine_keeps_the_session_open_and_accepting_input (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055104, "status": "passed", "test": "test_interactive.EngineTroubleTest.test_a_missing_engine_keeps_the_session_open_and_accepting_input", "type": "test_finish"}
running test_interactive.EngineTroubleTest.test_a_too_old_engine_keeps_the_session_open_and_accepting_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.EngineTroubleTest.test_a_too_old_engine_keeps_the_session_open_and_accepting_input", "type": "test_start"}
passed test_interactive.EngineTroubleTest.test_a_too_old_engine_keeps_the_session_open_and_accepting_input (0.411s)
FORGEL_TEST_EVENT {"duration": 0.411127, "status": "passed", "test": "test_interactive.EngineTroubleTest.test_a_too_old_engine_keeps_the_session_open_and_accepting_input", "type": "test_finish"}
running test_interactive.FailureTest.test_a_failure_shows_the_cause_and_the_next_step
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.FailureTest.test_a_failure_shows_the_cause_and_the_next_step", "type": "test_start"}
passed test_interactive.FailureTest.test_a_failure_shows_the_cause_and_the_next_step (0.335s)
FORGEL_TEST_EVENT {"duration": 0.335101, "status": "passed", "test": "test_interactive.FailureTest.test_a_failure_shows_the_cause_and_the_next_step", "type": "test_finish"}
running test_interactive.FailureTest.test_the_session_stays_usable_after_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.FailureTest.test_the_session_stays_usable_after_a_failure", "type": "test_start"}
passed test_interactive.FailureTest.test_the_session_stays_usable_after_a_failure (0.344s)
FORGEL_TEST_EVENT {"duration": 0.344192, "status": "passed", "test": "test_interactive.FailureTest.test_the_session_stays_usable_after_a_failure", "type": "test_finish"}
running test_interactive.LanguageTest.test_a_russian_message_gets_a_russian_reply
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.LanguageTest.test_a_russian_message_gets_a_russian_reply", "type": "test_start"}
passed test_interactive.LanguageTest.test_a_russian_message_gets_a_russian_reply (0.345s)
FORGEL_TEST_EVENT {"duration": 0.344784, "status": "passed", "test": "test_interactive.LanguageTest.test_a_russian_message_gets_a_russian_reply", "type": "test_finish"}
running test_interactive.LanguageTest.test_leaving_in_russian_ends_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.LanguageTest.test_leaving_in_russian_ends_the_session", "type": "test_start"}
passed test_interactive.LanguageTest.test_leaving_in_russian_ends_the_session (0.337s)
FORGEL_TEST_EVENT {"duration": 0.336515, "status": "passed", "test": "test_interactive.LanguageTest.test_leaving_in_russian_ends_the_session", "type": "test_finish"}
running test_interactive.LeaveTest.test_leaving_ends_the_session_immediately
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.LeaveTest.test_leaving_ends_the_session_immediately", "type": "test_start"}
passed test_interactive.LeaveTest.test_leaving_ends_the_session_immediately (0.332s)
FORGEL_TEST_EVENT {"duration": 0.331845, "status": "passed", "test": "test_interactive.LeaveTest.test_leaving_ends_the_session_immediately", "type": "test_finish"}
running test_interactive.LeaveTest.test_no_request_continues_after_leaving
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.LeaveTest.test_no_request_continues_after_leaving", "type": "test_start"}
passed test_interactive.LeaveTest.test_no_request_continues_after_leaving (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053037, "status": "passed", "test": "test_interactive.LeaveTest.test_no_request_continues_after_leaving", "type": "test_finish"}
running test_interactive.LeaveTest.test_the_end_of_input_ends_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.LeaveTest.test_the_end_of_input_ends_the_session", "type": "test_start"}
passed test_interactive.LeaveTest.test_the_end_of_input_ends_the_session (0.336s)
FORGEL_TEST_EVENT {"duration": 0.336194, "status": "passed", "test": "test_interactive.LeaveTest.test_the_end_of_input_ends_the_session", "type": "test_finish"}
running test_interactive.OneShotUnchangedTest.test_one_shot_output_and_exit_status_are_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OneShotUnchangedTest.test_one_shot_output_and_exit_status_are_unchanged", "type": "test_start"}
passed test_interactive.OneShotUnchangedTest.test_one_shot_output_and_exit_status_are_unchanged (0.331s)
FORGEL_TEST_EVENT {"duration": 0.331258, "status": "passed", "test": "test_interactive.OneShotUnchangedTest.test_one_shot_output_and_exit_status_are_unchanged", "type": "test_finish"}
running test_interactive.OneShotUnchangedTest.test_the_machine_readable_form_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OneShotUnchangedTest.test_the_machine_readable_form_is_unchanged", "type": "test_start"}
passed test_interactive.OneShotUnchangedTest.test_the_machine_readable_form_is_unchanged (0.332s)
FORGEL_TEST_EVENT {"duration": 0.331516, "status": "passed", "test": "test_interactive.OneShotUnchangedTest.test_the_machine_readable_form_is_unchanged", "type": "test_finish"}
running test_interactive.OrdinaryTextTest.test_a_send_back_without_remarks_is_sent_to_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OrdinaryTextTest.test_a_send_back_without_remarks_is_sent_to_the_engine", "type": "test_start"}
passed test_interactive.OrdinaryTextTest.test_a_send_back_without_remarks_is_sent_to_the_engine (0.338s)
FORGEL_TEST_EVENT {"duration": 0.337781, "status": "passed", "test": "test_interactive.OrdinaryTextTest.test_a_send_back_without_remarks_is_sent_to_the_engine", "type": "test_finish"}
running test_interactive.OrdinaryTextTest.test_a_task_without_an_action_is_sent_to_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OrdinaryTextTest.test_a_task_without_an_action_is_sent_to_the_engine", "type": "test_start"}
passed test_interactive.OrdinaryTextTest.test_a_task_without_an_action_is_sent_to_the_engine (0.341s)
FORGEL_TEST_EVENT {"duration": 0.341238, "status": "passed", "test": "test_interactive.OrdinaryTextTest.test_a_task_without_an_action_is_sent_to_the_engine", "type": "test_finish"}
running test_interactive.OrdinaryTextTest.test_an_action_without_a_task_is_sent_to_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OrdinaryTextTest.test_an_action_without_a_task_is_sent_to_the_engine", "type": "test_start"}
passed test_interactive.OrdinaryTextTest.test_an_action_without_a_task_is_sent_to_the_engine (0.376s)
FORGEL_TEST_EVENT {"duration": 0.37645, "status": "passed", "test": "test_interactive.OrdinaryTextTest.test_an_action_without_a_task_is_sent_to_the_engine", "type": "test_finish"}
running test_interactive.OrdinaryTextTest.test_an_ambiguous_request_performs_no_local_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OrdinaryTextTest.test_an_ambiguous_request_performs_no_local_action", "type": "test_start"}
passed test_interactive.OrdinaryTextTest.test_an_ambiguous_request_performs_no_local_action (0.338s)
FORGEL_TEST_EVENT {"duration": 0.337738, "status": "passed", "test": "test_interactive.OrdinaryTextTest.test_an_ambiguous_request_performs_no_local_action", "type": "test_finish"}
running test_interactive.OrdinaryTextTest.test_several_matching_actions_reach_the_engine_as_a_model_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.OrdinaryTextTest.test_several_matching_actions_reach_the_engine_as_a_model_request", "type": "test_start"}
passed test_interactive.OrdinaryTextTest.test_several_matching_actions_reach_the_engine_as_a_model_request (0.340s)
FORGEL_TEST_EVENT {"duration": 0.340046, "status": "passed", "test": "test_interactive.OrdinaryTextTest.test_several_matching_actions_reach_the_engine_as_a_model_request", "type": "test_finish"}
running test_interactive.ResolveTest.test_a_plain_sentence_is_a_free_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.ResolveTest.test_a_plain_sentence_is_a_free_request", "type": "test_start"}
passed test_interactive.ResolveTest.test_a_plain_sentence_is_a_free_request (0.000s)
running test_interactive.ResolveTest.test_former_client_actions_are_free_requests_unaltered
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "test_interactive.ResolveTest.test_a_plain_sentence_is_a_free_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.ResolveTest.test_former_client_actions_are_free_requests_unaltered", "type": "test_start"}
passed test_interactive.ResolveTest.test_former_client_actions_are_free_requests_unaltered (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000197, "status": "passed", "test": "test_interactive.ResolveTest.test_former_client_actions_are_free_requests_unaltered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.ResolveTest.test_leaving_is_recognised", "type": "test_start"}
running test_interactive.ResolveTest.test_leaving_is_recognised
passed test_interactive.ResolveTest.test_leaving_is_recognised (0.000s)
running test_interactive.ResolveTest.test_other_requests_stay_free_text
FORGEL_TEST_EVENT {"duration": 0.000205, "status": "passed", "test": "test_interactive.ResolveTest.test_leaving_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.ResolveTest.test_other_requests_stay_free_text", "type": "test_start"}
passed test_interactive.ResolveTest.test_other_requests_stay_free_text (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000127, "status": "passed", "test": "test_interactive.ResolveTest.test_other_requests_stay_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SecretTest.test_a_secret_never_reaches_the_screen", "type": "test_start"}
running test_interactive.SecretTest.test_a_secret_never_reaches_the_screen
passed test_interactive.SecretTest.test_a_secret_never_reaches_the_screen (0.386s)
FORGEL_TEST_EVENT {"duration": 0.386192, "status": "passed", "test": "test_interactive.SecretTest.test_a_secret_never_reaches_the_screen", "type": "test_finish"}
running test_interactive.SecretTest.test_a_whole_failure_notice_keeps_its_identifier
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SecretTest.test_a_whole_failure_notice_keeps_its_identifier", "type": "test_start"}
passed test_interactive.SecretTest.test_a_whole_failure_notice_keeps_its_identifier (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055811, "status": "passed", "test": "test_interactive.SecretTest.test_a_whole_failure_notice_keeps_its_identifier", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SecretTest.test_an_identifier_is_not_mistaken_for_key_material", "type": "test_start"}
running test_interactive.SecretTest.test_an_identifier_is_not_mistaken_for_key_material
passed test_interactive.SecretTest.test_an_identifier_is_not_mistaken_for_key_material (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053652, "status": "passed", "test": "test_interactive.SecretTest.test_an_identifier_is_not_mistaken_for_key_material", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SecretTest.test_key_material_is_redacted", "type": "test_start"}
running test_interactive.SecretTest.test_key_material_is_redacted
passed test_interactive.SecretTest.test_key_material_is_redacted (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054537, "status": "passed", "test": "test_interactive.SecretTest.test_key_material_is_redacted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SecretTest.test_no_key_material_is_kept_in_the_conversation", "type": "test_start"}
running test_interactive.SecretTest.test_no_key_material_is_kept_in_the_conversation
passed test_interactive.SecretTest.test_no_key_material_is_kept_in_the_conversation (0.342s)
FORGEL_TEST_EVENT {"duration": 0.342328, "status": "passed", "test": "test_interactive.SecretTest.test_no_key_material_is_kept_in_the_conversation", "type": "test_finish"}
running test_interactive.SensitiveTest.test_a_request_is_sent_to_the_engine_as_free_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SensitiveTest.test_a_request_is_sent_to_the_engine_as_free_text", "type": "test_start"}
passed test_interactive.SensitiveTest.test_a_request_is_sent_to_the_engine_as_free_text (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054124, "status": "passed", "test": "test_interactive.SensitiveTest.test_a_request_is_sent_to_the_engine_as_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_a_phrase_is_answered_and_the_session_stays_open", "type": "test_start"}
running test_interactive.SessionFlowTest.test_a_phrase_is_answered_and_the_session_stays_open
passed test_interactive.SessionFlowTest.test_a_phrase_is_answered_and_the_session_stays_open (0.365s)
FORGEL_TEST_EVENT {"duration": 0.364599, "status": "passed", "test": "test_interactive.SessionFlowTest.test_a_phrase_is_answered_and_the_session_stays_open", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_a_project_selected_by_an_earlier_session_is_not_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_a_project_selected_by_an_earlier_session_is_not_shown", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_a_project_selected_by_an_earlier_session_is_not_shown (0.340s)
FORGEL_TEST_EVENT {"duration": 0.340013, "status": "passed", "test": "test_interactive.SessionFlowTest.test_a_project_selected_by_an_earlier_session_is_not_shown", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_a_refused_switch_keeps_the_previous_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_a_refused_switch_keeps_the_previous_project", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_a_refused_switch_keeps_the_previous_project (0.057s)
running test_interactive.SessionFlowTest.test_a_resume_the_engine_refuses_keeps_the_session_usable
FORGEL_TEST_EVENT {"duration": 0.056582, "status": "passed", "test": "test_interactive.SessionFlowTest.test_a_refused_switch_keeps_the_previous_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_a_resume_the_engine_refuses_keeps_the_session_usable", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_a_resume_the_engine_refuses_keeps_the_session_usable (0.340s)
FORGEL_TEST_EVENT {"duration": 0.339595, "status": "passed", "test": "test_interactive.SessionFlowTest.test_a_resume_the_engine_refuses_keeps_the_session_usable", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_a_task_is_shown_with_its_title_and_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_a_task_is_shown_with_its_title_and_state", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_a_task_is_shown_with_its_title_and_state (0.343s)
FORGEL_TEST_EVENT {"duration": 0.34338, "status": "passed", "test": "test_interactive.SessionFlowTest.test_a_task_is_shown_with_its_title_and_state", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_action_words_with_task_ids_reach_the_engine_as_model_requests
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_action_words_with_task_ids_reach_the_engine_as_model_requests", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_action_words_with_task_ids_reach_the_engine_as_model_requests (0.344s)
FORGEL_TEST_EVENT {"duration": 0.343614, "status": "passed", "test": "test_interactive.SessionFlowTest.test_action_words_with_task_ids_reach_the_engine_as_model_requests", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_goal_words_reach_the_engine_as_a_model_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_goal_words_reach_the_engine_as_a_model_request", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_goal_words_reach_the_engine_as_a_model_request (0.338s)
FORGEL_TEST_EVENT {"duration": 0.338011, "status": "passed", "test": "test_interactive.SessionFlowTest.test_goal_words_reach_the_engine_as_a_model_request", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_resume_after_a_project_is_selected_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_resume_after_a_project_is_selected_is_accepted", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_resume_after_a_project_is_selected_is_accepted (0.339s)
FORGEL_TEST_EVENT {"duration": 0.339423, "status": "passed", "test": "test_interactive.SessionFlowTest.test_resume_after_a_project_is_selected_is_accepted", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_retry_pause_and_resume_words_reach_the_engine_as_model_requests
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_retry_pause_and_resume_words_reach_the_engine_as_model_requests", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_retry_pause_and_resume_words_reach_the_engine_as_model_requests (0.369s)
FORGEL_TEST_EVENT {"duration": 0.368754, "status": "passed", "test": "test_interactive.SessionFlowTest.test_retry_pause_and_resume_words_reach_the_engine_as_model_requests", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_switching_project_applies_to_later_requests
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_switching_project_applies_to_later_requests", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_switching_project_applies_to_later_requests (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062644, "status": "passed", "test": "test_interactive.SessionFlowTest.test_switching_project_applies_to_later_requests", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_task_action_words_after_a_selected_project_name_it", "type": "test_start"}
running test_interactive.SessionFlowTest.test_task_action_words_after_a_selected_project_name_it
passed test_interactive.SessionFlowTest.test_task_action_words_after_a_selected_project_name_it (0.366s)
FORGEL_TEST_EVENT {"duration": 0.365534, "status": "passed", "test": "test_interactive.SessionFlowTest.test_task_action_words_after_a_selected_project_name_it", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_task_and_release_state_are_read_when_the_session_opens
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_task_and_release_state_are_read_when_the_session_opens", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_task_and_release_state_are_read_when_the_session_opens (0.340s)
FORGEL_TEST_EVENT {"duration": 0.340231, "status": "passed", "test": "test_interactive.SessionFlowTest.test_task_and_release_state_are_read_when_the_session_opens", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_the_project_of_the_place_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_the_project_of_the_place_is_shown", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_the_project_of_the_place_is_shown (0.331s)
FORGEL_TEST_EVENT {"duration": 0.331031, "status": "passed", "test": "test_interactive.SessionFlowTest.test_the_project_of_the_place_is_shown", "type": "test_finish"}
running test_interactive.SessionFlowTest.test_the_state_after_resume_is_read_for_the_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.SessionFlowTest.test_the_state_after_resume_is_read_for_the_selected_project", "type": "test_start"}
passed test_interactive.SessionFlowTest.test_the_state_after_resume_is_read_for_the_selected_project (0.339s)
FORGEL_TEST_EVENT {"duration": 0.338813, "status": "passed", "test": "test_interactive.SessionFlowTest.test_the_state_after_resume_is_read_for_the_selected_project", "type": "test_finish"}
running test_interactive.ThinClientTest.test_the_session_does_not_call_a_model_or_read_project_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_interactive.ThinClientTest.test_the_session_does_not_call_a_model_or_read_project_files", "type": "test_start"}
passed test_interactive.ThinClientTest.test_the_session_does_not_call_a_model_or_read_project_files (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003466, "status": "passed", "test": "test_interactive.ThinClientTest.test_the_session_does_not_call_a_model_or_read_project_files", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_start"}
running test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it
passed test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066885, "status": "passed", "test": "test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_start"}
running test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean
passed test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061288, "status": "passed", "test": "test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_start"}
running test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity
passed test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068889, "status": "passed", "test": "test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_finish"}
running test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_start"}
passed test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry (0.077s)
FORGEL_TEST_EVENT {"duration": 0.077146, "status": "passed", "test": "test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_start"}
running test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing
passed test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing (3.560s)
FORGEL_TEST_EVENT {"duration": 3.559742, "status": "passed", "test": "test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_finish"}
running test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_start"}
passed test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay (2.495s)
FORGEL_TEST_EVENT {"duration": 2.494714, "status": "passed", "test": "test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_finish"}
running test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first", "type": "test_start"}
passed test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first (3.398s)
FORGEL_TEST_EVENT {"duration": 3.397824, "status": "passed", "test": "test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive", "type": "test_start"}
running test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive
passed test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive (3.195s)
FORGEL_TEST_EVENT {"duration": 3.195092, "status": "passed", "test": "test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order", "type": "test_start"}
running test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order
passed test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order (3.100s)
FORGEL_TEST_EVENT {"duration": 3.100288, "status": "passed", "test": "test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries", "type": "test_start"}
running test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries
passed test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries (2.791s)
FORGEL_TEST_EVENT {"duration": 2.790607, "status": "passed", "test": "test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries", "type": "test_finish"}
running test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_start"}
passed test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged (2.464s)
FORGEL_TEST_EVENT {"duration": 2.463912, "status": "passed", "test": "test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_start"}
running test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs
passed test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs (2.479s)
FORGEL_TEST_EVENT {"duration": 2.479343, "status": "passed", "test": "test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_finish"}
running test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_start"}
passed test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing (2.473s)
FORGEL_TEST_EVENT {"duration": 2.473233, "status": "passed", "test": "test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_start"}
running test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown
passed test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown (1.271s)
FORGEL_TEST_EVENT {"duration": 1.271057, "status": "passed", "test": "test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_start"}
running test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves
passed test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves (2.485s)
FORGEL_TEST_EVENT {"duration": 2.485142, "status": "passed", "test": "test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_start"}
running test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives
passed test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives (2.485s)
FORGEL_TEST_EVENT {"duration": 2.484571, "status": "passed", "test": "test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_start"}
running test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it
passed test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it (2.484s)
FORGEL_TEST_EVENT {"duration": 2.484344, "status": "passed", "test": "test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_start"}
running test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work
passed test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work (2.487s)
FORGEL_TEST_EVENT {"duration": 2.487219, "status": "passed", "test": "test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_start"}
running test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached
passed test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached (2.480s)
FORGEL_TEST_EVENT {"duration": 2.479525, "status": "passed", "test": "test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_finish"}
running test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_start"}
passed test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached (0.000s)
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_start"}
running test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display
passed test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_start"}
running test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_start"}
passed test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own (0.000s)
running test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached
passed test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached (0.000s)
running test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
passed test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated (0.000s)
running test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it
passed test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it (0.000s)
running test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language
passed test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
running test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_start"}
passed test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work (0.000s)
running test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_start"}
passed test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it (2.498s)
FORGEL_TEST_EVENT {"duration": 2.498046, "status": "passed", "test": "test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_start"}
running test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome
passed test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome (3.702s)
FORGEL_TEST_EVENT {"duration": 3.702444, "status": "passed", "test": "test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_start"}
running test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed
passed test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed (1.273s)
FORGEL_TEST_EVENT {"duration": 1.273376, "status": "passed", "test": "test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_start"}
running test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted
passed test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted (20.360s)
FORGEL_TEST_EVENT {"duration": 20.36044, "status": "passed", "test": "test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_finish"}
running test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_start"}
passed test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000204, "status": "passed", "test": "test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_start"}
running test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are
passed test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are (2.480s)
FORGEL_TEST_EVENT {"duration": 2.480463, "status": "passed", "test": "test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
running test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
passed test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (2.472s)
FORGEL_TEST_EVENT {"duration": 2.472392, "status": "passed", "test": "test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
running test_localization.DetectionTest.test_a_french_elision_is_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.DetectionTest.test_a_french_elision_is_recognised", "type": "test_start"}
passed test_localization.DetectionTest.test_a_french_elision_is_recognised (0.000s)
running test_localization.DetectionTest.test_a_fresh_session_starts_in_english
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "test_localization.DetectionTest.test_a_french_elision_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.DetectionTest.test_a_fresh_session_starts_in_english", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "test_localization.DetectionTest.test_a_fresh_session_starts_in_english", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.DetectionTest.test_a_message_without_a_signal_keeps_the_current_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "test_localization.DetectionTest.test_a_message_without_a_signal_keeps_the_current_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.DetectionTest.test_diacritics_case_and_whitespace_carry_no_meaning", "type": "test_start"}
passed test_localization.DetectionTest.test_a_fresh_session_starts_in_english (0.000s)
running test_localization.DetectionTest.test_a_message_without_a_signal_keeps_the_current_language
passed test_localization.DetectionTest.test_a_message_without_a_signal_keeps_the_current_language (0.000s)
running test_localization.DetectionTest.test_diacritics_case_and_whitespace_carry_no_meaning
passed test_localization.DetectionTest.test_diacritics_case_and_whitespace_carry_no_meaning (0.000s)
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "test_localization.DetectionTest.test_diacritics_case_and_whitespace_carry_no_meaning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.DetectionTest.test_each_language_is_recognised", "type": "test_start"}
running test_localization.DetectionTest.test_each_language_is_recognised
passed test_localization.DetectionTest.test_each_language_is_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "test_localization.DetectionTest.test_each_language_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.FailureFramingTest.test_a_french_failure_is_framed_in_french_and_quotes_the_engine", "type": "test_start"}
running test_localization.FailureFramingTest.test_a_french_failure_is_framed_in_french_and_quotes_the_engine
passed test_localization.FailureFramingTest.test_a_french_failure_is_framed_in_french_and_quotes_the_engine (0.427s)
FORGEL_TEST_EVENT {"duration": 0.427337, "status": "passed", "test": "test_localization.FailureFramingTest.test_a_french_failure_is_framed_in_french_and_quotes_the_engine", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_a_french_message_composes_every_sentence_in_french
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_a_french_message_composes_every_sentence_in_french", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_a_french_message_composes_every_sentence_in_french (0.343s)
FORGEL_TEST_EVENT {"duration": 0.342732, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_a_french_message_composes_every_sentence_in_french", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_a_later_message_in_another_language_moves_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_a_later_message_in_another_language_moves_the_session", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_a_later_message_in_another_language_moves_the_session (0.357s)
FORGEL_TEST_EVENT {"duration": 0.357234, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_a_later_message_in_another_language_moves_the_session", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_a_message_without_letters_keeps_the_current_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_a_message_without_letters_keeps_the_current_language", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_a_message_without_letters_keeps_the_current_language (0.344s)
FORGEL_TEST_EVENT {"duration": 0.34399, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_a_message_without_letters_keeps_the_current_language", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_a_russian_message_reaches_the_engine_unaltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_a_russian_message_reaches_the_engine_unaltered", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_a_russian_message_reaches_the_engine_unaltered (0.341s)
FORGEL_TEST_EVENT {"duration": 0.341334, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_a_russian_message_reaches_the_engine_unaltered", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_a_spanish_message_composes_every_sentence_in_spanish
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_a_spanish_message_composes_every_sentence_in_spanish", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_a_spanish_message_composes_every_sentence_in_spanish (0.345s)
FORGEL_TEST_EVENT {"duration": 0.345449, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_a_spanish_message_composes_every_sentence_in_spanish", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_an_english_message_keeps_every_sentence_english
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_an_english_message_keeps_every_sentence_english", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_an_english_message_keeps_every_sentence_english (0.352s)
FORGEL_TEST_EVENT {"duration": 0.352127, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_an_english_message_keeps_every_sentence_english", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_engine_values_are_shown_as_the_engine_reported_them
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_engine_values_are_shown_as_the_engine_reported_them", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_engine_values_are_shown_as_the_engine_reported_them (0.347s)
FORGEL_TEST_EVENT {"duration": 0.347067, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_engine_values_are_shown_as_the_engine_reported_them", "type": "test_finish"}
running test_localization.OwnerLanguageTest.test_following_replies_stay_in_the_signalled_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.OwnerLanguageTest.test_following_replies_stay_in_the_signalled_language", "type": "test_start"}
passed test_localization.OwnerLanguageTest.test_following_replies_stay_in_the_signalled_language (0.370s)
FORGEL_TEST_EVENT {"duration": 0.370329, "status": "passed", "test": "test_localization.OwnerLanguageTest.test_following_replies_stay_in_the_signalled_language", "type": "test_finish"}
running test_localization.SensitiveDetectionTest.test_such_requests_are_free_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.SensitiveDetectionTest.test_such_requests_are_free_text", "type": "test_start"}
passed test_localization.SensitiveDetectionTest.test_such_requests_are_free_text (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000307, "status": "passed", "test": "test_localization.SensitiveDetectionTest.test_such_requests_are_free_text", "type": "test_finish"}
running test_localization.WordingSetTest.test_a_missing_language_is_never_filled_from_another
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.WordingSetTest.test_a_missing_language_is_never_filled_from_another", "type": "test_start"}
passed test_localization.WordingSetTest.test_a_missing_language_is_never_filled_from_another (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000752, "status": "passed", "test": "test_localization.WordingSetTest.test_a_missing_language_is_never_filled_from_another", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_localization.WordingSetTest.test_the_four_languages_carry_the_same_sentences", "type": "test_start"}
running test_localization.WordingSetTest.test_the_four_languages_carry_the_same_sentences
passed test_localization.WordingSetTest.test_the_four_languages_carry_the_same_sentences (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000634, "status": "passed", "test": "test_localization.WordingSetTest.test_the_four_languages_carry_the_same_sentences", "type": "test_finish"}
running test_markup.ArrivingChangeTest.test_a_change_is_drawn_as_a_diff_from_the_fence_that_opens_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.ArrivingChangeTest.test_a_change_is_drawn_as_a_diff_from_the_fence_that_opens_it", "type": "test_start"}
passed test_markup.ArrivingChangeTest.test_a_change_is_drawn_as_a_diff_from_the_fence_that_opens_it (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005292, "status": "passed", "test": "test_markup.ArrivingChangeTest.test_a_change_is_drawn_as_a_diff_from_the_fence_that_opens_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.ArrivingChangeTest.test_a_settled_change_is_drawn_as_the_completed_answer", "type": "test_start"}
running test_markup.ArrivingChangeTest.test_a_settled_change_is_drawn_as_the_completed_answer
passed test_markup.ArrivingChangeTest.test_a_settled_change_is_drawn_as_the_completed_answer (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001316, "status": "passed", "test": "test_markup.ArrivingChangeTest.test_a_settled_change_is_drawn_as_the_completed_answer", "type": "test_finish"}
running test_markup.ArrivingChangeTest.test_the_files_name_never_changes_once_it_is_drawn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.ArrivingChangeTest.test_the_files_name_never_changes_once_it_is_drawn", "type": "test_start"}
passed test_markup.ArrivingChangeTest.test_the_files_name_never_changes_once_it_is_drawn (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000522, "status": "passed", "test": "test_markup.ArrivingChangeTest.test_the_files_name_never_changes_once_it_is_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.ArrivingChangeTest.test_the_lines_that_arrived_never_change_once_they_are_drawn", "type": "test_start"}
running test_markup.ArrivingChangeTest.test_the_lines_that_arrived_never_change_once_they_are_drawn
passed test_markup.ArrivingChangeTest.test_the_lines_that_arrived_never_change_once_they_are_drawn (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000696, "status": "passed", "test": "test_markup.ArrivingChangeTest.test_the_lines_that_arrived_never_change_once_they_are_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CodeBlockTest.test_a_declared_language_tells_its_tokens_apart", "type": "test_start"}
running test_markup.CodeBlockTest.test_a_declared_language_tells_its_tokens_apart
passed test_markup.CodeBlockTest.test_a_declared_language_tells_its_tokens_apart (0.000s)
running test_markup.CodeBlockTest.test_an_undeclared_language_is_a_delimited_block
FORGEL_TEST_EVENT {"duration": 0.000214, "status": "passed", "test": "test_markup.CodeBlockTest.test_a_declared_language_tells_its_tokens_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CodeBlockTest.test_an_undeclared_language_is_a_delimited_block", "type": "test_start"}
passed test_markup.CodeBlockTest.test_an_undeclared_language_is_a_delimited_block (0.000s)
running test_markup.CodeBlockTest.test_an_unknown_language_is_a_delimited_block_without_colour
passed test_markup.CodeBlockTest.test_an_unknown_language_is_a_delimited_block_without_colour (0.000s)
running test_markup.CodeBlockTest.test_the_code_itself_is_unchanged
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "test_markup.CodeBlockTest.test_an_undeclared_language_is_a_delimited_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CodeBlockTest.test_an_unknown_language_is_a_delimited_block_without_colour", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "test_markup.CodeBlockTest.test_an_unknown_language_is_a_delimited_block_without_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CodeBlockTest.test_the_code_itself_is_unchanged", "type": "test_start"}
passed test_markup.CodeBlockTest.test_the_code_itself_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000236, "status": "passed", "test": "test_markup.CodeBlockTest.test_the_code_itself_is_unchanged", "type": "test_finish"}
running test_markup.CompletedReplyTest.test_a_table_keeps_its_rows_and_marks_its_header
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompletedReplyTest.test_a_table_keeps_its_rows_and_marks_its_header", "type": "test_start"}
passed test_markup.CompletedReplyTest.test_a_table_keeps_its_rows_and_marks_its_header (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000739, "status": "passed", "test": "test_markup.CompletedReplyTest.test_a_table_keeps_its_rows_and_marks_its_header", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompletedReplyTest.test_emphasis_and_inline_code_are_carried_by_styling", "type": "test_start"}
running test_markup.CompletedReplyTest.test_emphasis_and_inline_code_are_carried_by_styling
passed test_markup.CompletedReplyTest.test_emphasis_and_inline_code_are_carried_by_styling (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00067, "status": "passed", "test": "test_markup.CompletedReplyTest.test_emphasis_and_inline_code_are_carried_by_styling", "type": "test_finish"}
running test_markup.CompletedReplyTest.test_every_word_is_shown_once_in_its_own_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompletedReplyTest.test_every_word_is_shown_once_in_its_own_order", "type": "test_start"}
passed test_markup.CompletedReplyTest.test_every_word_is_shown_once_in_its_own_order (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000702, "status": "passed", "test": "test_markup.CompletedReplyTest.test_every_word_is_shown_once_in_its_own_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompletedReplyTest.test_no_construct_delimiter_is_shown", "type": "test_start"}
running test_markup.CompletedReplyTest.test_no_construct_delimiter_is_shown
passed test_markup.CompletedReplyTest.test_no_construct_delimiter_is_shown (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000578, "status": "passed", "test": "test_markup.CompletedReplyTest.test_no_construct_delimiter_is_shown", "type": "test_finish"}
running test_markup.CompletedReplyTest.test_the_structure_of_the_reply_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompletedReplyTest.test_the_structure_of_the_reply_is_shown", "type": "test_start"}
passed test_markup.CompletedReplyTest.test_the_structure_of_the_reply_is_shown (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000549, "status": "passed", "test": "test_markup.CompletedReplyTest.test_the_structure_of_the_reply_is_shown", "type": "test_finish"}
running test_markup.CompositionPresentationTest.test_a_plain_surface_is_shown_the_text_it_was_written_as
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompositionPresentationTest.test_a_plain_surface_is_shown_the_text_it_was_written_as", "type": "test_start"}
passed test_markup.CompositionPresentationTest.test_a_plain_surface_is_shown_the_text_it_was_written_as (0.000s)
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "test_markup.CompositionPresentationTest.test_a_plain_surface_is_shown_the_text_it_was_written_as", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompositionPresentationTest.test_scrolling_back_keeps_an_earlier_answer_formatted", "type": "test_start"}
running test_markup.CompositionPresentationTest.test_scrolling_back_keeps_an_earlier_answer_formatted
passed test_markup.CompositionPresentationTest.test_scrolling_back_keeps_an_earlier_answer_formatted (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000328, "status": "passed", "test": "test_markup.CompositionPresentationTest.test_scrolling_back_keeps_an_earlier_answer_formatted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompositionPresentationTest.test_the_answer_is_read_as_its_constructs", "type": "test_start"}
running test_markup.CompositionPresentationTest.test_the_answer_is_read_as_its_constructs
passed test_markup.CompositionPresentationTest.test_the_answer_is_read_as_its_constructs (0.000s)
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "test_markup.CompositionPresentationTest.test_the_answer_is_read_as_its_constructs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.CompositionPresentationTest.test_the_sessions_own_wording_is_never_read_as_markup", "type": "test_start"}
running test_markup.CompositionPresentationTest.test_the_sessions_own_wording_is_never_read_as_markup
passed test_markup.CompositionPresentationTest.test_the_sessions_own_wording_is_never_read_as_markup (0.000s)
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "test_markup.CompositionPresentationTest.test_the_sessions_own_wording_is_never_read_as_markup", "type": "test_finish"}
running test_markup.FileChangeTest.test_a_block_that_declares_itself_a_change_is_a_diff
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_block_that_declares_itself_a_change_is_a_diff", "type": "test_start"}
passed test_markup.FileChangeTest.test_a_block_that_declares_itself_a_change_is_a_diff (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000295, "status": "passed", "test": "test_markup.FileChangeTest.test_a_block_that_declares_itself_a_change_is_a_diff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_change_in_a_quote_is_drawn_inside_the_quote", "type": "test_start"}
running test_markup.FileChangeTest.test_a_change_in_a_quote_is_drawn_inside_the_quote
passed test_markup.FileChangeTest.test_a_change_in_a_quote_is_drawn_inside_the_quote (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000148, "status": "passed", "test": "test_markup.FileChangeTest.test_a_change_in_a_quote_is_drawn_inside_the_quote", "type": "test_finish"}
running test_markup.FileChangeTest.test_a_change_in_an_answer_is_drawn_as_its_diff
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_change_in_an_answer_is_drawn_as_its_diff", "type": "test_start"}
passed test_markup.FileChangeTest.test_a_change_in_an_answer_is_drawn_as_its_diff (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "test_markup.FileChangeTest.test_a_change_in_an_answer_is_drawn_as_its_diff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_change_is_laid_out_again_for_a_new_width", "type": "test_start"}
running test_markup.FileChangeTest.test_a_change_is_laid_out_again_for_a_new_width
passed test_markup.FileChangeTest.test_a_change_is_laid_out_again_for_a_new_width (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000239, "status": "passed", "test": "test_markup.FileChangeTest.test_a_change_is_laid_out_again_for_a_new_width", "type": "test_finish"}
running test_markup.FileChangeTest.test_a_change_never_merges_into_the_prose_around_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_change_never_merges_into_the_prose_around_it", "type": "test_start"}
passed test_markup.FileChangeTest.test_a_change_never_merges_into_the_prose_around_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000169, "status": "passed", "test": "test_markup.FileChangeTest.test_a_change_never_merges_into_the_prose_around_it", "type": "test_finish"}
running test_markup.FileChangeTest.test_a_change_of_several_files_names_each_of_them
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_change_of_several_files_names_each_of_them", "type": "test_start"}
passed test_markup.FileChangeTest.test_a_change_of_several_files_names_each_of_them (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000156, "status": "passed", "test": "test_markup.FileChangeTest.test_a_change_of_several_files_names_each_of_them", "type": "test_finish"}
running test_markup.FileChangeTest.test_a_header_with_no_change_stays_as_it_was_written
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_header_with_no_change_stays_as_it_was_written", "type": "test_start"}
passed test_markup.FileChangeTest.test_a_header_with_no_change_stays_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00017, "status": "passed", "test": "test_markup.FileChangeTest.test_a_header_with_no_change_stays_as_it_was_written", "type": "test_finish"}
running test_markup.FileChangeTest.test_a_line_a_change_does_not_write_stays_as_written
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_line_a_change_does_not_write_stays_as_written", "type": "test_start"}
passed test_markup.FileChangeTest.test_a_line_a_change_does_not_write_stays_as_written (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000121, "status": "passed", "test": "test_markup.FileChangeTest.test_a_line_a_change_does_not_write_stays_as_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_line_wider_than_the_window_is_kept_whole", "type": "test_start"}
running test_markup.FileChangeTest.test_a_line_wider_than_the_window_is_kept_whole
passed test_markup.FileChangeTest.test_a_line_wider_than_the_window_is_kept_whole (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00021, "status": "passed", "test": "test_markup.FileChangeTest.test_a_line_wider_than_the_window_is_kept_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_new_file_is_named_by_the_name_it_gets", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "test_markup.FileChangeTest.test_a_new_file_is_named_by_the_name_it_gets", "type": "test_finish"}
running test_markup.FileChangeTest.test_a_new_file_is_named_by_the_name_it_gets
passed test_markup.FileChangeTest.test_a_new_file_is_named_by_the_name_it_gets (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_a_settled_change_stays_drawn_in_the_conversation", "type": "test_start"}
running test_markup.FileChangeTest.test_a_settled_change_stays_drawn_in_the_conversation
passed test_markup.FileChangeTest.test_a_settled_change_stays_drawn_in_the_conversation (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000201, "status": "passed", "test": "test_markup.FileChangeTest.test_a_settled_change_stays_drawn_in_the_conversation", "type": "test_finish"}
running test_markup.FileChangeTest.test_added_removed_and_kept_lines_are_told_apart_without_colour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_added_removed_and_kept_lines_are_told_apart_without_colour", "type": "test_start"}
passed test_markup.FileChangeTest.test_added_removed_and_kept_lines_are_told_apart_without_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000204, "status": "passed", "test": "test_markup.FileChangeTest.test_added_removed_and_kept_lines_are_told_apart_without_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_its_lines_keep_the_order_they_were_written_in", "type": "test_start"}
running test_markup.FileChangeTest.test_its_lines_keep_the_order_they_were_written_in
passed test_markup.FileChangeTest.test_its_lines_keep_the_order_they_were_written_in (0.000s)
running test_markup.FileChangeTest.test_the_content_of_every_line_is_what_the_answer_wrote
FORGEL_TEST_EVENT {"duration": 0.000152, "status": "passed", "test": "test_markup.FileChangeTest.test_its_lines_keep_the_order_they_were_written_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_the_content_of_every_line_is_what_the_answer_wrote", "type": "test_start"}
passed test_markup.FileChangeTest.test_the_content_of_every_line_is_what_the_answer_wrote (0.000s)
running test_markup.FileChangeTest.test_the_files_it_touches_are_named
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "test_markup.FileChangeTest.test_the_content_of_every_line_is_what_the_answer_wrote", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.FileChangeTest.test_the_files_it_touches_are_named", "type": "test_start"}
passed test_markup.FileChangeTest.test_the_files_it_touches_are_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000114, "status": "passed", "test": "test_markup.FileChangeTest.test_the_files_it_touches_are_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MalformedReplyTest.test_a_malformed_table_stays_as_it_was_written", "type": "test_start"}
running test_markup.MalformedReplyTest.test_a_malformed_table_stays_as_it_was_written
passed test_markup.MalformedReplyTest.test_a_malformed_table_stays_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000151, "status": "passed", "test": "test_markup.MalformedReplyTest.test_a_malformed_table_stays_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MalformedReplyTest.test_an_image_stays_as_it_was_written", "type": "test_start"}
running test_markup.MalformedReplyTest.test_an_image_stays_as_it_was_written
passed test_markup.MalformedReplyTest.test_an_image_stays_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "test_markup.MalformedReplyTest.test_an_image_stays_as_it_was_written", "type": "test_finish"}
running test_markup.MalformedReplyTest.test_an_unclosed_emphasis_stays_as_it_was_written
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MalformedReplyTest.test_an_unclosed_emphasis_stays_as_it_was_written", "type": "test_start"}
passed test_markup.MalformedReplyTest.test_an_unclosed_emphasis_stays_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "test_markup.MalformedReplyTest.test_an_unclosed_emphasis_stays_as_it_was_written", "type": "test_finish"}
running test_markup.MalformedReplyTest.test_an_unclosed_fence_is_shown_as_code_as_it_arrives
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MalformedReplyTest.test_an_unclosed_fence_is_shown_as_code_as_it_arrives", "type": "test_start"}
passed test_markup.MalformedReplyTest.test_an_unclosed_fence_is_shown_as_code_as_it_arrives (0.007s)
FORGEL_TEST_EVENT {"duration": 0.00667, "status": "passed", "test": "test_markup.MalformedReplyTest.test_an_unclosed_fence_is_shown_as_code_as_it_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MalformedReplyTest.test_an_unclosed_link_stays_as_it_was_written", "type": "test_start"}
running test_markup.MalformedReplyTest.test_an_unclosed_link_stays_as_it_was_written
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "test_markup.MalformedReplyTest.test_an_unclosed_link_stays_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MalformedReplyTest.test_an_unknown_construct_stays_as_it_was_written", "type": "test_start"}
passed test_markup.MalformedReplyTest.test_an_unclosed_link_stays_as_it_was_written (0.000s)
running test_markup.MalformedReplyTest.test_an_unknown_construct_stays_as_it_was_written
FORGEL_TEST_EVENT {"duration": 6.7e-05, "status": "passed", "test": "test_markup.MalformedReplyTest.test_an_unknown_construct_stays_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_code_span_keeps_its_content", "type": "test_start"}
passed test_markup.MalformedReplyTest.test_an_unknown_construct_stays_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_code_span_keeps_its_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_hash_inside_a_heading_is_text", "type": "test_start"}
running test_markup.MarkupReadingTest.test_a_code_span_keeps_its_content
passed test_markup.MarkupReadingTest.test_a_code_span_keeps_its_content (0.000s)
running test_markup.MarkupReadingTest.test_a_hash_inside_a_heading_is_text
passed test_markup.MarkupReadingTest.test_a_hash_inside_a_heading_is_text (0.000s)
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_hash_inside_a_heading_is_text", "type": "test_finish"}
running test_markup.MarkupReadingTest.test_a_heading_keeps_its_text_and_loses_only_its_marker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_heading_keeps_its_text_and_loses_only_its_marker", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_heading_keeps_its_text_and_loses_only_its_marker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_language_name_is_read_in_its_common_forms", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_language_name_is_read_in_its_common_forms", "type": "test_finish"}
passed test_markup.MarkupReadingTest.test_a_heading_keeps_its_text_and_loses_only_its_marker (0.000s)
running test_markup.MarkupReadingTest.test_a_language_name_is_read_in_its_common_forms
passed test_markup.MarkupReadingTest.test_a_language_name_is_read_in_its_common_forms (0.000s)
running test_markup.MarkupReadingTest.test_a_link_keeps_its_text_and_its_target
passed test_markup.MarkupReadingTest.test_a_link_keeps_its_text_and_its_target (0.000s)
running test_markup.MarkupReadingTest.test_a_list_keeps_its_numbers_and_its_nesting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_link_keeps_its_text_and_its_target", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.9e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_link_keeps_its_text_and_its_target", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_list_keeps_its_numbers_and_its_nesting", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_list_keeps_its_numbers_and_its_nesting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_a_quote_is_read_as_the_blocks_it_quotes", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_a_quote_is_read_as_the_blocks_it_quotes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_an_escaped_marker_is_text", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_an_escaped_marker_is_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_an_underscore_inside_a_word_is_part_of_the_word", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_an_underscore_inside_a_word_is_part_of_the_word", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_an_unknown_language_has_no_token_kinds", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.9e-05, "status": "passed", "test": "test_markup.MarkupReadingTest.test_an_unknown_language_has_no_token_kinds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.MarkupReadingTest.test_code_of_a_language_keeps_every_character_in_its_tokens", "type": "test_start"}
passed test_markup.MarkupReadingTest.test_a_list_keeps_its_numbers_and_its_nesting (0.000s)
running test_markup.MarkupReadingTest.test_a_quote_is_read_as_the_blocks_it_quotes
passed test_markup.MarkupReadingTest.test_a_quote_is_read_as_the_blocks_it_quotes (0.000s)
running test_markup.MarkupReadingTest.test_an_escaped_marker_is_text
passed test_markup.MarkupReadingTest.test_an_escaped_marker_is_text (0.000s)
running test_markup.MarkupReadingTest.test_an_underscore_inside_a_word_is_part_of_the_word
passed test_markup.MarkupReadingTest.test_an_underscore_inside_a_word_is_part_of_the_word (0.000s)
running test_markup.MarkupReadingTest.test_an_unknown_language_has_no_token_kinds
passed test_markup.MarkupReadingTest.test_an_unknown_language_has_no_token_kinds (0.000s)
running test_markup.MarkupReadingTest.test_code_of_a_language_keeps_every_character_in_its_tokens
passed test_markup.MarkupReadingTest.test_code_of_a_language_keeps_every_character_in_its_tokens (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000379, "status": "passed", "test": "test_markup.MarkupReadingTest.test_code_of_a_language_keeps_every_character_in_its_tokens", "type": "test_finish"}
running test_markup.StreamingTest.test_a_completed_construct_keeps_its_form_while_text_arrives
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.StreamingTest.test_a_completed_construct_keeps_its_form_while_text_arrives", "type": "test_start"}
passed test_markup.StreamingTest.test_a_completed_construct_keeps_its_form_while_text_arrives (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012351, "status": "passed", "test": "test_markup.StreamingTest.test_a_completed_construct_keeps_its_form_while_text_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.StreamingTest.test_a_settled_answer_is_the_formatted_completed_reply", "type": "test_start"}
running test_markup.StreamingTest.test_a_settled_answer_is_the_formatted_completed_reply
passed test_markup.StreamingTest.test_a_settled_answer_is_the_formatted_completed_reply (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002278, "status": "passed", "test": "test_markup.StreamingTest.test_a_settled_answer_is_the_formatted_completed_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.StreamingTest.test_no_word_is_shown_twice_or_lost_as_text_arrives", "type": "test_start"}
running test_markup.StreamingTest.test_no_word_is_shown_twice_or_lost_as_text_arrives
passed test_markup.StreamingTest.test_no_word_is_shown_twice_or_lost_as_text_arrives (0.014s)
running test_markup.SurfaceTest.test_a_captured_stream_stays_plain
FORGEL_TEST_EVENT {"duration": 0.014044, "status": "passed", "test": "test_markup.StreamingTest.test_no_word_is_shown_twice_or_lost_as_text_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.SurfaceTest.test_a_captured_stream_stays_plain", "type": "test_start"}
passed test_markup.SurfaceTest.test_a_captured_stream_stays_plain (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000879, "status": "passed", "test": "test_markup.SurfaceTest.test_a_captured_stream_stays_plain", "type": "test_finish"}
running test_markup.SurfaceTest.test_a_stream_that_is_not_a_terminal_never_shows_colour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.SurfaceTest.test_a_stream_that_is_not_a_terminal_never_shows_colour", "type": "test_start"}
passed test_markup.SurfaceTest.test_a_stream_that_is_not_a_terminal_never_shows_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000478, "status": "passed", "test": "test_markup.SurfaceTest.test_a_stream_that_is_not_a_terminal_never_shows_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.SurfaceTest.test_a_terminal_with_colour_shows_a_reply_as_its_constructs", "type": "test_start"}
running test_markup.SurfaceTest.test_a_terminal_with_colour_shows_a_reply_as_its_constructs
passed test_markup.SurfaceTest.test_a_terminal_with_colour_shows_a_reply_as_its_constructs (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000594, "status": "passed", "test": "test_markup.SurfaceTest.test_a_terminal_with_colour_shows_a_reply_as_its_constructs", "type": "test_finish"}
running test_markup.SurfaceTest.test_a_terminal_without_colour_shows_the_structure_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.SurfaceTest.test_a_terminal_without_colour_shows_the_structure_alone", "type": "test_start"}
passed test_markup.SurfaceTest.test_a_terminal_without_colour_shows_the_structure_alone (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000678, "status": "passed", "test": "test_markup.SurfaceTest.test_a_terminal_without_colour_shows_the_structure_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.SurfaceTest.test_the_terminal_states_whether_it_shows_colour", "type": "test_start"}
running test_markup.SurfaceTest.test_the_terminal_states_whether_it_shows_colour
passed test_markup.SurfaceTest.test_the_terminal_states_whether_it_shows_colour (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00052, "status": "passed", "test": "test_markup.SurfaceTest.test_the_terminal_states_whether_it_shows_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.UnstyledSurfaceTest.test_without_colour_no_styling_reaches_the_reader", "type": "test_start"}
running test_markup.UnstyledSurfaceTest.test_without_colour_no_styling_reaches_the_reader
passed test_markup.UnstyledSurfaceTest.test_without_colour_no_styling_reaches_the_reader (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000655, "status": "passed", "test": "test_markup.UnstyledSurfaceTest.test_without_colour_no_styling_reaches_the_reader", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.UnstyledSurfaceTest.test_without_colour_the_structure_still_reads", "type": "test_start"}
running test_markup.UnstyledSurfaceTest.test_without_colour_the_structure_still_reads
passed test_markup.UnstyledSurfaceTest.test_without_colour_the_structure_still_reads (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000529, "status": "passed", "test": "test_markup.UnstyledSurfaceTest.test_without_colour_the_structure_still_reads", "type": "test_finish"}
running test_markup.WideContentTest.test_a_code_line_never_merges_into_the_prose_around_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.WideContentTest.test_a_code_line_never_merges_into_the_prose_around_it", "type": "test_start"}
passed test_markup.WideContentTest.test_a_code_line_never_merges_into_the_prose_around_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000223, "status": "passed", "test": "test_markup.WideContentTest.test_a_code_line_never_merges_into_the_prose_around_it", "type": "test_finish"}
running test_markup.WideContentTest.test_a_code_line_wider_than_the_window_is_fully_reachable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.WideContentTest.test_a_code_line_wider_than_the_window_is_fully_reachable", "type": "test_start"}
passed test_markup.WideContentTest.test_a_code_line_wider_than_the_window_is_fully_reachable (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000192, "status": "passed", "test": "test_markup.WideContentTest.test_a_code_line_wider_than_the_window_is_fully_reachable", "type": "test_finish"}
running test_markup.WideContentTest.test_a_fitting_table_is_aligned_by_column
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.WideContentTest.test_a_fitting_table_is_aligned_by_column", "type": "test_start"}
passed test_markup.WideContentTest.test_a_fitting_table_is_aligned_by_column (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000132, "status": "passed", "test": "test_markup.WideContentTest.test_a_fitting_table_is_aligned_by_column", "type": "test_finish"}
running test_markup.WideContentTest.test_a_table_wider_than_the_window_labels_every_cell
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.WideContentTest.test_a_table_wider_than_the_window_labels_every_cell", "type": "test_start"}
passed test_markup.WideContentTest.test_a_table_wider_than_the_window_labels_every_cell (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000167, "status": "passed", "test": "test_markup.WideContentTest.test_a_table_wider_than_the_window_labels_every_cell", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_markup.WideContentTest.test_a_wide_character_is_measured_as_two_cells", "type": "test_start"}
running test_markup.WideContentTest.test_a_wide_character_is_measured_as_two_cells
passed test_markup.WideContentTest.test_a_wide_character_is_measured_as_two_cells (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "test_markup.WideContentTest.test_a_wide_character_is_measured_as_two_cells", "type": "test_finish"}
running test_minimum_engine.BelowTheMinimumTest.test_an_internal_alpha_compares_below_its_final_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_minimum_engine.BelowTheMinimumTest.test_an_internal_alpha_compares_below_its_final_release", "type": "test_start"}
passed test_minimum_engine.BelowTheMinimumTest.test_an_internal_alpha_compares_below_its_final_release (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000992, "status": "passed", "test": "test_minimum_engine.BelowTheMinimumTest.test_an_internal_alpha_compares_below_its_final_release", "type": "test_finish"}
running test_minimum_engine.BelowTheMinimumTest.test_the_engine_one_step_below_the_floor_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_minimum_engine.BelowTheMinimumTest.test_the_engine_one_step_below_the_floor_is_refused", "type": "test_start"}
passed test_minimum_engine.BelowTheMinimumTest.test_the_engine_one_step_below_the_floor_is_refused (0.350s)
FORGEL_TEST_EVENT {"duration": 0.35025, "status": "passed", "test": "test_minimum_engine.BelowTheMinimumTest.test_the_engine_one_step_below_the_floor_is_refused", "type": "test_finish"}
running test_minimum_engine.StartAtTheMinimumTest.test_the_client_start_at_the_minimum_is_an_ordinary_start
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_minimum_engine.StartAtTheMinimumTest.test_the_client_start_at_the_minimum_is_an_ordinary_start", "type": "test_start"}
passed test_minimum_engine.StartAtTheMinimumTest.test_the_client_start_at_the_minimum_is_an_ordinary_start (0.399s)
FORGEL_TEST_EVENT {"duration": 0.399151, "status": "passed", "test": "test_minimum_engine.StartAtTheMinimumTest.test_the_client_start_at_the_minimum_is_an_ordinary_start", "type": "test_finish"}
running test_minimum_engine.StartAtTheMinimumTest.test_the_session_starts_and_answers_with_no_compatibility_notice
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_minimum_engine.StartAtTheMinimumTest.test_the_session_starts_and_answers_with_no_compatibility_notice", "type": "test_start"}
passed test_minimum_engine.StartAtTheMinimumTest.test_the_session_starts_and_answers_with_no_compatibility_notice (0.061s)
FORGEL_TEST_EVENT {"duration": 0.06093, "status": "passed", "test": "test_minimum_engine.StartAtTheMinimumTest.test_the_session_starts_and_answers_with_no_compatibility_notice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_minimum_engine.StartAtTheMinimumTest.test_the_stand_in_reports_exactly_the_declared_minimum", "type": "test_start"}
running test_minimum_engine.StartAtTheMinimumTest.test_the_stand_in_reports_exactly_the_declared_minimum
passed test_minimum_engine.StartAtTheMinimumTest.test_the_stand_in_reports_exactly_the_declared_minimum (0.308s)
FORGEL_TEST_EVENT {"duration": 0.308197, "status": "passed", "test": "test_minimum_engine.StartAtTheMinimumTest.test_the_stand_in_reports_exactly_the_declared_minimum", "type": "test_finish"}
running test_minimum_engine.WholeSessionAtTheMinimumTest.test_an_action_and_a_decided_change_stay_whole_at_the_minimum
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_minimum_engine.WholeSessionAtTheMinimumTest.test_an_action_and_a_decided_change_stay_whole_at_the_minimum", "type": "test_start"}
passed test_minimum_engine.WholeSessionAtTheMinimumTest.test_an_action_and_a_decided_change_stay_whole_at_the_minimum (1.081s)
FORGEL_TEST_EVENT {"duration": 1.081397, "status": "passed", "test": "test_minimum_engine.WholeSessionAtTheMinimumTest.test_an_action_and_a_decided_change_stay_whole_at_the_minimum", "type": "test_finish"}
running test_no_daemon.LocalDaemonLifecycleTest.test_client_operations_use_the_engine_only_for_version_and_lifecycle
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_no_daemon.LocalDaemonLifecycleTest.test_client_operations_use_the_engine_only_for_version_and_lifecycle", "type": "test_start"}
passed test_no_daemon.LocalDaemonLifecycleTest.test_client_operations_use_the_engine_only_for_version_and_lifecycle (0.308s)
FORGEL_TEST_EVENT {"duration": 0.307766, "status": "passed", "test": "test_no_daemon.LocalDaemonLifecycleTest.test_client_operations_use_the_engine_only_for_version_and_lifecycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_no_daemon.LocalDaemonLifecycleTest.test_no_daemon_and_none_makeable_available_fails_promptly", "type": "test_start"}
running test_no_daemon.LocalDaemonLifecycleTest.test_no_daemon_and_none_makeable_available_fails_promptly
passed test_no_daemon.LocalDaemonLifecycleTest.test_no_daemon_and_none_makeable_available_fails_promptly (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000866, "status": "passed", "test": "test_no_daemon.LocalDaemonLifecycleTest.test_no_daemon_and_none_makeable_available_fails_promptly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_no_daemon.LocalDaemonLifecycleTest.test_no_running_daemon_is_brought_up_and_the_operation_succeeds", "type": "test_start"}
running test_no_daemon.LocalDaemonLifecycleTest.test_no_running_daemon_is_brought_up_and_the_operation_succeeds
passed test_no_daemon.LocalDaemonLifecycleTest.test_no_running_daemon_is_brought_up_and_the_operation_succeeds (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056183, "status": "passed", "test": "test_no_daemon.LocalDaemonLifecycleTest.test_no_running_daemon_is_brought_up_and_the_operation_succeeds", "type": "test_finish"}
running test_no_daemon.NoDaemonTest.test_the_opt_out_skips_the_engine_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_no_daemon.NoDaemonTest.test_the_opt_out_skips_the_engine_call", "type": "test_start"}
passed test_no_daemon.NoDaemonTest.test_the_opt_out_skips_the_engine_call (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000922, "status": "passed", "test": "test_no_daemon.NoDaemonTest.test_the_opt_out_skips_the_engine_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_no_daemon.NoDaemonTest.test_without_the_opt_out_the_engine_is_asked", "type": "test_start"}
running test_no_daemon.NoDaemonTest.test_without_the_opt_out_the_engine_is_asked
passed test_no_daemon.NoDaemonTest.test_without_the_opt_out_the_engine_is_asked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000434, "status": "passed", "test": "test_no_daemon.NoDaemonTest.test_without_the_opt_out_the_engine_is_asked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_backend_needs_no_build_requirements", "type": "test_start"}
running test_packaging.BuildBackendTest.test_backend_needs_no_build_requirements
passed test_packaging.BuildBackendTest.test_backend_needs_no_build_requirements (0.125s)
FORGEL_TEST_EVENT {"duration": 0.125009, "status": "passed", "test": "test_packaging.BuildBackendTest.test_backend_needs_no_build_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_metadata_names_the_project_and_the_license", "type": "test_start"}
running test_packaging.BuildBackendTest.test_metadata_names_the_project_and_the_license
passed test_packaging.BuildBackendTest.test_metadata_names_the_project_and_the_license (0.083s)
FORGEL_TEST_EVENT {"duration": 0.082644, "status": "passed", "test": "test_packaging.BuildBackendTest.test_metadata_names_the_project_and_the_license", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_sdist_and_wheel_contents", "type": "test_start"}
running test_packaging.BuildBackendTest.test_sdist_and_wheel_contents
passed test_packaging.BuildBackendTest.test_sdist_and_wheel_contents (0.179s)
FORGEL_TEST_EVENT {"duration": 0.178722, "status": "passed", "test": "test_packaging.BuildBackendTest.test_sdist_and_wheel_contents", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_sdist_is_pep625_shaped", "type": "test_start"}
running test_packaging.BuildBackendTest.test_sdist_is_pep625_shaped
passed test_packaging.BuildBackendTest.test_sdist_is_pep625_shaped (0.149s)
FORGEL_TEST_EVENT {"duration": 0.148524, "status": "passed", "test": "test_packaging.BuildBackendTest.test_sdist_is_pep625_shaped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_sdist_pkg_info_names_the_version", "type": "test_start"}
running test_packaging.BuildBackendTest.test_sdist_pkg_info_names_the_version
passed test_packaging.BuildBackendTest.test_sdist_pkg_info_names_the_version (0.152s)
FORGEL_TEST_EVENT {"duration": 0.152283, "status": "passed", "test": "test_packaging.BuildBackendTest.test_sdist_pkg_info_names_the_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_wheel_carries_subpackages_and_package_data", "type": "test_start"}
running test_packaging.BuildBackendTest.test_wheel_carries_subpackages_and_package_data
passed test_packaging.BuildBackendTest.test_wheel_carries_subpackages_and_package_data (0.113s)
FORGEL_TEST_EVENT {"duration": 0.112663, "status": "passed", "test": "test_packaging.BuildBackendTest.test_wheel_carries_subpackages_and_package_data", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.BuildBackendTest.test_wheel_contains_the_client_and_the_console_script", "type": "test_start"}
running test_packaging.BuildBackendTest.test_wheel_contains_the_client_and_the_console_script
passed test_packaging.BuildBackendTest.test_wheel_contains_the_client_and_the_console_script (0.108s)
running test_packaging.PyprojectTest.test_pyproject_declares_the_in_tree_backend
FORGEL_TEST_EVENT {"duration": 0.108088, "status": "passed", "test": "test_packaging.BuildBackendTest.test_wheel_contains_the_client_and_the_console_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.PyprojectTest.test_pyproject_declares_the_in_tree_backend", "type": "test_start"}
passed test_packaging.PyprojectTest.test_pyproject_declares_the_in_tree_backend (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000144, "status": "passed", "test": "test_packaging.PyprojectTest.test_pyproject_declares_the_in_tree_backend", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.VersionSourceTest.test_backend_reads_the_package_version", "type": "test_start"}
running test_packaging.VersionSourceTest.test_backend_reads_the_package_version
passed test_packaging.VersionSourceTest.test_backend_reads_the_package_version (0.085s)
FORGEL_TEST_EVENT {"duration": 0.084655, "status": "passed", "test": "test_packaging.VersionSourceTest.test_backend_reads_the_package_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.VersionSourceTest.test_built_metadata_matches_the_package_version", "type": "test_start"}
running test_packaging.VersionSourceTest.test_built_metadata_matches_the_package_version
passed test_packaging.VersionSourceTest.test_built_metadata_matches_the_package_version (0.086s)
running test_packaging.VersionSourceTest.test_pyproject_does_not_duplicate_the_version
FORGEL_TEST_EVENT {"duration": 0.085672, "status": "passed", "test": "test_packaging.VersionSourceTest.test_built_metadata_matches_the_package_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.VersionSourceTest.test_pyproject_does_not_duplicate_the_version", "type": "test_start"}
passed test_packaging.VersionSourceTest.test_pyproject_does_not_duplicate_the_version (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089015, "status": "passed", "test": "test_packaging.VersionSourceTest.test_pyproject_does_not_duplicate_the_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.VersionSourceTest.test_version_option_matches_built_metadata", "type": "test_start"}
running test_packaging.VersionSourceTest.test_version_option_matches_built_metadata
passed test_packaging.VersionSourceTest.test_version_option_matches_built_metadata (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089347, "status": "passed", "test": "test_packaging.VersionSourceTest.test_version_option_matches_built_metadata", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.VersionSourceTest.test_version_option_prints_the_single_source", "type": "test_start"}
running test_packaging.VersionSourceTest.test_version_option_prints_the_single_source
passed test_packaging.VersionSourceTest.test_version_option_prints_the_single_source (0.091s)
running test_packaging.VersionSourceTest.test_wheel_metadata_version_matches_the_version_option
FORGEL_TEST_EVENT {"duration": 0.091022, "status": "passed", "test": "test_packaging.VersionSourceTest.test_version_option_prints_the_single_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging.VersionSourceTest.test_wheel_metadata_version_matches_the_version_option", "type": "test_start"}
passed test_packaging.VersionSourceTest.test_wheel_metadata_version_matches_the_version_option (0.108s)
FORGEL_TEST_EVENT {"duration": 0.108284, "status": "passed", "test": "test_packaging.VersionSourceTest.test_wheel_metadata_version_matches_the_version_option", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging_types.TypeFileTest.test_sdist_contains_the_type_file_and_the_subpackage", "type": "test_start"}
running test_packaging_types.TypeFileTest.test_sdist_contains_the_type_file_and_the_subpackage
passed test_packaging_types.TypeFileTest.test_sdist_contains_the_type_file_and_the_subpackage (0.156s)
running test_packaging_types.TypeFileTest.test_wheel_contains_the_type_file_and_the_subpackage
FORGEL_TEST_EVENT {"duration": 0.155566, "status": "passed", "test": "test_packaging_types.TypeFileTest.test_sdist_contains_the_type_file_and_the_subpackage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_packaging_types.TypeFileTest.test_wheel_contains_the_type_file_and_the_subpackage", "type": "test_start"}
passed test_packaging_types.TypeFileTest.test_wheel_contains_the_type_file_and_the_subpackage (0.108s)
FORGEL_TEST_EVENT {"duration": 0.108044, "status": "passed", "test": "test_packaging_types.TypeFileTest.test_wheel_contains_the_type_file_and_the_subpackage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.AskedToMarkPastesTest.test_a_terminal_that_does_not_know_it_gives_no_paste_signal", "type": "test_start"}
running test_paste.AskedToMarkPastesTest.test_a_terminal_that_does_not_know_it_gives_no_paste_signal
passed test_paste.AskedToMarkPastesTest.test_a_terminal_that_does_not_know_it_gives_no_paste_signal (0.000s)
running test_paste.AskedToMarkPastesTest.test_a_terminal_that_knows_the_marking_marks_its_pastes
FORGEL_TEST_EVENT {"duration": 0.000244, "status": "passed", "test": "test_paste.AskedToMarkPastesTest.test_a_terminal_that_does_not_know_it_gives_no_paste_signal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.AskedToMarkPastesTest.test_a_terminal_that_knows_the_marking_marks_its_pastes", "type": "test_start"}
passed test_paste.AskedToMarkPastesTest.test_a_terminal_that_knows_the_marking_marks_its_pastes (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000133, "status": "passed", "test": "test_paste.AskedToMarkPastesTest.test_a_terminal_that_knows_the_marking_marks_its_pastes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.AskedToMarkPastesTest.test_an_answer_split_over_reads_is_understood_and_carries_no_key", "type": "test_start"}
running test_paste.AskedToMarkPastesTest.test_an_answer_split_over_reads_is_understood_and_carries_no_key
passed test_paste.AskedToMarkPastesTest.test_an_answer_split_over_reads_is_understood_and_carries_no_key (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "test_paste.AskedToMarkPastesTest.test_an_answer_split_over_reads_is_understood_and_carries_no_key", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.AskedToMarkPastesTest.test_an_unanswered_terminal_is_not_taken_to_mark_pastes", "type": "test_start"}
running test_paste.AskedToMarkPastesTest.test_an_unanswered_terminal_is_not_taken_to_mark_pastes
passed test_paste.AskedToMarkPastesTest.test_an_unanswered_terminal_is_not_taken_to_mark_pastes (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000109, "status": "passed", "test": "test_paste.AskedToMarkPastesTest.test_an_unanswered_terminal_is_not_taken_to_mark_pastes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_block_handed_over_in_pieces_arrives_whole_and_sends_nothing", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_block_handed_over_in_pieces_arrives_whole_and_sends_nothing
passed test_paste.PasteFillsTheInputWindowTest.test_a_block_handed_over_in_pieces_arrives_whole_and_sends_nothing (9.459s)
FORGEL_TEST_EVENT {"duration": 9.458966, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_block_handed_over_in_pieces_arrives_whole_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send
passed test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068188, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_the_pasted_text_is_the_owners_send", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_the_pasted_text_is_the_owners_send
passed test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_the_pasted_text_is_the_owners_send (0.064s)
FORGEL_TEST_EVENT {"duration": 0.06401, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_the_pasted_text_is_the_owners_send", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_large_block_of_long_lines_arrives_complete
passed test_paste.PasteFillsTheInputWindowTest.test_a_large_block_of_long_lines_arrives_complete (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052825, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_marked_block_shows_an_unanswered_terminal_marks_pastes", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_marked_block_shows_an_unanswered_terminal_marks_pastes
passed test_paste.PasteFillsTheInputWindowTest.test_a_marked_block_shows_an_unanswered_terminal_marks_pastes (0.064s)
running test_paste.PasteFillsTheInputWindowTest.test_a_paste_never_sends_whatever_breaks_it_carries
FORGEL_TEST_EVENT {"duration": 0.063534, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_marked_block_shows_an_unanswered_terminal_marks_pastes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_paste_never_sends_whatever_breaks_it_carries", "type": "test_start"}
passed test_paste.PasteFillsTheInputWindowTest.test_a_paste_never_sends_whatever_breaks_it_carries (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054639, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_paste_never_sends_whatever_breaks_it_carries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_pasted_block_appears_whole_and_sends_nothing", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_pasted_block_appears_whole_and_sends_nothing
passed test_paste.PasteFillsTheInputWindowTest.test_a_pasted_block_appears_whole_and_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053151, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_pasted_block_appears_whole_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_single_very_long_line_fills_the_window_and_sends_nothing", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_single_very_long_line_fills_the_window_and_sends_nothing
passed test_paste.PasteFillsTheInputWindowTest.test_a_single_very_long_line_fills_the_window_and_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052787, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_single_very_long_line_fills_the_window_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_terminal_that_never_answers_gets_the_lines_as_content", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_a_terminal_that_never_answers_gets_the_lines_as_content
passed test_paste.PasteFillsTheInputWindowTest.test_a_terminal_that_never_answers_gets_the_lines_as_content (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064402, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_a_terminal_that_never_answers_gets_the_lines_as_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteFillsTheInputWindowTest.test_breaks_inside_what_arrived_are_content_and_send_nothing", "type": "test_start"}
running test_paste.PasteFillsTheInputWindowTest.test_breaks_inside_what_arrived_are_content_and_send_nothing
passed test_paste.PasteFillsTheInputWindowTest.test_breaks_inside_what_arrived_are_content_and_send_nothing (0.055s)
FORGEL_TEST_EVENT {"duration": 0.0548, "status": "passed", "test": "test_paste.PasteFillsTheInputWindowTest.test_breaks_inside_what_arrived_are_content_and_send_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PasteWhileAReplyArrivesTest.test_a_paste_during_a_reply_is_not_sent_with_that_exchange", "type": "test_start"}
running test_paste.PasteWhileAReplyArrivesTest.test_a_paste_during_a_reply_is_not_sent_with_that_exchange
passed test_paste.PasteWhileAReplyArrivesTest.test_a_paste_during_a_reply_is_not_sent_with_that_exchange (1.295s)
FORGEL_TEST_EVENT {"duration": 1.294669, "status": "passed", "test": "test_paste.PasteWhileAReplyArrivesTest.test_a_paste_during_a_reply_is_not_sent_with_that_exchange", "type": "test_finish"}
running test_paste.PastedKeysTest.test_a_block_of_line_breaks_alone_keeps_its_breaks_and_sends_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_a_block_of_line_breaks_alone_keeps_its_breaks_and_sends_once", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.2e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_a_block_of_line_breaks_alone_keeps_its_breaks_and_sends_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_a_block_whose_breaks_arrive_as_keystrokes_is_a_pasted_block", "type": "test_start"}
passed test_paste.PastedKeysTest.test_a_block_of_line_breaks_alone_keeps_its_breaks_and_sends_once (0.000s)
running test_paste.PastedKeysTest.test_a_block_whose_breaks_arrive_as_keystrokes_is_a_pasted_block
passed test_paste.PastedKeysTest.test_a_block_whose_breaks_arrive_as_keystrokes_is_a_pasted_block (0.000s)
running test_paste.PastedKeysTest.test_a_line_break_that_arrives_alone_stays_the_owners_send
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_a_block_whose_breaks_arrive_as_keystrokes_is_a_pasted_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_a_line_break_that_arrives_alone_stays_the_owners_send", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_a_line_break_that_arrives_alone_stays_the_owners_send", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_a_marked_paste_keeps_its_line_breaks", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_a_marked_paste_keeps_its_line_breaks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_a_two_line_paste_carrying_one_break_is_a_pasted_block", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_a_two_line_paste_carrying_one_break_is_a_pasted_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_line_breaks_the_terminal_sends_as_returns_become_lines", "type": "test_start"}
passed test_paste.PastedKeysTest.test_a_line_break_that_arrives_alone_stays_the_owners_send (0.000s)
running test_paste.PastedKeysTest.test_a_marked_paste_keeps_its_line_breaks
passed test_paste.PastedKeysTest.test_a_marked_paste_keeps_its_line_breaks (0.000s)
running test_paste.PastedKeysTest.test_a_two_line_paste_carrying_one_break_is_a_pasted_block
passed test_paste.PastedKeysTest.test_a_two_line_paste_carrying_one_break_is_a_pasted_block (0.000s)
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_line_breaks_the_terminal_sends_as_returns_become_lines", "type": "test_finish"}
running test_paste.PastedKeysTest.test_line_breaks_the_terminal_sends_as_returns_become_lines
passed test_paste.PastedKeysTest.test_line_breaks_the_terminal_sends_as_returns_become_lines (0.000s)
running test_paste.PastedKeysTest.test_only_the_breaks_inside_what_arrived_become_content
passed test_paste.PastedKeysTest.test_only_the_breaks_inside_what_arrived_become_content (0.000s)
running test_paste.RealEngineTerminalTest.test_a_block_that_ends_with_a_break_waits_for_the_owner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.PastedKeysTest.test_only_the_breaks_inside_what_arrived_become_content", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.3e-05, "status": "passed", "test": "test_paste.PastedKeysTest.test_only_the_breaks_inside_what_arrived_become_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealEngineTerminalTest.test_a_block_that_ends_with_a_break_waits_for_the_owner", "type": "test_start"}
passed test_paste.RealEngineTerminalTest.test_a_block_that_ends_with_a_break_waits_for_the_owner (0.517s)
FORGEL_TEST_EVENT {"duration": 0.517407, "status": "passed", "test": "test_paste.RealEngineTerminalTest.test_a_block_that_ends_with_a_break_waits_for_the_owner", "type": "test_finish"}
running test_paste.RealEngineTerminalTest.test_a_large_block_of_long_lines_arrives_complete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealEngineTerminalTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_start"}
passed test_paste.RealEngineTerminalTest.test_a_large_block_of_long_lines_arrives_complete (0.366s)
FORGEL_TEST_EVENT {"duration": 0.366227, "status": "passed", "test": "test_paste.RealEngineTerminalTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_finish"}
running test_paste.RealEngineTerminalTest.test_a_pasted_block_waits_and_goes_out_once_the_owner_sends_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealEngineTerminalTest.test_a_pasted_block_waits_and_goes_out_once_the_owner_sends_it", "type": "test_start"}
passed test_paste.RealEngineTerminalTest.test_a_pasted_block_waits_and_goes_out_once_the_owner_sends_it (0.373s)
FORGEL_TEST_EVENT {"duration": 0.373278, "status": "passed", "test": "test_paste.RealEngineTerminalTest.test_a_pasted_block_waits_and_goes_out_once_the_owner_sends_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealEngineTerminalTest.test_a_pasted_line_is_edited_before_it_is_sent", "type": "test_start"}
running test_paste.RealEngineTerminalTest.test_a_pasted_line_is_edited_before_it_is_sent
passed test_paste.RealEngineTerminalTest.test_a_pasted_line_is_edited_before_it_is_sent (0.367s)
FORGEL_TEST_EVENT {"duration": 0.367101, "status": "passed", "test": "test_paste.RealEngineTerminalTest.test_a_pasted_line_is_edited_before_it_is_sent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealEngineTerminalTest.test_nothing_pasted_still_moves_and_sends_as_before", "type": "test_start"}
running test_paste.RealEngineTerminalTest.test_nothing_pasted_still_moves_and_sends_as_before
passed test_paste.RealEngineTerminalTest.test_nothing_pasted_still_moves_and_sends_as_before (0.355s)
FORGEL_TEST_EVENT {"duration": 0.355387, "status": "passed", "test": "test_paste.RealEngineTerminalTest.test_nothing_pasted_still_moves_and_sends_as_before", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_a_block_that_ends_with_a_break_waits_for_the_owner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_a_block_that_ends_with_a_break_waits_for_the_owner", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_a_block_that_ends_with_a_break_waits_for_the_owner (0.494s)
FORGEL_TEST_EVENT {"duration": 0.493908, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_a_block_that_ends_with_a_break_waits_for_the_owner", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_a_large_block_of_long_lines_arrives_complete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_a_large_block_of_long_lines_arrives_complete (0.501s)
FORGEL_TEST_EVENT {"duration": 0.50149, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_a_pasted_block_fills_the_window_and_waits_for_the_owner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_a_pasted_block_fills_the_window_and_waits_for_the_owner", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_a_pasted_block_fills_the_window_and_waits_for_the_owner (0.499s)
FORGEL_TEST_EVENT {"duration": 0.499387, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_a_pasted_block_fills_the_window_and_waits_for_the_owner", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_a_pasted_line_is_edited_before_it_is_sent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_a_pasted_line_is_edited_before_it_is_sent", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_a_pasted_line_is_edited_before_it_is_sent (0.500s)
FORGEL_TEST_EVENT {"duration": 0.49957, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_a_pasted_line_is_edited_before_it_is_sent", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_a_terminal_that_never_answers_gets_the_lines_as_content
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_a_terminal_that_never_answers_gets_the_lines_as_content", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_a_terminal_that_never_answers_gets_the_lines_as_content (0.501s)
FORGEL_TEST_EVENT {"duration": 0.50065, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_a_terminal_that_never_answers_gets_the_lines_as_content", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends (0.490s)
FORGEL_TEST_EVENT {"duration": 0.490072, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_nothing_pasted_still_moves_and_sends_as_before
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_nothing_pasted_still_moves_and_sends_as_before", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_nothing_pasted_still_moves_and_sends_as_before (0.484s)
FORGEL_TEST_EVENT {"duration": 0.484059, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_nothing_pasted_still_moves_and_sends_as_before", "type": "test_finish"}
running test_paste.RealTerminalPasteTest.test_without_a_paste_signal_the_lines_fill_the_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.RealTerminalPasteTest.test_without_a_paste_signal_the_lines_fill_the_window", "type": "test_start"}
passed test_paste.RealTerminalPasteTest.test_without_a_paste_signal_the_lines_fill_the_window (0.535s)
FORGEL_TEST_EVENT {"duration": 0.535211, "status": "passed", "test": "test_paste.RealTerminalPasteTest.test_without_a_paste_signal_the_lines_fill_the_window", "type": "test_finish"}
running test_paste.SendByTheOwnerTest.test_a_block_that_ends_with_a_break_is_still_one_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.SendByTheOwnerTest.test_a_block_that_ends_with_a_break_is_still_one_message", "type": "test_start"}
passed test_paste.SendByTheOwnerTest.test_a_block_that_ends_with_a_break_is_still_one_message (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062545, "status": "passed", "test": "test_paste.SendByTheOwnerTest.test_a_block_that_ends_with_a_break_is_still_one_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.SendByTheOwnerTest.test_a_pasted_block_is_edited_like_typed_text", "type": "test_start"}
running test_paste.SendByTheOwnerTest.test_a_pasted_block_is_edited_like_typed_text
passed test_paste.SendByTheOwnerTest.test_a_pasted_block_is_edited_like_typed_text (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054661, "status": "passed", "test": "test_paste.SendByTheOwnerTest.test_a_pasted_block_is_edited_like_typed_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.SendByTheOwnerTest.test_the_send_after_the_paste_carries_the_block_once", "type": "test_start"}
running test_paste.SendByTheOwnerTest.test_the_send_after_the_paste_carries_the_block_once
passed test_paste.SendByTheOwnerTest.test_the_send_after_the_paste_carries_the_block_once (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065093, "status": "passed", "test": "test_paste.SendByTheOwnerTest.test_the_send_after_the_paste_carries_the_block_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.SendByTheOwnerTest.test_the_send_delivers_the_pasted_block_as_one_message", "type": "test_start"}
running test_paste.SendByTheOwnerTest.test_the_send_delivers_the_pasted_block_as_one_message
passed test_paste.SendByTheOwnerTest.test_the_send_delivers_the_pasted_block_as_one_message (0.062s)
FORGEL_TEST_EVENT {"duration": 0.06231, "status": "passed", "test": "test_paste.SendByTheOwnerTest.test_the_send_delivers_the_pasted_block_as_one_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.SendByTheOwnerTest.test_the_send_right_after_a_marked_paste_is_the_owners_send", "type": "test_start"}
running test_paste.SendByTheOwnerTest.test_the_send_right_after_a_marked_paste_is_the_owners_send
passed test_paste.SendByTheOwnerTest.test_the_send_right_after_a_marked_paste_is_the_owners_send (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062707, "status": "passed", "test": "test_paste.SendByTheOwnerTest.test_the_send_right_after_a_marked_paste_is_the_owners_send", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.SendByTheOwnerTest.test_the_send_with_an_empty_window_sends_nothing", "type": "test_start"}
running test_paste.SendByTheOwnerTest.test_the_send_with_an_empty_window_sends_nothing
passed test_paste.SendByTheOwnerTest.test_the_send_with_an_empty_window_sends_nothing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054193, "status": "passed", "test": "test_paste.SendByTheOwnerTest.test_the_send_with_an_empty_window_sends_nothing", "type": "test_finish"}
running test_paste.TerminalPasteModeTest.test_a_stream_that_is_not_a_terminal_is_asked_for_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TerminalPasteModeTest.test_a_stream_that_is_not_a_terminal_is_asked_for_nothing", "type": "test_start"}
passed test_paste.TerminalPasteModeTest.test_a_stream_that_is_not_a_terminal_is_asked_for_nothing (0.000s)
running test_paste.TerminalPasteModeTest.test_a_terminal_is_asked_to_mark_a_paste_and_given_it_back
FORGEL_TEST_EVENT {"duration": 0.00012, "status": "passed", "test": "test_paste.TerminalPasteModeTest.test_a_stream_that_is_not_a_terminal_is_asked_for_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TerminalPasteModeTest.test_a_terminal_is_asked_to_mark_a_paste_and_given_it_back", "type": "test_start"}
passed test_paste.TerminalPasteModeTest.test_a_terminal_is_asked_to_mark_a_paste_and_given_it_back (0.000s)
FORGEL_TEST_EVENT {"duration": 9.7e-05, "status": "passed", "test": "test_paste.TerminalPasteModeTest.test_a_terminal_is_asked_to_mark_a_paste_and_given_it_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TypingStaysAsItWasTest.test_a_line_break_that_arrives_alone_carries_the_typed_text_out", "type": "test_start"}
running test_paste.TypingStaysAsItWasTest.test_a_line_break_that_arrives_alone_carries_the_typed_text_out
passed test_paste.TypingStaysAsItWasTest.test_a_line_break_that_arrives_alone_carries_the_typed_text_out (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062184, "status": "passed", "test": "test_paste.TypingStaysAsItWasTest.test_a_line_break_that_arrives_alone_carries_the_typed_text_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_an_editing_key_still_sends", "type": "test_start"}
running test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_an_editing_key_still_sends
passed test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_an_editing_key_still_sends (0.061s)
FORGEL_TEST_EVENT {"duration": 0.06141, "status": "passed", "test": "test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_an_editing_key_still_sends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_more_typing_still_sends", "type": "test_start"}
running test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_more_typing_still_sends
passed test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_more_typing_still_sends (0.062s)
FORGEL_TEST_EVENT {"duration": 0.06193, "status": "passed", "test": "test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_more_typing_still_sends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TypingStaysAsItWasTest.test_moving_between_lines_and_editing_inside_one_is_unchanged", "type": "test_start"}
running test_paste.TypingStaysAsItWasTest.test_moving_between_lines_and_editing_inside_one_is_unchanged
passed test_paste.TypingStaysAsItWasTest.test_moving_between_lines_and_editing_inside_one_is_unchanged (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052902, "status": "passed", "test": "test_paste.TypingStaysAsItWasTest.test_moving_between_lines_and_editing_inside_one_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_paste.TypingStaysAsItWasTest.test_typed_characters_and_the_send_still_work", "type": "test_start"}
running test_paste.TypingStaysAsItWasTest.test_typed_characters_and_the_send_still_work
passed test_paste.TypingStaysAsItWasTest.test_typed_characters_and_the_send_still_work (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062539, "status": "passed", "test": "test_paste.TypingStaysAsItWasTest.test_typed_characters_and_the_send_still_work", "type": "test_finish"}
running test_project.EngineFailureTest.test_an_engine_that_cannot_be_asked_leaves_the_project_undetermined
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.EngineFailureTest.test_an_engine_that_cannot_be_asked_leaves_the_project_undetermined", "type": "test_start"}
passed test_project.EngineFailureTest.test_an_engine_that_cannot_be_asked_leaves_the_project_undetermined (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058061, "status": "passed", "test": "test_project.EngineFailureTest.test_an_engine_that_cannot_be_asked_leaves_the_project_undetermined", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.EngineFailureTest.test_the_resolution_reports_the_engine_error", "type": "test_start"}
running test_project.EngineFailureTest.test_the_resolution_reports_the_engine_error
passed test_project.EngineFailureTest.test_the_resolution_reports_the_engine_error (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058044, "status": "passed", "test": "test_project.EngineFailureTest.test_the_resolution_reports_the_engine_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_a_message_naming_another_project_never_changes_the_mode", "type": "test_start"}
running test_project.MessageModeTest.test_a_message_naming_another_project_never_changes_the_mode
passed test_project.MessageModeTest.test_a_message_naming_another_project_never_changes_the_mode (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069249, "status": "passed", "test": "test_project.MessageModeTest.test_a_message_naming_another_project_never_changes_the_mode", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_a_message_naming_its_project_as_an_object_is_written_under_it", "type": "test_start"}
running test_project.MessageModeTest.test_a_message_naming_its_project_as_an_object_is_written_under_it
passed test_project.MessageModeTest.test_a_message_naming_its_project_as_an_object_is_written_under_it (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066786, "status": "passed", "test": "test_project.MessageModeTest.test_a_message_naming_its_project_as_an_object_is_written_under_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_a_message_naming_no_project_is_shown_only_with_no_project", "type": "test_start"}
running test_project.MessageModeTest.test_a_message_naming_no_project_is_shown_only_with_no_project
passed test_project.MessageModeTest.test_a_message_naming_no_project_is_shown_only_with_no_project (0.085s)
FORGEL_TEST_EVENT {"duration": 0.08532, "status": "passed", "test": "test_project.MessageModeTest.test_a_message_naming_no_project_is_shown_only_with_no_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_a_message_naming_the_project_by_another_of_its_names_appears", "type": "test_start"}
running test_project.MessageModeTest.test_a_message_naming_the_project_by_another_of_its_names_appears
passed test_project.MessageModeTest.test_a_message_naming_the_project_by_another_of_its_names_appears (0.065s)
FORGEL_TEST_EVENT {"duration": 0.06489, "status": "passed", "test": "test_project.MessageModeTest.test_a_message_naming_the_project_by_another_of_its_names_appears", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_a_message_of_the_active_project_is_shown_without_a_project_name", "type": "test_start"}
running test_project.MessageModeTest.test_a_message_of_the_active_project_is_shown_without_a_project_name
passed test_project.MessageModeTest.test_a_message_of_the_active_project_is_shown_without_a_project_name (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064131, "status": "passed", "test": "test_project.MessageModeTest.test_a_message_of_the_active_project_is_shown_without_a_project_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_a_message_that_names_no_project_shows_with_no_project_set", "type": "test_start"}
running test_project.MessageModeTest.test_a_message_that_names_no_project_shows_with_no_project_set
passed test_project.MessageModeTest.test_a_message_that_names_no_project_shows_with_no_project_set (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065879, "status": "passed", "test": "test_project.MessageModeTest.test_a_message_that_names_no_project_shows_with_no_project_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_clearing_the_project_shows_every_message_under_its_project", "type": "test_start"}
running test_project.MessageModeTest.test_clearing_the_project_shows_every_message_under_its_project
passed test_project.MessageModeTest.test_clearing_the_project_shows_every_message_under_its_project (0.064s)
FORGEL_TEST_EVENT {"duration": 0.06437, "status": "passed", "test": "test_project.MessageModeTest.test_clearing_the_project_shows_every_message_under_its_project", "type": "test_finish"}
running test_project.MessageModeTest.test_clearing_the_project_shows_the_previously_hidden_messages
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_clearing_the_project_shows_the_previously_hidden_messages", "type": "test_start"}
passed test_project.MessageModeTest.test_clearing_the_project_shows_the_previously_hidden_messages (0.078s)
FORGEL_TEST_EVENT {"duration": 0.077943, "status": "passed", "test": "test_project.MessageModeTest.test_clearing_the_project_shows_the_previously_hidden_messages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_every_message_is_shown_under_the_project_that_reported_it", "type": "test_start"}
running test_project.MessageModeTest.test_every_message_is_shown_under_the_project_that_reported_it
passed test_project.MessageModeTest.test_every_message_is_shown_under_the_project_that_reported_it (0.069s)
FORGEL_TEST_EVENT {"duration": 0.06904, "status": "passed", "test": "test_project.MessageModeTest.test_every_message_is_shown_under_the_project_that_reported_it", "type": "test_finish"}
running test_project.MessageModeTest.test_every_projects_messages_appear_with_no_project_active
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_every_projects_messages_appear_with_no_project_active", "type": "test_start"}
passed test_project.MessageModeTest.test_every_projects_messages_appear_with_no_project_active (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066823, "status": "passed", "test": "test_project.MessageModeTest.test_every_projects_messages_appear_with_no_project_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageModeTest.test_only_the_active_projects_messages_appear", "type": "test_start"}
running test_project.MessageModeTest.test_only_the_active_projects_messages_appear
passed test_project.MessageModeTest.test_only_the_active_projects_messages_appear (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065402, "status": "passed", "test": "test_project.MessageModeTest.test_only_the_active_projects_messages_appear", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageSurfaceTest.test_a_message_of_each_project_keeps_its_own_row_and_its_own_name", "type": "test_start"}
running test_project.MessageSurfaceTest.test_a_message_of_each_project_keeps_its_own_row_and_its_own_name
passed test_project.MessageSurfaceTest.test_a_message_of_each_project_keeps_its_own_row_and_its_own_name (0.000s)
running test_project.MessageSurfaceTest.test_a_message_of_no_project_joins_no_name
FORGEL_TEST_EVENT {"duration": 0.000168, "status": "passed", "test": "test_project.MessageSurfaceTest.test_a_message_of_each_project_keeps_its_own_row_and_its_own_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageSurfaceTest.test_a_message_of_no_project_joins_no_name", "type": "test_start"}
passed test_project.MessageSurfaceTest.test_a_message_of_no_project_joins_no_name (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000157, "status": "passed", "test": "test_project.MessageSurfaceTest.test_a_message_of_no_project_joins_no_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageSurfaceTest.test_an_answer_arriving_in_pieces_carries_one_project_name", "type": "test_start"}
running test_project.MessageSurfaceTest.test_an_answer_arriving_in_pieces_carries_one_project_name
passed test_project.MessageSurfaceTest.test_an_answer_arriving_in_pieces_carries_one_project_name (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "test_project.MessageSurfaceTest.test_an_answer_arriving_in_pieces_carries_one_project_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.MessageSurfaceTest.test_the_terminal_draws_each_message_under_its_project", "type": "test_start"}
running test_project.MessageSurfaceTest.test_the_terminal_draws_each_message_under_its_project
passed test_project.MessageSurfaceTest.test_the_terminal_draws_each_message_under_its_project (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000357, "status": "passed", "test": "test_project.MessageSurfaceTest.test_the_terminal_draws_each_message_under_its_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_folder_of_an_attached_repository_names_its_project", "type": "test_start"}
running test_project.ResolutionTest.test_a_folder_of_an_attached_repository_names_its_project
passed test_project.ResolutionTest.test_a_folder_of_an_attached_repository_names_its_project (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058975, "status": "passed", "test": "test_project.ResolutionTest.test_a_folder_of_an_attached_repository_names_its_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_folder_that_cannot_be_consulted_leaves_the_project_undetermined", "type": "test_start"}
running test_project.ResolutionTest.test_a_folder_that_cannot_be_consulted_leaves_the_project_undetermined
passed test_project.ResolutionTest.test_a_folder_that_cannot_be_consulted_leaves_the_project_undetermined (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057051, "status": "passed", "test": "test_project.ResolutionTest.test_a_folder_that_cannot_be_consulted_leaves_the_project_undetermined", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_folder_that_cannot_be_read_is_reported", "type": "test_start"}
running test_project.ResolutionTest.test_a_folder_that_cannot_be_read_is_reported
passed test_project.ResolutionTest.test_a_folder_that_cannot_be_read_is_reported (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057896, "status": "passed", "test": "test_project.ResolutionTest.test_a_folder_that_cannot_be_read_is_reported", "type": "test_finish"}
running test_project.ResolutionTest.test_a_project_object_keeps_every_name_it_gives
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_project_object_keeps_every_name_it_gives", "type": "test_start"}
passed test_project.ResolutionTest.test_a_project_object_keeps_every_name_it_gives (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055544, "status": "passed", "test": "test_project.ResolutionTest.test_a_project_object_keeps_every_name_it_gives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_project_selected_earlier_does_not_decide_the_place", "type": "test_start"}
running test_project.ResolutionTest.test_a_project_selected_earlier_does_not_decide_the_place
passed test_project.ResolutionTest.test_a_project_selected_earlier_does_not_decide_the_place (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060791, "status": "passed", "test": "test_project.ResolutionTest.test_a_project_selected_earlier_does_not_decide_the_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_project_selected_earlier_does_not_fill_an_empty_folder", "type": "test_start"}
running test_project.ResolutionTest.test_a_project_selected_earlier_does_not_fill_an_empty_folder
passed test_project.ResolutionTest.test_a_project_selected_earlier_does_not_fill_an_empty_folder (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057481, "status": "passed", "test": "test_project.ResolutionTest.test_a_project_selected_earlier_does_not_fill_an_empty_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_project_selected_earlier_never_decides_an_attached_folder", "type": "test_start"}
running test_project.ResolutionTest.test_a_project_selected_earlier_never_decides_an_attached_folder
passed test_project.ResolutionTest.test_a_project_selected_earlier_never_decides_an_attached_folder (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056911, "status": "passed", "test": "test_project.ResolutionTest.test_a_project_selected_earlier_never_decides_an_attached_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_a_source_that_cannot_be_asked_is_reported_as_undetermined", "type": "test_start"}
running test_project.ResolutionTest.test_a_source_that_cannot_be_asked_is_reported_as_undetermined
passed test_project.ResolutionTest.test_a_source_that_cannot_be_asked_is_reported_as_undetermined (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057529, "status": "passed", "test": "test_project.ResolutionTest.test_a_source_that_cannot_be_asked_is_reported_as_undetermined", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_an_attached_repository_resolves_although_the_client_never_ran_there", "type": "test_start"}
running test_project.ResolutionTest.test_an_attached_repository_resolves_although_the_client_never_ran_there
passed test_project.ResolutionTest.test_an_attached_repository_resolves_although_the_client_never_ran_there (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057222, "status": "passed", "test": "test_project.ResolutionTest.test_an_attached_repository_resolves_although_the_client_never_ran_there", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_an_enclosing_folder_attaches_the_project_it_carries", "type": "test_start"}
running test_project.ResolutionTest.test_an_enclosing_folder_attaches_the_project_it_carries
passed test_project.ResolutionTest.test_an_enclosing_folder_attaches_the_project_it_carries (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056493, "status": "passed", "test": "test_project.ResolutionTest.test_an_enclosing_folder_attaches_the_project_it_carries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_no_project_is_the_outcome_when_no_attached_repository_contains_it", "type": "test_start"}
running test_project.ResolutionTest.test_no_project_is_the_outcome_when_no_attached_repository_contains_it
passed test_project.ResolutionTest.test_no_project_is_the_outcome_when_no_attached_repository_contains_it (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056098, "status": "passed", "test": "test_project.ResolutionTest.test_no_project_is_the_outcome_when_no_attached_repository_contains_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_only_the_folder_is_asked_about", "type": "test_start"}
running test_project.ResolutionTest.test_only_the_folder_is_asked_about
passed test_project.ResolutionTest.test_only_the_folder_is_asked_about (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059069, "status": "passed", "test": "test_project.ResolutionTest.test_only_the_folder_is_asked_about", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_the_answer_names_the_project_as_a_key_or_as_an_object", "type": "test_start"}
running test_project.ResolutionTest.test_the_answer_names_the_project_as_a_key_or_as_an_object
passed test_project.ResolutionTest.test_the_answer_names_the_project_as_a_key_or_as_an_object (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055007, "status": "passed", "test": "test_project.ResolutionTest.test_the_answer_names_the_project_as_a_key_or_as_an_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_the_closest_attached_folder_decides", "type": "test_start"}
running test_project.ResolutionTest.test_the_closest_attached_folder_decides
passed test_project.ResolutionTest.test_the_closest_attached_folder_decides (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058204, "status": "passed", "test": "test_project.ResolutionTest.test_the_closest_attached_folder_decides", "type": "test_finish"}
running test_project.ResolutionTest.test_the_engine_project_is_never_asked_about
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_the_engine_project_is_never_asked_about", "type": "test_start"}
passed test_project.ResolutionTest.test_the_engine_project_is_never_asked_about (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057625, "status": "passed", "test": "test_project.ResolutionTest.test_the_engine_project_is_never_asked_about", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_the_engine_project_never_becomes_the_sessions_project", "type": "test_start"}
running test_project.ResolutionTest.test_the_engine_project_never_becomes_the_sessions_project
passed test_project.ResolutionTest.test_the_engine_project_never_becomes_the_sessions_project (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057233, "status": "passed", "test": "test_project.ResolutionTest.test_the_engine_project_never_becomes_the_sessions_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ResolutionTest.test_the_folder_decides_although_the_engine_works_on_another_project", "type": "test_start"}
running test_project.ResolutionTest.test_the_folder_decides_although_the_engine_works_on_another_project
passed test_project.ResolutionTest.test_the_folder_decides_although_the_engine_works_on_another_project (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056937, "status": "passed", "test": "test_project.ResolutionTest.test_the_folder_decides_although_the_engine_works_on_another_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_cleared_project_is_not_restored_by_the_folder", "type": "test_start"}
running test_project.ScreenTest.test_a_cleared_project_is_not_restored_by_the_folder
passed test_project.ScreenTest.test_a_cleared_project_is_not_restored_by_the_folder (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064908, "status": "passed", "test": "test_project.ScreenTest.test_a_cleared_project_is_not_restored_by_the_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_folder_below_an_attached_place_belongs_to_that_place", "type": "test_start"}
running test_project.ScreenTest.test_a_folder_below_an_attached_place_belongs_to_that_place
passed test_project.ScreenTest.test_a_folder_below_an_attached_place_belongs_to_that_place (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059045, "status": "passed", "test": "test_project.ScreenTest.test_a_folder_below_an_attached_place_belongs_to_that_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_folder_project_is_active_on_the_first_screen", "type": "test_start"}
running test_project.ScreenTest.test_a_folder_project_is_active_on_the_first_screen
passed test_project.ScreenTest.test_a_folder_project_is_active_on_the_first_screen (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059729, "status": "passed", "test": "test_project.ScreenTest.test_a_folder_project_is_active_on_the_first_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_folder_project_scopes_every_read_of_the_session", "type": "test_start"}
running test_project.ScreenTest.test_a_folder_project_scopes_every_read_of_the_session
passed test_project.ScreenTest.test_a_folder_project_scopes_every_read_of_the_session (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064832, "status": "passed", "test": "test_project.ScreenTest.test_a_folder_project_scopes_every_read_of_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_folder_that_cannot_be_consulted_is_undetermined", "type": "test_start"}
running test_project.ScreenTest.test_a_folder_that_cannot_be_consulted_is_undetermined
passed test_project.ScreenTest.test_a_folder_that_cannot_be_consulted_is_undetermined (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062465, "status": "passed", "test": "test_project.ScreenTest.test_a_folder_that_cannot_be_consulted_is_undetermined", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_folder_that_cannot_be_read_is_undetermined", "type": "test_start"}
running test_project.ScreenTest.test_a_folder_that_cannot_be_read_is_undetermined
passed test_project.ScreenTest.test_a_folder_that_cannot_be_read_is_undetermined (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062827, "status": "passed", "test": "test_project.ScreenTest.test_a_folder_that_cannot_be_read_is_undetermined", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_later_engine_project_never_becomes_the_sessions_project", "type": "test_start"}
running test_project.ScreenTest.test_a_later_engine_project_never_becomes_the_sessions_project
passed test_project.ScreenTest.test_a_later_engine_project_never_becomes_the_sessions_project (0.070s)
FORGEL_TEST_EVENT {"duration": 0.06972, "status": "passed", "test": "test_project.ScreenTest.test_a_later_engine_project_never_becomes_the_sessions_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_does_not_fill_an_empty_start", "type": "test_start"}
running test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_does_not_fill_an_empty_start
passed test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_does_not_fill_an_empty_start (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060269, "status": "passed", "test": "test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_does_not_fill_an_empty_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_is_not_shown", "type": "test_start"}
running test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_is_not_shown
passed test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_is_not_shown (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059683, "status": "passed", "test": "test_project.ScreenTest.test_a_project_selected_by_an_earlier_session_is_not_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_selection_for_the_place_does_not_decide_the_screen", "type": "test_start"}
running test_project.ScreenTest.test_a_selection_for_the_place_does_not_decide_the_screen
passed test_project.ScreenTest.test_a_selection_for_the_place_does_not_decide_the_screen (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059931, "status": "passed", "test": "test_project.ScreenTest.test_a_selection_for_the_place_does_not_decide_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_selection_of_another_place_does_not_decide_this_folder", "type": "test_start"}
running test_project.ScreenTest.test_a_selection_of_another_place_does_not_decide_this_folder
passed test_project.ScreenTest.test_a_selection_of_another_place_does_not_decide_this_folder (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062148, "status": "passed", "test": "test_project.ScreenTest.test_a_selection_of_another_place_does_not_decide_this_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_source_that_cannot_be_asked_is_stated_on_the_screen", "type": "test_start"}
running test_project.ScreenTest.test_a_source_that_cannot_be_asked_is_stated_on_the_screen
passed test_project.ScreenTest.test_a_source_that_cannot_be_asked_is_stated_on_the_screen (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060896, "status": "passed", "test": "test_project.ScreenTest.test_a_source_that_cannot_be_asked_is_stated_on_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_switch_does_not_decide_a_later_session_in_the_same_place", "type": "test_start"}
running test_project.ScreenTest.test_a_switch_does_not_decide_a_later_session_in_the_same_place
passed test_project.ScreenTest.test_a_switch_does_not_decide_a_later_session_in_the_same_place (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063942, "status": "passed", "test": "test_project.ScreenTest.test_a_switch_does_not_decide_a_later_session_in_the_same_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_switch_during_the_session_replaces_the_resolved_project", "type": "test_start"}
running test_project.ScreenTest.test_a_switch_during_the_session_replaces_the_resolved_project
passed test_project.ScreenTest.test_a_switch_during_the_session_replaces_the_resolved_project (0.061s)
FORGEL_TEST_EVENT {"duration": 0.06124, "status": "passed", "test": "test_project.ScreenTest.test_a_switch_during_the_session_replaces_the_resolved_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_switch_is_not_overwritten_by_a_later_source", "type": "test_start"}
running test_project.ScreenTest.test_a_switch_is_not_overwritten_by_a_later_source
passed test_project.ScreenTest.test_a_switch_is_not_overwritten_by_a_later_source (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061347, "status": "passed", "test": "test_project.ScreenTest.test_a_switch_is_not_overwritten_by_a_later_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_a_switch_records_no_working_place", "type": "test_start"}
running test_project.ScreenTest.test_a_switch_records_no_working_place
passed test_project.ScreenTest.test_a_switch_records_no_working_place (0.060s)
running test_project.ScreenTest.test_an_engine_project_is_never_shown_as_active
FORGEL_TEST_EVENT {"duration": 0.059861, "status": "passed", "test": "test_project.ScreenTest.test_a_switch_records_no_working_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_an_engine_project_is_never_shown_as_active", "type": "test_start"}
passed test_project.ScreenTest.test_an_engine_project_is_never_shown_as_active (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062634, "status": "passed", "test": "test_project.ScreenTest.test_an_engine_project_is_never_shown_as_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_an_installation_operation_names_no_project", "type": "test_start"}
running test_project.ScreenTest.test_an_installation_operation_names_no_project
passed test_project.ScreenTest.test_an_installation_operation_names_no_project (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066878, "status": "passed", "test": "test_project.ScreenTest.test_an_installation_operation_names_no_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_clearing_the_project_returns_the_session_to_no_project", "type": "test_start"}
running test_project.ScreenTest.test_clearing_the_project_returns_the_session_to_no_project
passed test_project.ScreenTest.test_clearing_the_project_returns_the_session_to_no_project (0.081s)
FORGEL_TEST_EVENT {"duration": 0.081146, "status": "passed", "test": "test_project.ScreenTest.test_clearing_the_project_returns_the_session_to_no_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_every_project_request_of_the_session_names_the_active_project", "type": "test_start"}
running test_project.ScreenTest.test_every_project_request_of_the_session_names_the_active_project
passed test_project.ScreenTest.test_every_project_request_of_the_session_names_the_active_project (0.078s)
FORGEL_TEST_EVENT {"duration": 0.077988, "status": "passed", "test": "test_project.ScreenTest.test_every_project_request_of_the_session_names_the_active_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_no_project_is_stated_plainly_with_no_task_of_any_project", "type": "test_start"}
running test_project.ScreenTest.test_no_project_is_stated_plainly_with_no_task_of_any_project
passed test_project.ScreenTest.test_no_project_is_stated_plainly_with_no_task_of_any_project (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061916, "status": "passed", "test": "test_project.ScreenTest.test_no_project_is_stated_plainly_with_no_task_of_any_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_project.ScreenTest.test_the_owner_can_set_a_project_without_a_folder", "type": "test_start"}
running test_project.ScreenTest.test_the_owner_can_set_a_project_without_a_folder
passed test_project.ScreenTest.test_the_owner_can_set_a_project_without_a_folder (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060585, "status": "passed", "test": "test_project.ScreenTest.test_the_owner_can_set_a_project_without_a_folder", "type": "test_finish"}
running test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view (0.003s)
running test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order
FORGEL_TEST_EVENT {"duration": 0.002743, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order (0.001s)
running test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports
FORGEL_TEST_EVENT {"duration": 0.001144, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports (0.001s)
running test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.000954, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00117, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke", "type": "test_start"}
running test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke
passed test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke (0.001s)
running test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order
FORGEL_TEST_EVENT {"duration": 0.000809, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order (0.001s)
running test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once
FORGEL_TEST_EVENT {"duration": 0.001131, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00247, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once", "type": "test_finish"}
running test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001727, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again", "type": "test_start"}
running test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again
passed test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again (0.001s)
running test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once
FORGEL_TEST_EVENT {"duration": 0.001111, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once (0.001s)
running test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read
FORGEL_TEST_EVENT {"duration": 0.000899, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read", "type": "test_start"}
passed test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read (0.001s)
running test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard
FORGEL_TEST_EVENT {"duration": 0.001042, "status": "passed", "test": "test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard", "type": "test_start"}
passed test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard (2.099s)
FORGEL_TEST_EVENT {"duration": 2.098526, "status": "passed", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard", "type": "test_finish"}
running test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole", "type": "test_start"}
passed test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole (4.097s)
FORGEL_TEST_EVENT {"duration": 4.097322, "status": "passed", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input", "type": "test_start"}
running test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input
passed test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099115, "status": "passed", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow", "type": "test_start"}
running test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow
passed test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow (8.083s)
FORGEL_TEST_EVENT {"duration": 8.082789, "status": "passed", "test": "test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow", "type": "test_finish"}
running test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing", "type": "test_start"}
passed test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing (0.444s)
FORGEL_TEST_EVENT {"duration": 0.444165, "status": "passed", "test": "test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing", "type": "test_finish"}
running test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given", "type": "test_start"}
passed test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given (0.093s)
FORGEL_TEST_EVENT {"duration": 0.092992, "status": "passed", "test": "test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given", "type": "test_finish"}
running test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown", "type": "test_start"}
passed test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown (0.149s)
FORGEL_TEST_EVENT {"duration": 0.149285, "status": "passed", "test": "test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently", "type": "test_start"}
running test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently
passed test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently (0.086s)
FORGEL_TEST_EVENT {"duration": 0.086047, "status": "passed", "test": "test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently", "type": "test_finish"}
running test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen", "type": "test_start"}
passed test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085787, "status": "passed", "test": "test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for", "type": "test_start"}
running test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for
passed test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for (0.101s)
FORGEL_TEST_EVENT {"duration": 0.100575, "status": "passed", "test": "test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues", "type": "test_start"}
running test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues
passed test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues (0.080s)
running test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart
FORGEL_TEST_EVENT {"duration": 0.080354, "status": "passed", "test": "test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart", "type": "test_start"}
passed test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart (0.108s)
FORGEL_TEST_EVENT {"duration": 0.107841, "status": "passed", "test": "test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart", "type": "test_finish"}
running test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away", "type": "test_start"}
passed test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090893, "status": "passed", "test": "test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits", "type": "test_start"}
running test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits
passed test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086904, "status": "passed", "test": "test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits", "type": "test_finish"}
running test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so", "type": "test_start"}
passed test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000197, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden", "type": "test_start"}
running test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden
passed test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000167, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden", "type": "test_finish"}
running test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show", "type": "test_start"}
passed test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000551, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour", "type": "test_start"}
running test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour
passed test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000138, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff", "type": "test_start"}
running test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff
passed test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00014, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it", "type": "test_start"}
running test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it
passed test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00019, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language", "type": "test_start"}
running test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language
passed test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000141, "status": "passed", "test": "test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language", "type": "test_finish"}
running test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own", "type": "test_start"}
passed test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own", "type": "test_finish"}
running test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own
passed test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event", "type": "test_start"}
running test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event
passed test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event (0.000s)
running test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines", "type": "test_finish"}
passed test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines (0.000s)
running test_proposal.ProposalEventTest.test_an_action_is_still_an_action
passed test_proposal.ProposalEventTest.test_an_action_is_still_an_action (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalEventTest.test_an_action_is_still_an_action", "type": "test_start"}
running test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in
passed test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in (0.000s)
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "test_proposal.ProposalEventTest.test_an_action_is_still_an_action", "type": "test_finish"}
running test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide", "type": "test_start"}
passed test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide (0.468s)
FORGEL_TEST_EVENT {"duration": 0.468035, "status": "passed", "test": "test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide", "type": "test_finish"}
running test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance", "type": "test_start"}
passed test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054385, "status": "passed", "test": "test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing", "type": "test_start"}
running test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing
passed test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing (0.129s)
FORGEL_TEST_EVENT {"duration": 0.129116, "status": "passed", "test": "test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted", "type": "test_start"}
running test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted
passed test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted (0.102s)
FORGEL_TEST_EVENT {"duration": 0.102066, "status": "passed", "test": "test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided", "type": "test_start"}
running test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided
passed test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided (0.060s)
FORGEL_TEST_EVENT {"duration": 0.06026, "status": "passed", "test": "test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session", "type": "test_start"}
running test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session
passed test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session (0.107s)
running test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing
FORGEL_TEST_EVENT {"duration": 0.106723, "status": "passed", "test": "test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing", "type": "test_start"}
passed test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090704, "status": "passed", "test": "test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing", "type": "test_finish"}
running test_questions.AnswerDeliveryRuleTest.test_an_answer_is_written_while_the_requests_input_is_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.AnswerDeliveryRuleTest.test_an_answer_is_written_while_the_requests_input_is_open", "type": "test_start"}
passed test_questions.AnswerDeliveryRuleTest.test_an_answer_is_written_while_the_requests_input_is_open (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000144, "status": "passed", "test": "test_questions.AnswerDeliveryRuleTest.test_an_answer_is_written_while_the_requests_input_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_closed_input_is_not_delivered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_closed_input_is_not_delivered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_request_with_no_input_is_not_delivered", "type": "test_start"}
running test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_closed_input_is_not_delivered
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_request_with_no_input_is_not_delivered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.EndingDuringQuestionTest.test_ending_the_session_sends_no_answer", "type": "test_start"}
passed test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_closed_input_is_not_delivered (0.000s)
running test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_request_with_no_input_is_not_delivered
passed test_questions.AnswerDeliveryRuleTest.test_an_answer_to_a_request_with_no_input_is_not_delivered (0.000s)
running test_questions.EndingDuringQuestionTest.test_ending_the_session_sends_no_answer
passed test_questions.EndingDuringQuestionTest.test_ending_the_session_sends_no_answer (0.409s)
FORGEL_TEST_EVENT {"duration": 0.408759, "status": "passed", "test": "test_questions.EndingDuringQuestionTest.test_ending_the_session_sends_no_answer", "type": "test_finish"}
running test_questions.KeptQuestionTest.test_an_engine_that_refuses_the_answer_leaves_the_question_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.KeptQuestionTest.test_an_engine_that_refuses_the_answer_leaves_the_question_waiting", "type": "test_start"}
passed test_questions.KeptQuestionTest.test_an_engine_that_refuses_the_answer_leaves_the_question_waiting (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061076, "status": "passed", "test": "test_questions.KeptQuestionTest.test_an_engine_that_refuses_the_answer_leaves_the_question_waiting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.KeptQuestionTest.test_an_object_that_is_no_question_is_not_shown_or_asked", "type": "test_start"}
running test_questions.KeptQuestionTest.test_an_object_that_is_no_question_is_not_shown_or_asked
passed test_questions.KeptQuestionTest.test_an_object_that_is_no_question_is_not_shown_or_asked (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057168, "status": "passed", "test": "test_questions.KeptQuestionTest.test_an_object_that_is_no_question_is_not_shown_or_asked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.KeptQuestionTest.test_the_answer_to_a_kept_question_is_recorded_against_it", "type": "test_start"}
running test_questions.KeptQuestionTest.test_the_answer_to_a_kept_question_is_recorded_against_it
passed test_questions.KeptQuestionTest.test_the_answer_to_a_kept_question_is_recorded_against_it (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059128, "status": "passed", "test": "test_questions.KeptQuestionTest.test_the_answer_to_a_kept_question_is_recorded_against_it", "type": "test_finish"}
running test_questions.KeptQuestionTest.test_the_question_the_engine_keeps_is_shown_at_rest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.KeptQuestionTest.test_the_question_the_engine_keeps_is_shown_at_rest", "type": "test_start"}
passed test_questions.KeptQuestionTest.test_the_question_the_engine_keeps_is_shown_at_rest (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061825, "status": "passed", "test": "test_questions.KeptQuestionTest.test_the_question_the_engine_keeps_is_shown_at_rest", "type": "test_finish"}
running test_questions.MultipleAnswerTest.test_an_option_unchecked_before_confirming_is_not_delivered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.MultipleAnswerTest.test_an_option_unchecked_before_confirming_is_not_delivered", "type": "test_start"}
passed test_questions.MultipleAnswerTest.test_an_option_unchecked_before_confirming_is_not_delivered (0.088s)
FORGEL_TEST_EVENT {"duration": 0.087639, "status": "passed", "test": "test_questions.MultipleAnswerTest.test_an_option_unchecked_before_confirming_is_not_delivered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.MultipleAnswerTest.test_confirming_nothing_sends_nothing_and_says_what_is_missing", "type": "test_start"}
running test_questions.MultipleAnswerTest.test_confirming_nothing_sends_nothing_and_says_what_is_missing
passed test_questions.MultipleAnswerTest.test_confirming_nothing_sends_nothing_and_says_what_is_missing (0.079s)
FORGEL_TEST_EVENT {"duration": 0.078835, "status": "passed", "test": "test_questions.MultipleAnswerTest.test_confirming_nothing_sends_nothing_and_says_what_is_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.MultipleAnswerTest.test_the_checked_options_travel_with_the_typed_answer", "type": "test_start"}
running test_questions.MultipleAnswerTest.test_the_checked_options_travel_with_the_typed_answer
passed test_questions.MultipleAnswerTest.test_the_checked_options_travel_with_the_typed_answer (0.083s)
FORGEL_TEST_EVENT {"duration": 0.083279, "status": "passed", "test": "test_questions.MultipleAnswerTest.test_the_checked_options_travel_with_the_typed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.MultipleAnswerTest.test_typed_text_with_no_option_ticked_is_the_whole_answer", "type": "test_start"}
running test_questions.MultipleAnswerTest.test_typed_text_with_no_option_ticked_is_the_whole_answer
passed test_questions.MultipleAnswerTest.test_typed_text_with_no_option_ticked_is_the_whole_answer (0.083s)
FORGEL_TEST_EVENT {"duration": 0.083101, "status": "passed", "test": "test_questions.MultipleAnswerTest.test_typed_text_with_no_option_ticked_is_the_whole_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_a_multi_select_question_keeps_its_free_text_beside_the_checkboxes", "type": "test_start"}
running test_questions.QuestionDrawingTest.test_a_multi_select_question_keeps_its_free_text_beside_the_checkboxes
passed test_questions.QuestionDrawingTest.test_a_multi_select_question_keeps_its_free_text_beside_the_checkboxes (0.000s)
running test_questions.QuestionDrawingTest.test_a_multi_select_question_shows_a_checkbox_per_option
FORGEL_TEST_EVENT {"duration": 0.000267, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_a_multi_select_question_keeps_its_free_text_beside_the_checkboxes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_a_multi_select_question_shows_a_checkbox_per_option", "type": "test_start"}
passed test_questions.QuestionDrawingTest.test_a_multi_select_question_shows_a_checkbox_per_option (0.000s)
running test_questions.QuestionDrawingTest.test_a_single_question_always_offers_a_free_text_form
FORGEL_TEST_EVENT {"duration": 0.000209, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_a_multi_select_question_shows_a_checkbox_per_option", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_a_single_question_always_offers_a_free_text_form", "type": "test_start"}
passed test_questions.QuestionDrawingTest.test_a_single_question_always_offers_a_free_text_form (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000194, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_a_single_question_always_offers_a_free_text_form", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_a_single_question_shows_its_text_every_label_and_description", "type": "test_start"}
running test_questions.QuestionDrawingTest.test_a_single_question_shows_its_text_every_label_and_description
passed test_questions.QuestionDrawingTest.test_a_single_question_shows_its_text_every_label_and_description (0.000s)
running test_questions.QuestionDrawingTest.test_no_pending_question_draws_no_surface
FORGEL_TEST_EVENT {"duration": 0.000191, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_a_single_question_shows_its_text_every_label_and_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_no_pending_question_draws_no_surface", "type": "test_start"}
passed test_questions.QuestionDrawingTest.test_no_pending_question_draws_no_surface (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000191, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_no_pending_question_draws_no_surface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_several_questions_are_one_list_with_the_current_one_marked", "type": "test_start"}
running test_questions.QuestionDrawingTest.test_several_questions_are_one_list_with_the_current_one_marked
passed test_questions.QuestionDrawingTest.test_several_questions_are_one_list_with_the_current_one_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000298, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_several_questions_are_one_list_with_the_current_one_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_the_count_names_the_question_being_answered", "type": "test_start"}
running test_questions.QuestionDrawingTest.test_the_count_names_the_question_being_answered
passed test_questions.QuestionDrawingTest.test_the_count_names_the_question_being_answered (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000235, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_the_count_names_the_question_being_answered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_the_option_the_owner_picked_is_marked", "type": "test_start"}
running test_questions.QuestionDrawingTest.test_the_option_the_owner_picked_is_marked
passed test_questions.QuestionDrawingTest.test_the_option_the_owner_picked_is_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00022, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_the_option_the_owner_picked_is_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionDrawingTest.test_the_surface_speaks_the_owner_language", "type": "test_start"}
running test_questions.QuestionDrawingTest.test_the_surface_speaks_the_owner_language
passed test_questions.QuestionDrawingTest.test_the_surface_speaks_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000203, "status": "passed", "test": "test_questions.QuestionDrawingTest.test_the_surface_speaks_the_owner_language", "type": "test_finish"}
running test_questions.QuestionEventTest.test_a_question_answers_are_reported_as_pending_answered_or_withdrawn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_a_question_answers_are_reported_as_pending_answered_or_withdrawn", "type": "test_start"}
passed test_questions.QuestionEventTest.test_a_question_answers_are_reported_as_pending_answered_or_withdrawn (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "test_questions.QuestionEventTest.test_a_question_answers_are_reported_as_pending_answered_or_withdrawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_a_question_may_carry_its_own_report_as_one_object", "type": "test_start"}
running test_questions.QuestionEventTest.test_a_question_may_carry_its_own_report_as_one_object
passed test_questions.QuestionEventTest.test_a_question_may_carry_its_own_report_as_one_object (0.000s)
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "test_questions.QuestionEventTest.test_a_question_may_carry_its_own_report_as_one_object", "type": "test_finish"}
running test_questions.QuestionEventTest.test_a_question_naming_nothing_is_no_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_a_question_naming_nothing_is_no_event", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "test_questions.QuestionEventTest.test_a_question_naming_nothing_is_no_event", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_a_question_that_accepts_several_answers_says_so", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "test_questions.QuestionEventTest.test_a_question_that_accepts_several_answers_says_so", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_a_single_answer_question_is_an_event_of_its_own", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "test_questions.QuestionEventTest.test_a_single_answer_question_is_an_event_of_its_own", "type": "test_finish"}
passed test_questions.QuestionEventTest.test_a_question_naming_nothing_is_no_event (0.000s)
running test_questions.QuestionEventTest.test_a_question_that_accepts_several_answers_says_so
passed test_questions.QuestionEventTest.test_a_question_that_accepts_several_answers_says_so (0.000s)
running test_questions.QuestionEventTest.test_a_single_answer_question_is_an_event_of_its_own
passed test_questions.QuestionEventTest.test_a_single_answer_question_is_an_event_of_its_own (0.000s)
running test_questions.QuestionEventTest.test_an_action_and_a_text_are_still_what_they_were
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_an_action_and_a_text_are_still_what_they_were", "type": "test_start"}
passed test_questions.QuestionEventTest.test_an_action_and_a_text_are_still_what_they_were (0.000s)
running test_questions.QuestionEventTest.test_each_option_carries_its_answer_its_label_and_its_description
passed test_questions.QuestionEventTest.test_each_option_carries_its_answer_its_label_and_its_description (0.000s)
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "test_questions.QuestionEventTest.test_an_action_and_a_text_are_still_what_they_were", "type": "test_finish"}
running test_questions.QuestionEventTest.test_questions_asked_together_are_one_event_with_each_of_them
passed test_questions.QuestionEventTest.test_questions_asked_together_are_one_event_with_each_of_them (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_each_option_carries_its_answer_its_label_and_its_description", "type": "test_start"}
running test_questions.QuestionOutlivingItsRequestTest.test_a_question_left_by_a_finished_request_keeps_waiting
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "test_questions.QuestionEventTest.test_each_option_carries_its_answer_its_label_and_its_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionEventTest.test_questions_asked_together_are_one_event_with_each_of_them", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "test_questions.QuestionEventTest.test_questions_asked_together_are_one_event_with_each_of_them", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionOutlivingItsRequestTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_start"}
passed test_questions.QuestionOutlivingItsRequestTest.test_a_question_left_by_a_finished_request_keeps_waiting (0.086s)
FORGEL_TEST_EVENT {"duration": 0.086025, "status": "passed", "test": "test_questions.QuestionOutlivingItsRequestTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionOutlivingItsRequestTest.test_an_answer_after_the_request_ended_reaches_no_other_question", "type": "test_start"}
running test_questions.QuestionOutlivingItsRequestTest.test_an_answer_after_the_request_ended_reaches_no_other_question
passed test_questions.QuestionOutlivingItsRequestTest.test_an_answer_after_the_request_ended_reaches_no_other_question (0.096s)
FORGEL_TEST_EVENT {"duration": 0.096471, "status": "passed", "test": "test_questions.QuestionOutlivingItsRequestTest.test_an_answer_after_the_request_ended_reaches_no_other_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionScopeTest.test_a_failing_request_leaves_the_question_unanswered", "type": "test_start"}
running test_questions.QuestionScopeTest.test_a_failing_request_leaves_the_question_unanswered
passed test_questions.QuestionScopeTest.test_a_failing_request_leaves_the_question_unanswered (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063127, "status": "passed", "test": "test_questions.QuestionScopeTest.test_a_failing_request_leaves_the_question_unanswered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionScopeTest.test_a_later_request_asking_the_same_question_is_answered_again", "type": "test_start"}
running test_questions.QuestionScopeTest.test_a_later_request_asking_the_same_question_is_answered_again
passed test_questions.QuestionScopeTest.test_a_later_request_asking_the_same_question_is_answered_again (0.126s)
FORGEL_TEST_EVENT {"duration": 0.125637, "status": "passed", "test": "test_questions.QuestionScopeTest.test_a_later_request_asking_the_same_question_is_answered_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionScopeTest.test_a_question_the_engine_withdraws_stops_being_displayed", "type": "test_start"}
running test_questions.QuestionScopeTest.test_a_question_the_engine_withdraws_stops_being_displayed
passed test_questions.QuestionScopeTest.test_a_question_the_engine_withdraws_stops_being_displayed (0.567s)
FORGEL_TEST_EVENT {"duration": 0.566567, "status": "passed", "test": "test_questions.QuestionScopeTest.test_a_question_the_engine_withdraws_stops_being_displayed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionScopeTest.test_a_request_without_a_question_leaves_the_input_as_it_was", "type": "test_start"}
running test_questions.QuestionScopeTest.test_a_request_without_a_question_leaves_the_input_as_it_was
passed test_questions.QuestionScopeTest.test_a_request_without_a_question_leaves_the_input_as_it_was (0.060s)
FORGEL_TEST_EVENT {"duration": 0.06043, "status": "passed", "test": "test_questions.QuestionScopeTest.test_a_request_without_a_question_leaves_the_input_as_it_was", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionScopeTest.test_leaving_the_question_sends_no_answer", "type": "test_start"}
running test_questions.QuestionScopeTest.test_leaving_the_question_sends_no_answer
passed test_questions.QuestionScopeTest.test_leaving_the_question_sends_no_answer (0.080s)
running test_questions.QuestionScopeTest.test_the_keyboard_acts_inside_the_question_and_the_composed_text_stays
FORGEL_TEST_EVENT {"duration": 0.080074, "status": "passed", "test": "test_questions.QuestionScopeTest.test_leaving_the_question_sends_no_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.QuestionScopeTest.test_the_keyboard_acts_inside_the_question_and_the_composed_text_stays", "type": "test_start"}
passed test_questions.QuestionScopeTest.test_the_keyboard_acts_inside_the_question_and_the_composed_text_stays (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056601, "status": "passed", "test": "test_questions.QuestionScopeTest.test_the_keyboard_acts_inside_the_question_and_the_composed_text_stays", "type": "test_finish"}
running test_questions.SeveralQuestionsTest.test_each_answer_is_delivered_once_to_the_question_that_asked_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SeveralQuestionsTest.test_each_answer_is_delivered_once_to_the_question_that_asked_it", "type": "test_start"}
passed test_questions.SeveralQuestionsTest.test_each_answer_is_delivered_once_to_the_question_that_asked_it (0.089s)
FORGEL_TEST_EVENT {"duration": 0.088532, "status": "passed", "test": "test_questions.SeveralQuestionsTest.test_each_answer_is_delivered_once_to_the_question_that_asked_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SeveralQuestionsTest.test_the_count_follows_the_answer_being_given", "type": "test_start"}
running test_questions.SeveralQuestionsTest.test_the_count_follows_the_answer_being_given
passed test_questions.SeveralQuestionsTest.test_the_count_follows_the_answer_being_given (0.086s)
running test_questions.SeveralQuestionsTest.test_they_are_one_list_with_the_current_one_marked_and_the_rest_counted
FORGEL_TEST_EVENT {"duration": 0.085997, "status": "passed", "test": "test_questions.SeveralQuestionsTest.test_the_count_follows_the_answer_being_given", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SeveralQuestionsTest.test_they_are_one_list_with_the_current_one_marked_and_the_rest_counted", "type": "test_start"}
passed test_questions.SeveralQuestionsTest.test_they_are_one_list_with_the_current_one_marked_and_the_rest_counted (0.085s)
FORGEL_TEST_EVENT {"duration": 0.085258, "status": "passed", "test": "test_questions.SeveralQuestionsTest.test_they_are_one_list_with_the_current_one_marked_and_the_rest_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SharedIdentifierQuestionsTest.test_a_report_that_carries_the_whole_set_shows_each_of_its_questions", "type": "test_start"}
running test_questions.SharedIdentifierQuestionsTest.test_a_report_that_carries_the_whole_set_shows_each_of_its_questions
passed test_questions.SharedIdentifierQuestionsTest.test_a_report_that_carries_the_whole_set_shows_each_of_its_questions (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053184, "status": "passed", "test": "test_questions.SharedIdentifierQuestionsTest.test_a_report_that_carries_the_whole_set_shows_each_of_its_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SharedIdentifierQuestionsTest.test_an_answered_question_leaves_the_others_in_their_order", "type": "test_start"}
running test_questions.SharedIdentifierQuestionsTest.test_an_answered_question_leaves_the_others_in_their_order
passed test_questions.SharedIdentifierQuestionsTest.test_an_answered_question_leaves_the_others_in_their_order (0.088s)
running test_questions.SharedIdentifierQuestionsTest.test_each_answer_reaches_the_question_it_was_given_for
FORGEL_TEST_EVENT {"duration": 0.088403, "status": "passed", "test": "test_questions.SharedIdentifierQuestionsTest.test_an_answered_question_leaves_the_others_in_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SharedIdentifierQuestionsTest.test_each_answer_reaches_the_question_it_was_given_for", "type": "test_start"}
passed test_questions.SharedIdentifierQuestionsTest.test_each_answer_reaches_the_question_it_was_given_for (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093203, "status": "passed", "test": "test_questions.SharedIdentifierQuestionsTest.test_each_answer_reaches_the_question_it_was_given_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SharedIdentifierQuestionsTest.test_one_question_being_over_leaves_the_others_of_its_set", "type": "test_start"}
running test_questions.SharedIdentifierQuestionsTest.test_one_question_being_over_leaves_the_others_of_its_set
passed test_questions.SharedIdentifierQuestionsTest.test_one_question_being_over_leaves_the_others_of_its_set (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053531, "status": "passed", "test": "test_questions.SharedIdentifierQuestionsTest.test_one_question_being_over_leaves_the_others_of_its_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SharedIdentifierQuestionsTest.test_they_are_all_kept_in_the_order_they_were_asked", "type": "test_start"}
running test_questions.SharedIdentifierQuestionsTest.test_they_are_all_kept_in_the_order_they_were_asked
passed test_questions.SharedIdentifierQuestionsTest.test_they_are_all_kept_in_the_order_they_were_asked (0.079s)
FORGEL_TEST_EVENT {"duration": 0.078503, "status": "passed", "test": "test_questions.SharedIdentifierQuestionsTest.test_they_are_all_kept_in_the_order_they_were_asked", "type": "test_finish"}
running test_questions.ShownQuestionTest.test_a_question_is_shown_before_the_request_that_asked_it_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.ShownQuestionTest.test_a_question_is_shown_before_the_request_that_asked_it_ends", "type": "test_start"}
passed test_questions.ShownQuestionTest.test_a_question_is_shown_before_the_request_that_asked_it_ends (0.083s)
FORGEL_TEST_EVENT {"duration": 0.082982, "status": "passed", "test": "test_questions.ShownQuestionTest.test_a_question_is_shown_before_the_request_that_asked_it_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.ShownQuestionTest.test_the_question_and_its_options_are_shown_while_the_engine_waits", "type": "test_start"}
running test_questions.ShownQuestionTest.test_the_question_and_its_options_are_shown_while_the_engine_waits
passed test_questions.ShownQuestionTest.test_the_question_and_its_options_are_shown_while_the_engine_waits (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084008, "status": "passed", "test": "test_questions.ShownQuestionTest.test_the_question_and_its_options_are_shown_while_the_engine_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.ShownQuestionTest.test_the_rest_of_the_session_keeps_working_while_the_question_waits", "type": "test_start"}
running test_questions.ShownQuestionTest.test_the_rest_of_the_session_keeps_working_while_the_question_waits
passed test_questions.ShownQuestionTest.test_the_rest_of_the_session_keeps_working_while_the_question_waits (0.081s)
FORGEL_TEST_EVENT {"duration": 0.080622, "status": "passed", "test": "test_questions.ShownQuestionTest.test_the_rest_of_the_session_keeps_working_while_the_question_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SingleAnswerTest.test_the_answer_is_stated_as_taken_for_the_question_it_belongs_to", "type": "test_start"}
running test_questions.SingleAnswerTest.test_the_answer_is_stated_as_taken_for_the_question_it_belongs_to
passed test_questions.SingleAnswerTest.test_the_answer_is_stated_as_taken_for_the_question_it_belongs_to (0.090s)
FORGEL_TEST_EVENT {"duration": 0.089802, "status": "passed", "test": "test_questions.SingleAnswerTest.test_the_answer_is_stated_as_taken_for_the_question_it_belongs_to", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SingleAnswerTest.test_the_arrows_pick_an_option_and_confirming_delivers_it", "type": "test_start"}
running test_questions.SingleAnswerTest.test_the_arrows_pick_an_option_and_confirming_delivers_it
passed test_questions.SingleAnswerTest.test_the_arrows_pick_an_option_and_confirming_delivers_it (0.085s)
FORGEL_TEST_EVENT {"duration": 0.08452, "status": "passed", "test": "test_questions.SingleAnswerTest.test_the_arrows_pick_an_option_and_confirming_delivers_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SingleAnswerTest.test_the_arrows_return_to_an_option_after_typing", "type": "test_start"}
running test_questions.SingleAnswerTest.test_the_arrows_return_to_an_option_after_typing
passed test_questions.SingleAnswerTest.test_the_arrows_return_to_an_option_after_typing (0.079s)
FORGEL_TEST_EVENT {"duration": 0.079137, "status": "passed", "test": "test_questions.SingleAnswerTest.test_the_arrows_return_to_an_option_after_typing", "type": "test_finish"}
running test_questions.SingleAnswerTest.test_typing_an_answer_takes_the_place_of_the_picked_option
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.SingleAnswerTest.test_typing_an_answer_takes_the_place_of_the_picked_option", "type": "test_start"}
passed test_questions.SingleAnswerTest.test_typing_an_answer_takes_the_place_of_the_picked_option (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084186, "status": "passed", "test": "test_questions.SingleAnswerTest.test_typing_an_answer_takes_the_place_of_the_picked_option", "type": "test_finish"}
running test_questions.StateAnswerParsingTest.test_a_nested_question_is_found_and_an_answered_one_is_skipped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.StateAnswerParsingTest.test_a_nested_question_is_found_and_an_answered_one_is_skipped", "type": "test_start"}
passed test_questions.StateAnswerParsingTest.test_a_nested_question_is_found_and_an_answered_one_is_skipped (0.000s)
running test_questions.StateAnswerParsingTest.test_an_object_that_merely_has_an_identifier_and_a_title_is_no_question
FORGEL_TEST_EVENT {"duration": 0.000117, "status": "passed", "test": "test_questions.StateAnswerParsingTest.test_a_nested_question_is_found_and_an_answered_one_is_skipped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.StateAnswerParsingTest.test_an_object_that_merely_has_an_identifier_and_a_title_is_no_question", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "test_questions.StateAnswerParsingTest.test_an_object_that_merely_has_an_identifier_and_a_title_is_no_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_questions.StateAnswerParsingTest.test_questions_are_read_from_the_state_they_are_kept_in", "type": "test_start"}
passed test_questions.StateAnswerParsingTest.test_an_object_that_merely_has_an_identifier_and_a_title_is_no_question (0.000s)
running test_questions.StateAnswerParsingTest.test_questions_are_read_from_the_state_they_are_kept_in
passed test_questions.StateAnswerParsingTest.test_questions_are_read_from_the_state_they_are_kept_in (0.000s)
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "test_questions.StateAnswerParsingTest.test_questions_are_read_from_the_state_they_are_kept_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_bracketed_value_is_masked_with_its_brackets", "type": "test_start"}
running test_redact.LineBreakAndPunctuationFormTest.test_a_bracketed_value_is_masked_with_its_brackets
passed test_redact.LineBreakAndPunctuationFormTest.test_a_bracketed_value_is_masked_with_its_brackets (0.000s)
running test_redact.LineBreakAndPunctuationFormTest.test_a_label_without_a_value_stays_as_written
FORGEL_TEST_EVENT {"duration": 0.000222, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_bracketed_value_is_masked_with_its_brackets", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_label_without_a_value_stays_as_written", "type": "test_start"}
passed test_redact.LineBreakAndPunctuationFormTest.test_a_label_without_a_value_stays_as_written (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000261, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_label_without_a_value_stays_as_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_a_colon_is_masked", "type": "test_start"}
running test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_a_colon_is_masked
passed test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_a_colon_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_a_colon_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_the_label_is_masked", "type": "test_start"}
running test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_the_label_is_masked
passed test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_the_label_is_masked (0.000s)
running test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_next_line_keeps_the_line_count
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_line_after_the_label_is_masked", "type": "test_finish"}
passed test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_next_line_keeps_the_line_count (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_next_line_keeps_the_line_count", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_a_value_on_the_next_line_keeps_the_line_count", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_any_whitespace_with_a_line_break_separates", "type": "test_start"}
running test_redact.LineBreakAndPunctuationFormTest.test_any_whitespace_with_a_line_break_separates
passed test_redact.LineBreakAndPunctuationFormTest.test_any_whitespace_with_a_line_break_separates (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000164, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_any_whitespace_with_a_line_break_separates", "type": "test_finish"}
running test_redact.LineBreakAndPunctuationFormTest.test_other_lines_stay_character_for_character
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_other_lines_stay_character_for_character", "type": "test_start"}
passed test_redact.LineBreakAndPunctuationFormTest.test_other_lines_stay_character_for_character (0.000s)
running test_redact.LineBreakAndPunctuationFormTest.test_punctuation_before_a_value_is_masked_with_it
FORGEL_TEST_EVENT {"duration": 9.9e-05, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_other_lines_stay_character_for_character", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_punctuation_before_a_value_is_masked_with_it", "type": "test_start"}
passed test_redact.LineBreakAndPunctuationFormTest.test_punctuation_before_a_value_is_masked_with_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000177, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_punctuation_before_a_value_is_masked_with_it", "type": "test_finish"}
running test_redact.LineBreakAndPunctuationFormTest.test_secret_free_multiline_text_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_secret_free_multiline_text_is_unchanged", "type": "test_start"}
passed test_redact.LineBreakAndPunctuationFormTest.test_secret_free_multiline_text_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000181, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_secret_free_multiline_text_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.LineBreakAndPunctuationFormTest.test_the_new_forms_are_idempotent_and_carry_one_marker", "type": "test_start"}
running test_redact.LineBreakAndPunctuationFormTest.test_the_new_forms_are_idempotent_and_carry_one_marker
passed test_redact.LineBreakAndPunctuationFormTest.test_the_new_forms_are_idempotent_and_carry_one_marker (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000197, "status": "passed", "test": "test_redact.LineBreakAndPunctuationFormTest.test_the_new_forms_are_idempotent_and_carry_one_marker", "type": "test_finish"}
running test_redact.RedactFormTest.test_a_colon_joined_value_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_colon_joined_value_is_masked", "type": "test_start"}
passed test_redact.RedactFormTest.test_a_colon_joined_value_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_a_colon_joined_value_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_compound_label_is_masked", "type": "test_start"}
running test_redact.RedactFormTest.test_a_compound_label_is_masked
passed test_redact.RedactFormTest.test_a_compound_label_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000132, "status": "passed", "test": "test_redact.RedactFormTest.test_a_compound_label_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_double_quoted_label_keeps_its_quotes_and_masks_the_value", "type": "test_start"}
running test_redact.RedactFormTest.test_a_double_quoted_label_keeps_its_quotes_and_masks_the_value
passed test_redact.RedactFormTest.test_a_double_quoted_label_keeps_its_quotes_and_masks_the_value (0.000s)
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_a_double_quoted_label_keeps_its_quotes_and_masks_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_json_style_label_masks_its_value", "type": "test_start"}
running test_redact.RedactFormTest.test_a_json_style_label_masks_its_value
passed test_redact.RedactFormTest.test_a_json_style_label_masks_its_value (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000137, "status": "passed", "test": "test_redact.RedactFormTest.test_a_json_style_label_masks_its_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_mentioned_label_is_left_alone", "type": "test_start"}
running test_redact.RedactFormTest.test_a_mentioned_label_is_left_alone
passed test_redact.RedactFormTest.test_a_mentioned_label_is_left_alone (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000254, "status": "passed", "test": "test_redact.RedactFormTest.test_a_mentioned_label_is_left_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_quoted_label_does_not_mask_its_neighbours", "type": "test_start"}
running test_redact.RedactFormTest.test_a_quoted_label_does_not_mask_its_neighbours
passed test_redact.RedactFormTest.test_a_quoted_label_does_not_mask_its_neighbours (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000153, "status": "passed", "test": "test_redact.RedactFormTest.test_a_quoted_label_does_not_mask_its_neighbours", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_quoted_label_keeps_repeated_separators_visible", "type": "test_start"}
running test_redact.RedactFormTest.test_a_quoted_label_keeps_repeated_separators_visible
passed test_redact.RedactFormTest.test_a_quoted_label_keeps_repeated_separators_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_a_quoted_label_keeps_repeated_separators_visible", "type": "test_finish"}
running test_redact.RedactFormTest.test_a_quoted_label_masks_an_unquoted_value
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_quoted_label_masks_an_unquoted_value", "type": "test_start"}
passed test_redact.RedactFormTest.test_a_quoted_label_masks_an_unquoted_value (0.000s)
FORGEL_TEST_EVENT {"duration": 9.7e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_a_quoted_label_masks_an_unquoted_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_quoted_value_is_masked_between_its_quotes", "type": "test_start"}
running test_redact.RedactFormTest.test_a_quoted_value_is_masked_between_its_quotes
passed test_redact.RedactFormTest.test_a_quoted_value_is_masked_between_its_quotes (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000135, "status": "passed", "test": "test_redact.RedactFormTest.test_a_quoted_value_is_masked_between_its_quotes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_russian_label_is_masked", "type": "test_start"}
running test_redact.RedactFormTest.test_a_russian_label_is_masked
passed test_redact.RedactFormTest.test_a_russian_label_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_a_russian_label_is_masked", "type": "test_finish"}
running test_redact.RedactFormTest.test_a_single_quoted_label_keeps_its_quotes_and_masks_the_value
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_single_quoted_label_keeps_its_quotes_and_masks_the_value", "type": "test_start"}
passed test_redact.RedactFormTest.test_a_single_quoted_label_keeps_its_quotes_and_masks_the_value (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "test_redact.RedactFormTest.test_a_single_quoted_label_keeps_its_quotes_and_masks_the_value", "type": "test_finish"}
running test_redact.RedactFormTest.test_a_whitespace_joined_value_still_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_a_whitespace_joined_value_still_is_masked", "type": "test_start"}
passed test_redact.RedactFormTest.test_a_whitespace_joined_value_still_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_a_whitespace_joined_value_still_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_an_authorization_scheme_stays_visible", "type": "test_start"}
running test_redact.RedactFormTest.test_an_authorization_scheme_stays_visible
passed test_redact.RedactFormTest.test_an_authorization_scheme_stays_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_an_authorization_scheme_stays_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_an_equals_joined_value_is_masked", "type": "test_start"}
running test_redact.RedactFormTest.test_an_equals_joined_value_is_masked
passed test_redact.RedactFormTest.test_an_equals_joined_value_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_an_equals_joined_value_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_each_masked_value_carries_exactly_one_marker", "type": "test_start"}
running test_redact.RedactFormTest.test_each_masked_value_carries_exactly_one_marker
passed test_redact.RedactFormTest.test_each_masked_value_carries_exactly_one_marker (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000128, "status": "passed", "test": "test_redact.RedactFormTest.test_each_masked_value_carries_exactly_one_marker", "type": "test_finish"}
running test_redact.RedactFormTest.test_every_separator_character_stays_visible
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_every_separator_character_stays_visible", "type": "test_start"}
passed test_redact.RedactFormTest.test_every_separator_character_stays_visible (0.000s)
running test_redact.RedactFormTest.test_no_character_of_a_quoted_secret_stays_visible
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "test_redact.RedactFormTest.test_every_separator_character_stays_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_no_character_of_a_quoted_secret_stays_visible", "type": "test_start"}
passed test_redact.RedactFormTest.test_no_character_of_a_quoted_secret_stays_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "test_redact.RedactFormTest.test_no_character_of_a_quoted_secret_stays_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_redaction_is_idempotent", "type": "test_start"}
running test_redact.RedactFormTest.test_redaction_is_idempotent
passed test_redact.RedactFormTest.test_redaction_is_idempotent (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000317, "status": "passed", "test": "test_redact.RedactFormTest.test_redaction_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.RedactFormTest.test_secret_free_text_is_unchanged", "type": "test_start"}
running test_redact.RedactFormTest.test_secret_free_text_is_unchanged
passed test_redact.RedactFormTest.test_secret_free_text_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00014, "status": "passed", "test": "test_redact.RedactFormTest.test_secret_free_text_is_unchanged", "type": "test_finish"}
running test_redact.ScreenMaskingTest.test_a_quoted_label_in_an_engine_reply_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.ScreenMaskingTest.test_a_quoted_label_in_an_engine_reply_is_masked", "type": "test_start"}
passed test_redact.ScreenMaskingTest.test_a_quoted_label_in_an_engine_reply_is_masked (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067055, "status": "passed", "test": "test_redact.ScreenMaskingTest.test_a_quoted_label_in_an_engine_reply_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.ScreenMaskingTest.test_a_value_on_the_next_line_of_a_reply_is_masked", "type": "test_start"}
running test_redact.ScreenMaskingTest.test_a_value_on_the_next_line_of_a_reply_is_masked
passed test_redact.ScreenMaskingTest.test_a_value_on_the_next_line_of_a_reply_is_masked (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068414, "status": "passed", "test": "test_redact.ScreenMaskingTest.test_a_value_on_the_next_line_of_a_reply_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.ScreenMaskingTest.test_an_engine_error_is_masked_before_display", "type": "test_start"}
running test_redact.ScreenMaskingTest.test_an_engine_error_is_masked_before_display
passed test_redact.ScreenMaskingTest.test_an_engine_error_is_masked_before_display (0.065s)
FORGEL_TEST_EVENT {"duration": 0.06468, "status": "passed", "test": "test_redact.ScreenMaskingTest.test_an_engine_error_is_masked_before_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.ScreenMaskingTest.test_an_engine_reply_is_masked_before_display", "type": "test_start"}
running test_redact.ScreenMaskingTest.test_an_engine_reply_is_masked_before_display
passed test_redact.ScreenMaskingTest.test_an_engine_reply_is_masked_before_display (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069049, "status": "passed", "test": "test_redact.ScreenMaskingTest.test_an_engine_reply_is_masked_before_display", "type": "test_finish"}
running test_redact.ScreenMaskingTest.test_engine_state_shown_in_the_session_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact.ScreenMaskingTest.test_engine_state_shown_in_the_session_is_masked", "type": "test_start"}
passed test_redact.ScreenMaskingTest.test_engine_state_shown_in_the_session_is_masked (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069503, "status": "passed", "test": "test_redact.ScreenMaskingTest.test_engine_state_shown_in_the_session_is_masked", "type": "test_finish"}
running test_redact_descriptor.DescriptorFormTest.test_a_descriptor_before_the_value_keeps_the_label_visible
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_a_descriptor_before_the_value_keeps_the_label_visible", "type": "test_start"}
passed test_redact_descriptor.DescriptorFormTest.test_a_descriptor_before_the_value_keeps_the_label_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000376, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_a_descriptor_before_the_value_keeps_the_label_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_a_russian_label_with_a_descriptor_is_masked", "type": "test_start"}
running test_redact_descriptor.DescriptorFormTest.test_a_russian_label_with_a_descriptor_is_masked
passed test_redact_descriptor.DescriptorFormTest.test_a_russian_label_with_a_descriptor_is_masked (0.000s)
running test_redact_descriptor.DescriptorFormTest.test_a_sentence_that_begins_with_the_label_is_masked
FORGEL_TEST_EVENT {"duration": 0.000226, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_a_russian_label_with_a_descriptor_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_a_sentence_that_begins_with_the_label_is_masked", "type": "test_start"}
passed test_redact_descriptor.DescriptorFormTest.test_a_sentence_that_begins_with_the_label_is_masked (0.000s)
running test_redact_descriptor.DescriptorFormTest.test_no_part_of_the_credential_stays_visible
FORGEL_TEST_EVENT {"duration": 0.000165, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_a_sentence_that_begins_with_the_label_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_no_part_of_the_credential_stays_visible", "type": "test_start"}
passed test_redact_descriptor.DescriptorFormTest.test_no_part_of_the_credential_stays_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000222, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_no_part_of_the_credential_stays_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_prose_without_a_value_stays_unchanged", "type": "test_start"}
running test_redact_descriptor.DescriptorFormTest.test_prose_without_a_value_stays_unchanged
passed test_redact_descriptor.DescriptorFormTest.test_prose_without_a_value_stays_unchanged (0.000s)
running test_redact_descriptor.DescriptorFormTest.test_several_ordinary_words_keep_the_value_the_credential
FORGEL_TEST_EVENT {"duration": 0.000281, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_prose_without_a_value_stays_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_several_ordinary_words_keep_the_value_the_credential", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000156, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_several_ordinary_words_keep_the_value_the_credential", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_the_descriptor_correction_is_idempotent", "type": "test_start"}
passed test_redact_descriptor.DescriptorFormTest.test_several_ordinary_words_keep_the_value_the_credential (0.000s)
running test_redact_descriptor.DescriptorFormTest.test_the_descriptor_correction_is_idempotent
passed test_redact_descriptor.DescriptorFormTest.test_the_descriptor_correction_is_idempotent (0.000s)
running test_redact_descriptor.DescriptorFormTest.test_the_previously_masked_forms_are_unchanged
FORGEL_TEST_EVENT {"duration": 0.000317, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_the_descriptor_correction_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorFormTest.test_the_previously_masked_forms_are_unchanged", "type": "test_start"}
passed test_redact_descriptor.DescriptorFormTest.test_the_previously_masked_forms_are_unchanged (0.000s)
running test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_hides_the_credential
FORGEL_TEST_EVENT {"duration": 0.000221, "status": "passed", "test": "test_redact_descriptor.DescriptorFormTest.test_the_previously_masked_forms_are_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_hides_the_credential", "type": "test_start"}
passed test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_hides_the_credential (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055869, "status": "passed", "test": "test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_hides_the_credential", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_read_failure_hides_the_credential", "type": "test_start"}
running test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_read_failure_hides_the_credential
passed test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_read_failure_hides_the_credential (0.056s)
FORGEL_TEST_EVENT {"duration": 0.05583, "status": "passed", "test": "test_redact_descriptor.DescriptorRetentionTest.test_the_retained_state_read_failure_hides_the_credential", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_masks_its_value", "type": "test_start"}
running test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_masks_its_value
passed test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_masks_its_value (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000332, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_masks_its_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_matches_its_spaced_equivalent", "type": "test_start"}
running test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_matches_its_spaced_equivalent
passed test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_matches_its_spaced_equivalent (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001518, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_matches_its_spaced_equivalent", "type": "test_finish"}
running test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_without_a_value_is_left_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_without_a_value_is_left_alone", "type": "test_start"}
passed test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_without_a_value_is_left_alone (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000291, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_a_joined_label_without_a_value_is_left_alone", "type": "test_finish"}
running test_redact_french_joined.JoinedFrenchLabelTest.test_every_joined_spelling_removes_the_value
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_every_joined_spelling_removes_the_value", "type": "test_start"}
passed test_redact_french_joined.JoinedFrenchLabelTest.test_every_joined_spelling_removes_the_value (0.000s)
running test_redact_french_joined.JoinedFrenchLabelTest.test_joined_masking_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.000378, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_every_joined_spelling_removes_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_joined_masking_is_idempotent", "type": "test_start"}
passed test_redact_french_joined.JoinedFrenchLabelTest.test_joined_masking_is_idempotent (0.000s)
running test_redact_french_joined.JoinedFrenchLabelTest.test_other_labels_and_the_spaced_form_still_redact
FORGEL_TEST_EVENT {"duration": 0.000166, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_joined_masking_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_other_labels_and_the_spaced_form_still_redact", "type": "test_start"}
passed test_redact_french_joined.JoinedFrenchLabelTest.test_other_labels_and_the_spaced_form_still_redact (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000149, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchLabelTest.test_other_labels_and_the_spaced_form_still_redact", "type": "test_finish"}
running test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_error_is_masked_before_display_and_retention
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_error_is_masked_before_display_and_retention", "type": "test_start"}
passed test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_error_is_masked_before_display_and_retention (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056768, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_error_is_masked_before_display_and_retention", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_reply_is_masked_before_display", "type": "test_start"}
running test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_reply_is_masked_before_display
passed test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_reply_is_masked_before_display (0.056s)
running test_redact_french_joined.JoinedFrenchRetentionTest.test_the_joined_state_is_retained_masked
FORGEL_TEST_EVENT {"duration": 0.056152, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchRetentionTest.test_a_joined_reply_is_masked_before_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_joined.JoinedFrenchRetentionTest.test_the_joined_state_is_retained_masked", "type": "test_start"}
passed test_redact_french_joined.JoinedFrenchRetentionTest.test_the_joined_state_is_retained_masked (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058204, "status": "passed", "test": "test_redact_french_joined.JoinedFrenchRetentionTest.test_the_joined_state_is_retained_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_error_is_masked_before_display_and_retention", "type": "test_start"}
running test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_error_is_masked_before_display_and_retention
passed test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_error_is_masked_before_display_and_retention (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056786, "status": "passed", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_error_is_masked_before_display_and_retention", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_reply_is_masked_before_display", "type": "test_start"}
running test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_reply_is_masked_before_display
passed test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_reply_is_masked_before_display (0.057s)
FORGEL_TEST_EVENT {"duration": 0.05704, "status": "passed", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_french_reply_is_masked_before_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_error_is_masked_before_display_and_retention", "type": "test_start"}
running test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_error_is_masked_before_display_and_retention
passed test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_error_is_masked_before_display_and_retention (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057377, "status": "passed", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_error_is_masked_before_display_and_retention", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_reply_is_masked_before_display", "type": "test_start"}
running test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_reply_is_masked_before_display
passed test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_reply_is_masked_before_display (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055983, "status": "passed", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_a_spanish_reply_is_masked_before_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_french_state_is_retained_masked", "type": "test_start"}
running test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_french_state_is_retained_masked
passed test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_french_state_is_retained_masked (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057951, "status": "passed", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_french_state_is_retained_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_spanish_state_is_retained_masked", "type": "test_start"}
running test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_spanish_state_is_retained_masked
passed test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_spanish_state_is_retained_masked (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057889, "status": "passed", "test": "test_redact_french_spanish.FrenchAndSpanishSessionTest.test_the_spanish_state_is_retained_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_a_french_label_inside_another_language_is_masked", "type": "test_start"}
running test_redact_french_spanish.FrenchLabelTest.test_a_french_label_inside_another_language_is_masked
passed test_redact_french_spanish.FrenchLabelTest.test_a_french_label_inside_another_language_is_masked (0.000s)
running test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_is_masked
FORGEL_TEST_EVENT {"duration": 0.000252, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_a_french_label_inside_another_language_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_is_masked", "type": "test_start"}
passed test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_is_masked (0.000s)
running test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_tolerates_any_whitespace
FORGEL_TEST_EVENT {"duration": 0.000261, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_tolerates_any_whitespace", "type": "test_start"}
passed test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_tolerates_any_whitespace (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000181, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_a_french_password_label_tolerates_any_whitespace", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_every_french_value_of_one_line_is_masked", "type": "test_start"}
running test_redact_french_spanish.FrenchLabelTest.test_every_french_value_of_one_line_is_masked
passed test_redact_french_spanish.FrenchLabelTest.test_every_french_value_of_one_line_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000214, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_every_french_value_of_one_line_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_french_masking_is_idempotent", "type": "test_start"}
running test_redact_french_spanish.FrenchLabelTest.test_french_masking_is_idempotent
passed test_redact_french_spanish.FrenchLabelTest.test_french_masking_is_idempotent (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000186, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_french_masking_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_french_prose_without_a_value_is_unchanged", "type": "test_start"}
running test_redact_french_spanish.FrenchLabelTest.test_french_prose_without_a_value_is_unchanged
passed test_redact_french_spanish.FrenchLabelTest.test_french_prose_without_a_value_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000285, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_french_prose_without_a_value_is_unchanged", "type": "test_finish"}
running test_redact_french_spanish.FrenchLabelTest.test_no_part_of_a_french_value_stays_visible
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_no_part_of_a_french_value_stays_visible", "type": "test_start"}
passed test_redact_french_spanish.FrenchLabelTest.test_no_part_of_a_french_value_stays_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000143, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_no_part_of_a_french_value_stays_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_the_french_separators_match_the_existing_ones", "type": "test_start"}
running test_redact_french_spanish.FrenchLabelTest.test_the_french_separators_match_the_existing_ones
passed test_redact_french_spanish.FrenchLabelTest.test_the_french_separators_match_the_existing_ones (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000268, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_the_french_separators_match_the_existing_ones", "type": "test_finish"}
running test_redact_french_spanish.FrenchLabelTest.test_the_french_words_for_key_token_and_secret_are_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.FrenchLabelTest.test_the_french_words_for_key_token_and_secret_are_masked", "type": "test_start"}
passed test_redact_french_spanish.FrenchLabelTest.test_the_french_words_for_key_token_and_secret_are_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000227, "status": "passed", "test": "test_redact_french_spanish.FrenchLabelTest.test_the_french_words_for_key_token_and_secret_are_masked", "type": "test_finish"}
running test_redact_french_spanish.SpanishLabelTest.test_a_spanish_label_inside_another_language_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_a_spanish_label_inside_another_language_is_masked", "type": "test_start"}
passed test_redact_french_spanish.SpanishLabelTest.test_a_spanish_label_inside_another_language_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_a_spanish_label_inside_another_language_is_masked", "type": "test_finish"}
running test_redact_french_spanish.SpanishLabelTest.test_a_spanish_password_label_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_a_spanish_password_label_is_masked", "type": "test_start"}
passed test_redact_french_spanish.SpanishLabelTest.test_a_spanish_password_label_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000188, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_a_spanish_password_label_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_every_spanish_value_of_one_line_is_masked", "type": "test_start"}
running test_redact_french_spanish.SpanishLabelTest.test_every_spanish_value_of_one_line_is_masked
passed test_redact_french_spanish.SpanishLabelTest.test_every_spanish_value_of_one_line_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000101, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_every_spanish_value_of_one_line_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_no_part_of_a_spanish_value_stays_visible", "type": "test_start"}
running test_redact_french_spanish.SpanishLabelTest.test_no_part_of_a_spanish_value_stays_visible
passed test_redact_french_spanish.SpanishLabelTest.test_no_part_of_a_spanish_value_stays_visible (0.000s)
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_no_part_of_a_spanish_value_stays_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_spanish_masking_is_idempotent", "type": "test_start"}
running test_redact_french_spanish.SpanishLabelTest.test_spanish_masking_is_idempotent
passed test_redact_french_spanish.SpanishLabelTest.test_spanish_masking_is_idempotent (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_spanish_masking_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_spanish_prose_without_a_value_is_unchanged", "type": "test_start"}
running test_redact_french_spanish.SpanishLabelTest.test_spanish_prose_without_a_value_is_unchanged
passed test_redact_french_spanish.SpanishLabelTest.test_spanish_prose_without_a_value_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000151, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_spanish_prose_without_a_value_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_the_english_and_russian_forms_are_unchanged", "type": "test_start"}
running test_redact_french_spanish.SpanishLabelTest.test_the_english_and_russian_forms_are_unchanged
passed test_redact_french_spanish.SpanishLabelTest.test_the_english_and_russian_forms_are_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_the_english_and_russian_forms_are_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_the_spanish_separators_match_the_existing_ones", "type": "test_start"}
running test_redact_french_spanish.SpanishLabelTest.test_the_spanish_separators_match_the_existing_ones
passed test_redact_french_spanish.SpanishLabelTest.test_the_spanish_separators_match_the_existing_ones (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000167, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_the_spanish_separators_match_the_existing_ones", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_french_spanish.SpanishLabelTest.test_the_spanish_words_for_key_and_secret_are_masked", "type": "test_start"}
running test_redact_french_spanish.SpanishLabelTest.test_the_spanish_words_for_key_and_secret_are_masked
passed test_redact_french_spanish.SpanishLabelTest.test_the_spanish_words_for_key_and_secret_are_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "test_redact_french_spanish.SpanishLabelTest.test_the_spanish_words_for_key_and_secret_are_masked", "type": "test_finish"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_bare_value_ending_the_clause_is_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_bare_value_ending_the_clause_is_masked", "type": "test_start"}
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_bare_value_ending_the_clause_is_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000107, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_bare_value_ending_the_clause_is_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_double_quoted_label_masks_a_bare_value", "type": "test_start"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_double_quoted_label_masks_a_bare_value
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_double_quoted_label_masks_a_bare_value (0.000s)
FORGEL_TEST_EVENT {"duration": 9.7e-05, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_double_quoted_label_masks_a_bare_value", "type": "test_finish"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_quoted_value_is_still_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_quoted_value_is_still_masked", "type": "test_start"}
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_quoted_value_is_still_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 6.7e-05, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_quoted_value_is_still_masked", "type": "test_finish"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_separator_is_still_masked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_separator_is_still_masked", "type": "test_start"}
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_separator_is_still_masked (0.000s)
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_label_with_a_separator_is_still_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_that_merely_continues_the_sentence_is_left_alone", "type": "test_start"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_that_merely_continues_the_sentence_is_left_alone
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_that_merely_continues_the_sentence_is_left_alone (0.000s)
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_that_merely_continues_the_sentence_is_left_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_without_a_value_is_left_alone", "type": "test_start"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_without_a_value_is_left_alone
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_without_a_value_is_left_alone (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000215, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_quoted_word_without_a_value_is_left_alone", "type": "test_finish"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_single_quoted_label_masks_a_bare_value
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_single_quoted_label_masks_a_bare_value", "type": "test_start"}
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_single_quoted_label_masks_a_bare_value (0.000s)
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_an_unquoted_label_still_masks_a_bare_value
FORGEL_TEST_EVENT {"duration": 0.000249, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_a_single_quoted_label_masks_a_bare_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_an_unquoted_label_still_masks_a_bare_value", "type": "test_start"}
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_an_unquoted_label_still_masks_a_bare_value (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000178, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_an_unquoted_label_still_masks_a_bare_value", "type": "test_finish"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_output_without_a_binding_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_output_without_a_binding_is_unchanged", "type": "test_start"}
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_output_without_a_binding_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000253, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_output_without_a_binding_is_unchanged", "type": "test_finish"}
running test_redact_quoted_bare.QuotedLabelBareValueTest.test_the_new_form_is_idempotent_and_carries_one_marker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_the_new_form_is_idempotent_and_carries_one_marker", "type": "test_start"}
passed test_redact_quoted_bare.QuotedLabelBareValueTest.test_the_new_form_is_idempotent_and_carries_one_marker (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000131, "status": "passed", "test": "test_redact_quoted_bare.QuotedLabelBareValueTest.test_the_new_form_is_idempotent_and_carries_one_marker", "type": "test_finish"}
running test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with", "type": "test_start"}
passed test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000644, "status": "passed", "test": "test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once", "type": "test_start"}
running test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once
passed test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000774, "status": "passed", "test": "test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once", "type": "test_finish"}
running test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced", "type": "test_start"}
passed test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001177, "status": "passed", "test": "test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced", "type": "test_finish"}
running test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line", "type": "test_start"}
passed test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000809, "status": "passed", "test": "test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line", "type": "test_finish"}
running test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line", "type": "test_start"}
passed test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000407, "status": "passed", "test": "test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line", "type": "test_finish"}
running test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all", "type": "test_start"}
passed test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000307, "status": "passed", "test": "test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows", "type": "test_start"}
running test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows
passed test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004059, "status": "passed", "test": "test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change", "type": "test_start"}
running test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change
passed test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000487, "status": "passed", "test": "test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line", "type": "test_start"}
running test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line
passed test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001185, "status": "passed", "test": "test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line", "type": "test_finish"}
running test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row", "type": "test_start"}
passed test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000546, "status": "passed", "test": "test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row", "type": "test_finish"}
running test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows", "type": "test_start"}
passed test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000357, "status": "passed", "test": "test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows", "type": "test_finish"}
running test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame", "type": "test_start"}
passed test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000188, "status": "passed", "test": "test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame", "type": "test_finish"}
running test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame", "type": "test_start"}
passed test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000159, "status": "passed", "test": "test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame", "type": "test_finish"}
running test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame", "type": "test_start"}
passed test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000106, "status": "passed", "test": "test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame", "type": "test_finish"}
running test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed", "type": "test_start"}
passed test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed (0.000s)
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed", "type": "test_finish"}
running test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed", "type": "test_start"}
passed test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed (0.000s)
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed", "type": "test_finish"}
running test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame", "type": "test_start"}
passed test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000369, "status": "passed", "test": "test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame", "type": "test_finish"}
running test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape", "type": "test_start"}
passed test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000109, "status": "passed", "test": "test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape", "type": "test_finish"}
running test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking", "type": "test_start"}
passed test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000107, "status": "passed", "test": "test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking", "type": "test_finish"}
running test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame", "type": "test_start"}
passed test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame", "type": "test_finish"}
running test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own", "type": "test_start"}
passed test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour", "type": "test_start"}
running test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour
passed test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour", "type": "test_start"}
running test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour
passed test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000117, "status": "passed", "test": "test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour", "type": "test_finish"}
running test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize", "type": "test_start"}
passed test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000225, "status": "passed", "test": "test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves", "type": "test_start"}
running test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves
passed test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00019, "status": "passed", "test": "test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves", "type": "test_finish"}
running test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour", "type": "test_start"}
passed test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000121, "status": "passed", "test": "test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour", "type": "test_finish"}
running test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours", "type": "test_start"}
passed test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours", "type": "test_finish"}
running test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions", "type": "test_start"}
passed test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000666, "status": "passed", "test": "test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width", "type": "test_start"}
running test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width
passed test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000527, "status": "passed", "test": "test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing", "type": "test_start"}
running test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing
passed test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00035, "status": "passed", "test": "test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is", "type": "test_start"}
running test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is
passed test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000336, "status": "passed", "test": "test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged", "type": "test_start"}
running test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged
passed test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame", "type": "test_start"}
running test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame
passed test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame", "type": "test_finish"}
running test_release_audit_installed.CapabilityNoticeTest.test_the_session_opens_and_names_the_unavailable_capability
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.CapabilityNoticeTest.test_the_session_opens_and_names_the_unavailable_capability", "type": "test_start"}
passed test_release_audit_installed.CapabilityNoticeTest.test_the_session_opens_and_names_the_unavailable_capability (0.413s)
FORGEL_TEST_EVENT {"duration": 0.413056, "status": "passed", "test": "test_release_audit_installed.CapabilityNoticeTest.test_the_session_opens_and_names_the_unavailable_capability", "type": "test_finish"}
running test_release_audit_installed.CompatibleEngineTest.test_an_engine_above_the_declared_minimum_starts_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.CompatibleEngineTest.test_an_engine_above_the_declared_minimum_starts_the_session", "type": "test_start"}
passed test_release_audit_installed.CompatibleEngineTest.test_an_engine_above_the_declared_minimum_starts_the_session (3.731s)
FORGEL_TEST_EVENT {"duration": 3.730641, "status": "passed", "test": "test_release_audit_installed.CompatibleEngineTest.test_an_engine_above_the_declared_minimum_starts_the_session", "type": "test_finish"}
running test_release_audit_installed.CompatibleEngineTest.test_an_engine_at_the_declared_minimum_starts_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.CompatibleEngineTest.test_an_engine_at_the_declared_minimum_starts_the_session", "type": "test_start"}
passed test_release_audit_installed.CompatibleEngineTest.test_an_engine_at_the_declared_minimum_starts_the_session (3.420s)
FORGEL_TEST_EVENT {"duration": 3.420453, "status": "passed", "test": "test_release_audit_installed.CompatibleEngineTest.test_an_engine_at_the_declared_minimum_starts_the_session", "type": "test_finish"}
running test_release_audit_installed.CompatibleEngineTest.test_starting_the_session_leaves_the_engine_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.CompatibleEngineTest.test_starting_the_session_leaves_the_engine_unchanged", "type": "test_start"}
passed test_release_audit_installed.CompatibleEngineTest.test_starting_the_session_leaves_the_engine_unchanged (3.596s)
FORGEL_TEST_EVENT {"duration": 3.595929, "status": "passed", "test": "test_release_audit_installed.CompatibleEngineTest.test_starting_the_session_leaves_the_engine_unchanged", "type": "test_finish"}
running test_release_audit_installed.InstalledCopyTest.test_installing_again_offline_leaves_one_working_copy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.InstalledCopyTest.test_installing_again_offline_leaves_one_working_copy", "type": "test_start"}
passed test_release_audit_installed.InstalledCopyTest.test_installing_again_offline_leaves_one_working_copy (6.181s)
FORGEL_TEST_EVENT {"duration": 6.180501, "status": "passed", "test": "test_release_audit_installed.InstalledCopyTest.test_installing_again_offline_leaves_one_working_copy", "type": "test_finish"}
running test_release_audit_installed.InstalledCopyTest.test_the_installed_client_starts_by_name_from_an_unrelated_directory
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.InstalledCopyTest.test_the_installed_client_starts_by_name_from_an_unrelated_directory", "type": "test_start"}
passed test_release_audit_installed.InstalledCopyTest.test_the_installed_client_starts_by_name_from_an_unrelated_directory (3.207s)
FORGEL_TEST_EVENT {"duration": 3.20656, "status": "passed", "test": "test_release_audit_installed.InstalledCopyTest.test_the_installed_client_starts_by_name_from_an_unrelated_directory", "type": "test_finish"}
running test_release_audit_installed.InstalledCopyTest.test_the_installed_client_states_its_version_from_an_unrelated_directory
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.InstalledCopyTest.test_the_installed_client_states_its_version_from_an_unrelated_directory", "type": "test_start"}
passed test_release_audit_installed.InstalledCopyTest.test_the_installed_client_states_its_version_from_an_unrelated_directory (0.155s)
FORGEL_TEST_EVENT {"duration": 0.154743, "status": "passed", "test": "test_release_audit_installed.InstalledCopyTest.test_the_installed_client_states_its_version_from_an_unrelated_directory", "type": "test_finish"}
running test_release_audit_installed.InstalledCopyTest.test_the_installed_copy_ignores_later_edits_to_its_source
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.InstalledCopyTest.test_the_installed_copy_ignores_later_edits_to_its_source", "type": "test_start"}
passed test_release_audit_installed.InstalledCopyTest.test_the_installed_copy_ignores_later_edits_to_its_source (3.416s)
FORGEL_TEST_EVENT {"duration": 3.416458, "status": "passed", "test": "test_release_audit_installed.InstalledCopyTest.test_the_installed_copy_ignores_later_edits_to_its_source", "type": "test_finish"}
running test_release_audit_installed.OneDeclaredMinimumTest.test_the_installation_enforces_the_altered_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.OneDeclaredMinimumTest.test_the_installation_enforces_the_altered_declaration", "type": "test_start"}
passed test_release_audit_installed.OneDeclaredMinimumTest.test_the_installation_enforces_the_altered_declaration (1.325s)
FORGEL_TEST_EVENT {"duration": 1.32518, "status": "passed", "test": "test_release_audit_installed.OneDeclaredMinimumTest.test_the_installation_enforces_the_altered_declaration", "type": "test_finish"}
running test_release_audit_installed.OneDeclaredMinimumTest.test_the_startup_confirmation_enforces_the_same_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.OneDeclaredMinimumTest.test_the_startup_confirmation_enforces_the_same_declaration", "type": "test_start"}
passed test_release_audit_installed.OneDeclaredMinimumTest.test_the_startup_confirmation_enforces_the_same_declaration (3.666s)
FORGEL_TEST_EVENT {"duration": 3.665521, "status": "passed", "test": "test_release_audit_installed.OneDeclaredMinimumTest.test_the_startup_confirmation_enforces_the_same_declaration", "type": "test_finish"}
running test_release_audit_installed.OutsideSourcesTest.test_the_installed_copy_is_the_same_without_its_sources
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.OutsideSourcesTest.test_the_installed_copy_is_the_same_without_its_sources", "type": "test_start"}
passed test_release_audit_installed.OutsideSourcesTest.test_the_installed_copy_is_the_same_without_its_sources (4.275s)
FORGEL_TEST_EVENT {"duration": 4.274823, "status": "passed", "test": "test_release_audit_installed.OutsideSourcesTest.test_the_installed_copy_is_the_same_without_its_sources", "type": "test_finish"}
running test_release_audit_installed.RefusalTest.test_absent_refused_or_unusable_reports_are_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.RefusalTest.test_absent_refused_or_unusable_reports_are_refused", "type": "test_start"}
passed test_release_audit_installed.RefusalTest.test_absent_refused_or_unusable_reports_are_refused (3.869s)
FORGEL_TEST_EVENT {"duration": 3.868925, "status": "passed", "test": "test_release_audit_installed.RefusalTest.test_absent_refused_or_unusable_reports_are_refused", "type": "test_finish"}
running test_release_audit_installed.RefusalTest.test_an_engine_below_the_minimum_names_both_versions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.RefusalTest.test_an_engine_below_the_minimum_names_both_versions", "type": "test_start"}
passed test_release_audit_installed.RefusalTest.test_an_engine_below_the_minimum_names_both_versions (0.210s)
FORGEL_TEST_EVENT {"duration": 0.209938, "status": "passed", "test": "test_release_audit_installed.RefusalTest.test_an_engine_below_the_minimum_names_both_versions", "type": "test_finish"}
running test_release_audit_installed.RefusalTest.test_an_engine_that_cannot_be_started_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.RefusalTest.test_an_engine_that_cannot_be_started_is_refused", "type": "test_start"}
passed test_release_audit_installed.RefusalTest.test_an_engine_that_cannot_be_started_is_refused (0.158s)
FORGEL_TEST_EVENT {"duration": 0.157502, "status": "passed", "test": "test_release_audit_installed.RefusalTest.test_an_engine_that_cannot_be_started_is_refused", "type": "test_finish"}
running test_release_audit_installed.RefusalTest.test_no_reachable_engine_names_the_minimum_and_the_install
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.RefusalTest.test_no_reachable_engine_names_the_minimum_and_the_install", "type": "test_start"}
passed test_release_audit_installed.RefusalTest.test_no_reachable_engine_names_the_minimum_and_the_install (0.159s)
FORGEL_TEST_EVENT {"duration": 0.1591, "status": "passed", "test": "test_release_audit_installed.RefusalTest.test_no_reachable_engine_names_the_minimum_and_the_install", "type": "test_finish"}
running test_release_audit_installed.ReleasedSourceTest.test_the_released_source_is_installed_and_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.ReleasedSourceTest.test_the_released_source_is_installed_and_reported", "type": "test_start"}
passed test_release_audit_installed.ReleasedSourceTest.test_the_released_source_is_installed_and_reported (3.976s)
FORGEL_TEST_EVENT {"duration": 3.975562, "status": "passed", "test": "test_release_audit_installed.ReleasedSourceTest.test_the_released_source_is_installed_and_reported", "type": "test_finish"}
running test_release_audit_installed.VersionIdentityTest.test_an_intermediate_version_is_reported_exactly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.VersionIdentityTest.test_an_intermediate_version_is_reported_exactly", "type": "test_start"}
passed test_release_audit_installed.VersionIdentityTest.test_an_intermediate_version_is_reported_exactly (3.369s)
FORGEL_TEST_EVENT {"duration": 3.3692, "status": "passed", "test": "test_release_audit_installed.VersionIdentityTest.test_an_intermediate_version_is_reported_exactly", "type": "test_finish"}
running test_release_audit_installed.VersionIdentityTest.test_changing_only_the_declaration_changes_the_installed_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.VersionIdentityTest.test_changing_only_the_declaration_changes_the_installed_version", "type": "test_start"}
passed test_release_audit_installed.VersionIdentityTest.test_changing_only_the_declaration_changes_the_installed_version (6.022s)
FORGEL_TEST_EVENT {"duration": 6.021932, "status": "passed", "test": "test_release_audit_installed.VersionIdentityTest.test_changing_only_the_declaration_changes_the_installed_version", "type": "test_finish"}
running test_release_audit_installed.VersionIdentityTest.test_installing_over_an_earlier_copy_reports_the_new_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.VersionIdentityTest.test_installing_over_an_earlier_copy_reports_the_new_version", "type": "test_start"}
passed test_release_audit_installed.VersionIdentityTest.test_installing_over_an_earlier_copy_reports_the_new_version (5.849s)
FORGEL_TEST_EVENT {"duration": 5.84852, "status": "passed", "test": "test_release_audit_installed.VersionIdentityTest.test_installing_over_an_earlier_copy_reports_the_new_version", "type": "test_finish"}
running test_release_audit_installed.VersionIdentityTest.test_installing_twice_from_the_same_source_leaves_one_copy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_installed.VersionIdentityTest.test_installing_twice_from_the_same_source_leaves_one_copy", "type": "test_start"}
passed test_release_audit_installed.VersionIdentityTest.test_installing_twice_from_the_same_source_leaves_one_copy (5.842s)
FORGEL_TEST_EVENT {"duration": 5.841628, "status": "passed", "test": "test_release_audit_installed.VersionIdentityTest.test_installing_twice_from_the_same_source_leaves_one_copy", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words (3.840s)
FORGEL_TEST_EVENT {"duration": 3.840143, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown (3.694s)
FORGEL_TEST_EVENT {"duration": 3.694128, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent (3.697s)
FORGEL_TEST_EVENT {"duration": 3.696631, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_start"}
forgel answer: no question with id q-next-release
passed test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting (3.959s)
FORGEL_TEST_EVENT {"duration": 3.959169, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once (4.711s)
FORGEL_TEST_EVENT {"duration": 4.710796, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered (3.697s)
FORGEL_TEST_EVENT {"duration": 3.696546, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered (3.635s)
FORGEL_TEST_EVENT {"duration": 3.63464, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project (6.696s)
FORGEL_TEST_EVENT {"duration": 6.696432, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour (8.789s)
FORGEL_TEST_EVENT {"duration": 8.788959, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in (4.059s)
FORGEL_TEST_EVENT {"duration": 4.05909, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words (3.752s)
FORGEL_TEST_EVENT {"duration": 3.751527, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message (7.475s)
FORGEL_TEST_EVENT {"duration": 7.475278, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live (32.808s)
FORGEL_TEST_EVENT {"duration": 32.808033, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "type": "test_finish"}
running test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "type": "test_start"}
passed test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn (4.235s)
FORGEL_TEST_EVENT {"duration": 4.234613, "status": "passed", "test": "test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "type": "test_finish"}
running test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize", "type": "test_start"}
passed test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize (0.001s)
running test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize
FORGEL_TEST_EVENT {"duration": 0.001322, "status": "passed", "test": "test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize", "type": "test_start"}
passed test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000541, "status": "passed", "test": "test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize", "type": "test_finish"}
running test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width (0.001s)
running test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window
FORGEL_TEST_EVENT {"duration": 0.000718, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window (0.001s)
running test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same
FORGEL_TEST_EVENT {"duration": 0.000762, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000681, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice", "type": "test_start"}
running test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice
passed test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice (0.001s)
running test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable
FORGEL_TEST_EVENT {"duration": 0.00081, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000837, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height", "type": "test_start"}
running test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height
passed test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000577, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving", "type": "test_start"}
running test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving
passed test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving (0.001s)
running test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height
FORGEL_TEST_EVENT {"duration": 0.000628, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height", "type": "test_start"}
passed test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000592, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width", "type": "test_start"}
running test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width
passed test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000692, "status": "passed", "test": "test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width", "type": "test_finish"}
running test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize", "type": "test_start"}
passed test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize (0.001s)
running test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_only_the_closing_border
FORGEL_TEST_EVENT {"duration": 0.000806, "status": "passed", "test": "test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_only_the_closing_border", "type": "test_start"}
passed test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_only_the_closing_border (0.002s)
running test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window
FORGEL_TEST_EVENT {"duration": 0.002044, "status": "passed", "test": "test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_only_the_closing_border", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window", "type": "test_start"}
passed test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001187, "status": "passed", "test": "test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window", "type": "test_finish"}
running test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize", "type": "test_start"}
passed test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000393, "status": "passed", "test": "test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize", "type": "test_start"}
running test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize
passed test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000685, "status": "passed", "test": "test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border", "type": "test_start"}
running test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border
passed test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000831, "status": "passed", "test": "test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border", "type": "test_finish"}
running test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact", "type": "test_start"}
passed test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000948, "status": "passed", "test": "test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact", "type": "test_finish"}
running test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows", "type": "test_start"}
passed test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000614, "status": "passed", "test": "test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize", "type": "test_start"}
running test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize
passed test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000705, "status": "passed", "test": "test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize", "type": "test_finish"}
running test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame", "type": "test_start"}
passed test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005917, "status": "passed", "test": "test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum", "type": "test_start"}
running test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum
passed test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001061, "status": "passed", "test": "test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen", "type": "test_start"}
running test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen
passed test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001681, "status": "passed", "test": "test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen", "type": "test_finish"}
running test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again", "type": "test_start"}
passed test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000544, "status": "passed", "test": "test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback", "type": "test_start"}
running test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback
passed test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001028, "status": "passed", "test": "test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable", "type": "test_start"}
running test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable
passed test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004455, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue", "type": "test_start"}
running test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue
passed test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue (0.001s)
running test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal
FORGEL_TEST_EVENT {"duration": 0.001073, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal", "type": "test_start"}
passed test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001196, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal", "type": "test_finish"}
running test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text", "type": "test_start"}
passed test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text (0.003s)
running test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing
FORGEL_TEST_EVENT {"duration": 0.002793, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing", "type": "test_start"}
passed test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001306, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window", "type": "test_start"}
running test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window
passed test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window (0.011s)
running test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize
FORGEL_TEST_EVENT {"duration": 0.011057, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize", "type": "test_start"}
passed test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002152, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window", "type": "test_start"}
running test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window
passed test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001448, "status": "passed", "test": "test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window", "type": "test_finish"}
running test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen", "type": "test_start"}
passed test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003265, "status": "passed", "test": "test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen", "type": "test_finish"}
running test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside", "type": "test_start"}
passed test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000825, "status": "passed", "test": "test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen", "type": "test_start"}
running test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen
passed test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002735, "status": "passed", "test": "test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text", "type": "test_start"}
running test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text
passed test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000623, "status": "passed", "test": "test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text", "type": "test_finish"}
running test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly", "type": "test_start"}
passed test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001312, "status": "passed", "test": "test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it", "type": "test_start"}
running test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it
passed test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00047, "status": "passed", "test": "test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it", "type": "test_finish"}
running test_retained_text.RetainedFailureTest.test_a_state_read_failure_is_masked_before_it_is_retained
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_retained_text.RetainedFailureTest.test_a_state_read_failure_is_masked_before_it_is_retained", "type": "test_start"}
passed test_retained_text.RetainedFailureTest.test_a_state_read_failure_is_masked_before_it_is_retained (0.054s)
running test_retained_text.RetainedFailureTest.test_repeating_a_retained_failure_display_shows_the_mask
FORGEL_TEST_EVENT {"duration": 0.054351, "status": "passed", "test": "test_retained_text.RetainedFailureTest.test_a_state_read_failure_is_masked_before_it_is_retained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_retained_text.RetainedFailureTest.test_repeating_a_retained_failure_display_shows_the_mask", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.056076, "status": "passed", "test": "test_retained_text.RetainedFailureTest.test_repeating_a_retained_failure_display_shows_the_mask", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_retained_text.RetainedStateTest.test_a_state_read_retains_the_masked_state", "type": "test_start"}
passed test_retained_text.RetainedFailureTest.test_repeating_a_retained_failure_display_shows_the_mask (0.056s)
running test_retained_text.RetainedStateTest.test_a_state_read_retains_the_masked_state
passed test_retained_text.RetainedStateTest.test_a_state_read_retains_the_masked_state (0.055s)
running test_retained_text.RetainedStateTest.test_repeating_a_retained_state_display_shows_the_mask
FORGEL_TEST_EVENT {"duration": 0.055132, "status": "passed", "test": "test_retained_text.RetainedStateTest.test_a_state_read_retains_the_masked_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_retained_text.RetainedStateTest.test_repeating_a_retained_state_display_shows_the_mask", "type": "test_start"}
passed test_retained_text.RetainedStateTest.test_repeating_a_retained_state_display_shows_the_mask (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057085, "status": "passed", "test": "test_retained_text.RetainedStateTest.test_repeating_a_retained_state_display_shows_the_mask", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_retained_text.RetainedStateTest.test_secret_free_state_is_retained_unchanged", "type": "test_start"}
running test_retained_text.RetainedStateTest.test_secret_free_state_is_retained_unchanged
passed test_retained_text.RetainedStateTest.test_secret_free_state_is_retained_unchanged (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056889, "status": "passed", "test": "test_retained_text.RetainedStateTest.test_secret_free_state_is_retained_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_retained_text.RetainedStateTest.test_the_state_is_masked_before_it_is_retained", "type": "test_start"}
running test_retained_text.RetainedStateTest.test_the_state_is_masked_before_it_is_retained
passed test_retained_text.RetainedStateTest.test_the_state_is_masked_before_it_is_retained (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056159, "status": "passed", "test": "test_retained_text.RetainedStateTest.test_the_state_is_masked_before_it_is_retained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight", "type": "test_start"}
running test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight
passed test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000261, "status": "passed", "test": "test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked", "type": "test_start"}
running test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked
passed test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked (0.000s)
running test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail
FORGEL_TEST_EVENT {"duration": 0.000195, "status": "passed", "test": "test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail", "type": "test_start"}
passed test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail (0.000s)
running test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input
FORGEL_TEST_EVENT {"duration": 0.000404, "status": "passed", "test": "test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input", "type": "test_start"}
passed test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input (0.000s)
running test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written
FORGEL_TEST_EVENT {"duration": 0.000155, "status": "passed", "test": "test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written", "type": "test_start"}
passed test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written (0.000s)
running test_screen.CompositionTest.test_the_four_regions_are_separate
FORGEL_TEST_EVENT {"duration": 0.00012, "status": "passed", "test": "test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_the_four_regions_are_separate", "type": "test_start"}
passed test_screen.CompositionTest.test_the_four_regions_are_separate (0.000s)
running test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position
FORGEL_TEST_EVENT {"duration": 0.00014, "status": "passed", "test": "test_screen.CompositionTest.test_the_four_regions_are_separate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position", "type": "test_start"}
passed test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000148, "status": "passed", "test": "test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice", "type": "test_start"}
running test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice
passed test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice (0.000s)
running test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order
FORGEL_TEST_EVENT {"duration": 8.9e-05, "status": "passed", "test": "test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order", "type": "test_start"}
passed test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000139, "status": "passed", "test": "test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands", "type": "test_start"}
running test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands
passed test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000404, "status": "passed", "test": "test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands", "type": "test_finish"}
running test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives", "type": "test_start"}
passed test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000485, "status": "passed", "test": "test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog", "type": "test_start"}
running test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog
passed test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000195, "status": "passed", "test": "test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog", "type": "test_finish"}
running test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown", "type": "test_start"}
passed test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000143, "status": "passed", "test": "test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal", "type": "test_start"}
running test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal
passed test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000365, "status": "passed", "test": "test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal", "type": "test_finish"}
running test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again", "type": "test_start"}
passed test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000166, "status": "passed", "test": "test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again", "type": "test_finish"}
running test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it", "type": "test_start"}
passed test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000318, "status": "passed", "test": "test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it", "type": "test_finish"}
running test_session_stream.FailureTest.test_a_long_refusal_keeps_its_code_when_the_line_wraps
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.FailureTest.test_a_long_refusal_keeps_its_code_when_the_line_wraps", "type": "test_start"}
passed test_session_stream.FailureTest.test_a_long_refusal_keeps_its_code_when_the_line_wraps (0.060s)
FORGEL_TEST_EVENT {"duration": 0.05959, "status": "passed", "test": "test_session_stream.FailureTest.test_a_long_refusal_keeps_its_code_when_the_line_wraps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.FailureTest.test_a_refused_request_leaves_the_session_open_and_usable", "type": "test_start"}
running test_session_stream.FailureTest.test_a_refused_request_leaves_the_session_open_and_usable
passed test_session_stream.FailureTest.test_a_refused_request_leaves_the_session_open_and_usable (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070442, "status": "passed", "test": "test_session_stream.FailureTest.test_a_refused_request_leaves_the_session_open_and_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.FailureTest.test_a_structured_refusal_names_its_own_code", "type": "test_start"}
running test_session_stream.FailureTest.test_a_structured_refusal_names_its_own_code
passed test_session_stream.FailureTest.test_a_structured_refusal_names_its_own_code (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060607, "status": "passed", "test": "test_session_stream.FailureTest.test_a_structured_refusal_names_its_own_code", "type": "test_finish"}
running test_session_stream.InterruptTest.test_an_answer_is_interrupted_and_the_session_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.InterruptTest.test_an_answer_is_interrupted_and_the_session_continues", "type": "test_start"}
passed test_session_stream.InterruptTest.test_an_answer_is_interrupted_and_the_session_continues (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099435, "status": "passed", "test": "test_session_stream.InterruptTest.test_an_answer_is_interrupted_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.InterruptTest.test_the_keyboard_interrupts_and_the_prompt_takes_the_next_message", "type": "test_start"}
running test_session_stream.InterruptTest.test_the_keyboard_interrupts_and_the_prompt_takes_the_next_message
passed test_session_stream.InterruptTest.test_the_keyboard_interrupts_and_the_prompt_takes_the_next_message (0.104s)
FORGEL_TEST_EVENT {"duration": 0.10355, "status": "passed", "test": "test_session_stream.InterruptTest.test_the_keyboard_interrupts_and_the_prompt_takes_the_next_message", "type": "test_finish"}
running test_session_stream.LanguageTest.test_the_request_reaches_the_engine_unaltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LanguageTest.test_the_request_reaches_the_engine_unaltered", "type": "test_start"}
passed test_session_stream.LanguageTest.test_the_request_reaches_the_engine_unaltered (0.060s)
running test_session_stream.LanguageTest.test_the_session_speaks_the_owner_language
FORGEL_TEST_EVENT {"duration": 0.0598, "status": "passed", "test": "test_session_stream.LanguageTest.test_the_request_reaches_the_engine_unaltered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LanguageTest.test_the_session_speaks_the_owner_language", "type": "test_start"}
passed test_session_stream.LanguageTest.test_the_session_speaks_the_owner_language (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058954, "status": "passed", "test": "test_session_stream.LanguageTest.test_the_session_speaks_the_owner_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LargeRequestTest.test_a_multiline_message_is_edited_line_by_line", "type": "test_start"}
running test_session_stream.LargeRequestTest.test_a_multiline_message_is_edited_line_by_line
passed test_session_stream.LargeRequestTest.test_a_multiline_message_is_edited_line_by_line (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051756, "status": "passed", "test": "test_session_stream.LargeRequestTest.test_a_multiline_message_is_edited_line_by_line", "type": "test_finish"}
running test_session_stream.LargeRequestTest.test_a_multiline_message_is_one_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LargeRequestTest.test_a_multiline_message_is_one_request", "type": "test_start"}
passed test_session_stream.LargeRequestTest.test_a_multiline_message_is_one_request (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059049, "status": "passed", "test": "test_session_stream.LargeRequestTest.test_a_multiline_message_is_one_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LargeRequestTest.test_a_request_of_several_thousand_characters_arrives_whole", "type": "test_start"}
running test_session_stream.LargeRequestTest.test_a_request_of_several_thousand_characters_arrives_whole
passed test_session_stream.LargeRequestTest.test_a_request_of_several_thousand_characters_arrives_whole (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069123, "status": "passed", "test": "test_session_stream.LargeRequestTest.test_a_request_of_several_thousand_characters_arrives_whole", "type": "test_finish"}
running test_session_stream.LiveAnswerTest.test_the_answer_is_shown_as_it_was_written
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LiveAnswerTest.test_the_answer_is_shown_as_it_was_written", "type": "test_start"}
passed test_session_stream.LiveAnswerTest.test_the_answer_is_shown_as_it_was_written (0.572s)
FORGEL_TEST_EVENT {"duration": 0.572451, "status": "passed", "test": "test_session_stream.LiveAnswerTest.test_the_answer_is_shown_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.LiveAnswerTest.test_the_answer_is_visible_before_it_is_complete", "type": "test_start"}
running test_session_stream.LiveAnswerTest.test_the_answer_is_visible_before_it_is_complete
passed test_session_stream.LiveAnswerTest.test_the_answer_is_visible_before_it_is_complete (2.076s)
FORGEL_TEST_EVENT {"duration": 2.075787, "status": "passed", "test": "test_session_stream.LiveAnswerTest.test_the_answer_is_visible_before_it_is_complete", "type": "test_finish"}
running test_session_stream.NonSerialTest.test_the_input_line_stays_usable_while_the_agent_works
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.NonSerialTest.test_the_input_line_stays_usable_while_the_agent_works", "type": "test_start"}
passed test_session_stream.NonSerialTest.test_the_input_line_stays_usable_while_the_agent_works (1.570s)
running test_session_stream.NonSerialTest.test_the_next_message_is_accepted_while_an_answer_runs
FORGEL_TEST_EVENT {"duration": 1.569714, "status": "passed", "test": "test_session_stream.NonSerialTest.test_the_input_line_stays_usable_while_the_agent_works", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.NonSerialTest.test_the_next_message_is_accepted_while_an_answer_runs", "type": "test_start"}
passed test_session_stream.NonSerialTest.test_the_next_message_is_accepted_while_an_answer_runs (3.084s)
FORGEL_TEST_EVENT {"duration": 3.083866, "status": "passed", "test": "test_session_stream.NonSerialTest.test_the_next_message_is_accepted_while_an_answer_runs", "type": "test_finish"}
running test_session_stream.RedactionTest.test_key_material_never_reaches_the_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_session_stream.RedactionTest.test_key_material_never_reaches_the_screen", "type": "test_start"}
passed test_session_stream.RedactionTest.test_key_material_never_reaches_the_screen (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062037, "status": "passed", "test": "test_session_stream.RedactionTest.test_key_material_never_reaches_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_start"}
running test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays
passed test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052806, "status": "passed", "test": "test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_start"}
running test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree
passed test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree (0.095s)
FORGEL_TEST_EVENT {"duration": 0.094901, "status": "passed", "test": "test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_finish"}
running test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_start"}
passed test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052544, "status": "passed", "test": "test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_finish"}
running test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_start"}
passed test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062246, "status": "passed", "test": "test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_start"}
running test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command
passed test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command (0.216s)
FORGEL_TEST_EVENT {"duration": 0.216006, "status": "passed", "test": "test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_start"}
running test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window
passed test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window (0.063s)
FORGEL_TEST_EVENT {"duration": 0.06305, "status": "passed", "test": "test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_start"}
running test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all
passed test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000179, "status": "passed", "test": "test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_start"}
running test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again
passed test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again (0.000s)
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_finish"}
running test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_start"}
passed test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000142, "status": "passed", "test": "test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_start"}
running test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked
passed test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00013, "status": "passed", "test": "test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_start"}
running test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language
passed test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000111, "status": "passed", "test": "test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_start"}
running test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may
passed test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000207, "status": "passed", "test": "test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_start"}
running test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else
passed test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else (0.053s)
running test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open
FORGEL_TEST_EVENT {"duration": 0.053242, "status": "passed", "test": "test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_start"}
passed test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open (0.053s)
running test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last
FORGEL_TEST_EVENT {"duration": 0.052513, "status": "passed", "test": "test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_start"}
passed test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053308, "status": "passed", "test": "test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_start"}
running test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again
passed test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_finish"}
running test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_start"}
passed test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000106, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_start"}
running test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing
passed test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing (0.000s)
running test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries
passed test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries (0.000s)
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_start"}
running test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards
passed test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00013, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_start"}
running test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered
passed test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered (0.000s)
running test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry
passed test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry (0.000s)
running test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.7e-05, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_start"}
passed test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical (0.000s)
running test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart
passed test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart (0.000s)
running test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once
passed test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052739, "status": "passed", "test": "test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_finish"}
running test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_start"}
passed test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054938, "status": "passed", "test": "test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_start"}
running test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind
passed test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053984, "status": "passed", "test": "test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_start"}
running test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing
passed test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing (0.064s)
FORGEL_TEST_EVENT {"duration": 0.06437, "status": "passed", "test": "test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_start"}
running test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text
passed test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text (0.092s)
FORGEL_TEST_EVENT {"duration": 0.09205, "status": "passed", "test": "test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_start"}
running test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message
passed test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053291, "status": "passed", "test": "test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_start"}
running test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message
passed test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054955, "status": "passed", "test": "test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_finish"}
running test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full", "type": "test_start"}
passed test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008672, "status": "passed", "test": "test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged", "type": "test_start"}
running test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged
passed test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged (0.007s)
running test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole
FORGEL_TEST_EVENT {"duration": 0.006896, "status": "passed", "test": "test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole", "type": "test_start"}
passed test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole (0.051s)
FORGEL_TEST_EVENT {"duration": 0.050615, "status": "passed", "test": "test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history", "type": "test_start"}
running test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history
passed test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history (0.053s)
running test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion
FORGEL_TEST_EVENT {"duration": 0.052588, "status": "passed", "test": "test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion", "type": "test_start"}
passed test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion (0.007s)
running test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen
FORGEL_TEST_EVENT {"duration": 0.007126, "status": "passed", "test": "test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen", "type": "test_start"}
passed test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006579, "status": "passed", "test": "test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal", "type": "test_start"}
running test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal
passed test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal (1.027s)
FORGEL_TEST_EVENT {"duration": 1.026882, "status": "passed", "test": "test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal", "type": "test_start"}
running test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal
passed test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal (1.504s)
FORGEL_TEST_EVENT {"duration": 1.504102, "status": "passed", "test": "test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal", "type": "test_finish"}
running test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound", "type": "test_start"}
passed test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004946, "status": "passed", "test": "test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions", "type": "test_start"}
running test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions
passed test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006804, "status": "passed", "test": "test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions", "type": "test_finish"}
running test_stub_contract.StubContractTest.test_an_installation_command_reaches_the_engine_without_a_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_an_installation_command_reaches_the_engine_without_a_project", "type": "test_start"}
passed test_stub_contract.StubContractTest.test_an_installation_command_reaches_the_engine_without_a_project (0.939s)
FORGEL_TEST_EVENT {"duration": 0.939279, "status": "passed", "test": "test_stub_contract.StubContractTest.test_an_installation_command_reaches_the_engine_without_a_project", "type": "test_finish"}
running test_stub_contract.StubContractTest.test_no_default_project_key_is_sent_without_use
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_no_default_project_key_is_sent_without_use", "type": "test_start"}
passed test_stub_contract.StubContractTest.test_no_default_project_key_is_sent_without_use (2.306s)
FORGEL_TEST_EVENT {"duration": 2.305986, "status": "passed", "test": "test_stub_contract.StubContractTest.test_no_default_project_key_is_sent_without_use", "type": "test_finish"}
running test_stub_contract.StubContractTest.test_ok_false_with_exit_zero_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_start"}
passed test_stub_contract.StubContractTest.test_ok_false_with_exit_zero_is_a_failure (0.454s)
FORGEL_TEST_EVENT {"duration": 0.454259, "status": "passed", "test": "test_stub_contract.StubContractTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_finish"}
running test_stub_contract.StubContractTest.test_the_selected_key_reaches_every_scoped_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_the_selected_key_reaches_every_scoped_command", "type": "test_start"}
passed test_stub_contract.StubContractTest.test_the_selected_key_reaches_every_scoped_command (1.605s)
FORGEL_TEST_EVENT {"duration": 1.604526, "status": "passed", "test": "test_stub_contract.StubContractTest.test_the_selected_key_reaches_every_scoped_command", "type": "test_finish"}
running test_stub_contract.StubContractTest.test_the_stand_in_refuses_a_project_key_a_command_does_not_declare
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_the_stand_in_refuses_a_project_key_a_command_does_not_declare", "type": "test_start"}
passed test_stub_contract.StubContractTest.test_the_stand_in_refuses_a_project_key_a_command_does_not_declare (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056045, "status": "passed", "test": "test_stub_contract.StubContractTest.test_the_stand_in_refuses_a_project_key_a_command_does_not_declare", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_the_version_report_is_the_recorded_permitted_form", "type": "test_start"}
running test_stub_contract.StubContractTest.test_the_version_report_is_the_recorded_permitted_form
passed test_stub_contract.StubContractTest.test_the_version_report_is_the_recorded_permitted_form (0.311s)
FORGEL_TEST_EVENT {"duration": 0.310967, "status": "passed", "test": "test_stub_contract.StubContractTest.test_the_version_report_is_the_recorded_permitted_form", "type": "test_finish"}
running test_stub_contract.StubContractTest.test_unsupported_command_is_a_structured_signal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_stub_contract.StubContractTest.test_unsupported_command_is_a_structured_signal", "type": "test_start"}
passed test_stub_contract.StubContractTest.test_unsupported_command_is_a_structured_signal (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054466, "status": "passed", "test": "test_stub_contract.StubContractTest.test_unsupported_command_is_a_structured_signal", "type": "test_finish"}
running test_task_list_view.ListNavigationTest.test_every_task_is_reached_and_the_list_scrolls_compactly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ListNavigationTest.test_every_task_is_reached_and_the_list_scrolls_compactly", "type": "test_start"}
passed test_task_list_view.ListNavigationTest.test_every_task_is_reached_and_the_list_scrolls_compactly (0.066s)
FORGEL_TEST_EVENT {"duration": 0.06591, "status": "passed", "test": "test_task_list_view.ListNavigationTest.test_every_task_is_reached_and_the_list_scrolls_compactly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ListNavigationTest.test_moving_up_keeps_the_current_entry_visible", "type": "test_start"}
running test_task_list_view.ListNavigationTest.test_moving_up_keeps_the_current_entry_visible
passed test_task_list_view.ListNavigationTest.test_moving_up_keeps_the_current_entry_visible (0.063s)
running test_task_list_view.ScopeTest.test_a_current_release_without_tasks_shows_an_explicit_empty_state
FORGEL_TEST_EVENT {"duration": 0.063033, "status": "passed", "test": "test_task_list_view.ListNavigationTest.test_moving_up_keeps_the_current_entry_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ScopeTest.test_a_current_release_without_tasks_shows_an_explicit_empty_state", "type": "test_start"}
passed test_task_list_view.ScopeTest.test_a_current_release_without_tasks_shows_an_explicit_empty_state (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062953, "status": "passed", "test": "test_task_list_view.ScopeTest.test_a_current_release_without_tasks_shows_an_explicit_empty_state", "type": "test_finish"}
running test_task_list_view.ScopeTest.test_a_project_restricts_the_list_and_no_project_does_not
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ScopeTest.test_a_project_restricts_the_list_and_no_project_does_not", "type": "test_start"}
passed test_task_list_view.ScopeTest.test_a_project_restricts_the_list_and_no_project_does_not (0.095s)
FORGEL_TEST_EVENT {"duration": 0.09495, "status": "passed", "test": "test_task_list_view.ScopeTest.test_a_project_restricts_the_list_and_no_project_does_not", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ScopeTest.test_a_project_with_no_matching_task_is_empty", "type": "test_start"}
running test_task_list_view.ScopeTest.test_a_project_with_no_matching_task_is_empty
passed test_task_list_view.ScopeTest.test_a_project_with_no_matching_task_is_empty (0.062s)
running test_task_list_view.ScopeTest.test_no_current_release_shows_an_explicit_empty_state
FORGEL_TEST_EVENT {"duration": 0.061558, "status": "passed", "test": "test_task_list_view.ScopeTest.test_a_project_with_no_matching_task_is_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ScopeTest.test_no_current_release_shows_an_explicit_empty_state", "type": "test_start"}
passed test_task_list_view.ScopeTest.test_no_current_release_shows_an_explicit_empty_state (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063718, "status": "passed", "test": "test_task_list_view.ScopeTest.test_no_current_release_shows_an_explicit_empty_state", "type": "test_finish"}
running test_task_list_view.ScopeTest.test_only_the_current_releases_tasks_are_listed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.ScopeTest.test_only_the_current_releases_tasks_are_listed", "type": "test_start"}
passed test_task_list_view.ScopeTest.test_only_the_current_releases_tasks_are_listed (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064363, "status": "passed", "test": "test_task_list_view.ScopeTest.test_only_the_current_releases_tasks_are_listed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.StructuredListTest.test_a_plain_surface_keeps_statuses_readable_without_colour", "type": "test_start"}
running test_task_list_view.StructuredListTest.test_a_plain_surface_keeps_statuses_readable_without_colour
passed test_task_list_view.StructuredListTest.test_a_plain_surface_keeps_statuses_readable_without_colour (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053599, "status": "passed", "test": "test_task_list_view.StructuredListTest.test_a_plain_surface_keeps_statuses_readable_without_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.StructuredListTest.test_no_active_marker_appears_when_no_task_is_active", "type": "test_start"}
running test_task_list_view.StructuredListTest.test_no_active_marker_appears_when_no_task_is_active
passed test_task_list_view.StructuredListTest.test_no_active_marker_appears_when_no_task_is_active (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055093, "status": "passed", "test": "test_task_list_view.StructuredListTest.test_no_active_marker_appears_when_no_task_is_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.StructuredListTest.test_status_colours_are_consistent_and_distinct", "type": "test_start"}
running test_task_list_view.StructuredListTest.test_status_colours_are_consistent_and_distinct
passed test_task_list_view.StructuredListTest.test_status_colours_are_consistent_and_distinct (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055114, "status": "passed", "test": "test_task_list_view.StructuredListTest.test_status_colours_are_consistent_and_distinct", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.StructuredListTest.test_the_list_shows_compact_entries_without_requirements", "type": "test_start"}
running test_task_list_view.StructuredListTest.test_the_list_shows_compact_entries_without_requirements
passed test_task_list_view.StructuredListTest.test_the_list_shows_compact_entries_without_requirements (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064406, "status": "passed", "test": "test_task_list_view.StructuredListTest.test_the_list_shows_compact_entries_without_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.TaskDetailTest.test_a_document_wraps_to_the_available_width", "type": "test_start"}
running test_task_list_view.TaskDetailTest.test_a_document_wraps_to_the_available_width
passed test_task_list_view.TaskDetailTest.test_a_document_wraps_to_the_available_width (0.065s)
FORGEL_TEST_EVENT {"duration": 0.06502, "status": "passed", "test": "test_task_list_view.TaskDetailTest.test_a_document_wraps_to_the_available_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.TaskDetailTest.test_a_long_document_scrolls_to_its_end", "type": "test_start"}
running test_task_list_view.TaskDetailTest.test_a_long_document_scrolls_to_its_end
passed test_task_list_view.TaskDetailTest.test_a_long_document_scrolls_to_its_end (0.122s)
FORGEL_TEST_EVENT {"duration": 0.121978, "status": "passed", "test": "test_task_list_view.TaskDetailTest.test_a_long_document_scrolls_to_its_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.TaskDetailTest.test_a_task_without_a_document_states_it_explicitly", "type": "test_start"}
running test_task_list_view.TaskDetailTest.test_a_task_without_a_document_states_it_explicitly
passed test_task_list_view.TaskDetailTest.test_a_task_without_a_document_states_it_explicitly (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062819, "status": "passed", "test": "test_task_list_view.TaskDetailTest.test_a_task_without_a_document_states_it_explicitly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_task_list_view.TaskDetailTest.test_detail_opens_on_selection_and_closes_back_to_the_list", "type": "test_start"}
running test_task_list_view.TaskDetailTest.test_detail_opens_on_selection_and_closes_back_to_the_list
passed test_task_list_view.TaskDetailTest.test_detail_opens_on_selection_and_closes_back_to_the_list (0.092s)
FORGEL_TEST_EVENT {"duration": 0.0916, "status": "passed", "test": "test_task_list_view.TaskDetailTest.test_detail_opens_on_selection_and_closes_back_to_the_list", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.SingleDeclarationTest.test_no_other_product_module_restates_the_engine_floor", "type": "test_start"}
running test_version_report.SingleDeclarationTest.test_no_other_product_module_restates_the_engine_floor
passed test_version_report.SingleDeclarationTest.test_no_other_product_module_restates_the_engine_floor (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013142, "status": "passed", "test": "test_version_report.SingleDeclarationTest.test_no_other_product_module_restates_the_engine_floor", "type": "test_finish"}
running test_version_report.SingleDeclarationTest.test_the_engine_floor_is_declared_exactly_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.SingleDeclarationTest.test_the_engine_floor_is_declared_exactly_once", "type": "test_start"}
passed test_version_report.SingleDeclarationTest.test_the_engine_floor_is_declared_exactly_once (0.000s)
running test_version_report.VersionDetectionTest.test_a_command_owns_the_words_after_its_name
FORGEL_TEST_EVENT {"duration": 0.000397, "status": "passed", "test": "test_version_report.SingleDeclarationTest.test_the_engine_floor_is_declared_exactly_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionDetectionTest.test_a_command_owns_the_words_after_its_name", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "test_version_report.VersionDetectionTest.test_a_command_owns_the_words_after_its_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionDetectionTest.test_the_option_before_any_command_is_the_version", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.8e-05, "status": "passed", "test": "test_version_report.VersionDetectionTest.test_the_option_before_any_command_is_the_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionReportTest.test_the_client_version_is_the_distribution_version", "type": "test_start"}
passed test_version_report.VersionDetectionTest.test_a_command_owns_the_words_after_its_name (0.000s)
running test_version_report.VersionDetectionTest.test_the_option_before_any_command_is_the_version
passed test_version_report.VersionDetectionTest.test_the_option_before_any_command_is_the_version (0.000s)
running test_version_report.VersionReportTest.test_the_client_version_is_the_distribution_version
passed test_version_report.VersionReportTest.test_the_client_version_is_the_distribution_version (0.097s)
FORGEL_TEST_EVENT {"duration": 0.096745, "status": "passed", "test": "test_version_report.VersionReportTest.test_the_client_version_is_the_distribution_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionReportTest.test_the_human_readable_version_output_names_the_engine_floor", "type": "test_start"}
running test_version_report.VersionReportTest.test_the_human_readable_version_output_names_the_engine_floor
passed test_version_report.VersionReportTest.test_the_human_readable_version_output_names_the_engine_floor (0.094s)
FORGEL_TEST_EVENT {"duration": 0.093504, "status": "passed", "test": "test_version_report.VersionReportTest.test_the_human_readable_version_output_names_the_engine_floor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionReportTest.test_the_minimum_is_a_single_well_formed_version_number", "type": "test_start"}
running test_version_report.VersionReportTest.test_the_minimum_is_a_single_well_formed_version_number
passed test_version_report.VersionReportTest.test_the_minimum_is_a_single_well_formed_version_number (0.000s)
running test_version_report.VersionReportTest.test_the_report_carries_the_client_version_and_the_engine_floor
FORGEL_TEST_EVENT {"duration": 0.000339, "status": "passed", "test": "test_version_report.VersionReportTest.test_the_minimum_is_a_single_well_formed_version_number", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionReportTest.test_the_report_carries_the_client_version_and_the_engine_floor", "type": "test_start"}
passed test_version_report.VersionReportTest.test_the_report_carries_the_client_version_and_the_engine_floor (0.094s)
FORGEL_TEST_EVENT {"duration": 0.094349, "status": "passed", "test": "test_version_report.VersionReportTest.test_the_report_carries_the_client_version_and_the_engine_floor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionReportTest.test_the_report_is_produced_with_no_engine_installed", "type": "test_start"}
running test_version_report.VersionReportTest.test_the_report_is_produced_with_no_engine_installed
passed test_version_report.VersionReportTest.test_the_report_is_produced_with_no_engine_installed (0.094s)
FORGEL_TEST_EVENT {"duration": 0.094365, "status": "passed", "test": "test_version_report.VersionReportTest.test_the_report_is_produced_with_no_engine_installed", "type": "test_finish"}
running test_version_report.VersionReportTest.test_the_report_never_runs_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_version_report.VersionReportTest.test_the_report_never_runs_the_engine", "type": "test_start"}
passed test_version_report.VersionReportTest.test_the_report_never_runs_the_engine (0.094s)
FORGEL_TEST_EVENT {"duration": 0.094216, "status": "passed", "test": "test_version_report.VersionReportTest.test_the_report_never_runs_the_engine", "type": "test_finish"}
running test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_start"}
passed test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended (0.334s)
FORGEL_TEST_EVENT {"duration": 0.334229, "status": "passed", "test": "test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_finish"}
running test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_start"}
passed test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion (0.347s)
FORGEL_TEST_EVENT {"duration": 0.346661, "status": "passed", "test": "test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_finish"}
running test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_start"}
passed test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place
passed test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063831, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
passed test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069897, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
running test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_start"}
passed test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063591, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are
passed test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are (0.066s)
FORGEL_TEST_EVENT {"duration": 0.0659, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged
passed test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged (0.066s)
FORGEL_TEST_EVENT {"duration": 0.06558, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown
passed test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062685, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area
passed test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area (0.094s)
FORGEL_TEST_EVENT {"duration": 0.09357, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window
passed test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065158, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied
passed test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064385, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work
passed test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064406, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_start"}
running test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered
passed test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered (0.079s)
FORGEL_TEST_EVENT {"duration": 0.079043, "status": "passed", "test": "test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open (0.997s)
FORGEL_TEST_EVENT {"duration": 0.99666, "status": "passed", "test": "test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns (5.204s)
FORGEL_TEST_EVENT {"duration": 5.20434, "status": "passed", "test": "test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current (2.720s)
FORGEL_TEST_EVENT {"duration": 2.720328, "status": "passed", "test": "test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered (1.686s)
FORGEL_TEST_EVENT {"duration": 1.686278, "status": "passed", "test": "test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen (2.749s)
FORGEL_TEST_EVENT {"duration": 2.74873, "status": "passed", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal (2.767s)
FORGEL_TEST_EVENT {"duration": 2.766851, "status": "passed", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport (2.815s)
FORGEL_TEST_EVENT {"duration": 2.814768, "status": "passed", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen (3.195s)
FORGEL_TEST_EVENT {"duration": 3.195004, "status": "passed", "test": "test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_finish"}
running test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_start"}
passed test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal (10.198s)
FORGEL_TEST_EVENT {"duration": 10.198115, "status": "passed", "test": "test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_finish"}
running test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_start"}
passed test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000435, "status": "passed", "test": "test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_start"}
running test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written
passed test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written (0.001s)
running test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself
FORGEL_TEST_EVENT {"duration": 0.000532, "status": "passed", "test": "test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_start"}
passed test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000394, "status": "passed", "test": "test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_start"}
running test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room
passed test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000211, "status": "passed", "test": "test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_finish"}
running test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such", "type": "test_start"}
passed test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000656, "status": "passed", "test": "test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such", "type": "test_finish"}
running test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again", "type": "test_start"}
passed test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000307, "status": "passed", "test": "test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again", "type": "test_finish"}
running test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
passed test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067247, "status": "passed", "test": "test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
running test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
passed test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059587, "status": "passed", "test": "test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were", "type": "test_start"}
running test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were
passed test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058912, "status": "passed", "test": "test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place", "type": "test_start"}
running test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place
passed test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place (0.063s)
FORGEL_TEST_EVENT {"duration": 0.06267, "status": "passed", "test": "test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one
passed test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053375, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one
passed test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062165, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current
passed test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05325, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities
passed test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053289, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state
passed test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058219, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state", "type": "test_finish"}
running test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past", "type": "test_start"}
passed test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past (0.140s)
FORGEL_TEST_EVENT {"duration": 0.139844, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero
passed test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059381, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero", "type": "test_finish"}
running test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown", "type": "test_start"}
passed test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061109, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work
passed test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063625, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work
passed test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work (0.068s)
FORGEL_TEST_EVENT {"duration": 0.06841, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon
passed test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon (0.060s)
running test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history
FORGEL_TEST_EVENT {"duration": 0.059721, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history", "type": "test_start"}
passed test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058995, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays
passed test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays (0.074s)
FORGEL_TEST_EVENT {"duration": 0.074267, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept
passed test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061439, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives
passed test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives (0.056s)
FORGEL_TEST_EVENT {"duration": 0.0556, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives
passed test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059425, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work
passed test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060339, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block", "type": "test_start"}
running test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block
passed test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053264, "status": "passed", "test": "test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it", "type": "test_start"}
running test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it
passed test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it (0.000s)
running test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry
FORGEL_TEST_EVENT {"duration": 0.000231, "status": "passed", "test": "test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry", "type": "test_start"}
passed test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000243, "status": "passed", "test": "test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero", "type": "test_start"}
running test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts
passed test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts (0.000s)
running test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state
passed test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state (0.000s)
running test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named
passed test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named (0.000s)
running test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero
passed test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero (0.000s)
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part", "type": "test_start"}
running test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part
passed test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part (0.000s)
running test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows", "type": "test_start"}
passed test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows (0.000s)
running test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size", "type": "test_start"}
passed test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
running test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size
passed test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000664, "status": "passed", "test": "test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short", "type": "test_start"}
running test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short
passed test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000218, "status": "passed", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner", "type": "test_start"}
running test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window", "type": "test_start"}
passed test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner (0.000s)
running test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window
passed test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000219, "status": "passed", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window", "type": "test_finish"}
running test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows", "type": "test_start"}
passed test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows (0.000s)
running test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight
FORGEL_TEST_EVENT {"duration": 0.000476, "status": "passed", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight", "type": "test_start"}
passed test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000355, "status": "passed", "test": "test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight", "type": "test_finish"}

----------------------------------------------------------------------
Ran 1163 tests in 859.285s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 1163, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
