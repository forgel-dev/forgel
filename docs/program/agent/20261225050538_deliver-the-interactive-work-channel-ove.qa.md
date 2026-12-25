# Task QA: Deliver the interactive work channel over HTTP in real time

- Task: `20261225050538_deliver-the-interactive-work-channel-ove`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-25T10:43:34+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=live_delivery,questions_and_answers,interrupt_in_flight python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_daemon_api_e2e.py::live_delivery ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::live_delivery ... passed in 1.635s
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... started
FORGEL_TEST_EVENT {"duration": 1.634588, "status": "passed", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... passed in 2.102s
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... started
FORGEL_TEST_EVENT {"duration": 2.102017, "status": "passed", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... passed in 2.336s
FORGEL_TEST_EVENT {"duration": 2.335845, "status": "passed", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... started
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... passed in 2.382s
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... started
FORGEL_TEST_EVENT {"duration": 2.382365, "status": "passed", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... passed in 2.043s
SCENARIO run_daemon_api_e2e.py::live_delivery ... started
FORGEL_TEST_EVENT {"duration": 2.042504, "status": "passed", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::live_delivery ... passed in 1.612s
FORGEL_TEST_EVENT {"duration": 1.611685, "status": "passed", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_finish"}
=== DAEMON API E2E ===
PASS the live event stream and the streamed reply reach the contract client while the work is still in progress
PASS agent questions, their answers and the agent's continuation work through the contract against the real daemon
PASS an in-flight request is interrupted through the contract and the daemon keeps serving afterwards
PASS an in-flight request is interrupted through the contract and the daemon keeps serving afterwards
PASS agent questions, their answers and the agent's continuation work through the contract against the real daemon
PASS the live event stream and the streamed reply reach the contract client while the work is still in progress
PASS live_delivery: repeated in another order gives the same outcome [first run: {'facts': {'the subscribed client is acknowledged and receives the snapshot first': True, 'the message produces the documented successful result with the reply': True, "the reply's own text arrives as documented live progress events before the operation completes": True, 'the live work-event stream reports the owner-message activity while the request is in flight': True, 'events arrive in the order the daemon produced them': True, 'events arrive by subscription without the client asking repeatedly': True, 'the conversation records the message and the answer': True}}; repeated run: {'facts': {'the subscribed client is acknowledged and receives the snapshot first': True, 'the message produces the documented successful result with the reply': True, "the reply's own text arrives as documented live progress events before the operation completes": True, 'the live work-event stream reports the owner-message activity while the request is in flight': True, 'events arrive in the order the daemon produced them': True, 'events arrive by subscription without the client asking repeatedly': True, 'the conversation records the message and the answer': True}}]
PASS questions_and_answers: repeated in another order gives the same outcome [first run: {'facts': {'an agent question asked during planning is recorded and reported to the caller': True, 'several pending questions are listed as one ordered list with their options and project': True, "a project-scoped listing returns only that project's question": True, 'a single-select question is answered with one offered option and the recorded decision matches': True, 'a multi-select question is answered with several choices and free text and the recorded decision matches': True, 'settled questions leave the pending list and a repeated answer is refused': True, 'the conversation history records the questions and the answers the client supplied': True, "the daemon continues after the client's answer with the recorded answer reaching the agent": True, 'the continued plan records its tasks and release state': True}}; repeated run: {'facts': {'an agent question asked during planning is recorded and reported to the caller': True, 'several pending questions are listed as one ordered list with their options and project': True, "a project-scoped listing returns only that project's question": True, 'a single-select question is answered with one offered option and the recorded decision matches': True, 'a multi-select question is answered with several choices and free text and the recorded decision matches': True, 'settled questions leave the pending list and a repeated answer is refused': True, 'the conversation history records the questions and the answers the client supplied': True, "the daemon continues after the client's answer with the recorded answer reaching the agent": True, 'the continued plan records its tasks and release state': True}}]
PASS interrupt_in_flight: repeated in another order gives the same outcome [first run: {'facts': {'the in-flight message streams part of its answer before the interrupt': True, 'an in-flight request is interrupted while it runs and reported as interrupted': True, 'the interrupted request delivers no further text and carries the part already delivered': True, 'the conversation records the interrupted answer and keeps it as the context of the next message': True, 'the daemon serves later operations normally after the interruption': True, 'interrupting an unknown request reports that nothing was interrupted': True}}; repeated run: {'facts': {'the in-flight message streams part of its answer before the interrupt': True, 'an in-flight request is interrupted while it runs and reported as interrupted': True, 'the interrupted request delivers no further text and carries the part already delivered': True, 'the conversation records the interrupted answer and keeps it as the context of the next message': True, 'the daemon serves later operations normally after the interruption': True, 'interrupting an unknown request reports that nothing was interrupted': True}}]
PASS state reset: every scenario starts from a fresh engine home and the reset stays proportionate [the scenarios ran 3 time(s) in two orders taking 12.1s and their fresh-state reset took 0.03s (limit 9.08s)]
PASS structured progress events were produced for every scenario and none was lost
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 6, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_interactive_channel tests.test_daemon_api tests.test_daemon_questions_interrupt
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_interactive_channel.InteractiveChannelTest.test_a_subscription_and_a_streaming_operation_arrive_together
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_interactive_channel.InteractiveChannelTest.test_a_subscription_and_a_streaming_operation_arrive_together", "type": "test_start"}
passed tests.test_interactive_channel.InteractiveChannelTest.test_a_subscription_and_a_streaming_operation_arrive_together (0.449s)
FORGEL_TEST_EVENT {"duration": 0.448839, "status": "passed", "test": "tests.test_interactive_channel.InteractiveChannelTest.test_a_subscription_and_a_streaming_operation_arrive_together", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_interactive_channel.InteractiveChannelTest.test_an_unsupported_version_on_an_operation_leaves_running_work_alone", "type": "test_start"}
running tests.test_interactive_channel.InteractiveChannelTest.test_an_unsupported_version_on_an_operation_leaves_running_work_alone
passed tests.test_interactive_channel.InteractiveChannelTest.test_an_unsupported_version_on_an_operation_leaves_running_work_alone (0.138s)
FORGEL_TEST_EVENT {"duration": 0.137551, "status": "passed", "test": "tests.test_interactive_channel.InteractiveChannelTest.test_an_unsupported_version_on_an_operation_leaves_running_work_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_interactive_channel.InteractiveChannelTest.test_another_operation_completes_while_one_operation_streams", "type": "test_start"}
running tests.test_interactive_channel.InteractiveChannelTest.test_another_operation_completes_while_one_operation_streams
passed tests.test_interactive_channel.InteractiveChannelTest.test_another_operation_completes_while_one_operation_streams (0.338s)
FORGEL_TEST_EVENT {"duration": 0.337984, "status": "passed", "test": "tests.test_interactive_channel.InteractiveChannelTest.test_another_operation_completes_while_one_operation_streams", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_interactive_channel.InteractiveChannelTest.test_output_arrives_before_the_outcome_and_nothing_follows_it", "type": "test_start"}
running tests.test_interactive_channel.InteractiveChannelTest.test_output_arrives_before_the_outcome_and_nothing_follows_it
passed tests.test_interactive_channel.InteractiveChannelTest.test_output_arrives_before_the_outcome_and_nothing_follows_it (0.114s)
FORGEL_TEST_EVENT {"duration": 0.114489, "status": "passed", "test": "tests.test_interactive_channel.InteractiveChannelTest.test_output_arrives_before_the_outcome_and_nothing_follows_it", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.366s)
FORGEL_TEST_EVENT {"duration": 0.365563, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.346s)
FORGEL_TEST_EVENT {"duration": 0.346422, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.352s)
FORGEL_TEST_EVENT {"duration": 0.351682, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome
passed tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome (0.354s)
FORGEL_TEST_EVENT {"duration": 0.354369, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.116s)
FORGEL_TEST_EVENT {"duration": 0.115963, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053047, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.098s)
FORGEL_TEST_EVENT {"duration": 0.09802, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result
passed tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result (0.102s)
FORGEL_TEST_EVENT {"duration": 0.102379, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.437s)
FORGEL_TEST_EVENT {"duration": 0.436922, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.108s)
FORGEL_TEST_EVENT {"duration": 0.108318, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.115s)
FORGEL_TEST_EVENT {"duration": 0.114983, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.218s)
FORGEL_TEST_EVENT {"duration": 0.217754, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used
passed tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used (0.220s)
FORGEL_TEST_EVENT {"duration": 0.220283, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.112s)
FORGEL_TEST_EVENT {"duration": 0.111736, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving
passed tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102812, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.110s)
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
FORGEL_TEST_EVENT {"duration": 0.110085, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.101s)
FORGEL_TEST_EVENT {"duration": 0.100797, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013982, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.7e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (5.060s)
FORGEL_TEST_EVENT {"duration": 5.060274, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018379, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object (0.354s)
FORGEL_TEST_EVENT {"duration": 0.354235, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer (0.272s)
FORGEL_TEST_EVENT {"duration": 0.272406, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text (0.349s)
FORGEL_TEST_EVENT {"duration": 0.349337, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout (0.145s)
FORGEL_TEST_EVENT {"duration": 0.145418, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint (4.143s)
FORGEL_TEST_EVENT {"duration": 4.142729, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused (0.205s)
running tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener
FORGEL_TEST_EVENT {"duration": 0.204815, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener (0.209s)
FORGEL_TEST_EVENT {"duration": 0.209167, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start (0.205s)
FORGEL_TEST_EVENT {"duration": 0.204761, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short
passed tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short (0.975s)
FORGEL_TEST_EVENT {"duration": 0.974764, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed
passed tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002546, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon
passed tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon (22.288s)
FORGEL_TEST_EVENT {"duration": 22.287958, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time (0.512s)
FORGEL_TEST_EVENT {"duration": 0.512487, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing (0.205s)
FORGEL_TEST_EVENT {"duration": 0.205113, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204243, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private
passed tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private (0.138s)
FORGEL_TEST_EVENT {"duration": 0.138423, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait
passed tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait (0.505s)
FORGEL_TEST_EVENT {"duration": 0.505147, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon (0.250s)
FORGEL_TEST_EVENT {"duration": 0.249938, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one (0.213s)
FORGEL_TEST_EVENT {"duration": 0.213478, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input (0.217s)
FORGEL_TEST_EVENT {"duration": 0.217294, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013084, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing (0.122s)
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface
FORGEL_TEST_EVENT {"duration": 0.122324, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016248, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library (0.319s)
FORGEL_TEST_EVENT {"duration": 0.318522, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted (0.346s)
FORGEL_TEST_EVENT {"duration": 0.346484, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it (0.774s)
FORGEL_TEST_EVENT {"duration": 0.773716, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted (0.350s)
FORGEL_TEST_EVENT {"duration": 0.350083, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused (0.342s)
FORGEL_TEST_EVENT {"duration": 0.342088, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_request_waiting_for_confirmation_keeps_it_undecided
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_request_waiting_for_confirmation_keeps_it_undecided", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_request_waiting_for_confirmation_keeps_it_undecided (0.399s)
FORGEL_TEST_EVENT {"duration": 0.398701, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_request_waiting_for_confirmation_keeps_it_undecided", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session (0.372s)
FORGEL_TEST_EVENT {"duration": 0.371765, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing (0.977s)
FORGEL_TEST_EVENT {"duration": 0.977172, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes (0.634s)
FORGEL_TEST_EVENT {"duration": 0.633926, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013652, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing (0.082s)
FORGEL_TEST_EVENT {"duration": 0.08174, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered (0.130s)
FORGEL_TEST_EVENT {"duration": 0.12967, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles (0.090s)
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once
FORGEL_TEST_EVENT {"duration": 0.090127, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once (0.116s)
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue
FORGEL_TEST_EVENT {"duration": 0.115639, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue (0.061s)
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open
FORGEL_TEST_EVENT {"duration": 0.061471, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open (0.143s)
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics
FORGEL_TEST_EVENT {"duration": 0.142796, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics (0.113s)
FORGEL_TEST_EVENT {"duration": 0.11347, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once (0.093s)
FORGEL_TEST_EVENT {"duration": 0.092912, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089313, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions (0.083s)
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content
FORGEL_TEST_EVENT {"duration": 0.083322, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content (0.091s)
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none
FORGEL_TEST_EVENT {"duration": 0.091118, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none (0.079s)
FORGEL_TEST_EVENT {"duration": 0.079354, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope (0.080s)
FORGEL_TEST_EVENT {"duration": 0.079803, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors (0.109s)
FORGEL_TEST_EVENT {"duration": 0.108659, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_finish"}

----------------------------------------------------------------------
Ran 72 tests in 46.882s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 72, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
