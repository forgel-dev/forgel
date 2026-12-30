# Task QA: Reach a local daemon addressed by a local name without leaving the machine

- Task: `20261229193413_reach-a-local-daemon-addressed-by-a-loca`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-30T00:02:30+00:00

## Checks

- task test command: pass (exit 0) [task sdk @ /Users/okalistratov/Documents/sites/sdk]

## Output

```
$ python3 -m unittest tests.test_connection -v
# cwd: /Users/okalistratov/Documents/sites/sdk
running tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00028, "status": "passed", "test": "tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command", "type": "test_start"}
passed tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable (0.000s)
running tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command
passed tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command (0.111s)
FORGEL_TEST_EVENT {"duration": 0.110878, "status": "passed", "test": "tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command", "type": "test_finish"}
running tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053483, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default
passed tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053312, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_recorded_under_a_local_name", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_recorded_under_a_local_name
passed tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_recorded_under_a_local_name (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053968, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_recorded_under_a_local_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token
passed tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053937, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home
passed tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053878, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default
passed tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053614, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent
passed tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent (0.207s)
FORGEL_TEST_EVENT {"duration": 0.206759, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_local_name_confirms_the_listener_before_sending_the_credential", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_local_name_confirms_the_listener_before_sending_the_credential
passed tests.test_connection.LocalConnectionTests.test_local_name_confirms_the_listener_before_sending_the_credential (0.106s)
running tests.test_connection.LocalConnectionTests.test_local_name_refuses_non_private_material_before_connecting
FORGEL_TEST_EVENT {"duration": 0.10569, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_local_name_confirms_the_listener_before_sending_the_credential", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_local_name_refuses_non_private_material_before_connecting", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_local_name_refuses_non_private_material_before_connecting (0.153s)
FORGEL_TEST_EVENT {"duration": 0.153474, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_local_name_refuses_non_private_material_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_local_name_silent_listener_fails_within_the_bounded_wait", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_local_name_silent_listener_fails_within_the_bounded_wait
passed tests.test_connection.LocalConnectionTests.test_local_name_silent_listener_fails_within_the_bounded_wait (0.256s)
FORGEL_TEST_EVENT {"duration": 0.255967, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_local_name_silent_listener_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_local_name_with_nothing_listening_reports_unavailable_without_starting_one", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_local_name_with_nothing_listening_reports_unavailable_without_starting_one
passed tests.test_connection.LocalConnectionTests.test_local_name_with_nothing_listening_reports_unavailable_without_starting_one (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002511, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_local_name_with_nothing_listening_reports_unavailable_without_starting_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_local_name_with_several_local_addresses_reaches_the_listening_one", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_local_name_with_several_local_addresses_reaches_the_listening_one
passed tests.test_connection.LocalConnectionTests.test_local_name_with_several_local_addresses_reaches_the_listening_one (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053576, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_local_name_with_several_local_addresses_reaches_the_listening_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable
passed tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable (0.258s)
running tests.test_connection.LocalConnectionTests.test_never_attempts_a_connection_outside_the_machine
FORGEL_TEST_EVENT {"duration": 0.257922, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_never_attempts_a_connection_outside_the_machine", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_never_attempts_a_connection_outside_the_machine (0.561s)
FORGEL_TEST_EVENT {"duration": 0.561341, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_never_attempts_a_connection_outside_the_machine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one
passed tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one (0.002s)
running tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user
FORGEL_TEST_EVENT {"duration": 0.00213, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user (0.458s)
FORGEL_TEST_EVENT {"duration": 0.457757, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_name_that_cannot_be_resolved_before_connecting", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_refuses_local_name_that_cannot_be_resolved_before_connecting
passed tests.test_connection.LocalConnectionTests.test_refuses_local_name_that_cannot_be_resolved_before_connecting (0.153s)
running tests.test_connection.LocalConnectionTests.test_refuses_name_resolving_outside_the_machine_before_connecting
FORGEL_TEST_EVENT {"duration": 0.152605, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_name_that_cannot_be_resolved_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_name_resolving_outside_the_machine_before_connecting", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_refuses_name_resolving_outside_the_machine_before_connecting (0.307s)
FORGEL_TEST_EVENT {"duration": 0.306588, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_name_resolving_outside_the_machine_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting
passed tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting (0.609s)
running tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.608916, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait (0.256s)
running tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number
FORGEL_TEST_EVENT {"duration": 0.255596, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001446, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number", "type": "test_finish"}
running tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053314, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message
passed tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message (0.204s)
running tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token
FORGEL_TEST_EVENT {"duration": 0.204008, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103616, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token
passed tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token (0.053s)
running tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon
FORGEL_TEST_EVENT {"duration": 0.052912, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon (0.204s)
running tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls
FORGEL_TEST_EVENT {"duration": 0.20403, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053104, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls", "type": "test_finish"}
running tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait (0.255s)
FORGEL_TEST_EVENT {"duration": 0.255014, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait", "type": "test_finish"}
running tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061773, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token", "type": "test_finish"}
running tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting", "type": "test_start"}
passed tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting (0.152s)
FORGEL_TEST_EVENT {"duration": 0.152172, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection", "type": "test_start"}
running tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection
passed tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection (0.306s)
running tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting
FORGEL_TEST_EVENT {"duration": 0.305679, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting", "type": "test_start"}
passed tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting (0.152s)
FORGEL_TEST_EVENT {"duration": 0.152143, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting", "type": "test_finish"}

----------------------------------------------------------------------
Ran 34 tests in 5.421s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 34, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
