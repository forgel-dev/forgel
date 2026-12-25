# Task QA: Serve daemon client operations over HTTP on the loopback interface with automatic local access

- Task: `20261225050538_serve-daemon-client-operations-over-http`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-25T10:07:17+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=daemon_lifecycle,endpoint_rule,contract_errors,live_delivery,questions_and_answers,interrupt_in_flight,protocol_version python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... passed in 2.780s
FORGEL_TEST_EVENT {"duration": 2.780118, "status": "passed", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::endpoint_rule", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::endpoint_rule ... started
FORGEL_TEST_EVENT {"duration": 9.754396, "status": "passed", "test": "run_daemon_api_e2e.py::endpoint_rule", "type": "test_finish"}
SCENARIO run_daemon_api_e2e.py::endpoint_rule ... passed in 9.754s
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::contract_errors ... started
SCENARIO run_daemon_api_e2e.py::contract_errors ... passed in 1.840s
SCENARIO run_daemon_api_e2e.py::live_delivery ... started
FORGEL_TEST_EVENT {"duration": 1.840037, "status": "passed", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::live_delivery ... passed in 1.894s
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... started
FORGEL_TEST_EVENT {"duration": 1.893622, "status": "passed", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 2.31775, "status": "passed", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... passed in 2.318s
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... started
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... passed in 2.649s
FORGEL_TEST_EVENT {"duration": 2.649317, "status": "passed", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_finish"}
SCENARIO run_daemon_api_e2e.py::protocol_version ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::protocol_version", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::protocol_version ... passed in 1.439s
SCENARIO run_daemon_api_e2e.py::protocol_version ... started
FORGEL_TEST_EVENT {"duration": 1.438842, "status": "passed", "test": "run_daemon_api_e2e.py::protocol_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::protocol_version", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::protocol_version ... passed in 1.430s
FORGEL_TEST_EVENT {"duration": 1.430066, "status": "passed", "test": "run_daemon_api_e2e.py::protocol_version", "type": "test_finish"}
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... passed in 2.673s
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... started
FORGEL_TEST_EVENT {"duration": 2.673086, "status": "passed", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... passed in 2.442s
FORGEL_TEST_EVENT {"duration": 2.441528, "status": "passed", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_finish"}
SCENARIO run_daemon_api_e2e.py::live_delivery ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::live_delivery ... passed in 1.785s
FORGEL_TEST_EVENT {"duration": 1.785396, "status": "passed", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::contract_errors ... started
SCENARIO run_daemon_api_e2e.py::contract_errors ... passed in 1.483s
SCENARIO run_daemon_api_e2e.py::endpoint_rule ... started
FORGEL_TEST_EVENT {"duration": 1.482977, "status": "passed", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::endpoint_rule", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::endpoint_rule ... passed in 9.671s
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... started
FORGEL_TEST_EVENT {"duration": 9.671193, "status": "passed", "test": "run_daemon_api_e2e.py::endpoint_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... passed in 3.352s
FORGEL_TEST_EVENT {"duration": 3.352204, "status": "passed", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_finish"}
=== DAEMON API E2E ===
PASS the daemon life cycle stays direct while every project and state operation returns its documented result
PASS the local HTTP access rule holds for automatic private local access, forwarded client auto-start, an untrusted interface and a private silent listener
PASS every contract-invalid request yields its documented structured error and the daemon keeps serving
PASS the live event stream and the streamed reply reach the contract client while the work is still in progress
PASS agent questions, their answers and the agent's continuation work through the contract against the real daemon
PASS an in-flight request is interrupted through the contract and the daemon keeps serving afterwards
PASS the protocol version is readable through the contract and an incompatible client receives a clear statement while the daemon stays usable
PASS the protocol version is readable through the contract and an incompatible client receives a clear statement while the daemon stays usable
PASS an in-flight request is interrupted through the contract and the daemon keeps serving afterwards
PASS agent questions, their answers and the agent's continuation work through the contract against the real daemon
PASS the live event stream and the streamed reply reach the contract client while the work is still in progress
PASS every contract-invalid request yields its documented structured error and the daemon keeps serving
PASS the local HTTP access rule holds for automatic private local access, forwarded client auto-start, an untrusted interface and a private silent listener
PASS the daemon life cycle stays direct while every project and state operation returns its documented result
PASS daemon_lifecycle: repeated in another order gives the same outcome [first run: {'facts': {'the status operation reports no daemon before the start': True, 'the daemon starts through its own direct life-cycle operation': True, 'the status operation reports the running daemon and its process': True, 'a second ensure starts no second daemon': True, 'projects lists the project with its identity and selection': True, 'use selects the project for the session': True, 'session reads the selected project and its pending questions': True, 'projects reports the selected project': True, 'project-for resolves the project that owns a folder': True, 'active reads the project holding active work': True, 'pause reports the paused state': True, 'task queues a task and reports it': True, 'tasks lists the queued task with its documented fields': True, 'status reads the project and its task and release state': True, 'history reads the session conversation': True, 'resume reports the daemon running again': True, 'session releases the selected project': True, 'the daemon stops through its own direct life-cycle operation': True, 'the status operation reports the stopped daemon': True, 'no endpoint accepts a client connection after the stop': True}}; repeated run: {'facts': {'the status operation reports no daemon before the start': True, 'the daemon starts through its own direct life-cycle operation': True, 'the status operation reports the running daemon and its process': True, 'a second ensure starts no second daemon': True, 'projects lists the project with its identity and selection': True, 'use selects the project for the session': True, 'session reads the selected project and its pending questions': True, 'projects reports the selected project': True, 'project-for resolves the project that owns a folder': True, 'active reads the project holding active work': True, 'pause reports the paused state': True, 'task queues a task and reports it': True, 'tasks lists the queued task with its documented fields': True, 'status reads the project and its task and release state': True, 'history reads the session conversation': True, 'resume reports the daemon running again': True, 'session releases the selected project': True, 'the daemon stops through its own direct life-cycle operation': True, 'the status operation reports the stopped daemon': True, 'no endpoint accepts a client connection after the stop': True}}]
PASS endpoint_rule: repeated in another order gives the same outcome [first run: {'facts': {'the local HTTP endpoint serves the current user automatically and keeps its interface and credential private to that user': True, 'a forwarded client operation with no daemon running starts a daemon and completes within a bounded time through exactly one daemon': True, 'a local interface the client may not trust is refused clearly within a bounded time, receives nothing and starts no daemon': True, 'a private listener that does not answer as the daemon fails clearly within a bounded time instead of hanging': True}}; repeated run: {'facts': {'the local HTTP endpoint serves the current user automatically and keeps its interface and credential private to that user': True, 'a forwarded client operation with no daemon running starts a daemon and completes within a bounded time through exactly one daemon': True, 'a local interface the client may not trust is refused clearly within a bounded time, receives nothing and starts no daemon': True, 'a private listener that does not answer as the daemon fails clearly within a bounded time instead of hanging': True}}]
PASS contract_errors: repeated in another order gives the same outcome [first run: {'facts': {'an unknown parameter is rejected with the invalid-parameter error': True, 'a wrongly typed parameter is rejected with the invalid-parameter error': True, 'an unknown context field is rejected with the invalid-parameter error': True, 'a malformed request is rejected with the malformed-request error': True, 'a non-object parameter container is rejected as malformed': True, 'an unknown operation is rejected with the unsupported-operation error naming the supported operations': True, 'a failing operation is reported with the operation-failed error': True, 'the daemon keeps running and serves later operations normally': True}}; repeated run: {'facts': {'an unknown parameter is rejected with the invalid-parameter error': True, 'a wrongly typed parameter is rejected with the invalid-parameter error': True, 'an unknown context field is rejected with the invalid-parameter error': True, 'a malformed request is rejected with the malformed-request error': True, 'a non-object parameter container is rejected as malformed': True, 'an unknown operation is rejected with the unsupported-operation error naming the supported operations': True, 'a failing operation is reported with the operation-failed error': True, 'the daemon keeps running and serves later operations normally': True}}]
PASS live_delivery: repeated in another order gives the same outcome [first run: {'facts': {'the subscribed client is acknowledged and receives the snapshot first': True, 'the message produces the documented successful result with the reply': True, "the reply's own text arrives as documented live progress events before the operation completes": True, 'the live work-event stream reports the owner-message activity while the request is in flight': True, 'events arrive in the order the daemon produced them': True, 'events arrive by subscription without the client asking repeatedly': True, 'the conversation records the message and the answer': True}}; repeated run: {'facts': {'the subscribed client is acknowledged and receives the snapshot first': True, 'the message produces the documented successful result with the reply': True, "the reply's own text arrives as documented live progress events before the operation completes": True, 'the live work-event stream reports the owner-message activity while the request is in flight': True, 'events arrive in the order the daemon produced them': True, 'events arrive by subscription without the client asking repeatedly': True, 'the conversation records the message and the answer': True}}]
PASS questions_and_answers: repeated in another order gives the same outcome [first run: {'facts': {'an agent question asked during planning is recorded and reported to the caller': True, 'several pending questions are listed as one ordered list with their options and project': True, "a project-scoped listing returns only that project's question": True, 'a single-select question is answered with one offered option and the recorded decision matches': True, 'a multi-select question is answered with several choices and free text and the recorded decision matches': True, 'settled questions leave the pending list and a repeated answer is refused': True, 'the conversation history records the questions and the answers the client supplied': True, "the daemon continues after the client's answer with the recorded answer reaching the agent": True, 'the continued plan records its tasks and release state': True}}; repeated run: {'facts': {'an agent question asked during planning is recorded and reported to the caller': True, 'several pending questions are listed as one ordered list with their options and project': True, "a project-scoped listing returns only that project's question": True, 'a single-select question is answered with one offered option and the recorded decision matches': True, 'a multi-select question is answered with several choices and free text and the recorded decision matches': True, 'settled questions leave the pending list and a repeated answer is refused': True, 'the conversation history records the questions and the answers the client supplied': True, "the daemon continues after the client's answer with the recorded answer reaching the agent": True, 'the continued plan records its tasks and release state': True}}]
PASS interrupt_in_flight: repeated in another order gives the same outcome [first run: {'facts': {'the in-flight message streams part of its answer before the interrupt': True, 'an in-flight request is interrupted while it runs and reported as interrupted': True, 'the interrupted request delivers no further text and carries the part already delivered': True, 'the conversation records the interrupted answer and keeps it as the context of the next message': True, 'the daemon serves later operations normally after the interruption': True, 'interrupting an unknown request reports that nothing was interrupted': True}}; repeated run: {'facts': {'the in-flight message streams part of its answer before the interrupt': True, 'an in-flight request is interrupted while it runs and reported as interrupted': True, 'the interrupted request delivers no further text and carries the part already delivered': True, 'the conversation records the interrupted answer and keeps it as the context of the next message': True, 'the daemon serves later operations normally after the interruption': True, 'interrupting an unknown request reports that nothing was interrupted': True}}]
PASS protocol_version: repeated in another order gives the same outcome [first run: {'facts': {"the daemon's protocol version is readable through the contract before any work begins": True, 'a client naming an unsupported protocol version receives a clear incompatibility statement': True, 'a request naming no protocol version receives the incompatibility statement too': True, 'a subscription naming an unsupported version is rejected and the daemon keeps running': True, 'the daemon stays usable after an incompatible request': True}}; repeated run: {'facts': {"the daemon's protocol version is readable through the contract before any work begins": True, 'a client naming an unsupported protocol version receives a clear incompatibility statement': True, 'a request naming no protocol version receives the incompatibility statement too': True, 'a subscription naming an unsupported version is rejected and the daemon keeps running': True, 'the daemon stays usable after an incompatible request': True}}]
PASS state reset: every scenario starts from a fresh engine home and the reset stays proportionate [the scenarios ran 7 time(s) in two orders taking 45.5s and their fresh-state reset took 0.75s (limit 34.13s)]
PASS structured progress events were produced for every scenario and none was lost
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 14, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_daemon_api tests.test_command_forwarding tests.test_daemon_event_stream tests.test_daemon_questions_interrupt tests.test_owner_message_interruption tests.test_daemon_request_failures tests.test_daemon_lifecycle tests.test_daemon_api_e2e
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.428s)
FORGEL_TEST_EVENT {"duration": 0.428057, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.420s)
FORGEL_TEST_EVENT {"duration": 0.419701, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.380s)
FORGEL_TEST_EVENT {"duration": 0.380298, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.121s)
FORGEL_TEST_EVENT {"duration": 0.121222, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055152, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.096s)
FORGEL_TEST_EVENT {"duration": 0.095679, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result
passed tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result (0.114s)
FORGEL_TEST_EVENT {"duration": 0.113828, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.433s)
FORGEL_TEST_EVENT {"duration": 0.432947, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.113s)
FORGEL_TEST_EVENT {"duration": 0.112828, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.101s)
FORGEL_TEST_EVENT {"duration": 0.100677, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.225s)
FORGEL_TEST_EVENT {"duration": 0.225444, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used
passed tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used (0.241s)
FORGEL_TEST_EVENT {"duration": 0.241089, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.120s)
FORGEL_TEST_EVENT {"duration": 0.119828, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving
passed tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving (0.111s)
FORGEL_TEST_EVENT {"duration": 0.111261, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.118s)
FORGEL_TEST_EVENT {"duration": 0.117902, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099146, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.009s)
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
FORGEL_TEST_EVENT {"duration": 0.009271, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (6.039s)
FORGEL_TEST_EVENT {"duration": 6.038916, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019909, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object (0.361s)
FORGEL_TEST_EVENT {"duration": 0.361, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer (0.297s)
FORGEL_TEST_EVENT {"duration": 0.296945, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text (0.356s)
FORGEL_TEST_EVENT {"duration": 0.356476, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout (0.180s)
FORGEL_TEST_EVENT {"duration": 0.180163, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint (4.769s)
FORGEL_TEST_EVENT {"duration": 4.769361, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204137, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener
passed tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener (0.210s)
FORGEL_TEST_EVENT {"duration": 0.210413, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start (0.205s)
FORGEL_TEST_EVENT {"duration": 0.205479, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short
passed tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short (1.026s)
FORGEL_TEST_EVENT {"duration": 1.026489, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003532, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon
passed tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon (25.627s)
FORGEL_TEST_EVENT {"duration": 25.626522, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time
passed tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time (0.513s)
FORGEL_TEST_EVENT {"duration": 0.512882, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing (0.205s)
FORGEL_TEST_EVENT {"duration": 0.205345, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused (0.205s)
FORGEL_TEST_EVENT {"duration": 0.205055, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private
passed tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private (0.122s)
FORGEL_TEST_EVENT {"duration": 0.122249, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait (0.504s)
FORGEL_TEST_EVENT {"duration": 0.504377, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one (0.217s)
FORGEL_TEST_EVENT {"duration": 0.21697, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused (0.014s)
running tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.013799, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing (0.117s)
FORGEL_TEST_EVENT {"duration": 0.11728, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011659, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library (0.361s)
FORGEL_TEST_EVENT {"duration": 0.360569, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon (3.750s)
FORGEL_TEST_EVENT {"duration": 3.750013, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine (3.897s)
FORGEL_TEST_EVENT {"duration": 3.897368, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged (3.644s)
FORGEL_TEST_EVENT {"duration": 3.643542, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input (3.436s)
FORGEL_TEST_EVENT {"duration": 3.435707, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it (5.418s)
FORGEL_TEST_EVENT {"duration": 5.417653, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it (5.753s)
FORGEL_TEST_EVENT {"duration": 5.753443, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (30.857s)
FORGEL_TEST_EVENT {"duration": 30.857243, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen
passed tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen (2.137s)
FORGEL_TEST_EVENT {"duration": 2.136764, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000946, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing
passed tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing (0.549s)
FORGEL_TEST_EVENT {"duration": 0.54949, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged (0.495s)
FORGEL_TEST_EVENT {"duration": 0.494916, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon (0.264s)
FORGEL_TEST_EVENT {"duration": 0.26365, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure
passed tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure (2.651s)
FORGEL_TEST_EVENT {"duration": 2.651177, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order (0.045s)
FORGEL_TEST_EVENT {"duration": 0.044906, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message
passed tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message (0.029s)
FORGEL_TEST_EVENT {"duration": 0.028857, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019697, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state (3.503s)
FORGEL_TEST_EVENT {"duration": 3.502639, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once (0.111s)
FORGEL_TEST_EVENT {"duration": 0.110597, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop
passed tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop (1.888s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order
FORGEL_TEST_EVENT {"duration": 1.887874, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order (0.220s)
FORGEL_TEST_EVENT {"duration": 0.220385, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps (0.081s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon
FORGEL_TEST_EVENT {"duration": 0.081108, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023552, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011891, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one
passed tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one (0.399s)
FORGEL_TEST_EVENT {"duration": 0.398811, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_finish"}
running tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_start"}
passed tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000994, "status": "passed", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_finish"}
running tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_start"}
passed tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers (0.040s)
FORGEL_TEST_EVENT {"duration": 0.039776, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_finish"}
running tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_start"}
passed tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014296, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_finish"}
running tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_start"}
passed tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion (0.458s)
FORGEL_TEST_EVENT {"duration": 0.457874, "status": "passed", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_finish"}
running tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_start"}
passed tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every (0.883s)
FORGEL_TEST_EVENT {"duration": 0.883025, "status": "passed", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_start"}
running tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events
passed tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events (0.327s)
FORGEL_TEST_EVENT {"duration": 0.326565, "status": "passed", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_finish"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_start"}
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events (0.303s)
FORGEL_TEST_EVENT {"duration": 0.30342, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_start"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client (0.627s)
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running
FORGEL_TEST_EVENT {"duration": 0.627305, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_start"}
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running (0.504s)
FORGEL_TEST_EVENT {"duration": 0.503832, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_start"}
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly (0.164s)
FORGEL_TEST_EVENT {"duration": 0.164087, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_finish"}
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_start"}
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream (0.461s)
FORGEL_TEST_EVENT {"duration": 0.460823, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted (0.346s)
FORGEL_TEST_EVENT {"duration": 0.346366, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it (0.795s)
FORGEL_TEST_EVENT {"duration": 0.794748, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted (0.332s)
FORGEL_TEST_EVENT {"duration": 0.331702, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused (0.336s)
FORGEL_TEST_EVENT {"duration": 0.336281, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session (0.377s)
FORGEL_TEST_EVENT {"duration": 0.376924, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing (0.985s)
FORGEL_TEST_EVENT {"duration": 0.985349, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes (0.640s)
FORGEL_TEST_EVENT {"duration": 0.639627, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016985, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing (0.086s)
FORGEL_TEST_EVENT {"duration": 0.08585, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered (0.099s)
FORGEL_TEST_EVENT {"duration": 0.098613, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles (0.094s)
FORGEL_TEST_EVENT {"duration": 0.094009, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once (0.119s)
FORGEL_TEST_EVENT {"duration": 0.119308, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue (0.108s)
FORGEL_TEST_EVENT {"duration": 0.108194, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open (0.206s)
FORGEL_TEST_EVENT {"duration": 0.206401, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics (0.133s)
FORGEL_TEST_EVENT {"duration": 0.133475, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once (0.096s)
FORGEL_TEST_EVENT {"duration": 0.096122, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope (0.128s)
FORGEL_TEST_EVENT {"duration": 0.127814, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions (0.083s)
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content
FORGEL_TEST_EVENT {"duration": 0.082777, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content (0.094s)
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none
FORGEL_TEST_EVENT {"duration": 0.093863, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none (0.046s)
FORGEL_TEST_EVENT {"duration": 0.045984, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope (0.079s)
FORGEL_TEST_EVENT {"duration": 0.078739, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors (0.117s)
FORGEL_TEST_EVENT {"duration": 0.117245, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues (1.265s)
FORGEL_TEST_EVENT {"duration": 1.264941, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once (0.425s)
FORGEL_TEST_EVENT {"duration": 0.425265, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap (0.829s)
FORGEL_TEST_EVENT {"duration": 0.829336, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action (0.750s)
FORGEL_TEST_EVENT {"duration": 0.750148, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing (0.665s)
FORGEL_TEST_EVENT {"duration": 0.664806, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues (0.666s)
FORGEL_TEST_EVENT {"duration": 0.666194, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state (0.880s)
FORGEL_TEST_EVENT {"duration": 0.879624, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary (1.055s)
FORGEL_TEST_EVENT {"duration": 1.054852, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements (1.051s)
FORGEL_TEST_EVENT {"duration": 1.051467, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled (0.758s)
FORGEL_TEST_EVENT {"duration": 0.758254, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported (0.732s)
FORGEL_TEST_EVENT {"duration": 0.731676, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported (0.777s)
FORGEL_TEST_EVENT {"duration": 0.776766, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues (0.843s)
FORGEL_TEST_EVENT {"duration": 0.842729, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished (0.750s)
FORGEL_TEST_EVENT {"duration": 0.750025, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task (0.959s)
FORGEL_TEST_EVENT {"duration": 0.958777, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order (0.862s)
FORGEL_TEST_EVENT {"duration": 0.862058, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes (0.960s)
FORGEL_TEST_EVENT {"duration": 0.959882, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state (0.939s)
FORGEL_TEST_EVENT {"duration": 0.938828, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles (0.887s)
FORGEL_TEST_EVENT {"duration": 0.887199, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_finish"}
running tests.test_daemon_request_failures.DaemonIterationFailureTest.test_a_failed_iteration_is_reported_and_the_loop_keeps_serving
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.DaemonIterationFailureTest.test_a_failed_iteration_is_reported_and_the_loop_keeps_serving", "type": "test_start"}
passed tests.test_daemon_request_failures.DaemonIterationFailureTest.test_a_failed_iteration_is_reported_and_the_loop_keeps_serving (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019764, "status": "passed", "test": "tests.test_daemon_request_failures.DaemonIterationFailureTest.test_a_failed_iteration_is_reported_and_the_loop_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_a_ledger_failure_while_tracking_still_serves_the_request", "type": "test_start"}
running tests.test_daemon_request_failures.RequestFailureTest.test_a_ledger_failure_while_tracking_still_serves_the_request
passed tests.test_daemon_request_failures.RequestFailureTest.test_a_ledger_failure_while_tracking_still_serves_the_request (0.034s)
running tests.test_daemon_request_failures.RequestFailureTest.test_a_request_served_at_a_step_boundary_is_answered_on_failure
FORGEL_TEST_EVENT {"duration": 0.034108, "status": "passed", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_a_ledger_failure_while_tracking_still_serves_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_a_request_served_at_a_step_boundary_is_answered_on_failure", "type": "test_start"}
passed tests.test_daemon_request_failures.RequestFailureTest.test_a_request_served_at_a_step_boundary_is_answered_on_failure (0.009s)
running tests.test_daemon_request_failures.RequestFailureTest.test_an_internal_failure_is_reported_and_the_loop_keeps_serving
FORGEL_TEST_EVENT {"duration": 0.009279, "status": "passed", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_a_request_served_at_a_step_boundary_is_answered_on_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_an_internal_failure_is_reported_and_the_loop_keeps_serving", "type": "test_start"}
passed tests.test_daemon_request_failures.RequestFailureTest.test_an_internal_failure_is_reported_and_the_loop_keeps_serving (0.040s)
FORGEL_TEST_EVENT {"duration": 0.03954, "status": "passed", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_an_internal_failure_is_reported_and_the_loop_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_an_os_error_while_serving_is_reported_not_dropped", "type": "test_start"}
running tests.test_daemon_request_failures.RequestFailureTest.test_an_os_error_while_serving_is_reported_not_dropped
passed tests.test_daemon_request_failures.RequestFailureTest.test_an_os_error_while_serving_is_reported_not_dropped (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034487, "status": "passed", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_an_os_error_while_serving_is_reported_not_dropped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_a_stop_that_cannot_end_the_worker_fails_with_its_reason", "type": "test_start"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_a_stop_that_cannot_end_the_worker_fails_with_its_reason
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_a_stop_that_cannot_end_the_worker_fails_with_its_reason (1.267s)
FORGEL_TEST_EVENT {"duration": 1.266979, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_a_stop_that_cannot_end_the_worker_fails_with_its_reason", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_all_three_lifecycle_operations_are_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_all_three_lifecycle_operations_are_recognised", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_all_three_lifecycle_operations_are_recognised (1.748s)
FORGEL_TEST_EVENT {"duration": 1.747745, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_all_three_lifecycle_operations_are_recognised", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_failures_carry_their_reason_and_a_non_success_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_failures_carry_their_reason_and_a_non_success_outcome", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_failures_carry_their_reason_and_a_non_success_outcome (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031502, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_failures_carry_their_reason_and_a_non_success_outcome", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_start_after_stop_starts_a_fresh_worker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_start_after_stop_starts_a_fresh_worker", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_start_after_stop_starts_a_fresh_worker (1.385s)
FORGEL_TEST_EVENT {"duration": 1.384633, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_start_after_stop_starts_a_fresh_worker", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_and_stop_answer_in_a_completely_empty_home
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_and_stop_answer_in_a_completely_empty_home", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_and_stop_answer_in_a_completely_empty_home (0.495s)
FORGEL_TEST_EVENT {"duration": 0.494706, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_and_stop_answer_in_a_completely_empty_home", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_does_not_start_a_worker_when_none_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_does_not_start_a_worker_when_none_runs", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_does_not_start_a_worker_when_none_runs (0.687s)
FORGEL_TEST_EVENT {"duration": 0.686823, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_does_not_start_a_worker_when_none_runs", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_reports_running_with_unknown_version_for_an_older_worker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_reports_running_with_unknown_version_for_an_older_worker", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_reports_running_with_unknown_version_for_an_older_worker (0.535s)
FORGEL_TEST_EVENT {"duration": 0.535003, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_reports_running_with_unknown_version_for_an_older_worker", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_no_worker_is_a_successful_not_running_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_no_worker_is_a_successful_not_running_answer", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_no_worker_is_a_successful_not_running_answer (0.498s)
FORGEL_TEST_EVENT {"duration": 0.497798, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_no_worker_is_a_successful_not_running_answer", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_running_worker_names_version_and_leaves_it_running
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_running_worker_names_version_and_leaves_it_running", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_running_worker_names_version_and_leaves_it_running (0.807s)
FORGEL_TEST_EVENT {"duration": 0.807147, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_running_worker_names_version_and_leaves_it_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_an_unrelated_process", "type": "test_start"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_an_unrelated_process
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_an_unrelated_process (0.268s)
FORGEL_TEST_EVENT {"duration": 0.267848, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_an_unrelated_process", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_another_engine_worker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_another_engine_worker", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_another_engine_worker (1.065s)
FORGEL_TEST_EVENT {"duration": 1.065344, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_another_engine_worker", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_the_process_that_issued_the_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_the_process_that_issued_the_request", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_the_process_that_issued_the_request (0.022s)
FORGEL_TEST_EVENT {"duration": 0.02153, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_the_process_that_issued_the_request", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_removes_only_the_endpoint_of_the_worker_it_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_removes_only_the_endpoint_of_the_worker_it_ends", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_removes_only_the_endpoint_of_the_worker_it_ends (0.822s)
FORGEL_TEST_EVENT {"duration": 0.822347, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_removes_only_the_endpoint_of_the_worker_it_ends", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_skips_cleanup_that_would_hold_the_worker_past_its_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_skips_cleanup_that_would_hold_the_worker_past_its_limit", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_skips_cleanup_that_would_hold_the_worker_past_its_limit (0.548s)
FORGEL_TEST_EVENT {"duration": 0.548395, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_skips_cleanup_that_would_hold_the_worker_past_its_limit", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_no_worker_succeeds_repeats_and_starts_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_no_worker_succeeds_repeats_and_starts_nothing", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_no_worker_succeeds_repeats_and_starts_nothing (0.943s)
FORGEL_TEST_EVENT {"duration": 0.943391, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_no_worker_succeeds_repeats_and_starts_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_running_worker_ends_it_and_status_reports_none", "type": "test_start"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_running_worker_ends_it_and_status_reports_none
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_running_worker_ends_it_and_status_reports_none (1.033s)
FORGEL_TEST_EVENT {"duration": 1.032687, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_running_worker_ends_it_and_status_reports_none", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
FORGEL_TEST_EVENT {"duration": 0.000995, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.044s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
FORGEL_TEST_EVENT {"duration": 0.043938, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.002s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
FORGEL_TEST_EVENT {"duration": 0.001627, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
FORGEL_TEST_EVENT {"duration": 0.00146, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003057, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001276, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002079, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001017, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001922, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001019, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001152, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002248, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.001006, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.002s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
FORGEL_TEST_EVENT {"duration": 0.002058, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.001s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
FORGEL_TEST_EVENT {"duration": 0.001048, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.002s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.001916, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001132, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.001s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.001294, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.002s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
FORGEL_TEST_EVENT {"duration": 0.001956, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000986, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00241, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000997, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001969, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00102, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}

----------------------------------------------------------------------
Ran 163 tests in 151.479s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 163, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
