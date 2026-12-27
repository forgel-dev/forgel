# Task QA: Ship the SDK with the Forgel Code installer

- Task: `20261226223742_ship-the-sdk-with-the-forgel-code-instal`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-27T04:14:10+00:00

## Checks

- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ python3 -m unittest tests.test_install_sdk tests.test_install
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_install_sdk.SdkInstallationTest.test_client_only_places_client_and_sdk_and_no_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_client_only_places_client_and_sdk_and_no_engine", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_client_only_places_client_and_sdk_and_no_engine (3.827s)
FORGEL_TEST_EVENT {"duration": 3.827357, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_client_only_places_client_and_sdk_and_no_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_combined_install_places_sdk_in_the_shared_environment", "type": "test_start"}
running tests.test_install_sdk.SdkInstallationTest.test_combined_install_places_sdk_in_the_shared_environment
passed tests.test_install_sdk.SdkInstallationTest.test_combined_install_places_sdk_in_the_shared_environment (4.447s)
FORGEL_TEST_EVENT {"duration": 4.447222, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_combined_install_places_sdk_in_the_shared_environment", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_failed_placement_after_an_engine_replacement_restores_previous_sdk
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_failed_placement_after_an_engine_replacement_restores_previous_sdk", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_failed_placement_after_an_engine_replacement_restores_previous_sdk (7.829s)
FORGEL_TEST_EVENT {"duration": 7.828632, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_failed_placement_after_an_engine_replacement_restores_previous_sdk", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_failed_placement_restores_the_previous_client_and_sdk
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_failed_placement_restores_the_previous_client_and_sdk", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_failed_placement_restores_the_previous_client_and_sdk (7.434s)
FORGEL_TEST_EVENT {"duration": 7.433579, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_failed_placement_restores_the_previous_client_and_sdk", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_local_sdk_copy_installs_with_no_network_access
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_local_sdk_copy_installs_with_no_network_access", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_local_sdk_copy_installs_with_no_network_access (4.242s)
FORGEL_TEST_EVENT {"duration": 4.242122, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_local_sdk_copy_installs_with_no_network_access", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_local_sdk_source_directory_installs_offline
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_local_sdk_source_directory_installs_offline", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_local_sdk_source_directory_installs_offline (3.775s)
FORGEL_TEST_EVENT {"duration": 3.774608, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_local_sdk_source_directory_installs_offline", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_removing_a_client_installed_alone_removes_sdk_with_its_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_removing_a_client_installed_alone_removes_sdk_with_its_environment", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_removing_a_client_installed_alone_removes_sdk_with_its_environment (3.602s)
FORGEL_TEST_EVENT {"duration": 3.602378, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_removing_a_client_installed_alone_removes_sdk_with_its_environment", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_removing_a_combined_client_keeps_the_engine_working
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_removing_a_combined_client_keeps_the_engine_working", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_removing_a_combined_client_keeps_the_engine_working (4.366s)
FORGEL_TEST_EVENT {"duration": 4.366257, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_removing_a_combined_client_keeps_the_engine_working", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_repeat_keeps_one_sdk_and_update_replaces_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_repeat_keeps_one_sdk_and_update_replaces_it", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_repeat_keeps_one_sdk_and_update_replaces_it (12.406s)
FORGEL_TEST_EVENT {"duration": 12.405759, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_repeat_keeps_one_sdk_and_update_replaces_it", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_sdk_comes_from_the_released_source_not_a_default_branch
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_sdk_comes_from_the_released_source_not_a_default_branch", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_sdk_comes_from_the_released_source_not_a_default_branch (4.111s)
FORGEL_TEST_EVENT {"duration": 4.110533, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_sdk_comes_from_the_released_source_not_a_default_branch", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_the_installed_client_resolves_sdk_only_from_the_owned_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_the_installed_client_resolves_sdk_only_from_the_owned_environment", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_the_installed_client_resolves_sdk_only_from_the_owned_environment (4.413s)
FORGEL_TEST_EVENT {"duration": 4.412836, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_the_installed_client_resolves_sdk_only_from_the_owned_environment", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_unobtainable_sdk_fails_and_keeps_the_previous_installation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_unobtainable_sdk_fails_and_keeps_the_previous_installation", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_unobtainable_sdk_fails_and_keeps_the_previous_installation (5.339s)
FORGEL_TEST_EVENT {"duration": 5.339148, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_unobtainable_sdk_fails_and_keeps_the_previous_installation", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_unsatisfying_sdk_fails_and_keeps_the_previous_installation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_unsatisfying_sdk_fails_and_keeps_the_previous_installation", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_unsatisfying_sdk_fails_and_keeps_the_previous_installation (5.955s)
FORGEL_TEST_EVENT {"duration": 5.954965, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_unsatisfying_sdk_fails_and_keeps_the_previous_installation", "type": "test_finish"}
running tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent", "type": "test_start"}
passed tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070352, "status": "passed", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent", "type": "test_finish"}
running tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker", "type": "test_start"}
passed tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker (0.047s)
FORGEL_TEST_EVENT {"duration": 0.046584, "status": "passed", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker", "type": "test_finish"}
running tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block", "type": "test_start"}
passed tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block (0.047s)
FORGEL_TEST_EVENT {"duration": 0.047231, "status": "passed", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block", "type": "test_finish"}
running tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged", "type": "test_start"}
passed tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged (0.037s)
FORGEL_TEST_EVENT {"duration": 0.037194, "status": "passed", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged", "type": "test_finish"}
running tests.test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed", "type": "test_start"}
passed tests.test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed (4.459s)
FORGEL_TEST_EVENT {"duration": 4.459261, "status": "passed", "test": "tests.test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed", "type": "test_finish"}
running tests.test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry", "type": "test_start"}
passed tests.test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry (3.833s)
FORGEL_TEST_EVENT {"duration": 3.833304, "status": "passed", "test": "tests.test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry", "type": "test_finish"}
running tests.test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded", "type": "test_start"}
passed tests.test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded (6.926s)
FORGEL_TEST_EVENT {"duration": 6.92592, "status": "passed", "test": "tests.test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded", "type": "test_finish"}
running tests.test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry", "type": "test_start"}
passed tests.test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry (4.124s)
FORGEL_TEST_EVENT {"duration": 4.124217, "status": "passed", "test": "tests.test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry", "type": "test_finish"}
running tests.test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success", "type": "test_start"}
passed tests.test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success (4.907s)
FORGEL_TEST_EVENT {"duration": 4.90728, "status": "passed", "test": "tests.test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success", "type": "test_finish"}
running tests.test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success", "type": "test_start"}
passed tests.test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success (4.880s)
FORGEL_TEST_EVENT {"duration": 4.879839, "status": "passed", "test": "tests.test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success", "type": "test_finish"}
running tests.test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout", "type": "test_start"}
passed tests.test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007295, "status": "passed", "test": "tests.test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path", "type": "test_start"}
running tests.test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path
passed tests.test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path (4.227s)
FORGEL_TEST_EVENT {"duration": 4.227411, "status": "passed", "test": "tests.test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path", "type": "test_finish"}
running tests.test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too", "type": "test_start"}
passed tests.test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too (3.972s)
FORGEL_TEST_EVENT {"duration": 3.971906, "status": "passed", "test": "tests.test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too", "type": "test_finish"}
running tests.test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched", "type": "test_start"}
passed tests.test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched (3.870s)
FORGEL_TEST_EVENT {"duration": 3.870052, "status": "passed", "test": "tests.test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched", "type": "test_finish"}
running tests.test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories", "type": "test_start"}
passed tests.test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002226, "status": "passed", "test": "tests.test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile", "type": "test_start"}
running tests.test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile
passed tests.test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile (8.100s)
FORGEL_TEST_EVENT {"duration": 8.100173, "status": "passed", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile", "type": "test_finish"}
running tests.test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable", "type": "test_start"}
passed tests.test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable (8.072s)
FORGEL_TEST_EVENT {"duration": 8.071674, "status": "passed", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable", "type": "test_finish"}
running tests.test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable", "type": "test_start"}
passed tests.test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable (7.958s)
FORGEL_TEST_EVENT {"duration": 7.9585, "status": "passed", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable", "type": "test_finish"}
running tests.test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines", "type": "test_start"}
passed tests.test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines (8.003s)
FORGEL_TEST_EVENT {"duration": 8.003063, "status": "passed", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once (0.048s)
FORGEL_TEST_EVENT {"duration": 0.0484, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021742, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left (3.922s)
FORGEL_TEST_EVENT {"duration": 3.922202, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045247, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed (4.376s)
FORGEL_TEST_EVENT {"duration": 4.376133, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017534, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045259, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile", "type": "test_finish"}
running tests.test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists", "type": "test_start"}
passed tests.test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists (4.197s)
FORGEL_TEST_EVENT {"duration": 4.196909, "status": "passed", "test": "tests.test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists", "type": "test_finish"}
running tests.test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile", "type": "test_start"}
passed tests.test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile (4.137s)
FORGEL_TEST_EVENT {"duration": 4.13722, "status": "passed", "test": "tests.test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile", "type": "test_finish"}
running tests.test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns", "type": "test_start"}
passed tests.test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns (4.437s)
FORGEL_TEST_EVENT {"duration": 4.436562, "status": "passed", "test": "tests.test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns", "type": "test_finish"}
running tests.test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc", "type": "test_start"}
passed tests.test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc (4.859s)
FORGEL_TEST_EVENT {"duration": 4.85926, "status": "passed", "test": "tests.test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc", "type": "test_finish"}
running tests.test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc", "type": "test_start"}
passed tests.test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc (4.675s)
FORGEL_TEST_EVENT {"duration": 4.674688, "status": "passed", "test": "tests.test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc", "type": "test_finish"}
running tests.test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path", "type": "test_start"}
passed tests.test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path (3.810s)
FORGEL_TEST_EVENT {"duration": 3.810329, "status": "passed", "test": "tests.test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path", "type": "test_finish"}
running tests.test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced", "type": "test_start"}
passed tests.test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced (4.301s)
FORGEL_TEST_EVENT {"duration": 4.30109, "status": "passed", "test": "tests.test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced", "type": "test_finish"}
running tests.test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory", "type": "test_start"}
passed tests.test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory (4.521s)
FORGEL_TEST_EVENT {"duration": 4.5215, "status": "passed", "test": "tests.test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory", "type": "test_finish"}
running tests.test_install.InstallerTest.test_install_exits_zero_and_prints_the_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_install_exits_zero_and_prints_the_version", "type": "test_start"}
passed tests.test_install.InstallerTest.test_install_exits_zero_and_prints_the_version (0.002s)
running tests.test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check
FORGEL_TEST_EVENT {"duration": 0.002132, "status": "passed", "test": "tests.test_install.InstallerTest.test_install_exits_zero_and_prints_the_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check", "type": "test_start"}
passed tests.test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check (0.002s)
running tests.test_install.InstallerTest.test_launcher_prints_the_installed_version
FORGEL_TEST_EVENT {"duration": 0.001704, "status": "passed", "test": "tests.test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_launcher_prints_the_installed_version", "type": "test_start"}
passed tests.test_install.InstallerTest.test_launcher_prints_the_installed_version (0.125s)
FORGEL_TEST_EVENT {"duration": 0.125418, "status": "passed", "test": "tests.test_install.InstallerTest.test_launcher_prints_the_installed_version", "type": "test_finish"}
running tests.test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install", "type": "test_start"}
passed tests.test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015867, "status": "passed", "test": "tests.test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install", "type": "test_finish"}
running tests.test_install.InstallerTest.test_missing_interpreter_fails_with_a_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_missing_interpreter_fails_with_a_message", "type": "test_start"}
passed tests.test_install.InstallerTest.test_missing_interpreter_fails_with_a_message (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019558, "status": "passed", "test": "tests.test_install.InstallerTest.test_missing_interpreter_fails_with_a_message", "type": "test_finish"}
running tests.test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin", "type": "test_start"}
passed tests.test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin (4.442s)
FORGEL_TEST_EVENT {"duration": 4.441894, "status": "passed", "test": "tests.test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin", "type": "test_finish"}
running tests.test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin", "type": "test_start"}
passed tests.test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin (4.500s)
FORGEL_TEST_EVENT {"duration": 4.499647, "status": "passed", "test": "tests.test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin", "type": "test_finish"}
running tests.test_install.InstallerTest.test_profile_gets_one_marked_path_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_profile_gets_one_marked_path_block", "type": "test_start"}
passed tests.test_install.InstallerTest.test_profile_gets_one_marked_path_block (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002192, "status": "passed", "test": "tests.test_install.InstallerTest.test_profile_gets_one_marked_path_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification", "type": "test_start"}
running tests.test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification
passed tests.test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification (3.803s)
FORGEL_TEST_EVENT {"duration": 3.80338, "status": "passed", "test": "tests.test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification", "type": "test_finish"}
running tests.test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry", "type": "test_start"}
passed tests.test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry (8.290s)
FORGEL_TEST_EVENT {"duration": 8.29017, "status": "passed", "test": "tests.test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry", "type": "test_finish"}
running tests.test_install.InstallerTest.test_script_is_executable_and_parses_with_sh
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_script_is_executable_and_parses_with_sh", "type": "test_start"}
passed tests.test_install.InstallerTest.test_script_is_executable_and_parses_with_sh (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015943, "status": "passed", "test": "tests.test_install.InstallerTest.test_script_is_executable_and_parses_with_sh", "type": "test_finish"}
running tests.test_install.InstallerTest.test_second_run_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_second_run_is_idempotent", "type": "test_start"}
passed tests.test_install.InstallerTest.test_second_run_is_idempotent (8.166s)
FORGEL_TEST_EVENT {"duration": 8.166063, "status": "passed", "test": "tests.test_install.InstallerTest.test_second_run_is_idempotent", "type": "test_finish"}
running tests.test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent", "type": "test_start"}
passed tests.test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent (0.252s)
FORGEL_TEST_EVENT {"duration": 0.252139, "status": "passed", "test": "tests.test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent", "type": "test_finish"}
running tests.test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile", "type": "test_start"}
passed tests.test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile (4.433s)
FORGEL_TEST_EVENT {"duration": 4.433165, "status": "passed", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile", "type": "test_finish"}
running tests.test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile", "type": "test_start"}
passed tests.test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile (4.455s)
FORGEL_TEST_EVENT {"duration": 4.454774, "status": "passed", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_removes_everything", "type": "test_start"}
running tests.test_install.InstallerUninstallTest.test_uninstall_removes_everything
passed tests.test_install.InstallerUninstallTest.test_uninstall_removes_everything (4.328s)
FORGEL_TEST_EVENT {"duration": 4.327804, "status": "passed", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_removes_everything", "type": "test_finish"}
running tests.test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc", "type": "test_start"}
passed tests.test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc (0.043s)
FORGEL_TEST_EVENT {"duration": 0.043449, "status": "passed", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc", "type": "test_finish"}
running tests.test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported", "type": "test_start"}
passed tests.test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported (4.883s)
FORGEL_TEST_EVENT {"duration": 4.883108, "status": "passed", "test": "tests.test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported", "type": "test_finish"}
running tests.test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version", "type": "test_start"}
passed tests.test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version (0.356s)
FORGEL_TEST_EVENT {"duration": 0.355526, "status": "passed", "test": "tests.test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.PlainPipInstallTest.test_install_exits_zero", "type": "test_start"}
running tests.test_install.PlainPipInstallTest.test_install_exits_zero
passed tests.test_install.PlainPipInstallTest.test_install_exits_zero (0.000s)
running tests.test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_install.PlainPipInstallTest.test_install_exits_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements", "type": "test_start"}
passed tests.test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000784, "status": "passed", "test": "tests.test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version", "type": "test_start"}
running tests.test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version
passed tests.test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104003, "status": "passed", "test": "tests.test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version", "type": "test_finish"}

----------------------------------------------------------------------
Ran 69 tests in 238.032s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 69, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
