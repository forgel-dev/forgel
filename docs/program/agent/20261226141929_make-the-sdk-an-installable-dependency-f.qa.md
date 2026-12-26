# Task QA: Make the SDK an installable, dependency-free Python package

- Task: `20261226141929_make-the-sdk-an-installable-dependency-f`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-26T17:24:47+00:00

## Checks

- task test command: pass (exit 0) [task sdk @ /Users/okalistratov/Documents/sites/sdk]

## Output

```
$ python3 -m unittest discover -s tests -t . -v
# cwd: /Users/okalistratov/Documents/sites/sdk
running tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000171, "status": "passed", "test": "tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command", "type": "test_start"}
passed tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable (0.000s)
running tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command
passed tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command (0.111s)
FORGEL_TEST_EVENT {"duration": 0.111048, "status": "passed", "test": "tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command", "type": "test_finish"}
running tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052703, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default
passed tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052946, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token
passed tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053268, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home
passed tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home (0.056s)
running tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default
FORGEL_TEST_EVENT {"duration": 0.055822, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053758, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent
passed tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent (0.207s)
FORGEL_TEST_EVENT {"duration": 0.207336, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable
passed tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable (0.257s)
running tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one
FORGEL_TEST_EVENT {"duration": 0.257213, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001435, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user
passed tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user (0.458s)
FORGEL_TEST_EVENT {"duration": 0.45789, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting
passed tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting (0.610s)
running tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.609548, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait (0.256s)
FORGEL_TEST_EVENT {"duration": 0.255675, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number
passed tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001579, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number", "type": "test_finish"}
running tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052784, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message
passed tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204062, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token
passed tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token (0.103s)
FORGEL_TEST_EVENT {"duration": 0.10329, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token
passed tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token (0.052s)
running tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon
FORGEL_TEST_EVENT {"duration": 0.051959, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon (0.205s)
running tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls
FORGEL_TEST_EVENT {"duration": 0.204897, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.052949, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls (0.053s)
running tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait
passed tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait (0.254s)
running tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token
FORGEL_TEST_EVENT {"duration": 0.253609, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062613, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token", "type": "test_finish"}
running tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting", "type": "test_start"}
passed tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting (0.152s)
FORGEL_TEST_EVENT {"duration": 0.152378, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection", "type": "test_start"}
running tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection
FORGEL_TEST_EVENT {"duration": 0.304859, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting", "type": "test_start"}
passed tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection (0.305s)
running tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting
passed tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting (0.151s)
FORGEL_TEST_EVENT {"duration": 0.15121, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting", "type": "test_finish"}
running tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000202, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented
passed tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000221, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters
passed tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064433, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000131, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations", "type": "test_finish"}
running tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations (0.000s)
running tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in
passed tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053809, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface
passed tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface (0.000s)
running tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused
FORGEL_TEST_EVENT {"duration": 0.000182, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053142, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon
passed tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052636, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement
passed tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement (0.054s)
running tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation
FORGEL_TEST_EVENT {"duration": 0.053533, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation (0.065s)
running tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.064989, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054749, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error
passed tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053984, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error", "type": "test_finish"}
running tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063971, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version", "type": "test_finish"}
running tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error (0.103s)
FORGEL_TEST_EVENT {"duration": 0.103487, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused
passed tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055368, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error
passed tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error (0.055s)
running tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact
FORGEL_TEST_EVENT {"duration": 0.054506, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055144, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error
passed tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error (0.105s)
FORGEL_TEST_EVENT {"duration": 0.105349, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message", "type": "test_start"}
running tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message
passed tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060861, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured", "type": "test_start"}
running tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured
passed tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057349, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller", "type": "test_start"}
running tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller
passed tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller (0.055s)
running tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays
FORGEL_TEST_EVENT {"duration": 0.055316, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays", "type": "test_start"}
passed tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054985, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result", "type": "test_start"}
running tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result
passed tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result (0.054s)
running tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone
FORGEL_TEST_EVENT {"duration": 0.054299, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone", "type": "test_start"}
passed tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone (0.055s)
running tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields
FORGEL_TEST_EVENT {"duration": 0.055044, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields", "type": "test_start"}
passed tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063003, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields", "type": "test_finish"}
running tests.test_owner_conversation.AccessAndErrorTests.test_answers_questions_input_and_interruption_match_on_both_paths
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_answers_questions_input_and_interruption_match_on_both_paths", "type": "test_start"}
passed tests.test_owner_conversation.AccessAndErrorTests.test_answers_questions_input_and_interruption_match_on_both_paths (0.117s)
FORGEL_TEST_EVENT {"duration": 0.117147, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_answers_questions_input_and_interruption_match_on_both_paths", "type": "test_finish"}
running tests.test_owner_conversation.AccessAndErrorTests.test_refused_access_is_a_structured_error_for_every_capability
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_refused_access_is_a_structured_error_for_every_capability", "type": "test_start"}
passed tests.test_owner_conversation.AccessAndErrorTests.test_refused_access_is_a_structured_error_for_every_capability (0.057s)
running tests.test_owner_conversation.AccessAndErrorTests.test_success_is_read_from_the_structured_indication_alone
FORGEL_TEST_EVENT {"duration": 0.05686, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_refused_access_is_a_structured_error_for_every_capability", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_success_is_read_from_the_structured_indication_alone", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.054377, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_success_is_read_from_the_structured_indication_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_these_capabilities_need_no_engine", "type": "test_start"}
passed tests.test_owner_conversation.AccessAndErrorTests.test_success_is_read_from_the_structured_indication_alone (0.054s)
running tests.test_owner_conversation.AccessAndErrorTests.test_these_capabilities_need_no_engine
passed tests.test_owner_conversation.AccessAndErrorTests.test_these_capabilities_need_no_engine (0.056s)
running tests.test_owner_conversation.AccessAndErrorTests.test_unsupported_reply_version_is_an_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.05616, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_these_capabilities_need_no_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_unsupported_reply_version_is_an_incompatibility_error", "type": "test_start"}
passed tests.test_owner_conversation.AccessAndErrorTests.test_unsupported_reply_version_is_an_incompatibility_error (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057038, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_unsupported_reply_version_is_an_incompatibility_error", "type": "test_finish"}
running tests.test_owner_conversation.AnswerInputTests.test_each_piece_of_input_is_acknowledged_and_keeps_the_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_each_piece_of_input_is_acknowledged_and_keeps_the_order", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_each_piece_of_input_is_acknowledged_and_keeps_the_order (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054852, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_each_piece_of_input_is_acknowledged_and_keeps_the_order", "type": "test_finish"}
running tests.test_owner_conversation.AnswerInputTests.test_identifier_addresses_the_request_through_its_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_identifier_addresses_the_request_through_its_path", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_identifier_addresses_the_request_through_its_path (0.055s)
running tests.test_owner_conversation.AnswerInputTests.test_input_from_another_thread_leaves_the_stream_ordered
FORGEL_TEST_EVENT {"duration": 0.055445, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_identifier_addresses_the_request_through_its_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_input_from_another_thread_leaves_the_stream_ordered", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_input_from_another_thread_leaves_the_stream_ordered (0.056s)
FORGEL_TEST_EVENT {"duration": 0.05605, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_input_from_another_thread_leaves_the_stream_ordered", "type": "test_finish"}
running tests.test_owner_conversation.AnswerInputTests.test_input_to_an_unknown_request_is_a_structured_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_input_to_an_unknown_request_is_a_structured_error", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_input_to_an_unknown_request_is_a_structured_error (0.054s)
running tests.test_owner_conversation.AnswerInputTests.test_invalid_input_arguments_are_refused_before_any_request
FORGEL_TEST_EVENT {"duration": 0.053973, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_input_to_an_unknown_request_is_a_structured_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_invalid_input_arguments_are_refused_before_any_request", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_invalid_input_arguments_are_refused_before_any_request (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052591, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_invalid_input_arguments_are_refused_before_any_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_library_names_the_request_when_the_caller_supplies_none", "type": "test_start"}
running tests.test_owner_conversation.AnswerInputTests.test_library_names_the_request_when_the_caller_supplies_none
passed tests.test_owner_conversation.AnswerInputTests.test_library_names_the_request_when_the_caller_supplies_none (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055787, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_library_names_the_request_when_the_caller_supplies_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_stream_declares_answer_input_and_carries_its_identifier", "type": "test_start"}
running tests.test_owner_conversation.AnswerInputTests.test_stream_declares_answer_input_and_carries_its_identifier
passed tests.test_owner_conversation.AnswerInputTests.test_stream_declares_answer_input_and_carries_its_identifier (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056406, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_stream_declares_answer_input_and_carries_its_identifier", "type": "test_finish"}
running tests.test_owner_conversation.AnswerRecordingTests.test_decline_settles_the_question_and_it_stays_answerable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_decline_settles_the_question_and_it_stays_answerable", "type": "test_start"}
passed tests.test_owner_conversation.AnswerRecordingTests.test_decline_settles_the_question_and_it_stays_answerable (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055038, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_decline_settles_the_question_and_it_stays_answerable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_each_refused_answer_leaves_the_question_unchanged", "type": "test_start"}
running tests.test_owner_conversation.AnswerRecordingTests.test_each_refused_answer_leaves_the_question_unchanged
passed tests.test_owner_conversation.AnswerRecordingTests.test_each_refused_answer_leaves_the_question_unchanged (0.059s)
running tests.test_owner_conversation.AnswerRecordingTests.test_explicit_project_confines_answering_to_that_project
FORGEL_TEST_EVENT {"duration": 0.058703, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_each_refused_answer_leaves_the_question_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_explicit_project_confines_answering_to_that_project", "type": "test_start"}
passed tests.test_owner_conversation.AnswerRecordingTests.test_explicit_project_confines_answering_to_that_project (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053834, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_explicit_project_confines_answering_to_that_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_multiple_choice_answer_takes_options_and_own_text", "type": "test_start"}
running tests.test_owner_conversation.AnswerRecordingTests.test_multiple_choice_answer_takes_options_and_own_text
passed tests.test_owner_conversation.AnswerRecordingTests.test_multiple_choice_answer_takes_options_and_own_text (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055133, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_multiple_choice_answer_takes_options_and_own_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_settled_answer_is_the_same_for_every_client", "type": "test_start"}
running tests.test_owner_conversation.AnswerRecordingTests.test_settled_answer_is_the_same_for_every_client
passed tests.test_owner_conversation.AnswerRecordingTests.test_settled_answer_is_the_same_for_every_client (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055899, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_settled_answer_is_the_same_for_every_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_answer_records_the_chosen_option", "type": "test_start"}
running tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_answer_records_the_chosen_option
passed tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_answer_records_the_chosen_option (0.055s)
FORGEL_TEST_EVENT {"duration": 0.05463, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_answer_records_the_chosen_option", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_question_accepts_the_owners_own_text", "type": "test_start"}
running tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_question_accepts_the_owners_own_text
passed tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_question_accepts_the_owners_own_text (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053722, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_question_accepts_the_owners_own_text", "type": "test_finish"}
running tests.test_owner_conversation.InterruptionTests.test_interrupt_reports_the_structured_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupt_reports_the_structured_outcome", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_interrupt_reports_the_structured_outcome (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055694, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupt_reports_the_structured_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupted_request_reports_its_outcome_and_delivered_text", "type": "test_start"}
running tests.test_owner_conversation.InterruptionTests.test_interrupted_request_reports_its_outcome_and_delivered_text
passed tests.test_owner_conversation.InterruptionTests.test_interrupted_request_reports_its_outcome_and_delivered_text (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055037, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupted_request_reports_its_outcome_and_delivered_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupted_request_without_delivered_text_is_empty", "type": "test_start"}
running tests.test_owner_conversation.InterruptionTests.test_interrupted_request_without_delivered_text_is_empty
passed tests.test_owner_conversation.InterruptionTests.test_interrupted_request_without_delivered_text_is_empty (0.054s)
running tests.test_owner_conversation.InterruptionTests.test_interruption_leaves_waiting_questions_and_confirmations
FORGEL_TEST_EVENT {"duration": 0.054147, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupted_request_without_delivered_text_is_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interruption_leaves_waiting_questions_and_confirmations", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_interruption_leaves_waiting_questions_and_confirmations (0.055s)
running tests.test_owner_conversation.InterruptionTests.test_interruption_stops_the_named_request_at_its_step_boundary
FORGEL_TEST_EVENT {"duration": 0.05465, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interruption_leaves_waiting_questions_and_confirmations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interruption_stops_the_named_request_at_its_step_boundary", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_interruption_stops_the_named_request_at_its_step_boundary (0.056s)
running tests.test_owner_conversation.InterruptionTests.test_invalid_request_identifier_is_refused_before_any_request
FORGEL_TEST_EVENT {"duration": 0.056235, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interruption_stops_the_named_request_at_its_step_boundary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_invalid_request_identifier_is_refused_before_any_request", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_invalid_request_identifier_is_refused_before_any_request (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052997, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_invalid_request_identifier_is_refused_before_any_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_not_interruptible_request_reads_so_and_finishes_naturally", "type": "test_start"}
running tests.test_owner_conversation.InterruptionTests.test_not_interruptible_request_reads_so_and_finishes_naturally
passed tests.test_owner_conversation.InterruptionTests.test_not_interruptible_request_reads_so_and_finishes_naturally (0.056s)
running tests.test_owner_conversation.InterruptionTests.test_project_scope_confines_interruption
FORGEL_TEST_EVENT {"duration": 0.056481, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_not_interruptible_request_reads_so_and_finishes_naturally", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_project_scope_confines_interruption", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_project_scope_confines_interruption (0.057s)
running tests.test_owner_conversation.InterruptionTests.test_unknown_finished_and_repeated_interruptions_succeed
FORGEL_TEST_EVENT {"duration": 0.056706, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_project_scope_confines_interruption", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_unknown_finished_and_repeated_interruptions_succeed", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_unknown_finished_and_repeated_interruptions_succeed (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058228, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_unknown_finished_and_repeated_interruptions_succeed", "type": "test_finish"}
running tests.test_owner_conversation.QuestionListingTests.test_each_question_carries_every_documented_field
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_each_question_carries_every_documented_field", "type": "test_start"}
passed tests.test_owner_conversation.QuestionListingTests.test_each_question_carries_every_documented_field (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057192, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_each_question_carries_every_documented_field", "type": "test_finish"}
running tests.test_owner_conversation.QuestionListingTests.test_empty_scope_succeeds_and_states_no_decision_is_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_empty_scope_succeeds_and_states_no_decision_is_waiting", "type": "test_start"}
passed tests.test_owner_conversation.QuestionListingTests.test_empty_scope_succeeds_and_states_no_decision_is_waiting (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058159, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_empty_scope_succeeds_and_states_no_decision_is_waiting", "type": "test_finish"}
running tests.test_owner_conversation.QuestionListingTests.test_no_project_scope_returns_every_projects_questions_oldest_first
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_no_project_scope_returns_every_projects_questions_oldest_first", "type": "test_start"}
passed tests.test_owner_conversation.QuestionListingTests.test_no_project_scope_returns_every_projects_questions_oldest_first (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054776, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_no_project_scope_returns_every_projects_questions_oldest_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_project_scope_returns_only_that_projects_waiting_questions", "type": "test_start"}
running tests.test_owner_conversation.QuestionListingTests.test_project_scope_returns_only_that_projects_waiting_questions
passed tests.test_owner_conversation.QuestionListingTests.test_project_scope_returns_only_that_projects_waiting_questions (0.055s)
running tests.test_owner_conversation.QuestionListingTests.test_reading_questions_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.054754, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_project_scope_returns_only_that_projects_waiting_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_reading_questions_changes_nothing", "type": "test_start"}
passed tests.test_owner_conversation.QuestionListingTests.test_reading_questions_changes_nothing (0.056s)
running tests.test_owner_conversation.QuestionListingTests.test_unresolvable_project_is_a_structured_failure
FORGEL_TEST_EVENT {"duration": 0.056315, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_reading_questions_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_unresolvable_project_is_a_structured_failure", "type": "test_start"}
passed tests.test_owner_conversation.QuestionListingTests.test_unresolvable_project_is_a_structured_failure (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054751, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_unresolvable_project_is_a_structured_failure", "type": "test_finish"}
running tests.test_packaging.BuildBackendTests.test_distribution_carries_a_pep_440_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTests.test_distribution_carries_a_pep_440_version", "type": "test_start"}
passed tests.test_packaging.BuildBackendTests.test_distribution_carries_a_pep_440_version (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000435, "status": "passed", "test": "tests.test_packaging.BuildBackendTests.test_distribution_carries_a_pep_440_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTests.test_producing_the_distribution_needs_nothing_beyond_the_standard_library", "type": "test_start"}
running tests.test_packaging.BuildBackendTests.test_producing_the_distribution_needs_nothing_beyond_the_standard_library
passed tests.test_packaging.BuildBackendTests.test_producing_the_distribution_needs_nothing_beyond_the_standard_library (0.000s)
running tests.test_packaging.BuildBackendTests.test_sdist_carries_the_project_sources
FORGEL_TEST_EVENT {"duration": 0.000141, "status": "passed", "test": "tests.test_packaging.BuildBackendTests.test_producing_the_distribution_needs_nothing_beyond_the_standard_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTests.test_sdist_carries_the_project_sources", "type": "test_start"}
passed tests.test_packaging.BuildBackendTests.test_sdist_carries_the_project_sources (0.003s)
running tests.test_packaging.BuildBackendTests.test_wheel_carries_the_package_and_consistent_metadata
FORGEL_TEST_EVENT {"duration": 0.002684, "status": "passed", "test": "tests.test_packaging.BuildBackendTests.test_sdist_carries_the_project_sources", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTests.test_wheel_carries_the_package_and_consistent_metadata", "type": "test_start"}
passed tests.test_packaging.BuildBackendTests.test_wheel_carries_the_package_and_consistent_metadata (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002177, "status": "passed", "test": "tests.test_packaging.BuildBackendTests.test_wheel_carries_the_package_and_consistent_metadata", "type": "test_finish"}
running tests.test_packaging.InstalledPackageTests.test_declares_no_third_party_runtime_requirement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_declares_no_third_party_runtime_requirement", "type": "test_start"}
passed tests.test_packaging.InstalledPackageTests.test_declares_no_third_party_runtime_requirement (0.231s)
FORGEL_TEST_EVENT {"duration": 0.230689, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_declares_no_third_party_runtime_requirement", "type": "test_finish"}
running tests.test_packaging.InstalledPackageTests.test_import_needs_no_engine_and_invokes_no_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_import_needs_no_engine_and_invokes_no_command", "type": "test_start"}
passed tests.test_packaging.InstalledPackageTests.test_import_needs_no_engine_and_invokes_no_command (0.119s)
FORGEL_TEST_EVENT {"duration": 0.118634, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_import_needs_no_engine_and_invokes_no_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_importable_from_outside_the_repository_under_its_public_name", "type": "test_start"}
running tests.test_packaging.InstalledPackageTests.test_importable_from_outside_the_repository_under_its_public_name
passed tests.test_packaging.InstalledPackageTests.test_importable_from_outside_the_repository_under_its_public_name (0.100s)
FORGEL_TEST_EVENT {"duration": 0.100337, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_importable_from_outside_the_repository_under_its_public_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_install_from_repository_sources_needs_no_network", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.3e-05, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_install_from_repository_sources_needs_no_network", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_reported_version_matches_installed_version_from_one_declared_value", "type": "test_start"}
running tests.test_packaging.InstalledPackageTests.test_install_from_repository_sources_needs_no_network
passed tests.test_packaging.InstalledPackageTests.test_install_from_repository_sources_needs_no_network (0.000s)
running tests.test_packaging.InstalledPackageTests.test_reported_version_matches_installed_version_from_one_declared_value
passed tests.test_packaging.InstalledPackageTests.test_reported_version_matches_installed_version_from_one_declared_value (0.124s)
FORGEL_TEST_EVENT {"duration": 0.124294, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_reported_version_matches_installed_version_from_one_declared_value", "type": "test_finish"}
running tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome", "type": "test_start"}
passed tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome (0.110s)
FORGEL_TEST_EVENT {"duration": 0.10977, "status": "passed", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors", "type": "test_start"}
running tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors
passed tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors (0.109s)
running tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token
FORGEL_TEST_EVENT {"duration": 0.10926, "status": "passed", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token", "type": "test_start"}
passed tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069342, "status": "passed", "test": "tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token", "type": "test_finish"}
running tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065353, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel", "type": "test_start"}
running tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel
passed tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel (0.055s)
running tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end
FORGEL_TEST_EVENT {"duration": 0.054684, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054679, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon", "type": "test_start"}
running tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon
passed tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055492, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon", "type": "test_finish"}
running tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome (0.060s)
running tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply
FORGEL_TEST_EVENT {"duration": 0.0596, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056317, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match", "type": "test_start"}
running tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match
FORGEL_TEST_EVENT {"duration": 0.056855, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match", "type": "test_finish"}
passed tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match (0.057s)
running tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration", "type": "test_start"}
passed tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054132, "status": "passed", "test": "tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply", "type": "test_start"}
running tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply
passed tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056648, "status": "passed", "test": "tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work", "type": "test_start"}
running tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work
passed tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work (0.055s)
FORGEL_TEST_EVENT {"duration": 0.05537, "status": "passed", "test": "tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work", "type": "test_finish"}
running tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054361, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version", "type": "test_start"}
running tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version
passed tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054711, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success", "type": "test_start"}
running tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success
passed tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104898, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait", "type": "test_start"}
running tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait
passed tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait (0.865s)
running tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable
FORGEL_TEST_EVENT {"duration": 0.864822, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104611, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable", "type": "test_finish"}
running tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error (0.055s)
FORGEL_TEST_EVENT {"duration": 0.05524, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing", "type": "test_start"}
running tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing
passed tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054498, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing", "type": "test_finish"}
running tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.05408, "status": "passed", "test": "tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing", "type": "test_start"}
passed tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text (0.054s)
running tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing
passed tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054283, "status": "passed", "test": "tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing", "type": "test_finish"}
running tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried (0.155s)
FORGEL_TEST_EVENT {"duration": 0.155047, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon", "type": "test_start"}
running tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon
passed tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon (0.055s)
running tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once
FORGEL_TEST_EVENT {"duration": 0.054511, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once (0.260s)
running tests.test_work_events.WorkEventRefusalTests.test_refused_subscriptions_keep_the_daemon_reason_and_are_not_retried
FORGEL_TEST_EVENT {"duration": 0.260498, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_refused_subscriptions_keep_the_daemon_reason_and_are_not_retried", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_refused_subscriptions_keep_the_daemon_reason_and_are_not_retried (0.155s)
FORGEL_TEST_EVENT {"duration": 0.154868, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_refused_subscriptions_keep_the_daemon_reason_and_are_not_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure", "type": "test_start"}
running tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure
passed tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure (0.053s)
running tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream
FORGEL_TEST_EVENT {"duration": 0.053356, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054052, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure", "type": "test_start"}
running tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure
passed tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104812, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores
passed tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores (0.260s)
running tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_snapshot
FORGEL_TEST_EVENT {"duration": 0.259681, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_snapshot", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_snapshot (0.257s)
FORGEL_TEST_EVENT {"duration": 0.25734, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_snapshot", "type": "test_finish"}
running tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state (0.257s)
FORGEL_TEST_EVENT {"duration": 0.257431, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait
passed tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait (0.466s)
FORGEL_TEST_EVENT {"duration": 0.4664, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state
passed tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state (0.262s)
FORGEL_TEST_EVENT {"duration": 0.261993, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection
passed tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054951, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt
passed tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt (0.156s)
running tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt
FORGEL_TEST_EVENT {"duration": 0.156421, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt (0.157s)
FORGEL_TEST_EVENT {"duration": 0.156965, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent
passed tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054311, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge
passed tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge (0.055s)
running tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query
FORGEL_TEST_EVENT {"duration": 0.054867, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query", "type": "test_start"}
passed tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query (0.054s)
running tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_active_tasks_and_releases_structurally
FORGEL_TEST_EVENT {"duration": 0.053853, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_active_tasks_and_releases_structurally", "type": "test_start"}
passed tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_active_tasks_and_releases_structurally (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054524, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_active_tasks_and_releases_structurally", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally
passed tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054535, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution
passed tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054216, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution", "type": "test_finish"}

----------------------------------------------------------------------
Ran 136 tests in 17.411s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 136, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
