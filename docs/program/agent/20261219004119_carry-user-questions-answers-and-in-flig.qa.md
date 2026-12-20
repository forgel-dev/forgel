# Task QA: Carry user questions, answers and in-flight interruption over the daemon API

- Task: `20261219004119_carry-user-questions-answers-and-in-flig`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-20T06:29:57+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_daemon_questions_interrupt tests.test_daemon_api
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it (0.787s)
FORGEL_TEST_EVENT {"duration": 0.787452, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted (0.353s)
FORGEL_TEST_EVENT {"duration": 0.352642, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused (0.332s)
FORGEL_TEST_EVENT {"duration": 0.331555, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session (20.403s)
FORGEL_TEST_EVENT {"duration": 20.402554, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing (1.007s)
FORGEL_TEST_EVENT {"duration": 1.00699, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes (0.655s)
FORGEL_TEST_EVENT {"duration": 0.65452, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084402, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles
FORGEL_TEST_EVENT {"duration": 0.101988, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_finish"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles (0.102s)
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once (0.129s)
FORGEL_TEST_EVENT {"duration": 0.128958, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue (0.070s)
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open
FORGEL_TEST_EVENT {"duration": 0.070069, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open (0.168s)
FORGEL_TEST_EVENT {"duration": 0.168387, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once (0.106s)
FORGEL_TEST_EVENT {"duration": 0.106456, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086557, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089119, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content (0.113s)
FORGEL_TEST_EVENT {"duration": 0.113083, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors (0.101s)
FORGEL_TEST_EVENT {"duration": 0.100707, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionStreamTest.test_the_event_stream_announces_questions_and_settlements
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionStreamTest.test_the_event_stream_announces_questions_and_settlements", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionStreamTest.test_the_event_stream_announces_questions_and_settlements (1.685s)
FORGEL_TEST_EVENT {"duration": 1.685056, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionStreamTest.test_the_event_stream_announces_questions_and_settlements", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.492s)
FORGEL_TEST_EVENT {"duration": 0.492028, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.452s)
FORGEL_TEST_EVENT {"duration": 0.452215, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.458s)
FORGEL_TEST_EVENT {"duration": 0.457923, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.144s)
FORGEL_TEST_EVENT {"duration": 0.143972, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.066s)
FORGEL_TEST_EVENT {"duration": 0.06623, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054149, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.565s)
FORGEL_TEST_EVENT {"duration": 0.56477, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.113s)
FORGEL_TEST_EVENT {"duration": 0.113449, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.079s)
FORGEL_TEST_EVENT {"duration": 0.079272, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021507, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.112s)
FORGEL_TEST_EVENT {"duration": 0.112466, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068167, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055678, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014532, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (5.894s)
FORGEL_TEST_EVENT {"duration": 5.893607, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.025s)
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint
FORGEL_TEST_EVENT {"duration": 0.025174, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint (4.185s)
FORGEL_TEST_EVENT {"duration": 4.18498, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063052, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable
passed tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable (0.115s)
FORGEL_TEST_EVENT {"duration": 0.114591, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable", "type": "test_finish"}

----------------------------------------------------------------------
Ran 38 tests in 39.253s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 38, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
