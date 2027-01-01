# Task QA: Report the configured state and explain a broken key/endpoint pair from a real model call

- Task: `20261231181951_report-the-configured-state-and-explain-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2027-01-01T05:12:38+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_configuration_state tests.test_key_endpoint_failure tests.test_doctor tests.test_sqlite_requirement tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer tests.test_coding_agent.CodingAgentTest.test_a_key_endpoint_failure_reaches_the_task_outcome tests.test_daemon_api.ContractBehaviourTest.test_a_key_endpoint_failure_reaches_a_failed_client_operation tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result tests.test_daemon_api.ContractSchemaTest tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_environment_address_names_the_address
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_environment_address_names_the_address", "type": "test_start"}
passed tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_environment_address_names_the_address (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002145, "status": "passed", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_environment_address_names_the_address", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_model_name_names_the_name", "type": "test_start"}
running tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_model_name_names_the_name
passed tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_model_name_names_the_name (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001242, "status": "passed", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_model_name_names_the_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_stored_address_names_the_address", "type": "test_start"}
running tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_stored_address_names_the_address
passed tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_stored_address_names_the_address (0.002s)
running tests.test_configuration_state.ConfiguredStateReportTest.test_key_present_is_configured_without_a_model_call
FORGEL_TEST_EVENT {"duration": 0.002247, "status": "passed", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_stored_address_names_the_address", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_key_present_is_configured_without_a_model_call", "type": "test_start"}
passed tests.test_configuration_state.ConfiguredStateReportTest.test_key_present_is_configured_without_a_model_call (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002558, "status": "passed", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_key_present_is_configured_without_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_no_model_key_is_unconfigured_and_names_only_the_key", "type": "test_start"}
running tests.test_configuration_state.ConfiguredStateReportTest.test_no_model_key_is_unconfigured_and_names_only_the_key
passed tests.test_configuration_state.ConfiguredStateReportTest.test_no_model_key_is_unconfigured_and_names_only_the_key (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001335, "status": "passed", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_no_model_key_is_unconfigured_and_names_only_the_key", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_secret_value_never_appears_in_the_report", "type": "test_start"}
running tests.test_configuration_state.ConfiguredStateReportTest.test_secret_value_never_appears_in_the_report
passed tests.test_configuration_state.ConfiguredStateReportTest.test_secret_value_never_appears_in_the_report (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00162, "status": "passed", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_secret_value_never_appears_in_the_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_names_an_unusable_address_as_the_missing_part", "type": "test_start"}
running tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_names_an_unusable_address_as_the_missing_part
passed tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_names_an_unusable_address_as_the_missing_part (0.551s)
FORGEL_TEST_EVENT {"duration": 0.551391, "status": "passed", "test": "tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_names_an_unusable_address_as_the_missing_part", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_a_configured_engine_agreeing_with_the_report", "type": "test_start"}
running tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_a_configured_engine_agreeing_with_the_report
passed tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_a_configured_engine_agreeing_with_the_report (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048916, "status": "passed", "test": "tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_a_configured_engine_agreeing_with_the_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_unconfigured_with_the_same_missing_setting", "type": "test_start"}
running tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_unconfigured_with_the_same_missing_setting
passed tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_unconfigured_with_the_same_missing_setting (0.232s)
FORGEL_TEST_EVENT {"duration": 0.232113, "status": "passed", "test": "tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_unconfigured_with_the_same_missing_setting", "type": "test_finish"}
running tests.test_configuration_state.SettingsStateOperationTest.test_a_secret_value_never_appears_in_the_answer_or_frames
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.SettingsStateOperationTest.test_a_secret_value_never_appears_in_the_answer_or_frames", "type": "test_start"}
passed tests.test_configuration_state.SettingsStateOperationTest.test_a_secret_value_never_appears_in_the_answer_or_frames (0.082s)
FORGEL_TEST_EVENT {"duration": 0.082242, "status": "passed", "test": "tests.test_configuration_state.SettingsStateOperationTest.test_a_secret_value_never_appears_in_the_answer_or_frames", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.SettingsStateOperationTest.test_the_configured_state_is_reported_locally_and_remotely", "type": "test_start"}
running tests.test_configuration_state.SettingsStateOperationTest.test_the_configured_state_is_reported_locally_and_remotely
passed tests.test_configuration_state.SettingsStateOperationTest.test_the_configured_state_is_reported_locally_and_remotely (0.116s)
FORGEL_TEST_EVENT {"duration": 0.115752, "status": "passed", "test": "tests.test_configuration_state.SettingsStateOperationTest.test_the_configured_state_is_reported_locally_and_remotely", "type": "test_finish"}
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_address_serving_no_model_is_explained
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_address_serving_no_model_is_explained", "type": "test_start"}
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_address_serving_no_model_is_explained (0.165s)
FORGEL_TEST_EVENT {"duration": 0.164829, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_address_serving_no_model_is_explained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_credential_refusal_is_explained_and_attempted_once", "type": "test_start"}
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_credential_refusal_is_explained_and_attempted_once
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_credential_refusal_is_explained_and_attempted_once (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016395, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_credential_refusal_is_explained_and_attempted_once", "type": "test_finish"}
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_corrected_pair_reaches_the_model_after_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_corrected_pair_reaches_the_model_after_a_failure", "type": "test_start"}
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_corrected_pair_reaches_the_model_after_a_failure (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017799, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_corrected_pair_reaches_the_model_after_a_failure", "type": "test_finish"}
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_key_never_appears_when_the_address_contains_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_key_never_appears_when_the_address_contains_it", "type": "test_start"}
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_key_never_appears_when_the_address_contains_it (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015839, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_key_never_appears_when_the_address_contains_it", "type": "test_finish"}
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_streamed_request_explains_the_broken_pair_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_streamed_request_explains_the_broken_pair_once", "type": "test_start"}
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_streamed_request_explains_the_broken_pair_once (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015309, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_streamed_request_explains_the_broken_pair_once", "type": "test_finish"}
running tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_bad_request_keeps_its_single_attempt_and_wording
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_bad_request_keeps_its_single_attempt_and_wording", "type": "test_start"}
passed tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_bad_request_keeps_its_single_attempt_and_wording (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000383, "status": "passed", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_bad_request_keeps_its_single_attempt_and_wording", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_temporary_service_failure_keeps_its_retries_and_wording", "type": "test_start"}
running tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_temporary_service_failure_keeps_its_retries_and_wording
passed tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_temporary_service_failure_keeps_its_retries_and_wording (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001213, "status": "passed", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_temporary_service_failure_keeps_its_retries_and_wording", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_existing_redaction_stays_in_force_for_other_failures", "type": "test_start"}
running tests.test_key_endpoint_failure.OtherFailureWordingTest.test_existing_redaction_stays_in_force_for_other_failures
passed tests.test_key_endpoint_failure.OtherFailureWordingTest.test_existing_redaction_stays_in_force_for_other_failures (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000825, "status": "passed", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_existing_redaction_stays_in_force_for_other_failures", "type": "test_finish"}
running tests.test_key_endpoint_failure.UnusableAddressTest.test_a_present_key_with_an_unusable_address_explains_the_pair
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_a_present_key_with_an_unusable_address_explains_the_pair", "type": "test_start"}
passed tests.test_key_endpoint_failure.UnusableAddressTest.test_a_present_key_with_an_unusable_address_explains_the_pair (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001962, "status": "passed", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_a_present_key_with_an_unusable_address_explains_the_pair", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_a_stored_empty_address_is_not_reported_as_no_model", "type": "test_start"}
running tests.test_key_endpoint_failure.UnusableAddressTest.test_a_stored_empty_address_is_not_reported_as_no_model
passed tests.test_key_endpoint_failure.UnusableAddressTest.test_a_stored_empty_address_is_not_reported_as_no_model (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003028, "status": "passed", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_a_stored_empty_address_is_not_reported_as_no_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_an_absent_or_malformed_address_is_not_reported_as_no_model", "type": "test_start"}
running tests.test_key_endpoint_failure.UnusableAddressTest.test_an_absent_or_malformed_address_is_not_reported_as_no_model
passed tests.test_key_endpoint_failure.UnusableAddressTest.test_an_absent_or_malformed_address_is_not_reported_as_no_model (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001609, "status": "passed", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_an_absent_or_malformed_address_is_not_reported_as_no_model", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_description_names_local_installation_not_deployment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_description_names_local_installation_not_deployment", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_description_names_local_installation_not_deployment (0.029s)
FORGEL_TEST_EVENT {"duration": 0.02923, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_description_names_local_installation_not_deployment", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_report_includes_sandbox_checks_when_enabled", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_report_includes_sandbox_checks_when_enabled
passed tests.test_doctor.DoctorTest.test_doctor_report_includes_sandbox_checks_when_enabled (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052192, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_report_includes_sandbox_checks_when_enabled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_report_names_only_performed_checks_with_values", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_report_names_only_performed_checks_with_values
passed tests.test_doctor.DoctorTest.test_doctor_report_names_only_performed_checks_with_values (0.048s)
FORGEL_TEST_EVENT {"duration": 0.048072, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_report_names_only_performed_checks_with_values", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation
passed tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057489, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029085, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_wording_mentions_no_removed_capability
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_wording_mentions_no_removed_capability", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_wording_mentions_no_removed_capability (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001398, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_wording_mentions_no_removed_capability", "type": "test_finish"}
running tests.test_sqlite_requirement.ComparisonBoundaryTest.test_an_uncomparable_version_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_an_uncomparable_version_is_refused", "type": "test_start"}
passed tests.test_sqlite_requirement.ComparisonBoundaryTest.test_an_uncomparable_version_is_refused (0.000s)
running tests.test_sqlite_requirement.ComparisonBoundaryTest.test_both_comparison_cases_hold_regardless_of_the_host_library
FORGEL_TEST_EVENT {"duration": 0.000189, "status": "passed", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_an_uncomparable_version_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_both_comparison_cases_hold_regardless_of_the_host_library", "type": "test_start"}
passed tests.test_sqlite_requirement.ComparisonBoundaryTest.test_both_comparison_cases_hold_regardless_of_the_host_library (0.000s)
running tests.test_sqlite_requirement.ComparisonBoundaryTest.test_the_refusal_names_the_version_the_minimum_and_the_action
FORGEL_TEST_EVENT {"duration": 0.000344, "status": "passed", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_both_comparison_cases_hold_regardless_of_the_host_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_the_refusal_names_the_version_the_minimum_and_the_action", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_the_refusal_names_the_version_the_minimum_and_the_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_versions_compare_by_numeric_release_components", "type": "test_start"}
passed tests.test_sqlite_requirement.ComparisonBoundaryTest.test_the_refusal_names_the_version_the_minimum_and_the_action (0.000s)
running tests.test_sqlite_requirement.ComparisonBoundaryTest.test_versions_compare_by_numeric_release_components
passed tests.test_sqlite_requirement.ComparisonBoundaryTest.test_versions_compare_by_numeric_release_components (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000198, "status": "passed", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_versions_compare_by_numeric_release_components", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_a_compliant_library_passes_with_the_version_in_use", "type": "test_start"}
running tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_a_compliant_library_passes_with_the_version_in_use
passed tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_a_compliant_library_passes_with_the_version_in_use (0.038s)
FORGEL_TEST_EVENT {"duration": 0.038247, "status": "passed", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_a_compliant_library_passes_with_the_version_in_use", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_an_old_library_fails_the_report_without_touching_a_database", "type": "test_start"}
running tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_an_old_library_fails_the_report_without_touching_a_database
passed tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_an_old_library_fails_the_report_without_touching_a_database (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027854, "status": "passed", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_an_old_library_fails_the_report_without_touching_a_database", "type": "test_finish"}
running tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_newer_versions_with_more_digits_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_newer_versions_with_more_digits_pass", "type": "test_start"}
passed tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_newer_versions_with_more_digits_pass (0.083s)
FORGEL_TEST_EVENT {"duration": 0.083022, "status": "passed", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_newer_versions_with_more_digits_pass", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_the_report_runs_locally_on_an_old_library", "type": "test_start"}
running tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_the_report_runs_locally_on_an_old_library
passed tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_the_report_runs_locally_on_an_old_library (0.195s)
FORGEL_TEST_EVENT {"duration": 0.195485, "status": "passed", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_the_report_runs_locally_on_an_old_library", "type": "test_finish"}
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_a_compliant_library_carries_the_operation_out
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_a_compliant_library_carries_the_operation_out", "type": "test_start"}
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_a_compliant_library_carries_the_operation_out (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036038, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_a_compliant_library_carries_the_operation_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_an_old_library_refuses_work_before_any_database_exists", "type": "test_start"}
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_an_old_library_refuses_work_before_any_database_exists
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_an_old_library_refuses_work_before_any_database_exists (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001217, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_an_old_library_refuses_work_before_any_database_exists", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_flag_only_invocations_stay_available_on_an_old_library", "type": "test_start"}
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_flag_only_invocations_stay_available_on_an_old_library
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_flag_only_invocations_stay_available_on_an_old_library (0.088s)
FORGEL_TEST_EVENT {"duration": 0.088464, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_flag_only_invocations_stay_available_on_an_old_library", "type": "test_finish"}
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_starting_the_background_service_is_refused_before_it_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_starting_the_background_service_is_refused_before_it_runs", "type": "test_start"}
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_starting_the_background_service_is_refused_before_it_runs (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034329, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_starting_the_background_service_is_refused_before_it_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_identity_report_stays_available_on_an_old_library", "type": "test_start"}
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_identity_report_stays_available_on_an_old_library
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_identity_report_stays_available_on_an_old_library (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002032, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_identity_report_stays_available_on_an_old_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_ledger_refuses_to_create_or_open_a_database", "type": "test_start"}
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_ledger_refuses_to_create_or_open_a_database
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_ledger_refuses_to_create_or_open_a_database (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00089, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_ledger_refuses_to_create_or_open_a_database", "type": "test_finish"}
running tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_a_relayed_operation_surfaces_the_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_a_relayed_operation_surfaces_the_refusal", "type": "test_start"}
passed tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_a_relayed_operation_surfaces_the_refusal (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003752, "status": "passed", "test": "tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_a_relayed_operation_surfaces_the_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_the_invoking_command_surface_surfaces_the_same_refusal", "type": "test_start"}
running tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_the_invoking_command_surface_surfaces_the_same_refusal
passed tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_the_invoking_command_surface_surfaces_the_same_refusal (0.044s)
FORGEL_TEST_EVENT {"duration": 0.044327, "status": "passed", "test": "tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_the_invoking_command_surface_surfaces_the_same_refusal", "type": "test_finish"}
running tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_remote_daemon_is_reached_before_any_local_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_remote_daemon_is_reached_before_any_local_refusal", "type": "test_start"}
passed tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_remote_daemon_is_reached_before_any_local_refusal (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062095, "status": "passed", "test": "tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_remote_daemon_is_reached_before_any_local_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_running_daemon_serves_a_client_with_an_old_local_library", "type": "test_start"}
running tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_running_daemon_serves_a_client_with_an_old_local_library
passed tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_running_daemon_serves_a_client_with_an_old_local_library (0.887s)
FORGEL_TEST_EVENT {"duration": 0.887449, "status": "passed", "test": "tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_running_daemon_serves_a_client_with_an_old_local_library", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer (0.058s)
FORGEL_TEST_EVENT {"duration": 0.05798, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_key_endpoint_failure_reaches_the_task_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_key_endpoint_failure_reaches_the_task_outcome", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_key_endpoint_failure_reaches_the_task_outcome (1.431s)
FORGEL_TEST_EVENT {"duration": 1.431058, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_key_endpoint_failure_reaches_the_task_outcome", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_key_endpoint_failure_reaches_a_failed_client_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_key_endpoint_failure_reaches_a_failed_client_operation", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_key_endpoint_failure_reaches_a_failed_client_operation (0.590s)
FORGEL_TEST_EVENT {"duration": 0.59005, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_key_endpoint_failure_reaches_a_failed_client_operation", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (1.057s)
FORGEL_TEST_EVENT {"duration": 1.056813, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023462, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000189, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (91.294s)
FORGEL_TEST_EVENT {"duration": 91.294362, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}

----------------------------------------------------------------------
Ran 54 tests in 97.474s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 54, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
