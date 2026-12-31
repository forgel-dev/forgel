# Task QA: Expose settings list, get, set and unset through the daemon API

- Task: `20261231181951_expose-settings-list-get-set-and-unset-t`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-31T19:39:40+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=contract_errors,protocol_version,http_local_access,http_remote_token_access python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_daemon_api_e2e.py::contract_errors ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::contract_errors ... passed in 1.852s
FORGEL_TEST_EVENT {"duration": 1.852375, "status": "passed", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::protocol_version", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::protocol_version ... started
SCENARIO run_daemon_api_e2e.py::protocol_version ... passed in 1.848s
FORGEL_TEST_EVENT {"duration": 1.847909, "status": "passed", "test": "run_daemon_api_e2e.py::protocol_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::http_local_access", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::http_local_access ... started
SCENARIO run_daemon_api_e2e.py::http_local_access ... passed in 5.170s
FORGEL_TEST_EVENT {"duration": 5.170302, "status": "passed", "test": "run_daemon_api_e2e.py::http_local_access", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::http_remote_token_access", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::http_remote_token_access ... started
SCENARIO run_daemon_api_e2e.py::http_remote_token_access ... passed in 12.766s
SCENARIO run_daemon_api_e2e.py::http_remote_token_access ... started
FORGEL_TEST_EVENT {"duration": 12.765708, "status": "passed", "test": "run_daemon_api_e2e.py::http_remote_token_access", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::http_remote_token_access", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::http_remote_token_access ... passed in 12.532s
SCENARIO run_daemon_api_e2e.py::http_local_access ... started
FORGEL_TEST_EVENT {"duration": 12.531793, "status": "passed", "test": "run_daemon_api_e2e.py::http_remote_token_access", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::http_local_access", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::http_local_access ... passed in 7.179s
SCENARIO run_daemon_api_e2e.py::protocol_version ... started
FORGEL_TEST_EVENT {"duration": 7.179352, "status": "passed", "test": "run_daemon_api_e2e.py::http_local_access", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::protocol_version", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::protocol_version ... passed in 2.827s
FORGEL_TEST_EVENT {"duration": 2.827226, "status": "passed", "test": "run_daemon_api_e2e.py::protocol_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::contract_errors ... started
SCENARIO run_daemon_api_e2e.py::contract_errors ... passed in 1.962s
FORGEL_TEST_EVENT {"duration": 1.962054, "status": "passed", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_finish"}
=== DAEMON API E2E ===
PASS every contract-invalid request yields its documented structured error and the daemon keeps serving
PASS the protocol version is readable through the contract and an incompatible client receives a clear statement while the daemon stays usable
PASS a same-machine client reaches the daemon over HTTP with nothing configured, receives the streamed output, live events, an owner question and its answer, interruption and the result in real time while other access is refused
PASS a client from another machine reaches the daemon through a TLS-terminating reverse proxy with an owner-created token and receives the same real-time service as a local client
PASS a client from another machine reaches the daemon through a TLS-terminating reverse proxy with an owner-created token and receives the same real-time service as a local client
PASS a same-machine client reaches the daemon over HTTP with nothing configured, receives the streamed output, live events, an owner question and its answer, interruption and the result in real time while other access is refused
PASS the protocol version is readable through the contract and an incompatible client receives a clear statement while the daemon stays usable
PASS every contract-invalid request yields its documented structured error and the daemon keeps serving
PASS contract_errors: repeated in another order gives the same outcome [first run: {'facts': {'an unknown parameter is rejected with the invalid-parameter error': True, 'a wrongly typed parameter is rejected with the invalid-parameter error': True, 'an unknown context field is rejected with the invalid-parameter error': True, 'a malformed request is rejected with the malformed-request error': True, 'a non-object parameter container is rejected as malformed': True, 'an unknown operation is rejected with the unsupported-operation error naming the supported operations': True, 'a failing operation is reported with the operation-failed error': True, 'a settings request naming an unknown setting, an override name or an invalid value is refused with its structured error and changes nothing': True, 'the daemon keeps running and serves later operations normally': True}}; repeated run: {'facts': {'an unknown parameter is rejected with the invalid-parameter error': True, 'a wrongly typed parameter is rejected with the invalid-parameter error': True, 'an unknown context field is rejected with the invalid-parameter error': True, 'a malformed request is rejected with the malformed-request error': True, 'a non-object parameter container is rejected as malformed': True, 'an unknown operation is rejected with the unsupported-operation error naming the supported operations': True, 'a failing operation is reported with the operation-failed error': True, 'a settings request naming an unknown setting, an override name or an invalid value is refused with its structured error and changes nothing': True, 'the daemon keeps running and serves later operations normally': True}}]
PASS protocol_version: repeated in another order gives the same outcome [first run: {'facts': {"the daemon's protocol version is readable through the contract before any work begins": True, 'a client naming an unsupported protocol version receives a clear incompatibility statement': True, 'a request naming no protocol version receives the incompatibility statement too': True, 'a subscription naming an unsupported version is rejected and the daemon keeps running': True, 'the settings operations belong to the supported contract version and answer with it, and an incompatible version changes nothing': True, 'the daemon stays usable after an incompatible request': True}}; repeated run: {'facts': {"the daemon's protocol version is readable through the contract before any work begins": True, 'a client naming an unsupported protocol version receives a clear incompatibility statement': True, 'a request naming no protocol version receives the incompatibility statement too': True, 'a subscription naming an unsupported version is rejected and the daemon keeps running': True, 'the settings operations belong to the supported contract version and answer with it, and an incompatible version changes nothing': True, 'the daemon stays usable after an incompatible request': True}}]
PASS http_local_access: repeated in another order gives the same outcome [first run: {'facts': {'every scenario starts from freshly reset state with its own daemon, credential, tokens and project state': True, 'the local credential and its endpoint are kept private to the current user on the loopback interface': True, 'a client with nothing configured performs client operations over HTTP and receives the documented results': True, 'the local credential appears in no client output, in no command output and in no project record': True, 'an access without the local credential, with another credential or through a file the current user cannot trust is not served as trusted local access': True, 'the runtime settings operations are served over the local HTTP interface like every other client operation': True, 'the daemon keeps running and serves later operations normally': True, 'a subscribed client receives the snapshot first and every live event is attributed': True, 'the operation streams its documented text progress before the operation ends': True, 'the live work-event stream reports the running activity while the request is in flight': True, 'events arrive in the order the daemon produced them and by subscription alone': True, 'the operation delivers its documented result when the work ends': True, 'the conversation records the message and the answer': True, "an in-flight request streams its partial answer and is interrupted at the client's request": True, 'the interrupted request ends interrupted with the delivered part and no further text': True, 'the conversation records the interrupted answer': True, 'an owner question asked during planning is delivered to the client with its options': True, 'the answer the client gives is applied and the question leaves the pending list': True, "the daemon continues after the client's answer with the answer reaching the agent": True, 'the continued plan records its task and release': True}}; repeated run: {'facts': {'every scenario starts from freshly reset state with its own daemon, credential, tokens and project state': True, 'the local credential and its endpoint are kept private to the current user on the loopback interface': True, 'a client with nothing configured performs client operations over HTTP and receives the documented results': True, 'the local credential appears in no client output, in no command output and in no project record': True, 'an access without the local credential, with another credential or through a file the current user cannot trust is not served as trusted local access': True, 'the runtime settings operations are served over the local HTTP interface like every other client operation': True, 'the daemon keeps running and serves later operations normally': True, 'a subscribed client receives the snapshot first and every live event is attributed': True, 'the operation streams its documented text progress before the operation ends': True, 'the live work-event stream reports the running activity while the request is in flight': True, 'events arrive in the order the daemon produced them and by subscription alone': True, 'the operation delivers its documented result when the work ends': True, 'the conversation records the message and the answer': True, "an in-flight request streams its partial answer and is interrupted at the client's request": True, 'the interrupted request ends interrupted with the delivered part and no further text': True, 'the conversation records the interrupted answer': True, 'an owner question asked during planning is delivered to the client with its options': True, 'the answer the client gives is applied and the question leaves the pending list': True, "the daemon continues after the client's answer with the answer reaching the agent": True, 'the continued plan records its task and release': True}}]
PASS http_remote_token_access: repeated in another order gives the same outcome [first run: {'facts': {'the owner creates a token whose secret is shown only at creation and is never stored in the clear': True, "a later listing shows the token's name, creation time and last use with no secret": True, 'no operation and no reply returns the secret again': True, 'the remote request reaches the daemon through a TLS-terminating reverse proxy while the daemon terminates no TLS connection': True, 'the forwarded remote request carrying a valid owner-created token is served by the daemon of this engine home': True, 'a same-machine client with no token keeps being served while the remote token is in use': True, 'the remote client receives the same settings content and the same settings refusal as a same-machine client, and a remote change is visible locally': True, 'a subscribed client receives the snapshot first and every live event is attributed': True, 'the operation streams its documented text progress before the operation ends': True, 'the live work-event stream reports the running activity while the request is in flight': True, 'events arrive in the order the daemon produced them and by subscription alone': True, 'the operation delivers its documented result when the work ends': True, 'the conversation records the message and the answer': True, "an in-flight request streams its partial answer and is interrupted at the client's request": True, 'the interrupted request ends interrupted with the delivered part and no further text': True, 'the conversation records the interrupted answer': True, 'an owner question asked during planning is delivered to the client with its options': True, 'the answer the client gives is applied and the question leaves the pending list': True, "the daemon continues after the client's answer with the answer reaching the agent": True, 'the continued plan records its task and release': True}}; repeated run: {'facts': {'the owner creates a token whose secret is shown only at creation and is never stored in the clear': True, "a later listing shows the token's name, creation time and last use with no secret": True, 'no operation and no reply returns the secret again': True, 'the remote request reaches the daemon through a TLS-terminating reverse proxy while the daemon terminates no TLS connection': True, 'the forwarded remote request carrying a valid owner-created token is served by the daemon of this engine home': True, 'a same-machine client with no token keeps being served while the remote token is in use': True, 'the remote client receives the same settings content and the same settings refusal as a same-machine client, and a remote change is visible locally': True, 'a subscribed client receives the snapshot first and every live event is attributed': True, 'the operation streams its documented text progress before the operation ends': True, 'the live work-event stream reports the running activity while the request is in flight': True, 'events arrive in the order the daemon produced them and by subscription alone': True, 'the operation delivers its documented result when the work ends': True, 'the conversation records the message and the answer': True, "an in-flight request streams its partial answer and is interrupted at the client's request": True, 'the interrupted request ends interrupted with the delivered part and no further text': True, 'the conversation records the interrupted answer': True, 'an owner question asked during planning is delivered to the client with its options': True, 'the answer the client gives is applied and the question leaves the pending list': True, "the daemon continues after the client's answer with the answer reaching the agent": True, 'the continued plan records its task and release': True}}]
PASS state reset: every scenario starts from a fresh engine home and the reset stays proportionate [the scenarios ran 4 time(s) in two orders taking 46.1s and their fresh-state reset took 0.05s (limit 34.60s)]
PASS structured progress events were produced for every scenario and none was lost
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 8, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_daemon_api_settings tests.test_daemon_api tests.test_daemon_api_e2e
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_daemon_api_settings.SettingsOperationsTest.test_a_project_scoped_setting_uses_the_named_or_session_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_project_scoped_setting_uses_the_named_or_session_project", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_a_project_scoped_setting_uses_the_named_or_session_project (0.118s)
FORGEL_TEST_EVENT {"duration": 0.118344, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_project_scoped_setting_uses_the_named_or_session_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_restart_requiring_setting_says_so_and_an_immediate_one_does_not", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_a_restart_requiring_setting_says_so_and_an_immediate_one_does_not
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_a_restart_requiring_setting_says_so_and_an_immediate_one_does_not (0.099s)
running tests.test_daemon_api_settings.SettingsOperationsTest.test_a_secret_is_masked_and_never_leaks_into_answers_records_or_logs
FORGEL_TEST_EVENT {"duration": 0.098678, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_restart_requiring_setting_says_so_and_an_immediate_one_does_not", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_secret_is_masked_and_never_leaks_into_answers_records_or_logs", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_a_secret_is_masked_and_never_leaks_into_answers_records_or_logs (0.146s)
FORGEL_TEST_EVENT {"duration": 0.146063, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_secret_is_masked_and_never_leaks_into_answers_records_or_logs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_value_failing_validation_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_a_value_failing_validation_is_refused_and_changes_nothing
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_a_value_failing_validation_is_refused_and_changes_nothing (0.110s)
running tests.test_daemon_api_settings.SettingsOperationsTest.test_an_environment_override_is_the_source_with_the_stored_value_beneath
FORGEL_TEST_EVENT {"duration": 0.109641, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_value_failing_validation_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_an_environment_override_is_the_source_with_the_stored_value_beneath", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_an_environment_override_is_the_source_with_the_stored_value_beneath (0.092s)
FORGEL_TEST_EVENT {"duration": 0.091525, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_an_environment_override_is_the_source_with_the_stored_value_beneath", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_an_incompatible_contract_version_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_an_incompatible_contract_version_is_refused_and_changes_nothing
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_an_incompatible_contract_version_is_refused_and_changes_nothing (0.091s)
FORGEL_TEST_EVENT {"duration": 0.091387, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_an_incompatible_contract_version_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_listing_and_reading_complete_while_project_work_is_running", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_listing_and_reading_complete_while_project_work_is_running
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_listing_and_reading_complete_while_project_work_is_running (0.092s)
FORGEL_TEST_EVENT {"duration": 0.092156, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_listing_and_reading_complete_while_project_work_is_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_missing_and_unknown_parameters_are_refused", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_missing_and_unknown_parameters_are_refused
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_missing_and_unknown_parameters_are_refused (0.090s)
running tests.test_daemon_api_settings.SettingsOperationsTest.test_the_catalog_lists_no_test_only_or_bootstrap_setting
FORGEL_TEST_EVENT {"duration": 0.089605, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_missing_and_unknown_parameters_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_the_catalog_lists_no_test_only_or_bootstrap_setting", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_the_catalog_lists_no_test_only_or_bootstrap_setting (0.055s)
FORGEL_TEST_EVENT {"duration": 0.05535, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_the_catalog_lists_no_test_only_or_bootstrap_setting", "type": "test_finish"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_the_four_operations_answer_with_the_contract_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_the_four_operations_answer_with_the_contract_version", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_the_four_operations_answer_with_the_contract_version (0.086s)
FORGEL_TEST_EVENT {"duration": 0.086003, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_the_four_operations_answer_with_the_contract_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_unknown_settings_and_override_names_are_refused_and_change_nothing", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_unknown_settings_and_override_names_are_refused_and_change_nothing
FORGEL_TEST_EVENT {"duration": 0.107975, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_unknown_settings_and_override_names_are_refused_and_change_nothing", "type": "test_finish"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_unknown_settings_and_override_names_are_refused_and_change_nothing (0.108s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsRemoteParityTest.test_remote_token_access_serves_the_same_content_and_refusals", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsRemoteParityTest.test_remote_token_access_serves_the_same_content_and_refusals
passed tests.test_daemon_api_settings.SettingsRemoteParityTest.test_remote_token_access_serves_the_same_content_and_refusals (0.159s)
FORGEL_TEST_EVENT {"duration": 0.159315, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsRemoteParityTest.test_remote_token_access_serves_the_same_content_and_refusals", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.504s)
FORGEL_TEST_EVENT {"duration": 0.504442, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.466s)
FORGEL_TEST_EVENT {"duration": 0.466109, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.633s)
FORGEL_TEST_EVENT {"duration": 0.633099, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome (0.582s)
FORGEL_TEST_EVENT {"duration": 0.581882, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.136s)
FORGEL_TEST_EVENT {"duration": 0.13559, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072855, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053071, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result
passed tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result (0.110s)
FORGEL_TEST_EVENT {"duration": 0.110175, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.773s)
FORGEL_TEST_EVENT {"duration": 0.773047, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.081s)
FORGEL_TEST_EVENT {"duration": 0.080659, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.156s)
FORGEL_TEST_EVENT {"duration": 0.156284, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.225s)
FORGEL_TEST_EVENT {"duration": 0.22534, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used
passed tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used (0.230s)
FORGEL_TEST_EVENT {"duration": 0.230292, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.148s)
FORGEL_TEST_EVENT {"duration": 0.148156, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving
passed tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving (0.125s)
FORGEL_TEST_EVENT {"duration": 0.125084, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084001, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.122s)
FORGEL_TEST_EVENT {"duration": 0.121509, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020899, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (4.128s)
FORGEL_TEST_EVENT {"duration": 4.128022, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036931, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object (0.350s)
FORGEL_TEST_EVENT {"duration": 0.349824, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer (0.316s)
FORGEL_TEST_EVENT {"duration": 0.31606, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text (0.354s)
FORGEL_TEST_EVENT {"duration": 0.354498, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout (0.133s)
FORGEL_TEST_EVENT {"duration": 0.132624, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint (3.274s)
FORGEL_TEST_EVENT {"duration": 3.274241, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused (0.205s)
running tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener
FORGEL_TEST_EVENT {"duration": 0.205224, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener (0.213s)
running tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start
FORGEL_TEST_EVENT {"duration": 0.212897, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start (0.206s)
FORGEL_TEST_EVENT {"duration": 0.206434, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short
passed tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short (1.018s)
FORGEL_TEST_EVENT {"duration": 1.017891, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed
passed tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003846, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon
passed tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon (0.936s)
FORGEL_TEST_EVENT {"duration": 0.935824, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time (0.513s)
FORGEL_TEST_EVENT {"duration": 0.513295, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing (0.205s)
FORGEL_TEST_EVENT {"duration": 0.205467, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused (0.204s)
FORGEL_TEST_EVENT {"duration": 0.203993, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private (0.127s)
FORGEL_TEST_EVENT {"duration": 0.126981, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait
passed tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait (0.506s)
FORGEL_TEST_EVENT {"duration": 0.506253, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon (0.307s)
FORGEL_TEST_EVENT {"duration": 0.306548, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one (0.222s)
running tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input
FORGEL_TEST_EVENT {"duration": 0.22164, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input (0.423s)
FORGEL_TEST_EVENT {"duration": 0.422611, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015659, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing (0.136s)
FORGEL_TEST_EVENT {"duration": 0.135705, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014463, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library (0.401s)
FORGEL_TEST_EVENT {"duration": 0.400855, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_finish"}
running tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing", "type": "test_start"}
passed tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing (0.085s)
FORGEL_TEST_EVENT {"duration": 0.085057, "status": "passed", "test": "tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002199, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009817, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005598, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.003s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
FORGEL_TEST_EVENT {"duration": 0.002887, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006295, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.006s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.005961, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.011s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.011355, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.004s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.003781, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.004s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.003952, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004109, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.004s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.003574, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.004s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.003686, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003591, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression (0.004s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate
FORGEL_TEST_EVENT {"duration": 0.004198, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004883, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression (0.004s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.00392, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004404, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003813, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003664, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003731, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_finish"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003401, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building (0.005s)
FORGEL_TEST_EVENT {"duration": 0.00493, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run (0.004s)
=== DAEMON API E2E ===
PASS ok
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"duration": 0.004138, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004696, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_finish"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059685, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack (0.006s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names
FORGEL_TEST_EVENT {"duration": 0.006003, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005431, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005964, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.004s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
FORGEL_TEST_EVENT {"duration": 0.003885, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004721, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.004s)
FORGEL_TEST_EVENT {"duration": 0.00391, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029469, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00305, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002884, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003331, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002952, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003049, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002939, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008223, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red (0.008s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red
FORGEL_TEST_EVENT {"duration": 0.008027, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004788, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources (0.004s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk
FORGEL_TEST_EVENT {"duration": 0.004428, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk (0.021s)
FORGEL_TEST_EVENT {"duration": 0.02084, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk", "type": "test_finish"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007192, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation (0.005s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared
FORGEL_TEST_EVENT {"duration": 0.004867, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared (0.006s)
FORGEL_TEST_EVENT {"duration": 0.00618, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared", "type": "test_finish"}

----------------------------------------------------------------------
Ran 105 tests in 20.431s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 105, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
