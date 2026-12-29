# Task QA: Complete a remote daemon session in Forgel Code and keep the client repository's checks green

- Task: `20261229193413_complete-a-remote-daemon-session-in-forg`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2026-12-29T22:23:18+00:00

## Checks

- task test command: fail (exit 1) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ python3 -m unittest tests.test_remote_target tests.test_release_audit_session
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_remote_target.RemoteConnectionTest.test_connect_dials_the_remote_daemon_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_connect_dials_the_remote_daemon_again", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_connect_dials_the_remote_daemon_again (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103815, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_connect_dials_the_remote_daemon_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins
passed tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104009, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation
passed tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation (0.155s)
FORGEL_TEST_EVENT {"duration": 0.154562, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102905, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token
passed tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token (0.155s)
FORGEL_TEST_EVENT {"duration": 0.155068, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly (0.155s)
FORGEL_TEST_EVENT {"duration": 0.155463, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token
passed tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token (0.154s)
FORGEL_TEST_EVENT {"duration": 0.154454, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged (0.377s)
FORGEL_TEST_EVENT {"duration": 0.376607, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named (0.205s)
FORGEL_TEST_EVENT {"duration": 0.205315, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104942, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104913, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement (0.407s)
FORGEL_TEST_EVENT {"duration": 0.407394, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target (0.458s)
FORGEL_TEST_EVENT {"duration": 0.458286, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target
passed tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target (0.408s)
FORGEL_TEST_EVENT {"duration": 0.408097, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_failure_removes_the_indicator_and_keeps_the_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_failure_removes_the_indicator_and_keeps_the_message", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_failure_removes_the_indicator_and_keeps_the_message (0.764s)
FORGEL_TEST_EVENT {"duration": 0.764366, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_failure_removes_the_indicator_and_keeps_the_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_removes_the_indicator_and_keeps_the_message", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_removes_the_indicator_and_keeps_the_message
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_removes_the_indicator_and_keeps_the_message (0.156s)
FORGEL_TEST_EVENT {"duration": 0.155814, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_removes_the_indicator_and_keeps_the_message", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks (0.206s)
FORGEL_TEST_EVENT {"duration": 0.205944, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_prompt_questions_are_shown_and_answered_for_each_kind
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_prompt_questions_are_shown_and_answered_for_each_kind", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_prompt_questions_are_shown_and_answered_for_each_kind (0.155s)
FORGEL_TEST_EVENT {"duration": 0.155403, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_prompt_questions_are_shown_and_answered_for_each_kind", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_request_question_shows_options_and_typed_form", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_request_question_shows_options_and_typed_form
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_request_question_shows_options_and_typed_form (0.155s)
FORGEL_TEST_EVENT {"duration": 0.155499, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_request_question_shows_options_and_typed_form", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_request_shows_in_flight_and_answer_as_it_arrives", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_request_shows_in_flight_and_answer_as_it_arrives
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_request_shows_in_flight_and_answer_as_it_arrives (0.968s)
FORGEL_TEST_EVENT {"duration": 0.968118, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_request_shows_in_flight_and_answer_as_it_arrives", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_session_reconnects_after_the_connection_is_lost
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_session_reconnects_after_the_connection_is_lost", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_session_reconnects_after_the_connection_is_lost (0.257s)
FORGEL_TEST_EVENT {"duration": 0.2574, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_session_reconnects_after_the_connection_is_lost", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers (0.157s)
FORGEL_TEST_EVENT {"duration": 0.15678, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer (0.156s)
FORGEL_TEST_EVENT {"duration": 0.155834, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable (0.460s)
FORGEL_TEST_EVENT {"duration": 0.459803, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused", "type": "test_start"}
running tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused
passed tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000401, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request", "type": "test_start"}
running tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request
passed tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request (0.017s)
running tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action
FORGEL_TEST_EVENT {"duration": 0.017247, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action", "type": "test_start"}
passed tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action (0.003s)
running tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback
FORGEL_TEST_EVENT {"duration": 0.003144, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback", "type": "test_start"}
passed tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000171, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words (4.890s)
FORGEL_TEST_EVENT {"duration": 4.890114, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown (4.675s)
FORGEL_TEST_EVENT {"duration": 4.6745, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent (4.781s)
FORGEL_TEST_EVENT {"duration": 4.780508, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_start"}
forgel answer: no question with id q-next-release
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting (4.733s)
FORGEL_TEST_EVENT {"duration": 4.733211, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once (5.692s)
FORGEL_TEST_EVENT {"duration": 5.691915, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered (4.735s)
FORGEL_TEST_EVENT {"duration": 4.734984, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered (4.679s)
FORGEL_TEST_EVENT {"duration": 4.678538, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project (7.818s)
FORGEL_TEST_EVENT {"duration": 7.818343, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour (10.813s)
FORGEL_TEST_EVENT {"duration": 10.812605, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in (5.026s)
FORGEL_TEST_EVENT {"duration": 5.026268, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words (4.735s)
FORGEL_TEST_EVENT {"duration": 4.734901, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message (7.106s)
FORGEL_TEST_EVENT {"duration": 7.105995, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "type": "test_start"}
failed tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live (92.344s)
FORGEL_TEST_EVENT {"duration": 92.344281, "status": "failed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "type": "test_start"}
running tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn
passed tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn (5.084s)
FORGEL_TEST_EVENT {"duration": 5.08429, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "type": "test_finish"}

======================================================================
FAIL: test_the_running_work_and_its_progress_are_shown_live (tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live)
One session watches its work and a release move while they happen.
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/code/tests/test_release_audit_session.py", line 1533, in test_the_running_work_and_its_progress_are_shown_live
    failed = session.wait_for(
        lambda shown: any(
    ...<3 lines>...
        "the work that ended in failure was not shown as failed",
    )
  File "/Users/okalistratov/Documents/sites/code/tests/test_release_audit_session.py", line 482, in wait_for
    raise AssertionError("%s\nThe terminal showed:\n%s" % (description, self.screen()))
AssertionError: the work that ended in failure was not shown as failed
The terminal showed:
      .                                                                                             
     / \                                                                                            
    / . \                                                                                           
   / / \ \                                                                                          
  /_/   \_\                                                                                         
Forgel Code 0.16.0-alpha.5                                                                          
Engine 0.5.0                                                                                        
── state ───────────────────────────────────────────────────                                        
project: acme (from the startup folder)                                                             
state: ready for the next message                                                                   
── dialog ──────────────────────────────────────────────────                                        
you run the release                                                                                 
state: the agent is working, the answer arrives as it is written                                    
release: 0.4.0 open                                                                                 
── answer ──────────────────────────────────────────────────                                        
▸ release stage: audit · release 0.4.0                                                              
▸ release stage: finalize · release 0.4.0                                                           
▸ release stage: publish · release 0.4.0                                                            
The release is published.                                                                           
state: ready for the next message                                                                   
you move the work                                                                                   
state: the agent is working, the answer arrives as it is written                                    
── answer ──────────────────────────────────────────────────                                        
▸ task a-1 acme entry point: running → done                                                         
▸ task a-3 acme release notes: queued → running                                                     
accepted: noteswait for the lock                                                                    
Both tasks are done.                                                                                
▸ task a-3 acme release notes: running → done                                                       
state: 1 more message(s) accepted, waiting for the engine                                           
you noteswait for the lock                                                                          
state: the agent is working, the answer arrives as it is written                                    
── answer ──────────────────────────────────────────────────                                        
▸ task a-1 acme entry point: done → running                                                         
▸ task a-3 acme release notes: done → running                                                       
▸ task a-3 acme release notes: running → queued                                                     
(interrupted, the shown part stays)                                                                 
state: ready for the next message                                                                   
state: 1 more message(s) accepted, waiting for the engine                                           
accepted: fail the work                                                                             
state: the agent is working, the answer arrives as it is written                                    
you fail the work                                                                                   
── answer ──────────────────────────────────────────────────                                        
failed: the engine did not complete the request.                                                    
the engine said: "work_failed: the work cannot be finished"                                         
next step: the session is still open. Check the engine with `forgel-code status` and send the reques
t again.                                                                                            
state: ready for the next message                                                                   
the work failed                                                                                     
                                                                                                    
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│ forgel>                                                                                          │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
project: acme · release: 0.4.0                                                                      
no task under way                                                                                   

----------------------------------------------------------------------
Ran 42 tests in 173.734s

FAILED (failures=1)
FORGEL_TEST_EVENT {"failed": 1, "passed": 41, "skipped": 0, "status": "failed", "terminated": 0, "type": "summary"}

```
