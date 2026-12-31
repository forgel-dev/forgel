# Task QA: Add the settings operations to the client library

- Task: `20261231181951_add-the-settings-operations-to-the-clien`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-31T20:20:48+00:00

## Checks

- task test command: pass (exit 0) [task sdk @ /Users/okalistratov/Documents/sites/sdk]

## Output

```
$ python3 -m unittest tests.test_settings tests.test_operations -v
# cwd: /Users/okalistratov/Documents/sites/sdk
running tests.test_settings.SettingsBoundaryTests.test_local_and_remote_connections_yield_identical_failures
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsBoundaryTests.test_local_and_remote_connections_yield_identical_failures", "type": "test_start"}
passed tests.test_settings.SettingsBoundaryTests.test_local_and_remote_connections_yield_identical_failures (0.120s)
running tests.test_settings.SettingsBoundaryTests.test_local_and_remote_connections_yield_identical_outcomes
FORGEL_TEST_EVENT {"duration": 0.120041, "status": "passed", "test": "tests.test_settings.SettingsBoundaryTests.test_local_and_remote_connections_yield_identical_failures", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsBoundaryTests.test_local_and_remote_connections_yield_identical_outcomes", "type": "test_start"}
passed tests.test_settings.SettingsBoundaryTests.test_local_and_remote_connections_yield_identical_outcomes (0.125s)
running tests.test_settings.SettingsBoundaryTests.test_no_engine_answering_fails_as_daemon_unavailable
FORGEL_TEST_EVENT {"duration": 0.124607, "status": "passed", "test": "tests.test_settings.SettingsBoundaryTests.test_local_and_remote_connections_yield_identical_outcomes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsBoundaryTests.test_no_engine_answering_fails_as_daemon_unavailable", "type": "test_start"}
passed tests.test_settings.SettingsBoundaryTests.test_no_engine_answering_fails_as_daemon_unavailable (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055378, "status": "passed", "test": "tests.test_settings.SettingsBoundaryTests.test_no_engine_answering_fails_as_daemon_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsBoundaryTests.test_settings_calls_need_no_command_and_touch_no_local_configuration", "type": "test_start"}
running tests.test_settings.SettingsBoundaryTests.test_settings_calls_need_no_command_and_touch_no_local_configuration
passed tests.test_settings.SettingsBoundaryTests.test_settings_calls_need_no_command_and_touch_no_local_configuration (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056668, "status": "passed", "test": "tests.test_settings.SettingsBoundaryTests.test_settings_calls_need_no_command_and_touch_no_local_configuration", "type": "test_finish"}
running tests.test_settings.SettingsFailureTests.test_incompatible_version_is_one_version_mismatch_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsFailureTests.test_incompatible_version_is_one_version_mismatch_failure", "type": "test_start"}
passed tests.test_settings.SettingsFailureTests.test_incompatible_version_is_one_version_mismatch_failure (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053543, "status": "passed", "test": "tests.test_settings.SettingsFailureTests.test_incompatible_version_is_one_version_mismatch_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsFailureTests.test_known_codes_map_and_unknown_codes_pass_through_unchanged", "type": "test_start"}
running tests.test_settings.SettingsFailureTests.test_known_codes_map_and_unknown_codes_pass_through_unchanged
passed tests.test_settings.SettingsFailureTests.test_known_codes_map_and_unknown_codes_pass_through_unchanged (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057131, "status": "passed", "test": "tests.test_settings.SettingsFailureTests.test_known_codes_map_and_unknown_codes_pass_through_unchanged", "type": "test_finish"}
running tests.test_settings.SettingsOutcomeTests.test_configured_state_comes_from_the_engine_reply
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsOutcomeTests.test_configured_state_comes_from_the_engine_reply", "type": "test_start"}
passed tests.test_settings.SettingsOutcomeTests.test_configured_state_comes_from_the_engine_reply (0.055s)
running tests.test_settings.SettingsOutcomeTests.test_get_returns_the_setting_object_the_listing_reports
FORGEL_TEST_EVENT {"duration": 0.054732, "status": "passed", "test": "tests.test_settings.SettingsOutcomeTests.test_configured_state_comes_from_the_engine_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsOutcomeTests.test_get_returns_the_setting_object_the_listing_reports", "type": "test_start"}
passed tests.test_settings.SettingsOutcomeTests.test_get_returns_the_setting_object_the_listing_reports (0.054s)
running tests.test_settings.SettingsOutcomeTests.test_listing_reports_catalog_facts_values_and_sources
FORGEL_TEST_EVENT {"duration": 0.054468, "status": "passed", "test": "tests.test_settings.SettingsOutcomeTests.test_get_returns_the_setting_object_the_listing_reports", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsOutcomeTests.test_listing_reports_catalog_facts_values_and_sources", "type": "test_start"}
passed tests.test_settings.SettingsOutcomeTests.test_listing_reports_catalog_facts_values_and_sources (0.053s)
running tests.test_settings.SettingsOutcomeTests.test_set_reports_effective_state_restart_and_environment_override
FORGEL_TEST_EVENT {"duration": 0.053396, "status": "passed", "test": "tests.test_settings.SettingsOutcomeTests.test_listing_reports_catalog_facts_values_and_sources", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsOutcomeTests.test_set_reports_effective_state_restart_and_environment_override", "type": "test_start"}
passed tests.test_settings.SettingsOutcomeTests.test_set_reports_effective_state_restart_and_environment_override (0.056s)
running tests.test_settings.SettingsOutcomeTests.test_settings_operations_stream_their_outcome_like_other_operations
FORGEL_TEST_EVENT {"duration": 0.056016, "status": "passed", "test": "tests.test_settings.SettingsOutcomeTests.test_set_reports_effective_state_restart_and_environment_override", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsOutcomeTests.test_settings_operations_stream_their_outcome_like_other_operations", "type": "test_start"}
passed tests.test_settings.SettingsOutcomeTests.test_settings_operations_stream_their_outcome_like_other_operations (0.055s)
running tests.test_settings.SettingsOutcomeTests.test_unaccepted_setting_keys_are_the_engines_structured_failure
FORGEL_TEST_EVENT {"duration": 0.054777, "status": "passed", "test": "tests.test_settings.SettingsOutcomeTests.test_settings_operations_stream_their_outcome_like_other_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsOutcomeTests.test_unaccepted_setting_keys_are_the_engines_structured_failure", "type": "test_start"}
passed tests.test_settings.SettingsOutcomeTests.test_unaccepted_setting_keys_are_the_engines_structured_failure (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104365, "status": "passed", "test": "tests.test_settings.SettingsOutcomeTests.test_unaccepted_setting_keys_are_the_engines_structured_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsOutcomeTests.test_unset_passes_through_what_the_engine_reports", "type": "test_start"}
running tests.test_settings.SettingsOutcomeTests.test_unset_passes_through_what_the_engine_reports
passed tests.test_settings.SettingsOutcomeTests.test_unset_passes_through_what_the_engine_reports (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056299, "status": "passed", "test": "tests.test_settings.SettingsOutcomeTests.test_unset_passes_through_what_the_engine_reports", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsOutcomeTests.test_unset_with_nothing_stored_follows_the_engine_outcome", "type": "test_start"}
running tests.test_settings.SettingsOutcomeTests.test_unset_with_nothing_stored_follows_the_engine_outcome
passed tests.test_settings.SettingsOutcomeTests.test_unset_with_nothing_stored_follows_the_engine_outcome (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055354, "status": "passed", "test": "tests.test_settings.SettingsOutcomeTests.test_unset_with_nothing_stored_follows_the_engine_outcome", "type": "test_finish"}
running tests.test_settings.SettingsSecretTests.test_a_secret_is_not_kept_after_it_is_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsSecretTests.test_a_secret_is_not_kept_after_it_is_removed", "type": "test_start"}
passed tests.test_settings.SettingsSecretTests.test_a_secret_is_not_kept_after_it_is_removed (0.055s)
running tests.test_settings.SettingsSecretTests.test_no_secret_value_appears_in_outcomes_errors_or_representations
FORGEL_TEST_EVENT {"duration": 0.054631, "status": "passed", "test": "tests.test_settings.SettingsSecretTests.test_a_secret_is_not_kept_after_it_is_removed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsSecretTests.test_no_secret_value_appears_in_outcomes_errors_or_representations", "type": "test_start"}
passed tests.test_settings.SettingsSecretTests.test_no_secret_value_appears_in_outcomes_errors_or_representations (0.055s)
running tests.test_settings.SettingsSecretTests.test_secret_value_never_appears_in_a_failure
FORGEL_TEST_EVENT {"duration": 0.055066, "status": "passed", "test": "tests.test_settings.SettingsSecretTests.test_no_secret_value_appears_in_outcomes_errors_or_representations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsSecretTests.test_secret_value_never_appears_in_a_failure", "type": "test_start"}
passed tests.test_settings.SettingsSecretTests.test_secret_value_never_appears_in_a_failure (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052938, "status": "passed", "test": "tests.test_settings.SettingsSecretTests.test_secret_value_never_appears_in_a_failure", "type": "test_finish"}
running tests.test_settings.SettingsSurfaceTests.test_each_settings_operation_is_callable_on_its_own_and_by_name
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsSurfaceTests.test_each_settings_operation_is_callable_on_its_own_and_by_name", "type": "test_start"}
passed tests.test_settings.SettingsSurfaceTests.test_each_settings_operation_is_callable_on_its_own_and_by_name (0.510s)
running tests.test_settings.SettingsSurfaceTests.test_invalid_settings_parameters_are_refused_before_any_request
FORGEL_TEST_EVENT {"duration": 0.509936, "status": "passed", "test": "tests.test_settings.SettingsSurfaceTests.test_each_settings_operation_is_callable_on_its_own_and_by_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsSurfaceTests.test_invalid_settings_parameters_are_refused_before_any_request", "type": "test_start"}
passed tests.test_settings.SettingsSurfaceTests.test_invalid_settings_parameters_are_refused_before_any_request (0.053s)
running tests.test_settings.SettingsSurfaceTests.test_omitted_optional_parameters_are_not_sent
FORGEL_TEST_EVENT {"duration": 0.053188, "status": "passed", "test": "tests.test_settings.SettingsSurfaceTests.test_invalid_settings_parameters_are_refused_before_any_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsSurfaceTests.test_omitted_optional_parameters_are_not_sent", "type": "test_start"}
passed tests.test_settings.SettingsSurfaceTests.test_omitted_optional_parameters_are_not_sent (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057026, "status": "passed", "test": "tests.test_settings.SettingsSurfaceTests.test_omitted_optional_parameters_are_not_sent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsSurfaceTests.test_published_surface_has_exactly_the_settings_operations", "type": "test_start"}
running tests.test_settings.SettingsSurfaceTests.test_published_surface_has_exactly_the_settings_operations
passed tests.test_settings.SettingsSurfaceTests.test_published_surface_has_exactly_the_settings_operations (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000142, "status": "passed", "test": "tests.test_settings.SettingsSurfaceTests.test_published_surface_has_exactly_the_settings_operations", "type": "test_finish"}
running tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000249, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented
passed tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented (0.000s)
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters
passed tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067415, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations
passed tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations (0.000s)
running tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in
passed tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in (0.054s)
running tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface
FORGEL_TEST_EVENT {"duration": 0.053882, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000257, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface", "type": "test_finish"}
running tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused (0.054s)
FORGEL_TEST_EVENT {"duration": 0.05354, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused", "type": "test_finish"}
running tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052963, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement
passed tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053909, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation
passed tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation (0.067s)
running tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.066927, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.054282, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error (0.054s)
running tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error
passed tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053893, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version
passed tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version (0.067s)
running tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.067, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error (0.104s)
running tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused
FORGEL_TEST_EVENT {"duration": 0.104476, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused (0.054s)
running tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.05399, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error (0.054s)
running tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact
FORGEL_TEST_EVENT {"duration": 0.054002, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact (0.056s)
running tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.055885, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error (0.105s)
FORGEL_TEST_EVENT {"duration": 0.10504, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message", "type": "test_start"}
running tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message
passed tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message (0.062s)
running tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured
FORGEL_TEST_EVENT {"duration": 0.061734, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured", "type": "test_start"}
passed tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055924, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller", "type": "test_start"}
running tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller
passed tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053631, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays", "type": "test_start"}
running tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays
passed tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054204, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays", "type": "test_finish"}
running tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result", "type": "test_start"}
passed tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05314, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result", "type": "test_finish"}
running tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone", "type": "test_start"}
passed tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055416, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone", "type": "test_finish"}
running tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields", "type": "test_start"}
passed tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067498, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields", "type": "test_finish"}

----------------------------------------------------------------------
Ran 46 tests in 3.048s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 46, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
