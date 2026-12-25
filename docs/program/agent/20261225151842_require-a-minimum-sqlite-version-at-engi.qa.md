# Task QA: Require a minimum SQLite version at engine start and in the doctor

- Task: `20261225151842_require-a-minimum-sqlite-version-at-engi`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-25T15:30:10+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=daemon_lifecycle python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... passed in 2.710s
FORGEL_TEST_EVENT {"duration": 2.710413, "status": "passed", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_finish"}
=== DAEMON API E2E ===
PASS the daemon life cycle stays direct while every project and state operation returns its documented result
PASS structured progress events were produced for every scenario and none was lost
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 1, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_sqlite_requirement tests.test_doctor tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_sqlite_requirement.ComparisonBoundaryTest.test_an_uncomparable_version_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_an_uncomparable_version_is_refused", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000253, "status": "passed", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_an_uncomparable_version_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_both_comparison_cases_hold_regardless_of_the_host_library", "type": "test_start"}
passed tests.test_sqlite_requirement.ComparisonBoundaryTest.test_an_uncomparable_version_is_refused (0.000s)
running tests.test_sqlite_requirement.ComparisonBoundaryTest.test_both_comparison_cases_hold_regardless_of_the_host_library
passed tests.test_sqlite_requirement.ComparisonBoundaryTest.test_both_comparison_cases_hold_regardless_of_the_host_library (0.000s)
running tests.test_sqlite_requirement.ComparisonBoundaryTest.test_the_refusal_names_the_version_the_minimum_and_the_action
FORGEL_TEST_EVENT {"duration": 0.000462, "status": "passed", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_both_comparison_cases_hold_regardless_of_the_host_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_the_refusal_names_the_version_the_minimum_and_the_action", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.7e-05, "status": "passed", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_the_refusal_names_the_version_the_minimum_and_the_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_versions_compare_by_numeric_release_components", "type": "test_start"}
passed tests.test_sqlite_requirement.ComparisonBoundaryTest.test_the_refusal_names_the_version_the_minimum_and_the_action (0.000s)
running tests.test_sqlite_requirement.ComparisonBoundaryTest.test_versions_compare_by_numeric_release_components
passed tests.test_sqlite_requirement.ComparisonBoundaryTest.test_versions_compare_by_numeric_release_components (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000174, "status": "passed", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_versions_compare_by_numeric_release_components", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_a_compliant_library_passes_with_the_version_in_use", "type": "test_start"}
running tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_a_compliant_library_passes_with_the_version_in_use
passed tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_a_compliant_library_passes_with_the_version_in_use (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021961, "status": "passed", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_a_compliant_library_passes_with_the_version_in_use", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_an_old_library_fails_the_report_without_touching_a_database", "type": "test_start"}
running tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_an_old_library_fails_the_report_without_touching_a_database
passed tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_an_old_library_fails_the_report_without_touching_a_database (0.015s)
running tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_newer_versions_with_more_digits_pass
FORGEL_TEST_EVENT {"duration": 0.015436, "status": "passed", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_an_old_library_fails_the_report_without_touching_a_database", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_newer_versions_with_more_digits_pass", "type": "test_start"}
passed tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_newer_versions_with_more_digits_pass (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042264, "status": "passed", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_newer_versions_with_more_digits_pass", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_the_report_runs_locally_on_an_old_library", "type": "test_start"}
running tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_the_report_runs_locally_on_an_old_library
passed tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_the_report_runs_locally_on_an_old_library (0.023s)
FORGEL_TEST_EVENT {"duration": 0.02291, "status": "passed", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_the_report_runs_locally_on_an_old_library", "type": "test_finish"}
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_a_compliant_library_carries_the_operation_out
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_a_compliant_library_carries_the_operation_out", "type": "test_start"}
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_a_compliant_library_carries_the_operation_out (0.012s)
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_an_old_library_refuses_work_before_any_database_exists
FORGEL_TEST_EVENT {"duration": 0.012224, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_a_compliant_library_carries_the_operation_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_an_old_library_refuses_work_before_any_database_exists", "type": "test_start"}
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_an_old_library_refuses_work_before_any_database_exists (0.000s)
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_starting_the_background_service_is_refused_before_it_runs
FORGEL_TEST_EVENT {"duration": 0.000441, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_an_old_library_refuses_work_before_any_database_exists", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_starting_the_background_service_is_refused_before_it_runs", "type": "test_start"}
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_starting_the_background_service_is_refused_before_it_runs (0.008s)
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_identity_report_stays_available_on_an_old_library
FORGEL_TEST_EVENT {"duration": 0.007783, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_starting_the_background_service_is_refused_before_it_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_identity_report_stays_available_on_an_old_library", "type": "test_start"}
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_identity_report_stays_available_on_an_old_library (0.001s)
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_ledger_refuses_to_create_or_open_a_database
FORGEL_TEST_EVENT {"duration": 0.000839, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_identity_report_stays_available_on_an_old_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_ledger_refuses_to_create_or_open_a_database", "type": "test_start"}
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_ledger_refuses_to_create_or_open_a_database (0.000s)
running tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_a_relayed_operation_surfaces_the_refusal
FORGEL_TEST_EVENT {"duration": 0.000406, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_ledger_refuses_to_create_or_open_a_database", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_a_relayed_operation_surfaces_the_refusal", "type": "test_start"}
passed tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_a_relayed_operation_surfaces_the_refusal (0.001s)
running tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_the_invoking_command_surface_surfaces_the_same_refusal
FORGEL_TEST_EVENT {"duration": 0.00091, "status": "passed", "test": "tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_a_relayed_operation_surfaces_the_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_the_invoking_command_surface_surfaces_the_same_refusal", "type": "test_start"}
passed tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_the_invoking_command_surface_surfaces_the_same_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000401, "status": "passed", "test": "tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_the_invoking_command_surface_surfaces_the_same_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation
passed tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation (0.146s)
FORGEL_TEST_EVENT {"duration": 0.14636, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings
passed tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022838, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (27.557s)
FORGEL_TEST_EVENT {"duration": 27.556913, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}

----------------------------------------------------------------------
Ran 18 tests in 27.854s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 18, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
