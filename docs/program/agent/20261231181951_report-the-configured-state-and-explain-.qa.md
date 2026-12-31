# Task QA: Report the configured state and explain a broken key/endpoint pair from a real model call

- Task: `20261231181951_report-the-configured-state-and-explain-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-31T20:06:19+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_configuration_state tests.test_key_endpoint_failure tests.test_doctor tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer tests.test_coding_agent.CodingAgentTest.test_a_key_endpoint_failure_reaches_the_task_outcome tests.test_daemon_api.ContractBehaviourTest.test_a_key_endpoint_failure_reaches_a_failed_client_operation tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result tests.test_daemon_api.ContractSchemaTest tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_environment_address_names_the_address
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_environment_address_names_the_address", "type": "test_start"}
passed tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_environment_address_names_the_address (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00138, "status": "passed", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_environment_address_names_the_address", "type": "test_finish"}
running tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_model_name_names_the_name
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_model_name_names_the_name", "type": "test_start"}
passed tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_model_name_names_the_name (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000714, "status": "passed", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_model_name_names_the_name", "type": "test_finish"}
running tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_stored_address_names_the_address
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_stored_address_names_the_address", "type": "test_start"}
passed tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_stored_address_names_the_address (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001256, "status": "passed", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_a_key_with_an_unusable_stored_address_names_the_address", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_key_present_is_configured_without_a_model_call", "type": "test_start"}
running tests.test_configuration_state.ConfiguredStateReportTest.test_key_present_is_configured_without_a_model_call
passed tests.test_configuration_state.ConfiguredStateReportTest.test_key_present_is_configured_without_a_model_call (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001412, "status": "passed", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_key_present_is_configured_without_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_no_model_key_is_unconfigured_and_names_only_the_key", "type": "test_start"}
running tests.test_configuration_state.ConfiguredStateReportTest.test_no_model_key_is_unconfigured_and_names_only_the_key
passed tests.test_configuration_state.ConfiguredStateReportTest.test_no_model_key_is_unconfigured_and_names_only_the_key (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000681, "status": "passed", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_no_model_key_is_unconfigured_and_names_only_the_key", "type": "test_finish"}
running tests.test_configuration_state.ConfiguredStateReportTest.test_secret_value_never_appears_in_the_report
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_secret_value_never_appears_in_the_report", "type": "test_start"}
passed tests.test_configuration_state.ConfiguredStateReportTest.test_secret_value_never_appears_in_the_report (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000675, "status": "passed", "test": "tests.test_configuration_state.ConfiguredStateReportTest.test_secret_value_never_appears_in_the_report", "type": "test_finish"}
running tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_names_an_unusable_address_as_the_missing_part
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_names_an_unusable_address_as_the_missing_part", "type": "test_start"}
passed tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_names_an_unusable_address_as_the_missing_part (0.208s)
FORGEL_TEST_EVENT {"duration": 0.207933, "status": "passed", "test": "tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_names_an_unusable_address_as_the_missing_part", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_a_configured_engine_agreeing_with_the_report", "type": "test_start"}
running tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_a_configured_engine_agreeing_with_the_report
passed tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_a_configured_engine_agreeing_with_the_report (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037859, "status": "passed", "test": "tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_a_configured_engine_agreeing_with_the_report", "type": "test_finish"}
running tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_unconfigured_with_the_same_missing_setting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_unconfigured_with_the_same_missing_setting", "type": "test_start"}
passed tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_unconfigured_with_the_same_missing_setting (0.040s)
FORGEL_TEST_EVENT {"duration": 0.039975, "status": "passed", "test": "tests.test_configuration_state.DiagnosticAgreementTest.test_doctor_reports_unconfigured_with_the_same_missing_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.SettingsStateOperationTest.test_a_secret_value_never_appears_in_the_answer_or_frames", "type": "test_start"}
running tests.test_configuration_state.SettingsStateOperationTest.test_a_secret_value_never_appears_in_the_answer_or_frames
passed tests.test_configuration_state.SettingsStateOperationTest.test_a_secret_value_never_appears_in_the_answer_or_frames (0.073s)
FORGEL_TEST_EVENT {"duration": 0.073455, "status": "passed", "test": "tests.test_configuration_state.SettingsStateOperationTest.test_a_secret_value_never_appears_in_the_answer_or_frames", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_configuration_state.SettingsStateOperationTest.test_the_configured_state_is_reported_locally_and_remotely", "type": "test_start"}
running tests.test_configuration_state.SettingsStateOperationTest.test_the_configured_state_is_reported_locally_and_remotely
passed tests.test_configuration_state.SettingsStateOperationTest.test_the_configured_state_is_reported_locally_and_remotely (0.084s)
FORGEL_TEST_EVENT {"duration": 0.083869, "status": "passed", "test": "tests.test_configuration_state.SettingsStateOperationTest.test_the_configured_state_is_reported_locally_and_remotely", "type": "test_finish"}
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_address_serving_no_model_is_explained
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_address_serving_no_model_is_explained", "type": "test_start"}
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_address_serving_no_model_is_explained (0.035s)
FORGEL_TEST_EVENT {"duration": 0.035272, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_address_serving_no_model_is_explained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_credential_refusal_is_explained_and_attempted_once", "type": "test_start"}
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_credential_refusal_is_explained_and_attempted_once
FORGEL_TEST_EVENT {"duration": 0.013385, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_credential_refusal_is_explained_and_attempted_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_corrected_pair_reaches_the_model_after_a_failure", "type": "test_start"}
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_credential_refusal_is_explained_and_attempted_once (0.013s)
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_corrected_pair_reaches_the_model_after_a_failure
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 401: 'Unauthorized'>
  _warnings.warn(self.warn_message, ResourceWarning)
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_corrected_pair_reaches_the_model_after_a_failure (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014409, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_corrected_pair_reaches_the_model_after_a_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_key_never_appears_when_the_address_contains_it", "type": "test_start"}
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_key_never_appears_when_the_address_contains_it
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_key_never_appears_when_the_address_contains_it (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012821, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_key_never_appears_when_the_address_contains_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_streamed_request_explains_the_broken_pair_once", "type": "test_start"}
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_streamed_request_explains_the_broken_pair_once
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_streamed_request_explains_the_broken_pair_once (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013932, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_streamed_request_explains_the_broken_pair_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_bad_request_keeps_its_single_attempt_and_wording", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000331, "status": "passed", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_bad_request_keeps_its_single_attempt_and_wording", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_temporary_service_failure_keeps_its_retries_and_wording", "type": "test_start"}
running tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_bad_request_keeps_its_single_attempt_and_wording
passed tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_bad_request_keeps_its_single_attempt_and_wording (0.000s)
running tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_temporary_service_failure_keeps_its_retries_and_wording
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 503: 'Unavailable'>
  _warnings.warn(self.warn_message, ResourceWarning)
passed tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_temporary_service_failure_keeps_its_retries_and_wording (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001152, "status": "passed", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_temporary_service_failure_keeps_its_retries_and_wording", "type": "test_finish"}
running tests.test_key_endpoint_failure.OtherFailureWordingTest.test_existing_redaction_stays_in_force_for_other_failures
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_existing_redaction_stays_in_force_for_other_failures", "type": "test_start"}
passed tests.test_key_endpoint_failure.OtherFailureWordingTest.test_existing_redaction_stays_in_force_for_other_failures (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000873, "status": "passed", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_existing_redaction_stays_in_force_for_other_failures", "type": "test_finish"}
running tests.test_key_endpoint_failure.UnusableAddressTest.test_a_present_key_with_an_unusable_address_explains_the_pair
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_a_present_key_with_an_unusable_address_explains_the_pair", "type": "test_start"}
passed tests.test_key_endpoint_failure.UnusableAddressTest.test_a_present_key_with_an_unusable_address_explains_the_pair (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00126, "status": "passed", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_a_present_key_with_an_unusable_address_explains_the_pair", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_a_stored_empty_address_is_not_reported_as_no_model", "type": "test_start"}
running tests.test_key_endpoint_failure.UnusableAddressTest.test_a_stored_empty_address_is_not_reported_as_no_model
passed tests.test_key_endpoint_failure.UnusableAddressTest.test_a_stored_empty_address_is_not_reported_as_no_model (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001839, "status": "passed", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_a_stored_empty_address_is_not_reported_as_no_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_an_absent_or_malformed_address_is_not_reported_as_no_model", "type": "test_start"}
running tests.test_key_endpoint_failure.UnusableAddressTest.test_an_absent_or_malformed_address_is_not_reported_as_no_model
passed tests.test_key_endpoint_failure.UnusableAddressTest.test_an_absent_or_malformed_address_is_not_reported_as_no_model (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001021, "status": "passed", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_an_absent_or_malformed_address_is_not_reported_as_no_model", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_description_names_local_installation_not_deployment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_description_names_local_installation_not_deployment", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_description_names_local_installation_not_deployment (0.013s)
running tests.test_doctor.DoctorTest.test_doctor_report_includes_sandbox_checks_when_enabled
FORGEL_TEST_EVENT {"duration": 0.012849, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_description_names_local_installation_not_deployment", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_report_includes_sandbox_checks_when_enabled", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_report_includes_sandbox_checks_when_enabled (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034073, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_report_includes_sandbox_checks_when_enabled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_report_names_only_performed_checks_with_values", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_report_names_only_performed_checks_with_values
passed tests.test_doctor.DoctorTest.test_doctor_report_names_only_performed_checks_with_values (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031033, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_report_names_only_performed_checks_with_values", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation
passed tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation (0.033s)
FORGEL_TEST_EVENT {"duration": 0.032976, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings
passed tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025244, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_wording_mentions_no_removed_capability", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_wording_mentions_no_removed_capability
passed tests.test_doctor.DoctorTest.test_doctor_wording_mentions_no_removed_capability (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001205, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_wording_mentions_no_removed_capability", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038946, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_key_endpoint_failure_reaches_the_task_outcome", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_key_endpoint_failure_reaches_the_task_outcome
passed tests.test_coding_agent.CodingAgentTest.test_a_key_endpoint_failure_reaches_the_task_outcome (0.613s)
FORGEL_TEST_EVENT {"duration": 0.61328, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_key_endpoint_failure_reaches_the_task_outcome", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_key_endpoint_failure_reaches_a_failed_client_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_key_endpoint_failure_reaches_a_failed_client_operation", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_key_endpoint_failure_reaches_a_failed_client_operation (0.308s)
FORGEL_TEST_EVENT {"duration": 0.307993, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_key_endpoint_failure_reaches_a_failed_client_operation", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/argparse.py:1676: ResourceWarning: unclosed <socket.socket [closed] fd=4, family=2, type=1, proto=6>
  long_option_strings.append(option_string)
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 404: 'Not Found'>
  _warnings.warn(self.warn_message, ResourceWarning)
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/argparse.py:1676: ResourceWarning: unclosed <socket.socket [closed] fd=6, family=2, type=1, proto=6>
  long_option_strings.append(option_string)
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 401: 'Unauthorized'>
  _warnings.warn(self.warn_message, ResourceWarning)
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/argparse.py:1676: ResourceWarning: unclosed <socket.socket [closed] fd=7, family=2, type=1, proto=6>
  long_option_strings.append(option_string)
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 400: 'Bad Request'>
  _warnings.warn(self.warn_message, ResourceWarning)
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 503: 'Unavailable'>
  _warnings.warn(self.warn_message, ResourceWarning)
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/argparse.py:1676: ResourceWarning: unclosed <socket.socket [closed] fd=24, family=2, type=1, proto=6>
  long_option_strings.append(option_string)
ResourceWarning: Enable tracemalloc to get the object allocation traceback
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.646s)
FORGEL_TEST_EVENT {"duration": 0.646311, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013841, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
FORGEL_TEST_EVENT {"duration": 0.000156, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (31.818s)
FORGEL_TEST_EVENT {"duration": 31.818182, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}

----------------------------------------------------------------------
Ran 36 tests in 34.126s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 36, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
