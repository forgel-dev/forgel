# Task QA: Give the engine one settings catalog and a validated settings store

- Task: `20261231181951_give-the-engine-one-settings-catalog-and`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-31T19:06:09+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python -m unittest tests.test_settings_catalog tests.test_settings tests.test_config tests.test_config_store tests.test_secrets
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_settings_catalog.AliasAddressingTest.test_every_alias_resolves_to_its_own_setting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.AliasAddressingTest.test_every_alias_resolves_to_its_own_setting", "type": "test_start"}
passed tests.test_settings_catalog.AliasAddressingTest.test_every_alias_resolves_to_its_own_setting (0.001s)
running tests.test_settings_catalog.AliasAddressingTest.test_reading_through_an_alias_yields_the_same_setting
FORGEL_TEST_EVENT {"duration": 0.001457, "status": "passed", "test": "tests.test_settings_catalog.AliasAddressingTest.test_every_alias_resolves_to_its_own_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.AliasAddressingTest.test_reading_through_an_alias_yields_the_same_setting", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000774, "status": "passed", "test": "tests.test_settings_catalog.AliasAddressingTest.test_reading_through_an_alias_yields_the_same_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.AliasAddressingTest.test_writing_through_an_alias_stores_the_canonical_setting", "type": "test_start"}
passed tests.test_settings_catalog.AliasAddressingTest.test_reading_through_an_alias_yields_the_same_setting (0.001s)
running tests.test_settings_catalog.AliasAddressingTest.test_writing_through_an_alias_stores_the_canonical_setting
passed tests.test_settings_catalog.AliasAddressingTest.test_writing_through_an_alias_stores_the_canonical_setting (0.002s)
running tests.test_settings_catalog.ApplyMarkerTest.test_a_restart_setting_says_so_and_the_running_engine_keeps_its_value
FORGEL_TEST_EVENT {"duration": 0.001611, "status": "passed", "test": "tests.test_settings_catalog.AliasAddressingTest.test_writing_through_an_alias_stores_the_canonical_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_a_restart_setting_says_so_and_the_running_engine_keeps_its_value", "type": "test_start"}
passed tests.test_settings_catalog.ApplyMarkerTest.test_a_restart_setting_says_so_and_the_running_engine_keeps_its_value (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004655, "status": "passed", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_a_restart_setting_says_so_and_the_running_engine_keeps_its_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_an_immediate_setting_changes_the_engine_without_a_restart", "type": "test_start"}
running tests.test_settings_catalog.ApplyMarkerTest.test_an_immediate_setting_changes_the_engine_without_a_restart
passed tests.test_settings_catalog.ApplyMarkerTest.test_an_immediate_setting_changes_the_engine_without_a_restart (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005059, "status": "passed", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_an_immediate_setting_changes_the_engine_without_a_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_the_restart_marker_matches_what_the_readers_re_read", "type": "test_start"}
running tests.test_settings_catalog.ApplyMarkerTest.test_the_restart_marker_matches_what_the_readers_re_read
passed tests.test_settings_catalog.ApplyMarkerTest.test_the_restart_marker_matches_what_the_readers_re_read (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000666, "status": "passed", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_the_restart_marker_matches_what_the_readers_re_read", "type": "test_finish"}
running tests.test_settings_catalog.CatalogBoundaryTest.test_bootstrap_and_connection_settings_are_not_settings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_bootstrap_and_connection_settings_are_not_settings", "type": "test_start"}
passed tests.test_settings_catalog.CatalogBoundaryTest.test_bootstrap_and_connection_settings_are_not_settings (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000136, "status": "passed", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_bootstrap_and_connection_settings_are_not_settings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_no_runtime_setting_is_read_outside_the_catalog", "type": "test_start"}
running tests.test_settings_catalog.CatalogBoundaryTest.test_no_runtime_setting_is_read_outside_the_catalog
FORGEL_TEST_EVENT {"duration": 0.013572, "status": "passed", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_no_runtime_setting_is_read_outside_the_catalog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_test_only_markers_are_not_settings", "type": "test_start"}
passed tests.test_settings_catalog.CatalogBoundaryTest.test_no_runtime_setting_is_read_outside_the_catalog (0.014s)
running tests.test_settings_catalog.CatalogBoundaryTest.test_test_only_markers_are_not_settings
passed tests.test_settings_catalog.CatalogBoundaryTest.test_test_only_markers_are_not_settings (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_test_only_markers_are_not_settings", "type": "test_finish"}
running tests.test_settings_catalog.CatalogShapeTest.test_every_alias_is_a_distinct_environment_name
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_alias_is_a_distinct_environment_name", "type": "test_start"}
passed tests.test_settings_catalog.CatalogShapeTest.test_every_alias_is_a_distinct_environment_name (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000475, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_alias_is_a_distinct_environment_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_declared_default_satisfies_its_own_rule", "type": "test_start"}
running tests.test_settings_catalog.CatalogShapeTest.test_every_declared_default_satisfies_its_own_rule
passed tests.test_settings_catalog.CatalogShapeTest.test_every_declared_default_satisfies_its_own_rule (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000753, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_declared_default_satisfies_its_own_rule", "type": "test_finish"}
running tests.test_settings_catalog.CatalogShapeTest.test_every_entry_carries_its_full_description
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_entry_carries_its_full_description", "type": "test_start"}
passed tests.test_settings_catalog.CatalogShapeTest.test_every_entry_carries_its_full_description (0.001s)
running tests.test_settings_catalog.CatalogShapeTest.test_no_two_entries_describe_the_same_setting
FORGEL_TEST_EVENT {"duration": 0.000644, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_entry_carries_its_full_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_no_two_entries_describe_the_same_setting", "type": "test_start"}
passed tests.test_settings_catalog.CatalogShapeTest.test_no_two_entries_describe_the_same_setting (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000715, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_no_two_entries_describe_the_same_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_secret_settings_have_no_default_and_live_in_the_secret_store", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_secret_settings_have_no_default_and_live_in_the_secret_store", "type": "test_finish"}
running tests.test_settings_catalog.CatalogShapeTest.test_secret_settings_have_no_default_and_live_in_the_secret_store
passed tests.test_settings_catalog.CatalogShapeTest.test_secret_settings_have_no_default_and_live_in_the_secret_store (0.000s)
running tests.test_settings_catalog.CatalogShapeTest.test_the_catalog_keeps_the_engine_defaults
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_the_catalog_keeps_the_engine_defaults", "type": "test_start"}
passed tests.test_settings_catalog.CatalogShapeTest.test_the_catalog_keeps_the_engine_defaults (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000305, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_the_catalog_keeps_the_engine_defaults", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_engine_configuration_written_by_an_older_install_loads", "type": "test_start"}
running tests.test_settings_catalog.InstalledConfigurationTest.test_engine_configuration_written_by_an_older_install_loads
passed tests.test_settings_catalog.InstalledConfigurationTest.test_engine_configuration_written_by_an_older_install_loads (0.003s)
running tests.test_settings_catalog.InstalledConfigurationTest.test_environment_values_keep_their_meaning
FORGEL_TEST_EVENT {"duration": 0.002724, "status": "passed", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_engine_configuration_written_by_an_older_install_loads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_environment_values_keep_their_meaning", "type": "test_start"}
passed tests.test_settings_catalog.InstalledConfigurationTest.test_environment_values_keep_their_meaning (0.002s)
running tests.test_settings_catalog.InstalledConfigurationTest.test_invalid_environment_values_are_still_refused
FORGEL_TEST_EVENT {"duration": 0.001757, "status": "passed", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_environment_values_keep_their_meaning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_invalid_environment_values_are_still_refused", "type": "test_start"}
passed tests.test_settings_catalog.InstalledConfigurationTest.test_invalid_environment_values_are_still_refused (0.004s)
running tests.test_settings_catalog.InstalledConfigurationTest.test_project_configuration_keeps_its_values_and_sources
FORGEL_TEST_EVENT {"duration": 0.003523, "status": "passed", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_invalid_environment_values_are_still_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_project_configuration_keeps_its_values_and_sources", "type": "test_start"}
passed tests.test_settings_catalog.InstalledConfigurationTest.test_project_configuration_keeps_its_values_and_sources (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011011, "status": "passed", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_project_configuration_keeps_its_values_and_sources", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_an_unrecognised_mode_is_read_as_auto", "type": "test_start"}
running tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_an_unrecognised_mode_is_read_as_auto
passed tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_an_unrecognised_mode_is_read_as_auto (0.001s)
running tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_malformed_or_negative_backoff_items_are_skipped
FORGEL_TEST_EVENT {"duration": 0.000779, "status": "passed", "test": "tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_an_unrecognised_mode_is_read_as_auto", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_malformed_or_negative_backoff_items_are_skipped", "type": "test_start"}
passed tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_malformed_or_negative_backoff_items_are_skipped (0.001s)
running tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_out_of_range_or_malformed_retries_keep_their_reading
FORGEL_TEST_EVENT {"duration": 0.000859, "status": "passed", "test": "tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_malformed_or_negative_backoff_items_are_skipped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_out_of_range_or_malformed_retries_keep_their_reading", "type": "test_start"}
passed tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_out_of_range_or_malformed_retries_keep_their_reading (0.001s)
running tests.test_settings_catalog.SecretViewTest.test_a_refused_value_never_repeats_the_secret
FORGEL_TEST_EVENT {"duration": 0.001081, "status": "passed", "test": "tests.test_settings_catalog.ModelEnvironmentToleranceTest.test_out_of_range_or_malformed_retries_keep_their_reading", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_a_refused_value_never_repeats_the_secret", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_a_refused_value_never_repeats_the_secret (0.001s)
running tests.test_settings_catalog.SecretViewTest.test_a_secret_lives_in_the_engine_secret_store
FORGEL_TEST_EVENT {"duration": 0.000873, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_a_refused_value_never_repeats_the_secret", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_a_secret_lives_in_the_engine_secret_store", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_a_secret_lives_in_the_engine_secret_store (0.004s)
running tests.test_settings_catalog.SecretViewTest.test_an_empty_or_multiline_secret_is_refused
FORGEL_TEST_EVENT {"duration": 0.004283, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_a_secret_lives_in_the_engine_secret_store", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_an_empty_or_multiline_secret_is_refused", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_an_empty_or_multiline_secret_is_refused (0.001s)
running tests.test_settings_catalog.SecretViewTest.test_an_environment_secret_overrides_the_stored_one_masked
FORGEL_TEST_EVENT {"duration": 0.000881, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_an_empty_or_multiline_secret_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_an_environment_secret_overrides_the_stored_one_masked", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_an_environment_secret_overrides_the_stored_one_masked (0.002s)
FORGEL_TEST_EVENT {"duration": 0.0022, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_an_environment_secret_overrides_the_stored_one_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_no_view_or_message_contains_the_secret_value", "type": "test_start"}
running tests.test_settings_catalog.SecretViewTest.test_no_view_or_message_contains_the_secret_value
passed tests.test_settings_catalog.SecretViewTest.test_no_view_or_message_contains_the_secret_value (0.006s)
running tests.test_settings_catalog.SecretViewTest.test_removing_a_stored_secret_returns_to_environment_or_unset
FORGEL_TEST_EVENT {"duration": 0.005689, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_no_view_or_message_contains_the_secret_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_removing_a_stored_secret_returns_to_environment_or_unset", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_removing_a_stored_secret_returns_to_environment_or_unset (0.003s)
running tests.test_settings_catalog.SecretViewTest.test_secret_status_reports_presence_and_source_only
FORGEL_TEST_EVENT {"duration": 0.002648, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_removing_a_stored_secret_returns_to_environment_or_unset", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_secret_status_reports_presence_and_source_only", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_secret_status_reports_presence_and_source_only (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002217, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_secret_status_reports_presence_and_source_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SourceVisibilityTest.test_an_environment_override_names_the_stored_value_beneath", "type": "test_start"}
running tests.test_settings_catalog.SourceVisibilityTest.test_an_environment_override_names_the_stored_value_beneath
passed tests.test_settings_catalog.SourceVisibilityTest.test_an_environment_override_names_the_stored_value_beneath (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003675, "status": "passed", "test": "tests.test_settings_catalog.SourceVisibilityTest.test_an_environment_override_names_the_stored_value_beneath", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SourceVisibilityTest.test_listing_reports_every_source", "type": "test_start"}
running tests.test_settings_catalog.SourceVisibilityTest.test_listing_reports_every_source
passed tests.test_settings_catalog.SourceVisibilityTest.test_listing_reports_every_source (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012151, "status": "passed", "test": "tests.test_settings_catalog.SourceVisibilityTest.test_listing_reports_every_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_a_project_value_affects_only_its_own_project", "type": "test_start"}
running tests.test_settings_catalog.StorePersistenceTest.test_a_project_value_affects_only_its_own_project
passed tests.test_settings_catalog.StorePersistenceTest.test_a_project_value_affects_only_its_own_project (0.003s)
running tests.test_settings_catalog.StorePersistenceTest.test_a_stored_value_survives_a_restart
FORGEL_TEST_EVENT {"duration": 0.002635, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_a_project_value_affects_only_its_own_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_a_stored_value_survives_a_restart", "type": "test_start"}
passed tests.test_settings_catalog.StorePersistenceTest.test_a_stored_value_survives_a_restart (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007648, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_a_stored_value_survives_a_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_an_engine_wide_value_affects_the_whole_engine", "type": "test_start"}
running tests.test_settings_catalog.StorePersistenceTest.test_an_engine_wide_value_affects_the_whole_engine
passed tests.test_settings_catalog.StorePersistenceTest.test_an_engine_wide_value_affects_the_whole_engine (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001942, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_an_engine_wide_value_affects_the_whole_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_precedence_is_environment_over_stored_over_default", "type": "test_start"}
running tests.test_settings_catalog.StorePersistenceTest.test_precedence_is_environment_over_stored_over_default
passed tests.test_settings_catalog.StorePersistenceTest.test_precedence_is_environment_over_stored_over_default (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003725, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_precedence_is_environment_over_stored_over_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_removing_a_stored_value_returns_its_default", "type": "test_start"}
running tests.test_settings_catalog.StorePersistenceTest.test_removing_a_stored_value_returns_its_default
passed tests.test_settings_catalog.StorePersistenceTest.test_removing_a_stored_value_returns_its_default (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003061, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_removing_a_stored_value_returns_its_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_removing_a_value_that_is_not_stored_changes_nothing", "type": "test_start"}
running tests.test_settings_catalog.StorePersistenceTest.test_removing_a_value_that_is_not_stored_changes_nothing
passed tests.test_settings_catalog.StorePersistenceTest.test_removing_a_value_that_is_not_stored_changes_nothing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001007, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_removing_a_value_that_is_not_stored_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StoreRefusalTest.test_an_invalid_value_names_the_setting_and_the_rule", "type": "test_start"}
running tests.test_settings_catalog.StoreRefusalTest.test_an_invalid_value_names_the_setting_and_the_rule
passed tests.test_settings_catalog.StoreRefusalTest.test_an_invalid_value_names_the_setting_and_the_rule (0.003s)
running tests.test_settings_catalog.StoreRefusalTest.test_an_unknown_setting_is_refused_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.002612, "status": "passed", "test": "tests.test_settings_catalog.StoreRefusalTest.test_an_invalid_value_names_the_setting_and_the_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StoreRefusalTest.test_an_unknown_setting_is_refused_and_changes_nothing", "type": "test_start"}
passed tests.test_settings_catalog.StoreRefusalTest.test_an_unknown_setting_is_refused_and_changes_nothing (0.003s)
running tests.test_settings_catalog.StoreRefusalTest.test_stored_settings_contain_no_name_outside_the_catalog
FORGEL_TEST_EVENT {"duration": 0.002648, "status": "passed", "test": "tests.test_settings_catalog.StoreRefusalTest.test_an_unknown_setting_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StoreRefusalTest.test_stored_settings_contain_no_name_outside_the_catalog", "type": "test_start"}
passed tests.test_settings_catalog.StoreRefusalTest.test_stored_settings_contain_no_name_outside_the_catalog (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002702, "status": "passed", "test": "tests.test_settings_catalog.StoreRefusalTest.test_stored_settings_contain_no_name_outside_the_catalog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.WorkerThreadResolutionTest.test_an_unbound_process_reads_the_configured_engine_home", "type": "test_start"}
running tests.test_settings_catalog.WorkerThreadResolutionTest.test_an_unbound_process_reads_the_configured_engine_home
passed tests.test_settings_catalog.WorkerThreadResolutionTest.test_an_unbound_process_reads_the_configured_engine_home (0.014s)
running tests.test_settings_catalog.WorkerThreadResolutionTest.test_readers_with_a_home_use_their_own_home
FORGEL_TEST_EVENT {"duration": 0.014084, "status": "passed", "test": "tests.test_settings_catalog.WorkerThreadResolutionTest.test_an_unbound_process_reads_the_configured_engine_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.WorkerThreadResolutionTest.test_readers_with_a_home_use_their_own_home", "type": "test_start"}
passed tests.test_settings_catalog.WorkerThreadResolutionTest.test_readers_with_a_home_use_their_own_home (0.013s)
running tests.test_settings_catalog.WorkerThreadResolutionTest.test_stored_engine_wide_values_resolve_in_worker_threads
FORGEL_TEST_EVENT {"duration": 0.013015, "status": "passed", "test": "tests.test_settings_catalog.WorkerThreadResolutionTest.test_readers_with_a_home_use_their_own_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.WorkerThreadResolutionTest.test_stored_engine_wide_values_resolve_in_worker_threads", "type": "test_start"}
passed tests.test_settings_catalog.WorkerThreadResolutionTest.test_stored_engine_wide_values_resolve_in_worker_threads (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014804, "status": "passed", "test": "tests.test_settings_catalog.WorkerThreadResolutionTest.test_stored_engine_wide_values_resolve_in_worker_threads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_bundled_registry_and_jurisdictions_are_found", "type": "test_start"}
running tests.test_settings.SettingsTest.test_bundled_registry_and_jurisdictions_are_found
passed tests.test_settings.SettingsTest.test_bundled_registry_and_jurisdictions_are_found (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001378, "status": "passed", "test": "tests.test_settings.SettingsTest.test_bundled_registry_and_jurisdictions_are_found", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_context_window_is_read_from_env", "type": "test_start"}
running tests.test_settings.SettingsTest.test_context_window_is_read_from_env
passed tests.test_settings.SettingsTest.test_context_window_is_read_from_env (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00129, "status": "passed", "test": "tests.test_settings.SettingsTest.test_context_window_is_read_from_env", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_docker_sandbox_is_accepted", "type": "test_start"}
running tests.test_settings.SettingsTest.test_docker_sandbox_is_accepted
passed tests.test_settings.SettingsTest.test_docker_sandbox_is_accepted (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001222, "status": "passed", "test": "tests.test_settings.SettingsTest.test_docker_sandbox_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_free_text_spec_defaults", "type": "test_start"}
running tests.test_settings.SettingsTest.test_free_text_spec_defaults
passed tests.test_settings.SettingsTest.test_free_text_spec_defaults (0.001s)
running tests.test_settings.SettingsTest.test_invalid_context_window_is_rejected
FORGEL_TEST_EVENT {"duration": 0.001168, "status": "passed", "test": "tests.test_settings.SettingsTest.test_free_text_spec_defaults", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_invalid_context_window_is_rejected", "type": "test_start"}
passed tests.test_settings.SettingsTest.test_invalid_context_window_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000935, "status": "passed", "test": "tests.test_settings.SettingsTest.test_invalid_context_window_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_invalid_peak_settings_are_rejected", "type": "test_start"}
running tests.test_settings.SettingsTest.test_invalid_peak_settings_are_rejected
passed tests.test_settings.SettingsTest.test_invalid_peak_settings_are_rejected (0.003s)
running tests.test_settings.SettingsTest.test_invalid_sandbox_limits_are_rejected
FORGEL_TEST_EVENT {"duration": 0.003118, "status": "passed", "test": "tests.test_settings.SettingsTest.test_invalid_peak_settings_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_invalid_sandbox_limits_are_rejected", "type": "test_start"}
passed tests.test_settings.SettingsTest.test_invalid_sandbox_limits_are_rejected (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005389, "status": "passed", "test": "tests.test_settings.SettingsTest.test_invalid_sandbox_limits_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_local_sandbox_is_the_default", "type": "test_start"}
running tests.test_settings.SettingsTest.test_local_sandbox_is_the_default
passed tests.test_settings.SettingsTest.test_local_sandbox_is_the_default (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001501, "status": "passed", "test": "tests.test_settings.SettingsTest.test_local_sandbox_is_the_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_peak_policy_defaults_to_off_peak", "type": "test_start"}
running tests.test_settings.SettingsTest.test_peak_policy_defaults_to_off_peak
passed tests.test_settings.SettingsTest.test_peak_policy_defaults_to_off_peak (0.001s)
running tests.test_settings.SettingsTest.test_peak_settings_are_read_from_env
FORGEL_TEST_EVENT {"duration": 0.001257, "status": "passed", "test": "tests.test_settings.SettingsTest.test_peak_policy_defaults_to_off_peak", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_peak_settings_are_read_from_env", "type": "test_start"}
passed tests.test_settings.SettingsTest.test_peak_settings_are_read_from_env (0.001s)
running tests.test_settings.SettingsTest.test_retry_backoff_default_and_override
FORGEL_TEST_EVENT {"duration": 0.001249, "status": "passed", "test": "tests.test_settings.SettingsTest.test_peak_settings_are_read_from_env", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_retry_backoff_default_and_override", "type": "test_start"}
passed tests.test_settings.SettingsTest.test_retry_backoff_default_and_override (0.006s)
running tests.test_settings.SettingsTest.test_sandbox_limits_and_policy_are_read_from_env
FORGEL_TEST_EVENT {"duration": 0.005764, "status": "passed", "test": "tests.test_settings.SettingsTest.test_retry_backoff_default_and_override", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_sandbox_limits_and_policy_are_read_from_env", "type": "test_start"}
passed tests.test_settings.SettingsTest.test_sandbox_limits_and_policy_are_read_from_env (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00129, "status": "passed", "test": "tests.test_settings.SettingsTest.test_sandbox_limits_and_policy_are_read_from_env", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_task_pipeline_defaults", "type": "test_start"}
running tests.test_settings.SettingsTest.test_task_pipeline_defaults
passed tests.test_settings.SettingsTest.test_task_pipeline_defaults (0.001s)
running tests.test_settings.SettingsTest.test_unknown_sandbox_is_rejected
FORGEL_TEST_EVENT {"duration": 0.001306, "status": "passed", "test": "tests.test_settings.SettingsTest.test_task_pipeline_defaults", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_unknown_sandbox_is_rejected", "type": "test_start"}
passed tests.test_settings.SettingsTest.test_unknown_sandbox_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00077, "status": "passed", "test": "tests.test_settings.SettingsTest.test_unknown_sandbox_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_context_window_is_configurable", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_context_window_is_configurable
passed tests.test_config.ProjectConfigTest.test_context_window_is_configurable (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001046, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_context_window_is_configurable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_e2e_flag_rejects_a_non_boolean", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_e2e_flag_rejects_a_non_boolean
passed tests.test_config.ProjectConfigTest.test_e2e_flag_rejects_a_non_boolean (0.001s)
running tests.test_config.ProjectConfigTest.test_e2e_is_enabled_by_default_and_can_be_disabled
FORGEL_TEST_EVENT {"duration": 0.000726, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_e2e_flag_rejects_a_non_boolean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_e2e_is_enabled_by_default_and_can_be_disabled", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_e2e_is_enabled_by_default_and_can_be_disabled (0.002s)
running tests.test_config.ProjectConfigTest.test_git_defaults_and_overrides
FORGEL_TEST_EVENT {"duration": 0.002129, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_e2e_is_enabled_by_default_and_can_be_disabled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_git_defaults_and_overrides", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_git_defaults_and_overrides (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001759, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_git_defaults_and_overrides", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_context_window_is_rejected", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_invalid_context_window_is_rejected
passed tests.test_config.ProjectConfigTest.test_invalid_context_window_is_rejected (0.001s)
running tests.test_config.ProjectConfigTest.test_invalid_git_values
FORGEL_TEST_EVENT {"duration": 0.00129, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_context_window_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_git_values", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_invalid_git_values (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001064, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_git_values", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_peak_policy_is_rejected", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_invalid_peak_policy_is_rejected
passed tests.test_config.ProjectConfigTest.test_invalid_peak_policy_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000706, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_peak_policy_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_runtime", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_invalid_runtime
passed tests.test_config.ProjectConfigTest.test_invalid_runtime (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000726, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_runtime", "type": "test_finish"}
running tests.test_config.ProjectConfigTest.test_invalid_toml
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_toml", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_invalid_toml (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000744, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_toml", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_missing_file", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_missing_file
passed tests.test_config.ProjectConfigTest.test_missing_file (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000327, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_missing_file", "type": "test_finish"}
running tests.test_config.ProjectConfigTest.test_negative_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_negative_budget", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_negative_budget (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000776, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_negative_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_peak_policy_is_configurable", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_peak_policy_is_configurable
passed tests.test_config.ProjectConfigTest.test_peak_policy_is_configurable (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001023, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_peak_policy_is_configurable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_refactoring_overrides", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_refactoring_overrides
passed tests.test_config.ProjectConfigTest.test_refactoring_overrides (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00083, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_refactoring_overrides", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_release_flags", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_release_flags
passed tests.test_config.ProjectConfigTest.test_release_flags (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000805, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_release_flags", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_release_flags_must_be_boolean", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_release_flags_must_be_boolean
passed tests.test_config.ProjectConfigTest.test_release_flags_must_be_boolean (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000797, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_release_flags_must_be_boolean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_render_and_load", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_render_and_load
passed tests.test_config.ProjectConfigTest.test_render_and_load (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000969, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_render_and_load", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_simplicity_overrides", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_simplicity_overrides
passed tests.test_config.ProjectConfigTest.test_simplicity_overrides (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000744, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_simplicity_overrides", "type": "test_finish"}
running tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001879, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides", "type": "test_finish"}
running tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002618, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file", "type": "test_start"}
running tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file
passed tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file (0.001s)
running tests.test_config_store.ConfigStoreTest.test_set_valid_project_value
FORGEL_TEST_EVENT {"duration": 0.001001, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_set_valid_project_value", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_set_valid_project_value (0.002s)
running tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected
FORGEL_TEST_EVENT {"duration": 0.002226, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_set_valid_project_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected (0.001s)
running tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets
FORGEL_TEST_EVENT {"duration": 0.0008, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets (0.008s)
running tests.test_config_store.TomlEditTest.test_create_missing_section
FORGEL_TEST_EVENT {"duration": 0.008433, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_create_missing_section", "type": "test_start"}
passed tests.test_config_store.TomlEditTest.test_create_missing_section (0.001s)
running tests.test_config_store.TomlEditTest.test_insert_into_existing_section
FORGEL_TEST_EVENT {"duration": 0.001147, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_create_missing_section", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_insert_into_existing_section", "type": "test_start"}
passed tests.test_config_store.TomlEditTest.test_insert_into_existing_section (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001378, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_insert_into_existing_section", "type": "test_finish"}
running tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys", "type": "test_start"}
passed tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00137, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_delete", "type": "test_start"}
running tests.test_secrets.SecretsTest.test_delete
passed tests.test_secrets.SecretsTest.test_delete (0.002s)
running tests.test_secrets.SecretsTest.test_environment_wins
FORGEL_TEST_EVENT {"duration": 0.001916, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_delete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_environment_wins", "type": "test_start"}
passed tests.test_secrets.SecretsTest.test_environment_wins (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001751, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_environment_wins", "type": "test_finish"}
running tests.test_secrets.SecretsTest.test_file_is_private_and_persistent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_file_is_private_and_persistent", "type": "test_start"}
passed tests.test_secrets.SecretsTest.test_file_is_private_and_persistent (0.001s)
running tests.test_secrets.SecretsTest.test_status_reports_file_and_missing
FORGEL_TEST_EVENT {"duration": 0.001025, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_file_is_private_and_persistent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_status_reports_file_and_missing", "type": "test_start"}
passed tests.test_secrets.SecretsTest.test_status_reports_file_and_missing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001433, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_status_reports_file_and_missing", "type": "test_finish"}
running tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected", "type": "test_start"}
passed tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000333, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected", "type": "test_finish"}

----------------------------------------------------------------------
Ran 88 tests in 0.234s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 88, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
