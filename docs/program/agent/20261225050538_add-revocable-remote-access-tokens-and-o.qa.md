# Task QA: Add revocable remote access tokens and opt-in network exposure behind a TLS-terminating reverse proxy

- Task: `20261225050538_add-revocable-remote-access-tokens-and-o`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-25T11:07:46+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=daemon_lifecycle,endpoint_rule,contract_errors,protocol_version python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... passed in 2.729s
SCENARIO run_daemon_api_e2e.py::endpoint_rule ... started
FORGEL_TEST_EVENT {"duration": 2.729323, "status": "passed", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::endpoint_rule", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::endpoint_rule ... passed in 9.082s
SCENARIO run_daemon_api_e2e.py::contract_errors ... started
FORGEL_TEST_EVENT {"duration": 9.081891, "status": "passed", "test": "run_daemon_api_e2e.py::endpoint_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::contract_errors ... passed in 1.263s
FORGEL_TEST_EVENT {"duration": 1.263269, "status": "passed", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::protocol_version", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::protocol_version ... started
SCENARIO run_daemon_api_e2e.py::protocol_version ... passed in 1.274s
FORGEL_TEST_EVENT {"duration": 1.274367, "status": "passed", "test": "run_daemon_api_e2e.py::protocol_version", "type": "test_finish"}
SCENARIO run_daemon_api_e2e.py::protocol_version ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::protocol_version", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::protocol_version ... passed in 1.256s
FORGEL_TEST_EVENT {"duration": 1.255599, "status": "passed", "test": "run_daemon_api_e2e.py::protocol_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::contract_errors ... started
SCENARIO run_daemon_api_e2e.py::contract_errors ... passed in 1.303s
SCENARIO run_daemon_api_e2e.py::endpoint_rule ... started
FORGEL_TEST_EVENT {"duration": 1.303368, "status": "passed", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::endpoint_rule", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::endpoint_rule ... passed in 9.088s
FORGEL_TEST_EVENT {"duration": 9.08833, "status": "passed", "test": "run_daemon_api_e2e.py::endpoint_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... started
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... passed in 2.676s
FORGEL_TEST_EVENT {"duration": 2.675525, "status": "passed", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_finish"}
=== DAEMON API E2E ===
PASS the daemon life cycle stays direct while every project and state operation returns its documented result
PASS the local HTTP access rule holds for automatic private local access, forwarded client auto-start, an untrusted interface and a private silent listener
PASS every contract-invalid request yields its documented structured error and the daemon keeps serving
PASS the protocol version is readable through the contract and an incompatible client receives a clear statement while the daemon stays usable
PASS the protocol version is readable through the contract and an incompatible client receives a clear statement while the daemon stays usable
PASS every contract-invalid request yields its documented structured error and the daemon keeps serving
PASS the local HTTP access rule holds for automatic private local access, forwarded client auto-start, an untrusted interface and a private silent listener
PASS the daemon life cycle stays direct while every project and state operation returns its documented result
PASS daemon_lifecycle: repeated in another order gives the same outcome [first run: {'facts': {'the status operation reports no daemon before the start': True, 'the daemon starts through its own direct life-cycle operation': True, 'the status operation reports the running daemon and its process': True, 'a second ensure starts no second daemon': True, 'projects lists the project with its identity and selection': True, 'use selects the project for the session': True, 'session reads the selected project and its pending questions': True, 'projects reports the selected project': True, 'project-for resolves the project that owns a folder': True, 'active reads the project holding active work': True, 'pause reports the paused state': True, 'task queues a task and reports it': True, 'tasks lists the queued task with its documented fields': True, 'status reads the project and its task and release state': True, 'history reads the session conversation': True, 'resume reports the daemon running again': True, 'session releases the selected project': True, 'the daemon stops through its own direct life-cycle operation': True, 'the status operation reports the stopped daemon': True, 'no endpoint accepts a client connection after the stop': True}}; repeated run: {'facts': {'the status operation reports no daemon before the start': True, 'the daemon starts through its own direct life-cycle operation': True, 'the status operation reports the running daemon and its process': True, 'a second ensure starts no second daemon': True, 'projects lists the project with its identity and selection': True, 'use selects the project for the session': True, 'session reads the selected project and its pending questions': True, 'projects reports the selected project': True, 'project-for resolves the project that owns a folder': True, 'active reads the project holding active work': True, 'pause reports the paused state': True, 'task queues a task and reports it': True, 'tasks lists the queued task with its documented fields': True, 'status reads the project and its task and release state': True, 'history reads the session conversation': True, 'resume reports the daemon running again': True, 'session releases the selected project': True, 'the daemon stops through its own direct life-cycle operation': True, 'the status operation reports the stopped daemon': True, 'no endpoint accepts a client connection after the stop': True}}]
PASS endpoint_rule: repeated in another order gives the same outcome [first run: {'facts': {'the local HTTP endpoint serves the current user automatically and keeps its interface and credential private to that user': True, 'a forwarded client operation with no daemon running starts a daemon and completes within a bounded time through exactly one daemon': True, 'a local interface the client may not trust is refused clearly within a bounded time, receives nothing and starts no daemon': True, 'a private listener that does not answer as the daemon fails clearly within a bounded time instead of hanging': True}}; repeated run: {'facts': {'the local HTTP endpoint serves the current user automatically and keeps its interface and credential private to that user': True, 'a forwarded client operation with no daemon running starts a daemon and completes within a bounded time through exactly one daemon': True, 'a local interface the client may not trust is refused clearly within a bounded time, receives nothing and starts no daemon': True, 'a private listener that does not answer as the daemon fails clearly within a bounded time instead of hanging': True}}]
PASS contract_errors: repeated in another order gives the same outcome [first run: {'facts': {'an unknown parameter is rejected with the invalid-parameter error': True, 'a wrongly typed parameter is rejected with the invalid-parameter error': True, 'an unknown context field is rejected with the invalid-parameter error': True, 'a malformed request is rejected with the malformed-request error': True, 'a non-object parameter container is rejected as malformed': True, 'an unknown operation is rejected with the unsupported-operation error naming the supported operations': True, 'a failing operation is reported with the operation-failed error': True, 'the daemon keeps running and serves later operations normally': True}}; repeated run: {'facts': {'an unknown parameter is rejected with the invalid-parameter error': True, 'a wrongly typed parameter is rejected with the invalid-parameter error': True, 'an unknown context field is rejected with the invalid-parameter error': True, 'a malformed request is rejected with the malformed-request error': True, 'a non-object parameter container is rejected as malformed': True, 'an unknown operation is rejected with the unsupported-operation error naming the supported operations': True, 'a failing operation is reported with the operation-failed error': True, 'the daemon keeps running and serves later operations normally': True}}]
PASS protocol_version: repeated in another order gives the same outcome [first run: {'facts': {"the daemon's protocol version is readable through the contract before any work begins": True, 'a client naming an unsupported protocol version receives a clear incompatibility statement': True, 'a request naming no protocol version receives the incompatibility statement too': True, 'a subscription naming an unsupported version is rejected and the daemon keeps running': True, 'the daemon stays usable after an incompatible request': True}}; repeated run: {'facts': {"the daemon's protocol version is readable through the contract before any work begins": True, 'a client naming an unsupported protocol version receives a clear incompatibility statement': True, 'a request naming no protocol version receives the incompatibility statement too': True, 'a subscription naming an unsupported version is rejected and the daemon keeps running': True, 'the daemon stays usable after an incompatible request': True}}]
PASS state reset: every scenario starts from a fresh engine home and the reset stays proportionate [the scenarios ran 4 time(s) in two orders taking 28.7s and their fresh-state reset took 0.54s (limit 21.50s)]
PASS structured progress events were produced for every scenario and none was lost
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 8, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_daemon_remote_access tests.test_command_forwarding tests.test_daemon_command_surface_gate
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_daemon_remote_access.ForwardedOriginTest.test_remote_origin_and_protocol_are_read_from_standard_headers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_remote_access.ForwardedOriginTest.test_remote_origin_and_protocol_are_read_from_standard_headers", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000185, "status": "passed", "test": "tests.test_daemon_remote_access.ForwardedOriginTest.test_remote_origin_and_protocol_are_read_from_standard_headers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_a_remote_token_lists_and_answers_owner_questions", "type": "test_start"}
passed tests.test_daemon_remote_access.ForwardedOriginTest.test_remote_origin_and_protocol_are_read_from_standard_headers (0.000s)
running tests.test_daemon_remote_access.RemoteAccessTest.test_a_remote_token_lists_and_answers_owner_questions
passed tests.test_daemon_remote_access.RemoteAccessTest.test_a_remote_token_lists_and_answers_owner_questions (0.105s)
running tests.test_daemon_remote_access.RemoteAccessTest.test_a_secret_never_appears_in_records_logs_events_or_refusals
FORGEL_TEST_EVENT {"duration": 0.105397, "status": "passed", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_a_remote_token_lists_and_answers_owner_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_a_secret_never_appears_in_records_logs_events_or_refusals", "type": "test_start"}
passed tests.test_daemon_remote_access.RemoteAccessTest.test_a_secret_never_appears_in_records_logs_events_or_refusals (0.117s)
FORGEL_TEST_EVENT {"duration": 0.116754, "status": "passed", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_a_secret_never_appears_in_records_logs_events_or_refusals", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_default_network_access_is_off_and_local_access_needs_no_token", "type": "test_start"}
running tests.test_daemon_remote_access.RemoteAccessTest.test_default_network_access_is_off_and_local_access_needs_no_token
passed tests.test_daemon_remote_access.RemoteAccessTest.test_default_network_access_is_off_and_local_access_needs_no_token (0.382s)
FORGEL_TEST_EVENT {"duration": 0.382423, "status": "passed", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_default_network_access_is_off_and_local_access_needs_no_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_disabling_network_access_returns_to_local_only_on_restart", "type": "test_start"}
running tests.test_daemon_remote_access.RemoteAccessTest.test_disabling_network_access_returns_to_local_only_on_restart
passed tests.test_daemon_remote_access.RemoteAccessTest.test_disabling_network_access_returns_to_local_only_on_restart (0.950s)
running tests.test_daemon_remote_access.RemoteAccessTest.test_enabled_network_requires_a_confirmed_protected_channel
FORGEL_TEST_EVENT {"duration": 0.949678, "status": "passed", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_disabling_network_access_returns_to_local_only_on_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_enabled_network_requires_a_confirmed_protected_channel", "type": "test_start"}
passed tests.test_daemon_remote_access.RemoteAccessTest.test_enabled_network_requires_a_confirmed_protected_channel (0.369s)
FORGEL_TEST_EVENT {"duration": 0.369291, "status": "passed", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_enabled_network_requires_a_confirmed_protected_channel", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_remote_token_opens_the_live_work_event_stream", "type": "test_start"}
running tests.test_daemon_remote_access.RemoteAccessTest.test_remote_token_opens_the_live_work_event_stream
passed tests.test_daemon_remote_access.RemoteAccessTest.test_remote_token_opens_the_live_work_event_stream (0.088s)
running tests.test_daemon_remote_access.RemoteAccessTest.test_revocation_is_immediate_and_tokens_survive_restart
FORGEL_TEST_EVENT {"duration": 0.088039, "status": "passed", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_remote_token_opens_the_live_work_event_stream", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_revocation_is_immediate_and_tokens_survive_restart", "type": "test_start"}
passed tests.test_daemon_remote_access.RemoteAccessTest.test_revocation_is_immediate_and_tokens_survive_restart (0.231s)
running tests.test_daemon_remote_access.RemoteAccessTest.test_the_owner_manages_tokens_from_the_local_command_line
FORGEL_TEST_EVENT {"duration": 0.230781, "status": "passed", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_revocation_is_immediate_and_tokens_survive_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_the_owner_manages_tokens_from_the_local_command_line", "type": "test_start"}
passed tests.test_daemon_remote_access.RemoteAccessTest.test_the_owner_manages_tokens_from_the_local_command_line (5.103s)
FORGEL_TEST_EVENT {"duration": 5.102971, "status": "passed", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_the_owner_manages_tokens_from_the_local_command_line", "type": "test_finish"}
running tests.test_daemon_remote_access.RemoteAccessTest.test_token_administration_is_refused_from_another_machine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_token_administration_is_refused_from_another_machine", "type": "test_start"}
passed tests.test_daemon_remote_access.RemoteAccessTest.test_token_administration_is_refused_from_another_machine (0.086s)
running tests.test_daemon_remote_access.RemoteAccessTest.test_token_authenticated_requests_match_same_machine_behaviour
FORGEL_TEST_EVENT {"duration": 0.085602, "status": "passed", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_token_administration_is_refused_from_another_machine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_token_authenticated_requests_match_same_machine_behaviour", "type": "test_start"}
passed tests.test_daemon_remote_access.RemoteAccessTest.test_token_authenticated_requests_match_same_machine_behaviour (0.734s)
FORGEL_TEST_EVENT {"duration": 0.734276, "status": "passed", "test": "tests.test_daemon_remote_access.RemoteAccessTest.test_token_authenticated_requests_match_same_machine_behaviour", "type": "test_finish"}
running tests.test_daemon_remote_access.TokenStoreTest.test_a_secret_is_shown_once_and_only_metadata_is_stored
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_remote_access.TokenStoreTest.test_a_secret_is_shown_once_and_only_metadata_is_stored", "type": "test_start"}
passed tests.test_daemon_remote_access.TokenStoreTest.test_a_secret_is_shown_once_and_only_metadata_is_stored (0.002s)
running tests.test_daemon_remote_access.TokenStoreTest.test_duplicate_names_are_refused_and_revocation_is_immediate
FORGEL_TEST_EVENT {"duration": 0.002173, "status": "passed", "test": "tests.test_daemon_remote_access.TokenStoreTest.test_a_secret_is_shown_once_and_only_metadata_is_stored", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_remote_access.TokenStoreTest.test_duplicate_names_are_refused_and_revocation_is_immediate", "type": "test_start"}
passed tests.test_daemon_remote_access.TokenStoreTest.test_duplicate_names_are_refused_and_revocation_is_immediate (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005109, "status": "passed", "test": "tests.test_daemon_remote_access.TokenStoreTest.test_duplicate_names_are_refused_and_revocation_is_immediate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon (3.110s)
FORGEL_TEST_EVENT {"duration": 3.109999, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine (3.370s)
FORGEL_TEST_EVENT {"duration": 3.369524, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged (3.101s)
FORGEL_TEST_EVENT {"duration": 3.100763, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input (2.718s)
FORGEL_TEST_EVENT {"duration": 2.717637, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it (3.361s)
FORGEL_TEST_EVENT {"duration": 3.361455, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it (5.125s)
FORGEL_TEST_EVENT {"duration": 5.124901, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (27.854s)
FORGEL_TEST_EVENT {"duration": 27.853766, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen
passed tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen (1.925s)
FORGEL_TEST_EVENT {"duration": 1.925036, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged (0.002s)
running tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing
FORGEL_TEST_EVENT {"duration": 0.001711, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing (0.497s)
FORGEL_TEST_EVENT {"duration": 0.49701, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged (0.447s)
FORGEL_TEST_EVENT {"duration": 0.447051, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon (0.241s)
FORGEL_TEST_EVENT {"duration": 0.241356, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure
passed tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure (2.577s)
FORGEL_TEST_EVENT {"duration": 2.576725, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order (0.043s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message
FORGEL_TEST_EVENT {"duration": 0.043138, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033479, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request (0.024s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state
FORGEL_TEST_EVENT {"duration": 0.024456, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state (3.203s)
FORGEL_TEST_EVENT {"duration": 3.203345, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once (0.113s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop
FORGEL_TEST_EVENT {"duration": 0.113186, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop (1.803s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order
FORGEL_TEST_EVENT {"duration": 1.803442, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order (0.219s)
FORGEL_TEST_EVENT {"duration": 0.218731, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps (0.077s)
FORGEL_TEST_EVENT {"duration": 0.076713, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon
passed tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019929, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs
passed tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011267, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one
passed tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one (0.410s)
FORGEL_TEST_EVENT {"duration": 0.410169, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_finish"}
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_adds_no_separate_declared_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_adds_no_separate_declared_run", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_adds_no_separate_declared_run (0.002s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_is_declared_with_the_release_work_set
FORGEL_TEST_EVENT {"duration": 0.002331, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_adds_no_separate_declared_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_is_declared_with_the_release_work_set", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_is_declared_with_the_release_work_set (0.001s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_is_selectable_and_runnable
FORGEL_TEST_EVENT {"duration": 0.001096, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_is_declared_with_the_release_work_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_is_selectable_and_runnable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_is_selectable_and_runnable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_reads_the_delivered_client_installation", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_is_selectable_and_runnable (0.000s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_reads_the_delivered_client_installation
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_reads_the_delivered_client_installation (0.001s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_installation_failing_on_an_unsupported_operation_fails
FORGEL_TEST_EVENT {"duration": 0.00122, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceDeclarationTest.test_the_scenario_reads_the_delivered_client_installation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_installation_failing_on_an_unsupported_operation_fails", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_installation_failing_on_an_unsupported_operation_fails (0.001s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_installation_leaving_the_old_worker_alive_fails
FORGEL_TEST_EVENT {"duration": 0.000734, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_installation_failing_on_an_unsupported_operation_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_installation_leaving_the_old_worker_alive_fails", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_installation_leaving_the_old_worker_alive_fails (0.001s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_installation_without_the_worker_report_fails
FORGEL_TEST_EVENT {"duration": 0.000668, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_installation_leaving_the_old_worker_alive_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_installation_without_the_worker_report_fails", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_installation_without_the_worker_report_fails (0.001s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_worker_report_with_the_wrong_shape_fails
FORGEL_TEST_EVENT {"duration": 0.000636, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_installation_without_the_worker_report_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_worker_report_with_the_wrong_shape_fails", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_worker_report_with_the_wrong_shape_fails (0.001s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_command_completing_outside_the_daemon_fails
FORGEL_TEST_EVENT {"duration": 0.000656, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_client_worker_report_with_the_wrong_shape_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_command_completing_outside_the_daemon_fails", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_command_completing_outside_the_daemon_fails (0.001s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_daemon_left_after_stopping_fails_the_scenario
FORGEL_TEST_EVENT {"duration": 0.000643, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_command_completing_outside_the_daemon_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_daemon_left_after_stopping_fails_the_scenario", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_daemon_left_after_stopping_fails_the_scenario (0.001s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_daemon_left_after_the_final_stop_fails_the_scenario
FORGEL_TEST_EVENT {"duration": 0.000704, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_daemon_left_after_stopping_fails_the_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_daemon_left_after_the_final_stop_fails_the_scenario", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_daemon_left_after_the_final_stop_fails_the_scenario (0.001s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_diverging_failure_outcome_fails_the_scenario
FORGEL_TEST_EVENT {"duration": 0.000709, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_daemon_left_after_the_final_stop_fails_the_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_diverging_failure_outcome_fails_the_scenario", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_diverging_failure_outcome_fails_the_scenario (0.001s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_failing_command_that_breaks_the_daemon_fails
FORGEL_TEST_EVENT {"duration": 0.000636, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_diverging_failure_outcome_fails_the_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_failing_command_that_breaks_the_daemon_fails", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_failing_command_that_breaks_the_daemon_fails (0.001s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_first_command_that_starts_no_daemon_fails_the_scenario
FORGEL_TEST_EVENT {"duration": 0.000695, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_failing_command_that_breaks_the_daemon_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_first_command_that_starts_no_daemon_fails_the_scenario", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_first_command_that_starts_no_daemon_fails_the_scenario (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000634, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_first_command_that_starts_no_daemon_fails_the_scenario", "type": "test_finish"}
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_later_command_answered_by_another_daemon_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_later_command_answered_by_another_daemon_fails", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_later_command_answered_by_another_daemon_fails (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000652, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_later_command_answered_by_another_daemon_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_missing_terminal_fails_the_scenario", "type": "test_start"}
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_missing_terminal_fails_the_scenario
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_missing_terminal_fails_the_scenario (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000594, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_missing_terminal_fails_the_scenario", "type": "test_finish"}
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_second_daemon_fails_the_scenario
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_second_daemon_fails_the_scenario", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_second_daemon_fails_the_scenario (0.001s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_substitute_engine_fails_the_scenario
FORGEL_TEST_EVENT {"duration": 0.000695, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_second_daemon_fails_the_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_substitute_engine_fails_the_scenario", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_substitute_engine_fails_the_scenario (0.001s)
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_wrong_reported_engine_copy_fails_the_scenario
FORGEL_TEST_EVENT {"duration": 0.000608, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_substitute_engine_fails_the_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_wrong_reported_engine_copy_fails_the_scenario", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_wrong_reported_engine_copy_fails_the_scenario (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00069, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_a_wrong_reported_engine_copy_fails_the_scenario", "type": "test_finish"}
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_ensure_not_starting_a_daemon_fails_the_scenario
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_ensure_not_starting_a_daemon_fails_the_scenario", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_ensure_not_starting_a_daemon_fails_the_scenario (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000619, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_ensure_not_starting_a_daemon_fails_the_scenario", "type": "test_finish"}
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_starting_a_second_daemon_while_one_runs_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_starting_a_second_daemon_while_one_runs_fails", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_starting_a_second_daemon_while_one_runs_fails (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000699, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_starting_a_second_daemon_while_one_runs_fails", "type": "test_finish"}
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_status_starting_a_daemon_fails_the_scenario
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_status_starting_a_daemon_fails_the_scenario", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_status_starting_a_daemon_fails_the_scenario (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000696, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_status_starting_a_daemon_fails_the_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_stop_ending_an_unrelated_process_fails_the_scenario", "type": "test_start"}
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_stop_ending_an_unrelated_process_fails_the_scenario
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_stop_ending_an_unrelated_process_fails_the_scenario (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000684, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_stop_ending_an_unrelated_process_fails_the_scenario", "type": "test_finish"}
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_stopping_not_ending_the_worker_fails_the_scenario
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_stopping_not_ending_the_worker_fails_the_scenario", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_stopping_not_ending_the_worker_fails_the_scenario (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000692, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_stopping_not_ending_the_worker_fails_the_scenario", "type": "test_finish"}
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_the_baseline_observations_hold_every_fact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_the_baseline_observations_hold_every_fact", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_the_baseline_observations_hold_every_fact (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000689, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_the_baseline_observations_hold_every_fact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_the_outcome_reader_requires_one_json_object", "type": "test_start"}
running tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_the_outcome_reader_requires_one_json_object
passed tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_the_outcome_reader_requires_one_json_object (0.000s)
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_daemon_command_surface_gate.DaemonCommandSurfaceFactsTest.test_the_outcome_reader_requires_one_json_object", "type": "test_finish"}
running tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_status_answer_for_no_worker_names_no_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_status_answer_for_no_worker_names_no_engine", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_status_answer_for_no_worker_names_no_engine (0.010s)
running tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_status_answer_names_the_running_worker_and_engine_copy
FORGEL_TEST_EVENT {"duration": 0.010494, "status": "passed", "test": "tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_status_answer_for_no_worker_names_no_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_status_answer_names_the_running_worker_and_engine_copy", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_status_answer_names_the_running_worker_and_engine_copy (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010799, "status": "passed", "test": "tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_status_answer_names_the_running_worker_and_engine_copy", "type": "test_finish"}
running tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_worker_engine_falls_back_to_this_engine_copy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_worker_engine_falls_back_to_this_engine_copy", "type": "test_start"}
passed tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_worker_engine_falls_back_to_this_engine_copy (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000403, "status": "passed", "test": "tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_worker_engine_falls_back_to_this_engine_copy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_worker_engine_is_the_launcher_copy", "type": "test_start"}
running tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_worker_engine_is_the_launcher_copy
passed tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_worker_engine_is_the_launcher_copy (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001515, "status": "passed", "test": "tests.test_daemon_command_surface_gate.WorkerEngineAnswerTest.test_the_worker_engine_is_the_launcher_copy", "type": "test_finish"}

----------------------------------------------------------------------
Ran 67 tests in 68.505s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 67, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
