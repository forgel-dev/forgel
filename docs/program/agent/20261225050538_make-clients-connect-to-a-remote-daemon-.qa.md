# Task QA: Make clients connect to a remote daemon with an explicit address and token and fail clearly when one is missing

- Task: `20261225050538_make-clients-connect-to-a-remote-daemon-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-25T11:28:56+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=endpoint_rule python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_daemon_api_e2e.py::endpoint_rule ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::endpoint_rule", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::endpoint_rule ... passed in 9.075s
FORGEL_TEST_EVENT {"duration": 9.074944, "status": "passed", "test": "run_daemon_api_e2e.py::endpoint_rule", "type": "test_finish"}
=== DAEMON API E2E ===
PASS the local HTTP access rule holds for automatic private local access, forwarded client auto-start, an untrusted interface and a private silent listener
PASS structured progress events were produced for every scenario and none was lost
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 1, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_client_remote_access
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_client_remote_access.RemoteClientTest.test_a_silent_remote_endpoint_fails_within_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_a_silent_remote_endpoint_fails_within_the_bounded_wait", "type": "test_start"}
passed tests.test_client_remote_access.RemoteClientTest.test_a_silent_remote_endpoint_fails_within_the_bounded_wait (0.678s)
FORGEL_TEST_EVENT {"duration": 0.67766, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_a_silent_remote_endpoint_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_incompatible_version_is_reported_clearly", "type": "test_start"}
running tests.test_client_remote_access.RemoteClientTest.test_remote_incompatible_version_is_reported_clearly
passed tests.test_client_remote_access.RemoteClientTest.test_remote_incompatible_version_is_reported_clearly (0.507s)
FORGEL_TEST_EVENT {"duration": 0.507187, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_incompatible_version_is_reported_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_operation_streams_past_the_connect_wait", "type": "test_start"}
running tests.test_client_remote_access.RemoteClientTest.test_remote_operation_streams_past_the_connect_wait
passed tests.test_client_remote_access.RemoteClientTest.test_remote_operation_streams_past_the_connect_wait (1.699s)
FORGEL_TEST_EVENT {"duration": 1.698856, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_operation_streams_past_the_connect_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_operation_uses_only_the_addressed_daemon", "type": "test_start"}
running tests.test_client_remote_access.RemoteClientTest.test_remote_operation_uses_only_the_addressed_daemon
passed tests.test_client_remote_access.RemoteClientTest.test_remote_operation_uses_only_the_addressed_daemon (0.760s)
FORGEL_TEST_EVENT {"duration": 0.760399, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_operation_uses_only_the_addressed_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_question_answer_round_trip", "type": "test_start"}
running tests.test_client_remote_access.RemoteClientTest.test_remote_question_answer_round_trip
passed tests.test_client_remote_access.RemoteClientTest.test_remote_question_answer_round_trip (0.823s)
FORGEL_TEST_EVENT {"duration": 0.823433, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_question_answer_round_trip", "type": "test_finish"}
running tests.test_client_remote_access.RemoteClientTest.test_remote_refusals_are_access_failures_without_token_leak
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_refusals_are_access_failures_without_token_leak", "type": "test_start"}
passed tests.test_client_remote_access.RemoteClientTest.test_remote_refusals_are_access_failures_without_token_leak (0.808s)
FORGEL_TEST_EVENT {"duration": 0.808417, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_refusals_are_access_failures_without_token_leak", "type": "test_finish"}
running tests.test_client_remote_access.RemoteClientTest.test_remote_settings_do_not_change_a_later_local_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_settings_do_not_change_a_later_local_operation", "type": "test_start"}
passed tests.test_client_remote_access.RemoteClientTest.test_remote_settings_do_not_change_a_later_local_operation (3.978s)
FORGEL_TEST_EVENT {"duration": 3.978183, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_settings_do_not_change_a_later_local_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_unreachable_remote_address_fails_bounded_without_local_start", "type": "test_start"}
running tests.test_client_remote_access.RemoteClientTest.test_unreachable_remote_address_fails_bounded_without_local_start
passed tests.test_client_remote_access.RemoteClientTest.test_unreachable_remote_address_fails_bounded_without_local_start (0.467s)
FORGEL_TEST_EVENT {"duration": 0.466957, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_unreachable_remote_address_fails_bounded_without_local_start", "type": "test_finish"}
running tests.test_client_remote_access.RemoteClientTest.test_unverified_peer_identity_is_refused_without_a_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_unverified_peer_identity_is_refused_without_a_token", "type": "test_start"}
passed tests.test_client_remote_access.RemoteClientTest.test_unverified_peer_identity_is_refused_without_a_token (0.535s)
FORGEL_TEST_EVENT {"duration": 0.535153, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_unverified_peer_identity_is_refused_without_a_token", "type": "test_finish"}
running tests.test_client_remote_access.RemoteSettingsTest.test_an_unknown_remote_host_fails_within_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_an_unknown_remote_host_fails_within_the_bounded_wait", "type": "test_start"}
passed tests.test_client_remote_access.RemoteSettingsTest.test_an_unknown_remote_host_fails_within_the_bounded_wait (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011262, "status": "passed", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_an_unknown_remote_host_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_an_unprotected_address_is_refused_before_connecting", "type": "test_start"}
running tests.test_client_remote_access.RemoteSettingsTest.test_an_unprotected_address_is_refused_before_connecting
passed tests.test_client_remote_access.RemoteSettingsTest.test_an_unprotected_address_is_refused_before_connecting (0.212s)
running tests.test_client_remote_access.RemoteSettingsTest.test_incomplete_or_malformed_remote_settings_fail_without_contact
FORGEL_TEST_EVENT {"duration": 0.211761, "status": "passed", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_an_unprotected_address_is_refused_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_incomplete_or_malformed_remote_settings_fail_without_contact", "type": "test_start"}
passed tests.test_client_remote_access.RemoteSettingsTest.test_incomplete_or_malformed_remote_settings_fail_without_contact (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015066, "status": "passed", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_incomplete_or_malformed_remote_settings_fail_without_contact", "type": "test_finish"}
running tests.test_client_remote_access.RemoteSettingsTest.test_remote_settings_validation_and_address_shape
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_remote_settings_validation_and_address_shape", "type": "test_start"}
passed tests.test_client_remote_access.RemoteSettingsTest.test_remote_settings_validation_and_address_shape (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000771, "status": "passed", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_remote_settings_validation_and_address_shape", "type": "test_finish"}

----------------------------------------------------------------------
Ran 13 tests in 10.497s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 13, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
