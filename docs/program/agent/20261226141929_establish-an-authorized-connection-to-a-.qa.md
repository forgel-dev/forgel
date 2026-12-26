# Task QA: Establish an authorized connection to a local or a remote daemon

- Task: `20261226141929_establish-an-authorized-connection-to-a-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-26T14:33:11+00:00

## Checks

- task test command: pass (exit 0) [task sdk @ /Users/okalistratov/Documents/sites/sdk]

## Output

```
$ python3 -m unittest tests.test_connection -v
# cwd: /Users/okalistratov/Documents/sites/sdk
running tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00016, "status": "passed", "test": "tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command", "type": "test_start"}
passed tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable (0.000s)
running tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command
passed tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command (0.112s)
FORGEL_TEST_EVENT {"duration": 0.111696, "status": "passed", "test": "tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command", "type": "test_finish"}
running tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053571, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default
passed tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default (0.054s)
running tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token
FORGEL_TEST_EVENT {"duration": 0.053911, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053688, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home
passed tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home (0.054s)
running tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default
FORGEL_TEST_EVENT {"duration": 0.05376, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default (0.054s)
running tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent
FORGEL_TEST_EVENT {"duration": 0.054419, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent (0.206s)
running tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable
FORGEL_TEST_EVENT {"duration": 0.206482, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable (0.256s)
running tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one
FORGEL_TEST_EVENT {"duration": 0.256423, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001493, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user
passed tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user (0.456s)
running tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting
FORGEL_TEST_EVENT {"duration": 0.455939, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting (0.609s)
FORGEL_TEST_EVENT {"duration": 0.608669, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait
passed tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait (0.257s)
running tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number
FORGEL_TEST_EVENT {"duration": 0.256957, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001479, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number", "type": "test_finish"}
running tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token (0.052s)
running tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message
FORGEL_TEST_EVENT {"duration": 0.052114, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204097, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token
passed tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token (0.103s)
running tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token
FORGEL_TEST_EVENT {"duration": 0.103278, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052279, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token", "type": "test_finish"}
running tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon (0.204s)
running tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls
FORGEL_TEST_EVENT {"duration": 0.204381, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls (0.053s)
running tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.053279, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait (0.255s)
FORGEL_TEST_EVENT {"duration": 0.254883, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token
passed tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061921, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token", "type": "test_finish"}
running tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting", "type": "test_start"}
passed tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting (0.152s)
running tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection
FORGEL_TEST_EVENT {"duration": 0.151859, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection", "type": "test_start"}
passed tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection (0.306s)
FORGEL_TEST_EVENT {"duration": 0.306268, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection", "type": "test_finish"}
running tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting", "type": "test_start"}
passed tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting (0.152s)
FORGEL_TEST_EVENT {"duration": 0.151729, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting", "type": "test_finish"}

----------------------------------------------------------------------
Ran 25 tests in 3.772s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 25, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
