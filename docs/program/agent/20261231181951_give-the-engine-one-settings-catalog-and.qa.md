# Task QA: Give the engine one settings catalog and a validated settings store

- Task: `20261231181951_give-the-engine-one-settings-catalog-and`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2027-01-01T04:01:38+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python -m unittest tests.test_settings_catalog tests.test_settings tests.test_config tests.test_config_store tests.test_secrets
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_settings_catalog.AliasAddressingTest.test_every_alias_resolves_to_its_own_setting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.AliasAddressingTest.test_every_alias_resolves_to_its_own_setting", "type": "test_start"}
passed tests.test_settings_catalog.AliasAddressingTest.test_every_alias_resolves_to_its_own_setting (0.002s)
running tests.test_settings_catalog.AliasAddressingTest.test_reading_through_an_alias_yields_the_same_setting
FORGEL_TEST_EVENT {"duration": 0.002235, "status": "passed", "test": "tests.test_settings_catalog.AliasAddressingTest.test_every_alias_resolves_to_its_own_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.AliasAddressingTest.test_reading_through_an_alias_yields_the_same_setting", "type": "test_start"}
passed tests.test_settings_catalog.AliasAddressingTest.test_reading_through_an_alias_yields_the_same_setting (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001283, "status": "passed", "test": "tests.test_settings_catalog.AliasAddressingTest.test_reading_through_an_alias_yields_the_same_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.AliasAddressingTest.test_writing_through_an_alias_stores_the_canonical_setting", "type": "test_start"}
running tests.test_settings_catalog.AliasAddressingTest.test_writing_through_an_alias_stores_the_canonical_setting
passed tests.test_settings_catalog.AliasAddressingTest.test_writing_through_an_alias_stores_the_canonical_setting (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002052, "status": "passed", "test": "tests.test_settings_catalog.AliasAddressingTest.test_writing_through_an_alias_stores_the_canonical_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_a_restart_setting_says_so_and_the_running_engine_keeps_its_value", "type": "test_start"}
running tests.test_settings_catalog.ApplyMarkerTest.test_a_restart_setting_says_so_and_the_running_engine_keeps_its_value
passed tests.test_settings_catalog.ApplyMarkerTest.test_a_restart_setting_says_so_and_the_running_engine_keeps_its_value (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005649, "status": "passed", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_a_restart_setting_says_so_and_the_running_engine_keeps_its_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_an_immediate_setting_changes_the_engine_without_a_restart", "type": "test_start"}
running tests.test_settings_catalog.ApplyMarkerTest.test_an_immediate_setting_changes_the_engine_without_a_restart
passed tests.test_settings_catalog.ApplyMarkerTest.test_an_immediate_setting_changes_the_engine_without_a_restart (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006529, "status": "passed", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_an_immediate_setting_changes_the_engine_without_a_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_the_restart_marker_matches_what_the_readers_re_read", "type": "test_start"}
running tests.test_settings_catalog.ApplyMarkerTest.test_the_restart_marker_matches_what_the_readers_re_read
passed tests.test_settings_catalog.ApplyMarkerTest.test_the_restart_marker_matches_what_the_readers_re_read (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000942, "status": "passed", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_the_restart_marker_matches_what_the_readers_re_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_bootstrap_and_connection_settings_are_not_settings", "type": "test_start"}
running tests.test_settings_catalog.CatalogBoundaryTest.test_bootstrap_and_connection_settings_are_not_settings
passed tests.test_settings_catalog.CatalogBoundaryTest.test_bootstrap_and_connection_settings_are_not_settings (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00018, "status": "passed", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_bootstrap_and_connection_settings_are_not_settings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_no_runtime_setting_is_read_outside_the_catalog", "type": "test_start"}
running tests.test_settings_catalog.CatalogBoundaryTest.test_no_runtime_setting_is_read_outside_the_catalog
passed tests.test_settings_catalog.CatalogBoundaryTest.test_no_runtime_setting_is_read_outside_the_catalog (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017034, "status": "passed", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_no_runtime_setting_is_read_outside_the_catalog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_test_only_markers_are_not_settings", "type": "test_start"}
running tests.test_settings_catalog.CatalogBoundaryTest.test_test_only_markers_are_not_settings
passed tests.test_settings_catalog.CatalogBoundaryTest.test_test_only_markers_are_not_settings (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000155, "status": "passed", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_test_only_markers_are_not_settings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_alias_is_a_distinct_environment_name", "type": "test_start"}
running tests.test_settings_catalog.CatalogShapeTest.test_every_alias_is_a_distinct_environment_name
passed tests.test_settings_catalog.CatalogShapeTest.test_every_alias_is_a_distinct_environment_name (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000601, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_alias_is_a_distinct_environment_name", "type": "test_finish"}
running tests.test_settings_catalog.CatalogShapeTest.test_every_declared_default_satisfies_its_own_rule
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_declared_default_satisfies_its_own_rule", "type": "test_start"}
passed tests.test_settings_catalog.CatalogShapeTest.test_every_declared_default_satisfies_its_own_rule (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001126, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_declared_default_satisfies_its_own_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_entry_carries_its_full_description", "type": "test_start"}
running tests.test_settings_catalog.CatalogShapeTest.test_every_entry_carries_its_full_description
passed tests.test_settings_catalog.CatalogShapeTest.test_every_entry_carries_its_full_description (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000831, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_entry_carries_its_full_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_no_two_entries_describe_the_same_setting", "type": "test_start"}
running tests.test_settings_catalog.CatalogShapeTest.test_no_two_entries_describe_the_same_setting
passed tests.test_settings_catalog.CatalogShapeTest.test_no_two_entries_describe_the_same_setting (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001253, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_no_two_entries_describe_the_same_setting", "type": "test_finish"}
running tests.test_settings_catalog.CatalogShapeTest.test_secret_settings_have_no_default_and_live_in_the_secret_store
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_secret_settings_have_no_default_and_live_in_the_secret_store", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000178, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_secret_settings_have_no_default_and_live_in_the_secret_store", "type": "test_finish"}
passed tests.test_settings_catalog.CatalogShapeTest.test_secret_settings_have_no_default_and_live_in_the_secret_store (0.000s)
running tests.test_settings_catalog.CatalogShapeTest.test_the_catalog_keeps_the_engine_defaults
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_the_catalog_keeps_the_engine_defaults", "type": "test_start"}
passed tests.test_settings_catalog.CatalogShapeTest.test_the_catalog_keeps_the_engine_defaults (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000465, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_the_catalog_keeps_the_engine_defaults", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_engine_configuration_written_by_an_older_install_loads", "type": "test_start"}
running tests.test_settings_catalog.InstalledConfigurationTest.test_engine_configuration_written_by_an_older_install_loads
passed tests.test_settings_catalog.InstalledConfigurationTest.test_engine_configuration_written_by_an_older_install_loads (0.003s)
running tests.test_settings_catalog.InstalledConfigurationTest.test_environment_values_keep_their_meaning
FORGEL_TEST_EVENT {"duration": 0.003369, "status": "passed", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_engine_configuration_written_by_an_older_install_loads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_environment_values_keep_their_meaning", "type": "test_start"}
passed tests.test_settings_catalog.InstalledConfigurationTest.test_environment_values_keep_their_meaning (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002364, "status": "passed", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_environment_values_keep_their_meaning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_invalid_environment_values_are_still_refused", "type": "test_start"}
running tests.test_settings_catalog.InstalledConfigurationTest.test_invalid_environment_values_are_still_refused
passed tests.test_settings_catalog.InstalledConfigurationTest.test_invalid_environment_values_are_still_refused (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005727, "status": "passed", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_invalid_environment_values_are_still_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_project_configuration_keeps_its_values_and_sources", "type": "test_start"}
running tests.test_settings_catalog.InstalledConfigurationTest.test_project_configuration_keeps_its_values_and_sources
passed tests.test_settings_catalog.InstalledConfigurationTest.test_project_configuration_keeps_its_values_and_sources (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015019, "status": "passed", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_project_configuration_keeps_its_values_and_sources", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_an_unrecognised_mode_is_read_as_auto", "type": "test_start"}
running tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_an_unrecognised_mode_is_read_as_auto
passed tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_an_unrecognised_mode_is_read_as_auto (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001117, "status": "passed", "test": "tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_an_unrecognised_mode_is_read_as_auto", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_malformed_or_negative_backoff_items_are_skipped", "type": "test_start"}
running tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_malformed_or_negative_backoff_items_are_skipped
passed tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_malformed_or_negative_backoff_items_are_skipped (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001076, "status": "passed", "test": "tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_malformed_or_negative_backoff_items_are_skipped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_out_of_range_or_malformed_retries_keep_their_reading", "type": "test_start"}
running tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_out_of_range_or_malformed_retries_keep_their_reading
passed tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_out_of_range_or_malformed_retries_keep_their_reading (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001332, "status": "passed", "test": "tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_out_of_range_or_malformed_retries_keep_their_reading", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_a_refused_value_never_repeats_the_secret", "type": "test_start"}
running tests.test_settings_catalog.SecretViewTest.test_a_refused_value_never_repeats_the_secret
passed tests.test_settings_catalog.SecretViewTest.test_a_refused_value_never_repeats_the_secret (0.001s)
running tests.test_settings_catalog.SecretViewTest.test_a_secret_lives_in_the_engine_secret_store
FORGEL_TEST_EVENT {"duration": 0.000856, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_a_refused_value_never_repeats_the_secret", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_a_secret_lives_in_the_engine_secret_store", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_a_secret_lives_in_the_engine_secret_store (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005228, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_a_secret_lives_in_the_engine_secret_store", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_an_empty_or_multiline_secret_is_refused", "type": "test_start"}
running tests.test_settings_catalog.SecretViewTest.test_an_empty_or_multiline_secret_is_refused
passed tests.test_settings_catalog.SecretViewTest.test_an_empty_or_multiline_secret_is_refused (0.001s)
running tests.test_settings_catalog.SecretViewTest.test_an_environment_secret_overrides_the_stored_one_masked
FORGEL_TEST_EVENT {"duration": 0.000992, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_an_empty_or_multiline_secret_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_an_environment_secret_overrides_the_stored_one_masked", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_an_environment_secret_overrides_the_stored_one_masked (0.002s)
running tests.test_settings_catalog.SecretViewTest.test_no_view_or_message_contains_the_secret_value
FORGEL_TEST_EVENT {"duration": 0.0022, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_an_environment_secret_overrides_the_stored_one_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_no_view_or_message_contains_the_secret_value", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_no_view_or_message_contains_the_secret_value (0.011s)
running tests.test_settings_catalog.SecretViewTest.test_removing_a_stored_secret_returns_to_environment_or_unset
FORGEL_TEST_EVENT {"duration": 0.01087, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_no_view_or_message_contains_the_secret_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_removing_a_stored_secret_returns_to_environment_or_unset", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_removing_a_stored_secret_returns_to_environment_or_unset (0.006s)
running tests.test_settings_catalog.SecretViewTest.test_secret_status_reports_presence_and_source_only
FORGEL_TEST_EVENT {"duration": 0.006492, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_removing_a_stored_secret_returns_to_environment_or_unset", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_secret_status_reports_presence_and_source_only", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_secret_status_reports_presence_and_source_only (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004339, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_secret_status_reports_presence_and_source_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SourceVisibilityTest.test_an_environment_override_names_the_stored_value_beneath", "type": "test_start"}
running tests.test_settings_catalog.SourceVisibilityTest.test_an_environment_override_names_the_stored_value_beneath
passed tests.test_settings_catalog.SourceVisibilityTest.test_an_environment_override_names_the_stored_value_beneath (0.005s)
running tests.test_settings_catalog.SourceVisibilityTest.test_listing_reports_every_source
FORGEL_TEST_EVENT {"duration": 0.004714, "status": "passed", "test": "tests.test_settings_catalog.SourceVisibilityTest.test_an_environment_override_names_the_stored_value_beneath", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SourceVisibilityTest.test_listing_reports_every_source", "type": "test_start"}
passed tests.test_settings_catalog.SourceVisibilityTest.test_listing_reports_every_source (0.030s)
running tests.test_settings_catalog.StorePersistenceTest.test_a_project_value_affects_only_its_own_project
FORGEL_TEST_EVENT {"duration": 0.029645, "status": "passed", "test": "tests.test_settings_catalog.SourceVisibilityTest.test_listing_reports_every_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_a_project_value_affects_only_its_own_project", "type": "test_start"}
passed tests.test_settings_catalog.StorePersistenceTest.test_a_project_value_affects_only_its_own_project (0.176s)
FORGEL_TEST_EVENT {"duration": 0.175935, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_a_project_value_affects_only_its_own_project", "type": "test_finish"}
running tests.test_settings_catalog.StorePersistenceTest.test_a_stored_value_survives_a_restart
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_a_stored_value_survives_a_restart", "type": "test_start"}
passed tests.test_settings_catalog.StorePersistenceTest.test_a_stored_value_survives_a_restart (0.027s)
FORGEL_TEST_EVENT {"duration": 0.026825, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_a_stored_value_survives_a_restart", "type": "test_finish"}
running tests.test_settings_catalog.StorePersistenceTest.test_an_engine_wide_value_affects_the_whole_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_an_engine_wide_value_affects_the_whole_engine", "type": "test_start"}
passed tests.test_settings_catalog.StorePersistenceTest.test_an_engine_wide_value_affects_the_whole_engine (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005534, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_an_engine_wide_value_affects_the_whole_engine", "type": "test_finish"}
running tests.test_settings_catalog.StorePersistenceTest.test_precedence_is_environment_over_stored_over_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_precedence_is_environment_over_stored_over_default", "type": "test_start"}
passed tests.test_settings_catalog.StorePersistenceTest.test_precedence_is_environment_over_stored_over_default (0.161s)
FORGEL_TEST_EVENT {"duration": 0.161023, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_precedence_is_environment_over_stored_over_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_removing_a_stored_value_returns_its_default", "type": "test_start"}
running tests.test_settings_catalog.StorePersistenceTest.test_removing_a_stored_value_returns_its_default
passed tests.test_settings_catalog.StorePersistenceTest.test_removing_a_stored_value_returns_its_default (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006793, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_removing_a_stored_value_returns_its_default", "type": "test_finish"}
running tests.test_settings_catalog.StorePersistenceTest.test_removing_a_value_that_is_not_stored_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_removing_a_value_that_is_not_stored_changes_nothing", "type": "test_start"}
passed tests.test_settings_catalog.StorePersistenceTest.test_removing_a_value_that_is_not_stored_changes_nothing (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002676, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_removing_a_value_that_is_not_stored_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StoreRefusalTest.test_an_invalid_value_names_the_setting_and_the_rule", "type": "test_start"}
running tests.test_settings_catalog.StoreRefusalTest.test_an_invalid_value_names_the_setting_and_the_rule
passed tests.test_settings_catalog.StoreRefusalTest.test_an_invalid_value_names_the_setting_and_the_rule (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009601, "status": "passed", "test": "tests.test_settings_catalog.StoreRefusalTest.test_an_invalid_value_names_the_setting_and_the_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StoreRefusalTest.test_an_unknown_setting_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_settings_catalog.StoreRefusalTest.test_an_unknown_setting_is_refused_and_changes_nothing
passed tests.test_settings_catalog.StoreRefusalTest.test_an_unknown_setting_is_refused_and_changes_nothing (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004399, "status": "passed", "test": "tests.test_settings_catalog.StoreRefusalTest.test_an_unknown_setting_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StoreRefusalTest.test_stored_settings_contain_no_name_outside_the_catalog", "type": "test_start"}
running tests.test_settings_catalog.StoreRefusalTest.test_stored_settings_contain_no_name_outside_the_catalog
passed tests.test_settings_catalog.StoreRefusalTest.test_stored_settings_contain_no_name_outside_the_catalog (0.010s)
FORGEL_TEST_EVENT {"duration": 0.0102, "status": "passed", "test": "tests.test_settings_catalog.StoreRefusalTest.test_stored_settings_contain_no_name_outside_the_catalog", "type": "test_finish"}
running tests.test_settings_catalog.WorkerThreadResolutionTest.test_an_unbound_process_reads_the_configured_engine_home
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.WorkerThreadResolutionTest.test_an_unbound_process_reads_the_configured_engine_home", "type": "test_start"}
passed tests.test_settings_catalog.WorkerThreadResolutionTest.test_an_unbound_process_reads_the_configured_engine_home (0.034s)
FORGEL_TEST_EVENT {"duration": 0.033679, "status": "passed", "test": "tests.test_settings_catalog.WorkerThreadResolutionTest.test_an_unbound_process_reads_the_configured_engine_home", "type": "test_finish"}
running tests.test_settings_catalog.WorkerThreadResolutionTest.test_readers_with_a_home_use_their_own_home
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.WorkerThreadResolutionTest.test_readers_with_a_home_use_their_own_home", "type": "test_start"}
passed tests.test_settings_catalog.WorkerThreadResolutionTest.test_readers_with_a_home_use_their_own_home (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030419, "status": "passed", "test": "tests.test_settings_catalog.WorkerThreadResolutionTest.test_readers_with_a_home_use_their_own_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.WorkerThreadResolutionTest.test_stored_engine_wide_values_resolve_in_worker_threads", "type": "test_start"}
running tests.test_settings_catalog.WorkerThreadResolutionTest.test_stored_engine_wide_values_resolve_in_worker_threads
passed tests.test_settings_catalog.WorkerThreadResolutionTest.test_stored_engine_wide_values_resolve_in_worker_threads (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030492, "status": "passed", "test": "tests.test_settings_catalog.WorkerThreadResolutionTest.test_stored_engine_wide_values_resolve_in_worker_threads", "type": "test_finish"}
running tests.test_settings.SettingsTest.test_bundled_registry_and_jurisdictions_are_found
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_bundled_registry_and_jurisdictions_are_found", "type": "test_start"}
passed tests.test_settings.SettingsTest.test_bundled_registry_and_jurisdictions_are_found (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00263, "status": "passed", "test": "tests.test_settings.SettingsTest.test_bundled_registry_and_jurisdictions_are_found", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_context_window_is_read_from_env", "type": "test_start"}
running tests.test_settings.SettingsTest.test_context_window_is_read_from_env
passed tests.test_settings.SettingsTest.test_context_window_is_read_from_env (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002581, "status": "passed", "test": "tests.test_settings.SettingsTest.test_context_window_is_read_from_env", "type": "test_finish"}
running tests.test_settings.SettingsTest.test_docker_sandbox_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_docker_sandbox_is_accepted", "type": "test_start"}
passed tests.test_settings.SettingsTest.test_docker_sandbox_is_accepted (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002241, "status": "passed", "test": "tests.test_settings.SettingsTest.test_docker_sandbox_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_free_text_spec_defaults", "type": "test_start"}
running tests.test_settings.SettingsTest.test_free_text_spec_defaults
passed tests.test_settings.SettingsTest.test_free_text_spec_defaults (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002201, "status": "passed", "test": "tests.test_settings.SettingsTest.test_free_text_spec_defaults", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_invalid_context_window_is_rejected", "type": "test_start"}
running tests.test_settings.SettingsTest.test_invalid_context_window_is_rejected
passed tests.test_settings.SettingsTest.test_invalid_context_window_is_rejected (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001957, "status": "passed", "test": "tests.test_settings.SettingsTest.test_invalid_context_window_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_invalid_peak_settings_are_rejected", "type": "test_start"}
running tests.test_settings.SettingsTest.test_invalid_peak_settings_are_rejected
passed tests.test_settings.SettingsTest.test_invalid_peak_settings_are_rejected (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01392, "status": "passed", "test": "tests.test_settings.SettingsTest.test_invalid_peak_settings_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_invalid_sandbox_limits_are_rejected", "type": "test_start"}
running tests.test_settings.SettingsTest.test_invalid_sandbox_limits_are_rejected
passed tests.test_settings.SettingsTest.test_invalid_sandbox_limits_are_rejected (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012596, "status": "passed", "test": "tests.test_settings.SettingsTest.test_invalid_sandbox_limits_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_local_sandbox_is_the_default", "type": "test_start"}
running tests.test_settings.SettingsTest.test_local_sandbox_is_the_default
passed tests.test_settings.SettingsTest.test_local_sandbox_is_the_default (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005198, "status": "passed", "test": "tests.test_settings.SettingsTest.test_local_sandbox_is_the_default", "type": "test_finish"}
running tests.test_settings.SettingsTest.test_peak_policy_defaults_to_off_peak
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_peak_policy_defaults_to_off_peak", "type": "test_start"}
passed tests.test_settings.SettingsTest.test_peak_policy_defaults_to_off_peak (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004021, "status": "passed", "test": "tests.test_settings.SettingsTest.test_peak_policy_defaults_to_off_peak", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_peak_settings_are_read_from_env", "type": "test_start"}
running tests.test_settings.SettingsTest.test_peak_settings_are_read_from_env
passed tests.test_settings.SettingsTest.test_peak_settings_are_read_from_env (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004382, "status": "passed", "test": "tests.test_settings.SettingsTest.test_peak_settings_are_read_from_env", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_retry_backoff_default_and_override", "type": "test_start"}
running tests.test_settings.SettingsTest.test_retry_backoff_default_and_override
passed tests.test_settings.SettingsTest.test_retry_backoff_default_and_override (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014535, "status": "passed", "test": "tests.test_settings.SettingsTest.test_retry_backoff_default_and_override", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_sandbox_limits_and_policy_are_read_from_env", "type": "test_start"}
running tests.test_settings.SettingsTest.test_sandbox_limits_and_policy_are_read_from_env
passed tests.test_settings.SettingsTest.test_sandbox_limits_and_policy_are_read_from_env (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005174, "status": "passed", "test": "tests.test_settings.SettingsTest.test_sandbox_limits_and_policy_are_read_from_env", "type": "test_finish"}
running tests.test_settings.SettingsTest.test_task_pipeline_defaults
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_task_pipeline_defaults", "type": "test_start"}
passed tests.test_settings.SettingsTest.test_task_pipeline_defaults (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004849, "status": "passed", "test": "tests.test_settings.SettingsTest.test_task_pipeline_defaults", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_unknown_sandbox_is_rejected", "type": "test_start"}
running tests.test_settings.SettingsTest.test_unknown_sandbox_is_rejected
passed tests.test_settings.SettingsTest.test_unknown_sandbox_is_rejected (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001585, "status": "passed", "test": "tests.test_settings.SettingsTest.test_unknown_sandbox_is_rejected", "type": "test_finish"}
running tests.test_config.ProjectConfigTest.test_context_window_is_configurable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_context_window_is_configurable", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_context_window_is_configurable (0.004s)
FORGEL_TEST_EVENT {"duration": 0.00412, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_context_window_is_configurable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_e2e_flag_rejects_a_non_boolean", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_e2e_flag_rejects_a_non_boolean
passed tests.test_config.ProjectConfigTest.test_e2e_flag_rejects_a_non_boolean (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002053, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_e2e_flag_rejects_a_non_boolean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_e2e_is_enabled_by_default_and_can_be_disabled", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_e2e_is_enabled_by_default_and_can_be_disabled
passed tests.test_config.ProjectConfigTest.test_e2e_is_enabled_by_default_and_can_be_disabled (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004977, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_e2e_is_enabled_by_default_and_can_be_disabled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_git_defaults_and_overrides", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_git_defaults_and_overrides
passed tests.test_config.ProjectConfigTest.test_git_defaults_and_overrides (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002312, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_git_defaults_and_overrides", "type": "test_finish"}
running tests.test_config.ProjectConfigTest.test_invalid_context_window_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_context_window_is_rejected", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_invalid_context_window_is_rejected (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002118, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_context_window_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_git_values", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_invalid_git_values
passed tests.test_config.ProjectConfigTest.test_invalid_git_values (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002566, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_git_values", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_peak_policy_is_rejected", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_invalid_peak_policy_is_rejected
passed tests.test_config.ProjectConfigTest.test_invalid_peak_policy_is_rejected (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002596, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_peak_policy_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_runtime", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_invalid_runtime
passed tests.test_config.ProjectConfigTest.test_invalid_runtime (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001646, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_runtime", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_toml", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_invalid_toml
passed tests.test_config.ProjectConfigTest.test_invalid_toml (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001324, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_toml", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_missing_file", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_missing_file
passed tests.test_config.ProjectConfigTest.test_missing_file (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000672, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_missing_file", "type": "test_finish"}
running tests.test_config.ProjectConfigTest.test_negative_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_negative_budget", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_negative_budget (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001395, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_negative_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_peak_policy_is_configurable", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_peak_policy_is_configurable
passed tests.test_config.ProjectConfigTest.test_peak_policy_is_configurable (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002173, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_peak_policy_is_configurable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_refactoring_overrides", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_refactoring_overrides
passed tests.test_config.ProjectConfigTest.test_refactoring_overrides (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001532, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_refactoring_overrides", "type": "test_finish"}
running tests.test_config.ProjectConfigTest.test_release_flags
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_release_flags", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_release_flags (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001469, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_release_flags", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_release_flags_must_be_boolean", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_release_flags_must_be_boolean
passed tests.test_config.ProjectConfigTest.test_release_flags_must_be_boolean (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004909, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_release_flags_must_be_boolean", "type": "test_finish"}
running tests.test_config.ProjectConfigTest.test_render_and_load
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_render_and_load", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_render_and_load (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003023, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_render_and_load", "type": "test_finish"}
running tests.test_config.ProjectConfigTest.test_simplicity_overrides
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_simplicity_overrides", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_simplicity_overrides (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003091, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_simplicity_overrides", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides", "type": "test_start"}
running tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides
passed tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004329, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off", "type": "test_start"}
running tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off
passed tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006862, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file", "type": "test_start"}
running tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file
passed tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file (0.002s)
running tests.test_config_store.ConfigStoreTest.test_set_valid_project_value
FORGEL_TEST_EVENT {"duration": 0.002203, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_set_valid_project_value", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_set_valid_project_value (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005051, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_set_valid_project_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected", "type": "test_start"}
running tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected
passed tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001493, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets", "type": "test_start"}
running tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets
passed tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011515, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_create_missing_section", "type": "test_start"}
running tests.test_config_store.TomlEditTest.test_create_missing_section
passed tests.test_config_store.TomlEditTest.test_create_missing_section (0.002s)
running tests.test_config_store.TomlEditTest.test_insert_into_existing_section
FORGEL_TEST_EVENT {"duration": 0.001712, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_create_missing_section", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_insert_into_existing_section", "type": "test_start"}
passed tests.test_config_store.TomlEditTest.test_insert_into_existing_section (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001519, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_insert_into_existing_section", "type": "test_finish"}
running tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys", "type": "test_start"}
passed tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001599, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys", "type": "test_finish"}
running tests.test_secrets.SecretsTest.test_delete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_delete", "type": "test_start"}
passed tests.test_secrets.SecretsTest.test_delete (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002458, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_delete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_environment_wins", "type": "test_start"}
running tests.test_secrets.SecretsTest.test_environment_wins
passed tests.test_secrets.SecretsTest.test_environment_wins (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002746, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_environment_wins", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_file_is_private_and_persistent", "type": "test_start"}
running tests.test_secrets.SecretsTest.test_file_is_private_and_persistent
passed tests.test_secrets.SecretsTest.test_file_is_private_and_persistent (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001526, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_file_is_private_and_persistent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_status_reports_file_and_missing", "type": "test_start"}
running tests.test_secrets.SecretsTest.test_status_reports_file_and_missing
passed tests.test_secrets.SecretsTest.test_status_reports_file_and_missing (0.002s)
running tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected
FORGEL_TEST_EVENT {"duration": 0.001904, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_status_reports_file_and_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected", "type": "test_start"}
passed tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000437, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected", "type": "test_finish"}

----------------------------------------------------------------------
Ran 88 tests in 0.809s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 88, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
