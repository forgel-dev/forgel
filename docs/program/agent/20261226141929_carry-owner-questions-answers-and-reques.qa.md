# Task QA: Carry owner questions, answers and request interruption over the SDK

- Task: `20261226141929_carry-owner-questions-answers-and-reques`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-26T15:29:29+00:00

## Checks

- task test command: pass (exit 0) [task sdk @ /Users/okalistratov/Documents/sites/sdk]

## Output

```
$ python3 -m unittest tests.test_owner_conversation tests.test_operations tests.test_streaming
# cwd: /Users/okalistratov/Documents/sites/sdk
running tests.test_owner_conversation.AccessAndErrorTests.test_answers_questions_input_and_interruption_match_on_both_paths
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_answers_questions_input_and_interruption_match_on_both_paths", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.125086, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_answers_questions_input_and_interruption_match_on_both_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_refused_access_is_a_structured_error_for_every_capability", "type": "test_start"}
passed tests.test_owner_conversation.AccessAndErrorTests.test_answers_questions_input_and_interruption_match_on_both_paths (0.125s)
running tests.test_owner_conversation.AccessAndErrorTests.test_refused_access_is_a_structured_error_for_every_capability
passed tests.test_owner_conversation.AccessAndErrorTests.test_refused_access_is_a_structured_error_for_every_capability (0.061s)
FORGEL_TEST_EVENT {"duration": 0.06108, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_refused_access_is_a_structured_error_for_every_capability", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_success_is_read_from_the_structured_indication_alone", "type": "test_start"}
running tests.test_owner_conversation.AccessAndErrorTests.test_success_is_read_from_the_structured_indication_alone
passed tests.test_owner_conversation.AccessAndErrorTests.test_success_is_read_from_the_structured_indication_alone (0.056s)
running tests.test_owner_conversation.AccessAndErrorTests.test_these_capabilities_need_no_engine
FORGEL_TEST_EVENT {"duration": 0.055805, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_success_is_read_from_the_structured_indication_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_these_capabilities_need_no_engine", "type": "test_start"}
passed tests.test_owner_conversation.AccessAndErrorTests.test_these_capabilities_need_no_engine (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056257, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_these_capabilities_need_no_engine", "type": "test_finish"}
running tests.test_owner_conversation.AccessAndErrorTests.test_unsupported_reply_version_is_an_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_unsupported_reply_version_is_an_incompatibility_error", "type": "test_start"}
passed tests.test_owner_conversation.AccessAndErrorTests.test_unsupported_reply_version_is_an_incompatibility_error (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057233, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_unsupported_reply_version_is_an_incompatibility_error", "type": "test_finish"}
running tests.test_owner_conversation.AnswerInputTests.test_each_piece_of_input_is_acknowledged_and_keeps_the_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_each_piece_of_input_is_acknowledged_and_keeps_the_order", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_each_piece_of_input_is_acknowledged_and_keeps_the_order (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055663, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_each_piece_of_input_is_acknowledged_and_keeps_the_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_identifier_addresses_the_request_through_its_path", "type": "test_start"}
running tests.test_owner_conversation.AnswerInputTests.test_identifier_addresses_the_request_through_its_path
passed tests.test_owner_conversation.AnswerInputTests.test_identifier_addresses_the_request_through_its_path (0.057s)
running tests.test_owner_conversation.AnswerInputTests.test_input_from_another_thread_leaves_the_stream_ordered
FORGEL_TEST_EVENT {"duration": 0.057178, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_identifier_addresses_the_request_through_its_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_input_from_another_thread_leaves_the_stream_ordered", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_input_from_another_thread_leaves_the_stream_ordered (0.057s)
running tests.test_owner_conversation.AnswerInputTests.test_input_to_an_unknown_request_is_a_structured_error
FORGEL_TEST_EVENT {"duration": 0.05651, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_input_from_another_thread_leaves_the_stream_ordered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_input_to_an_unknown_request_is_a_structured_error", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.055148, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_input_to_an_unknown_request_is_a_structured_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_invalid_input_arguments_are_refused_before_any_request", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_input_to_an_unknown_request_is_a_structured_error (0.055s)
running tests.test_owner_conversation.AnswerInputTests.test_invalid_input_arguments_are_refused_before_any_request
passed tests.test_owner_conversation.AnswerInputTests.test_invalid_input_arguments_are_refused_before_any_request (0.053s)
running tests.test_owner_conversation.AnswerInputTests.test_library_names_the_request_when_the_caller_supplies_none
FORGEL_TEST_EVENT {"duration": 0.053444, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_invalid_input_arguments_are_refused_before_any_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_library_names_the_request_when_the_caller_supplies_none", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_library_names_the_request_when_the_caller_supplies_none (0.058s)
running tests.test_owner_conversation.AnswerInputTests.test_stream_declares_answer_input_and_carries_its_identifier
FORGEL_TEST_EVENT {"duration": 0.058228, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_library_names_the_request_when_the_caller_supplies_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_stream_declares_answer_input_and_carries_its_identifier", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_stream_declares_answer_input_and_carries_its_identifier (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057956, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_stream_declares_answer_input_and_carries_its_identifier", "type": "test_finish"}
running tests.test_owner_conversation.AnswerRecordingTests.test_decline_settles_the_question_and_it_stays_answerable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_decline_settles_the_question_and_it_stays_answerable", "type": "test_start"}
passed tests.test_owner_conversation.AnswerRecordingTests.test_decline_settles_the_question_and_it_stays_answerable (0.059s)
running tests.test_owner_conversation.AnswerRecordingTests.test_each_refused_answer_leaves_the_question_unchanged
FORGEL_TEST_EVENT {"duration": 0.058664, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_decline_settles_the_question_and_it_stays_answerable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_each_refused_answer_leaves_the_question_unchanged", "type": "test_start"}
passed tests.test_owner_conversation.AnswerRecordingTests.test_each_refused_answer_leaves_the_question_unchanged (0.062s)
running tests.test_owner_conversation.AnswerRecordingTests.test_explicit_project_confines_answering_to_that_project
FORGEL_TEST_EVENT {"duration": 0.062124, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_each_refused_answer_leaves_the_question_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_explicit_project_confines_answering_to_that_project", "type": "test_start"}
passed tests.test_owner_conversation.AnswerRecordingTests.test_explicit_project_confines_answering_to_that_project (0.054s)
running tests.test_owner_conversation.AnswerRecordingTests.test_multiple_choice_answer_takes_options_and_own_text
FORGEL_TEST_EVENT {"duration": 0.054282, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_explicit_project_confines_answering_to_that_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_multiple_choice_answer_takes_options_and_own_text", "type": "test_start"}
passed tests.test_owner_conversation.AnswerRecordingTests.test_multiple_choice_answer_takes_options_and_own_text (0.057s)
running tests.test_owner_conversation.AnswerRecordingTests.test_settled_answer_is_the_same_for_every_client
FORGEL_TEST_EVENT {"duration": 0.056543, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_multiple_choice_answer_takes_options_and_own_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_settled_answer_is_the_same_for_every_client", "type": "test_start"}
passed tests.test_owner_conversation.AnswerRecordingTests.test_settled_answer_is_the_same_for_every_client (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060141, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_settled_answer_is_the_same_for_every_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_answer_records_the_chosen_option", "type": "test_start"}
running tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_answer_records_the_chosen_option
passed tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_answer_records_the_chosen_option (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056675, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_answer_records_the_chosen_option", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_question_accepts_the_owners_own_text", "type": "test_start"}
running tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_question_accepts_the_owners_own_text
passed tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_question_accepts_the_owners_own_text (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055824, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_question_accepts_the_owners_own_text", "type": "test_finish"}
running tests.test_owner_conversation.InterruptionTests.test_interrupt_reports_the_structured_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupt_reports_the_structured_outcome", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_interrupt_reports_the_structured_outcome (0.055s)
running tests.test_owner_conversation.InterruptionTests.test_interrupted_request_reports_its_outcome_and_delivered_text
FORGEL_TEST_EVENT {"duration": 0.054737, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupt_reports_the_structured_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupted_request_reports_its_outcome_and_delivered_text", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_interrupted_request_reports_its_outcome_and_delivered_text (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056974, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupted_request_reports_its_outcome_and_delivered_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupted_request_without_delivered_text_is_empty", "type": "test_start"}
running tests.test_owner_conversation.InterruptionTests.test_interrupted_request_without_delivered_text_is_empty
passed tests.test_owner_conversation.InterruptionTests.test_interrupted_request_without_delivered_text_is_empty (0.057s)
running tests.test_owner_conversation.InterruptionTests.test_interruption_leaves_waiting_questions_and_confirmations
FORGEL_TEST_EVENT {"duration": 0.057026, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupted_request_without_delivered_text_is_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interruption_leaves_waiting_questions_and_confirmations", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_interruption_leaves_waiting_questions_and_confirmations (0.057s)
running tests.test_owner_conversation.InterruptionTests.test_interruption_stops_the_named_request_at_its_step_boundary
FORGEL_TEST_EVENT {"duration": 0.05665, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interruption_leaves_waiting_questions_and_confirmations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interruption_stops_the_named_request_at_its_step_boundary", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_interruption_stops_the_named_request_at_its_step_boundary (0.058s)
running tests.test_owner_conversation.InterruptionTests.test_invalid_request_identifier_is_refused_before_any_request
FORGEL_TEST_EVENT {"duration": 0.057597, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interruption_stops_the_named_request_at_its_step_boundary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_invalid_request_identifier_is_refused_before_any_request", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_invalid_request_identifier_is_refused_before_any_request (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053563, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_invalid_request_identifier_is_refused_before_any_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_not_interruptible_request_reads_so_and_finishes_naturally", "type": "test_start"}
running tests.test_owner_conversation.InterruptionTests.test_not_interruptible_request_reads_so_and_finishes_naturally
passed tests.test_owner_conversation.InterruptionTests.test_not_interruptible_request_reads_so_and_finishes_naturally (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057514, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_not_interruptible_request_reads_so_and_finishes_naturally", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_project_scope_confines_interruption", "type": "test_start"}
running tests.test_owner_conversation.InterruptionTests.test_project_scope_confines_interruption
passed tests.test_owner_conversation.InterruptionTests.test_project_scope_confines_interruption (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058364, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_project_scope_confines_interruption", "type": "test_finish"}
running tests.test_owner_conversation.InterruptionTests.test_unknown_finished_and_repeated_interruptions_succeed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_unknown_finished_and_repeated_interruptions_succeed", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_unknown_finished_and_repeated_interruptions_succeed (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064221, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_unknown_finished_and_repeated_interruptions_succeed", "type": "test_finish"}
running tests.test_owner_conversation.QuestionListingTests.test_each_question_carries_every_documented_field
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_each_question_carries_every_documented_field", "type": "test_start"}
passed tests.test_owner_conversation.QuestionListingTests.test_each_question_carries_every_documented_field (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055359, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_each_question_carries_every_documented_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_empty_scope_succeeds_and_states_no_decision_is_waiting", "type": "test_start"}
running tests.test_owner_conversation.QuestionListingTests.test_empty_scope_succeeds_and_states_no_decision_is_waiting
passed tests.test_owner_conversation.QuestionListingTests.test_empty_scope_succeeds_and_states_no_decision_is_waiting (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055633, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_empty_scope_succeeds_and_states_no_decision_is_waiting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_no_project_scope_returns_every_projects_questions_oldest_first", "type": "test_start"}
running tests.test_owner_conversation.QuestionListingTests.test_no_project_scope_returns_every_projects_questions_oldest_first
passed tests.test_owner_conversation.QuestionListingTests.test_no_project_scope_returns_every_projects_questions_oldest_first (0.055s)
FORGEL_TEST_EVENT {"duration": 0.05539, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_no_project_scope_returns_every_projects_questions_oldest_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_project_scope_returns_only_that_projects_waiting_questions", "type": "test_start"}
running tests.test_owner_conversation.QuestionListingTests.test_project_scope_returns_only_that_projects_waiting_questions
passed tests.test_owner_conversation.QuestionListingTests.test_project_scope_returns_only_that_projects_waiting_questions (0.055s)
running tests.test_owner_conversation.QuestionListingTests.test_reading_questions_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.054704, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_project_scope_returns_only_that_projects_waiting_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_reading_questions_changes_nothing", "type": "test_start"}
passed tests.test_owner_conversation.QuestionListingTests.test_reading_questions_changes_nothing (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056092, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_reading_questions_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_unresolvable_project_is_a_structured_failure", "type": "test_start"}
running tests.test_owner_conversation.QuestionListingTests.test_unresolvable_project_is_a_structured_failure
passed tests.test_owner_conversation.QuestionListingTests.test_unresolvable_project_is_a_structured_failure (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055465, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_unresolvable_project_is_a_structured_failure", "type": "test_finish"}
running tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000326, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented
passed tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00012, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented", "type": "test_finish"}
running tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065346, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters", "type": "test_finish"}
running tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations
passed tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations (0.000s)
running tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056197, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface
passed tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001127, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface", "type": "test_finish"}
running tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061462, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon
passed tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054986, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon", "type": "test_finish"}
running tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054717, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation
passed tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067006, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error
passed tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054663, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error
passed tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error (0.054s)
running tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version
FORGEL_TEST_EVENT {"duration": 0.054402, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065734, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error
passed tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error (0.104s)
running tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused
FORGEL_TEST_EVENT {"duration": 0.104297, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055214, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused", "type": "test_finish"}
running tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error (0.055s)
running tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact
FORGEL_TEST_EVENT {"duration": 0.054958, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059978, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact", "type": "test_finish"}
running tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error (0.105s)
FORGEL_TEST_EVENT {"duration": 0.10493, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error", "type": "test_finish"}
running tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message", "type": "test_start"}
passed tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061266, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message", "type": "test_finish"}
running tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured", "type": "test_start"}
passed tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured (0.056s)
running tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller
FORGEL_TEST_EVENT {"duration": 0.056479, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller", "type": "test_start"}
passed tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller (0.055s)
running tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays
FORGEL_TEST_EVENT {"duration": 0.05484, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays", "type": "test_start"}
passed tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054857, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result", "type": "test_start"}
running tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result
passed tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056144, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone", "type": "test_start"}
running tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone
passed tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055895, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields", "type": "test_start"}
running tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields
passed tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066076, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields", "type": "test_finish"}
running tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome", "type": "test_start"}
passed tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome (0.111s)
running tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors
FORGEL_TEST_EVENT {"duration": 0.110983, "status": "passed", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors", "type": "test_start"}
passed tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors (0.111s)
FORGEL_TEST_EVENT {"duration": 0.110779, "status": "passed", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token", "type": "test_start"}
running tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token
passed tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token (0.063s)
FORGEL_TEST_EVENT {"duration": 0.06314, "status": "passed", "test": "tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed", "type": "test_start"}
running tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed
passed tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066618, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel", "type": "test_start"}
running tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel
passed tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055071, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel", "type": "test_finish"}
running tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end (0.054s)
running tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon
FORGEL_TEST_EVENT {"duration": 0.054389, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054161, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome", "type": "test_start"}
running tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome
passed tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054928, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply", "type": "test_start"}
running tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply
passed tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054223, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match", "type": "test_start"}
running tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match
passed tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054752, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match", "type": "test_finish"}
running tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration", "type": "test_start"}
passed tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054987, "status": "passed", "test": "tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply", "type": "test_start"}
running tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply
passed tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056721, "status": "passed", "test": "tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work", "type": "test_start"}
running tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work
passed tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056167, "status": "passed", "test": "tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work", "type": "test_finish"}
running tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output (0.056s)
running tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version
FORGEL_TEST_EVENT {"duration": 0.056346, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version (0.054s)
running tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success
FORGEL_TEST_EVENT {"duration": 0.054172, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104135, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait", "type": "test_start"}
running tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait
passed tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait (0.863s)
running tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable
FORGEL_TEST_EVENT {"duration": 0.863141, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable (0.106s)
running tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error
FORGEL_TEST_EVENT {"duration": 0.106051, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error (0.056s)
running tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing
FORGEL_TEST_EVENT {"duration": 0.056461, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054547, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing", "type": "test_finish"}
running tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text", "type": "test_start"}
passed tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053872, "status": "passed", "test": "tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing", "type": "test_start"}
running tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing
passed tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055772, "status": "passed", "test": "tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing", "type": "test_finish"}

----------------------------------------------------------------------
Ran 81 tests in 5.599s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 81, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
