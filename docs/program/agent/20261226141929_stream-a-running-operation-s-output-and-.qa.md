# Task QA: Stream a running operation's output and progress as it is produced

- Task: `20261226141929_stream-a-running-operation-s-output-and-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-26T14:50:22+00:00

## Checks

- task test command: pass (exit 0) [task sdk @ /Users/okalistratov/Documents/sites/sdk]

## Output

```
$ python3 -m unittest tests.test_streaming tests.test_operations -v
# cwd: /Users/okalistratov/Documents/sites/sdk
running tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome", "type": "test_start"}
passed tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome (0.115s)
running tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors
FORGEL_TEST_EVENT {"duration": 0.115315, "status": "passed", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors", "type": "test_start"}
passed tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors (0.109s)
FORGEL_TEST_EVENT {"duration": 0.108792, "status": "passed", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token", "type": "test_start"}
running tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token
passed tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062275, "status": "passed", "test": "tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token", "type": "test_finish"}
running tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed (0.064s)
running tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel
FORGEL_TEST_EVENT {"duration": 0.064277, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel (0.054s)
running tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end
FORGEL_TEST_EVENT {"duration": 0.054181, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end (0.054s)
running tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon
FORGEL_TEST_EVENT {"duration": 0.053837, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052571, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome", "type": "test_start"}
running tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome
passed tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome (0.053s)
running tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply
FORGEL_TEST_EVENT {"duration": 0.053296, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply (0.054s)
running tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match
FORGEL_TEST_EVENT {"duration": 0.053602, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053761, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match", "type": "test_finish"}
running tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration", "type": "test_start"}
passed tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054361, "status": "passed", "test": "tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply", "type": "test_start"}
running tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply
passed tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055586, "status": "passed", "test": "tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work", "type": "test_start"}
running tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work
passed tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055594, "status": "passed", "test": "tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work", "type": "test_finish"}
running tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output (0.054s)
running tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version
FORGEL_TEST_EVENT {"duration": 0.054, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053883, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success", "type": "test_start"}
running tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success
passed tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success (0.105s)
running tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait
FORGEL_TEST_EVENT {"duration": 0.105147, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait (0.865s)
FORGEL_TEST_EVENT {"duration": 0.865336, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable", "type": "test_start"}
running tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable
passed tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable (0.106s)
running tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error
FORGEL_TEST_EVENT {"duration": 0.105951, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055021, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing", "type": "test_start"}
running tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing
passed tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054267, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing", "type": "test_finish"}
running tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text", "type": "test_start"}
passed tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053551, "status": "passed", "test": "tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing", "type": "test_start"}
running tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing
passed tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054378, "status": "passed", "test": "tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing", "type": "test_finish"}
running tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface (0.000s)
running tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented
FORGEL_TEST_EVENT {"duration": 0.000361, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented (0.000s)
running tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters
FORGEL_TEST_EVENT {"duration": 9.9e-05, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062137, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations
passed tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations (0.000s)
running tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in
passed tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in (0.054s)
running tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface
FORGEL_TEST_EVENT {"duration": 0.054351, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00021, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused
passed tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused (0.054s)
running tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon
FORGEL_TEST_EVENT {"duration": 0.053987, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053567, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement
passed tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055162, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation
passed tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062478, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error
passed tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error (0.055s)
running tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.055178, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054386, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error", "type": "test_finish"}
running tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version (0.063s)
running tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.06253, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error (0.105s)
running tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused
FORGEL_TEST_EVENT {"duration": 0.105176, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused (0.054s)
running tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.054286, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055257, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact
passed tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact (0.057s)
running tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.056815, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104698, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error", "type": "test_finish"}
running tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message", "type": "test_start"}
passed tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058028, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message", "type": "test_finish"}
running tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured", "type": "test_start"}
passed tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured (0.055s)
running tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller
FORGEL_TEST_EVENT {"duration": 0.054878, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller", "type": "test_start"}
passed tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller (0.055s)
running tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays
FORGEL_TEST_EVENT {"duration": 0.055364, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays", "type": "test_start"}
passed tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054605, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays", "type": "test_finish"}
running tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result", "type": "test_start"}
passed tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result (0.055s)
running tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone
FORGEL_TEST_EVENT {"duration": 0.054514, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone", "type": "test_start"}
passed tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056392, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields", "type": "test_start"}
running tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields
passed tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063081, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields", "type": "test_finish"}

----------------------------------------------------------------------
Ran 47 tests in 3.536s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 47, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
