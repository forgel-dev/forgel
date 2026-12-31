# Task QA: Give the engine one settings catalog and a validated settings store

- Task: `20261231181951_give-the-engine-one-settings-catalog-and`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-31T18:53:04+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python -m unittest tests.test_settings_catalog tests.test_settings tests.test_config tests.test_config_store tests.test_secrets
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_settings_catalog.AliasAddressingTest.test_every_alias_resolves_to_its_own_setting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.AliasAddressingTest.test_every_alias_resolves_to_its_own_setting", "type": "test_start"}
passed tests.test_settings_catalog.AliasAddressingTest.test_every_alias_resolves_to_its_own_setting (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001588, "status": "passed", "test": "tests.test_settings_catalog.AliasAddressingTest.test_every_alias_resolves_to_its_own_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.AliasAddressingTest.test_reading_through_an_alias_yields_the_same_setting", "type": "test_start"}
running tests.test_settings_catalog.AliasAddressingTest.test_reading_through_an_alias_yields_the_same_setting
passed tests.test_settings_catalog.AliasAddressingTest.test_reading_through_an_alias_yields_the_same_setting (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000837, "status": "passed", "test": "tests.test_settings_catalog.AliasAddressingTest.test_reading_through_an_alias_yields_the_same_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.AliasAddressingTest.test_writing_through_an_alias_stores_the_canonical_setting", "type": "test_start"}
running tests.test_settings_catalog.AliasAddressingTest.test_writing_through_an_alias_stores_the_canonical_setting
passed tests.test_settings_catalog.AliasAddressingTest.test_writing_through_an_alias_stores_the_canonical_setting (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001606, "status": "passed", "test": "tests.test_settings_catalog.AliasAddressingTest.test_writing_through_an_alias_stores_the_canonical_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_a_restart_setting_says_so_and_the_running_engine_keeps_its_value", "type": "test_start"}
running tests.test_settings_catalog.ApplyMarkerTest.test_a_restart_setting_says_so_and_the_running_engine_keeps_its_value
passed tests.test_settings_catalog.ApplyMarkerTest.test_a_restart_setting_says_so_and_the_running_engine_keeps_its_value (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005374, "status": "passed", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_a_restart_setting_says_so_and_the_running_engine_keeps_its_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_an_immediate_setting_changes_the_engine_without_a_restart", "type": "test_start"}
running tests.test_settings_catalog.ApplyMarkerTest.test_an_immediate_setting_changes_the_engine_without_a_restart
passed tests.test_settings_catalog.ApplyMarkerTest.test_an_immediate_setting_changes_the_engine_without_a_restart (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005197, "status": "passed", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_an_immediate_setting_changes_the_engine_without_a_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_the_restart_marker_matches_what_the_readers_re_read", "type": "test_start"}
running tests.test_settings_catalog.ApplyMarkerTest.test_the_restart_marker_matches_what_the_readers_re_read
passed tests.test_settings_catalog.ApplyMarkerTest.test_the_restart_marker_matches_what_the_readers_re_read (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000862, "status": "passed", "test": "tests.test_settings_catalog.ApplyMarkerTest.test_the_restart_marker_matches_what_the_readers_re_read", "type": "test_finish"}
running tests.test_settings_catalog.CatalogBoundaryTest.test_bootstrap_and_connection_settings_are_not_settings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_bootstrap_and_connection_settings_are_not_settings", "type": "test_start"}
passed tests.test_settings_catalog.CatalogBoundaryTest.test_bootstrap_and_connection_settings_are_not_settings (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000177, "status": "passed", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_bootstrap_and_connection_settings_are_not_settings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_no_runtime_setting_is_read_outside_the_catalog", "type": "test_start"}
running tests.test_settings_catalog.CatalogBoundaryTest.test_no_runtime_setting_is_read_outside_the_catalog
passed tests.test_settings_catalog.CatalogBoundaryTest.test_no_runtime_setting_is_read_outside_the_catalog (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015873, "status": "passed", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_no_runtime_setting_is_read_outside_the_catalog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_test_only_markers_are_not_settings", "type": "test_start"}
running tests.test_settings_catalog.CatalogBoundaryTest.test_test_only_markers_are_not_settings
passed tests.test_settings_catalog.CatalogBoundaryTest.test_test_only_markers_are_not_settings (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000132, "status": "passed", "test": "tests.test_settings_catalog.CatalogBoundaryTest.test_test_only_markers_are_not_settings", "type": "test_finish"}
running tests.test_settings_catalog.CatalogShapeTest.test_every_alias_is_a_distinct_environment_name
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_alias_is_a_distinct_environment_name", "type": "test_start"}
passed tests.test_settings_catalog.CatalogShapeTest.test_every_alias_is_a_distinct_environment_name (0.001s)
running tests.test_settings_catalog.CatalogShapeTest.test_every_declared_default_satisfies_its_own_rule
FORGEL_TEST_EVENT {"duration": 0.000508, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_alias_is_a_distinct_environment_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_declared_default_satisfies_its_own_rule", "type": "test_start"}
passed tests.test_settings_catalog.CatalogShapeTest.test_every_declared_default_satisfies_its_own_rule (0.001s)
running tests.test_settings_catalog.CatalogShapeTest.test_every_entry_carries_its_full_description
FORGEL_TEST_EVENT {"duration": 0.000853, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_declared_default_satisfies_its_own_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_entry_carries_its_full_description", "type": "test_start"}
passed tests.test_settings_catalog.CatalogShapeTest.test_every_entry_carries_its_full_description (0.001s)
running tests.test_settings_catalog.CatalogShapeTest.test_no_two_entries_describe_the_same_setting
FORGEL_TEST_EVENT {"duration": 0.000789, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_every_entry_carries_its_full_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_no_two_entries_describe_the_same_setting", "type": "test_start"}
passed tests.test_settings_catalog.CatalogShapeTest.test_no_two_entries_describe_the_same_setting (0.001s)
running tests.test_settings_catalog.CatalogShapeTest.test_secret_settings_have_no_default_and_live_in_the_secret_store
FORGEL_TEST_EVENT {"duration": 0.000804, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_no_two_entries_describe_the_same_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_secret_settings_have_no_default_and_live_in_the_secret_store", "type": "test_start"}
passed tests.test_settings_catalog.CatalogShapeTest.test_secret_settings_have_no_default_and_live_in_the_secret_store (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_secret_settings_have_no_default_and_live_in_the_secret_store", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.CatalogShapeTest.test_the_catalog_keeps_the_engine_defaults", "type": "test_start"}
running tests.test_settings_catalog.CatalogShapeTest.test_the_catalog_keeps_the_engine_defaults
passed tests.test_settings_catalog.CatalogShapeTest.test_the_catalog_keeps_the_engine_defaults (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000328, "status": "passed", "test": "tests.test_settings_catalog.CatalogShapeTest.test_the_catalog_keeps_the_engine_defaults", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_engine_configuration_written_by_an_older_install_loads", "type": "test_start"}
running tests.test_settings_catalog.InstalledConfigurationTest.test_engine_configuration_written_by_an_older_install_loads
passed tests.test_settings_catalog.InstalledConfigurationTest.test_engine_configuration_written_by_an_older_install_loads (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002658, "status": "passed", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_engine_configuration_written_by_an_older_install_loads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_environment_values_keep_their_meaning", "type": "test_start"}
running tests.test_settings_catalog.InstalledConfigurationTest.test_environment_values_keep_their_meaning
passed tests.test_settings_catalog.InstalledConfigurationTest.test_environment_values_keep_their_meaning (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002098, "status": "passed", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_environment_values_keep_their_meaning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_invalid_environment_values_are_still_refused", "type": "test_start"}
running tests.test_settings_catalog.InstalledConfigurationTest.test_invalid_environment_values_are_still_refused
passed tests.test_settings_catalog.InstalledConfigurationTest.test_invalid_environment_values_are_still_refused (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003874, "status": "passed", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_invalid_environment_values_are_still_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_project_configuration_keeps_its_values_and_sources", "type": "test_start"}
running tests.test_settings_catalog.InstalledConfigurationTest.test_project_configuration_keeps_its_values_and_sources
passed tests.test_settings_catalog.InstalledConfigurationTest.test_project_configuration_keeps_its_values_and_sources (0.012s)
FORGEL_TEST_EVENT {"duration": 0.01171, "status": "passed", "test": "tests.test_settings_catalog.InstalledConfigurationTest.test_project_configuration_keeps_its_values_and_sources", "type": "test_finish"}
running tests.test_settings_catalog.SecretViewTest.test_a_refused_value_never_repeats_the_secret
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_a_refused_value_never_repeats_the_secret", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_a_refused_value_never_repeats_the_secret (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00155, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_a_refused_value_never_repeats_the_secret", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_a_secret_lives_in_the_engine_secret_store", "type": "test_start"}
running tests.test_settings_catalog.SecretViewTest.test_a_secret_lives_in_the_engine_secret_store
passed tests.test_settings_catalog.SecretViewTest.test_a_secret_lives_in_the_engine_secret_store (0.005s)
running tests.test_settings_catalog.SecretViewTest.test_an_empty_or_multiline_secret_is_refused
FORGEL_TEST_EVENT {"duration": 0.004595, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_a_secret_lives_in_the_engine_secret_store", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_an_empty_or_multiline_secret_is_refused", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_an_empty_or_multiline_secret_is_refused (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000777, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_an_empty_or_multiline_secret_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_an_environment_secret_overrides_the_stored_one_masked", "type": "test_start"}
running tests.test_settings_catalog.SecretViewTest.test_an_environment_secret_overrides_the_stored_one_masked
passed tests.test_settings_catalog.SecretViewTest.test_an_environment_secret_overrides_the_stored_one_masked (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001629, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_an_environment_secret_overrides_the_stored_one_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_no_view_or_message_contains_the_secret_value", "type": "test_start"}
running tests.test_settings_catalog.SecretViewTest.test_no_view_or_message_contains_the_secret_value
passed tests.test_settings_catalog.SecretViewTest.test_no_view_or_message_contains_the_secret_value (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005005, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_no_view_or_message_contains_the_secret_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_removing_a_stored_secret_returns_to_environment_or_unset", "type": "test_start"}
running tests.test_settings_catalog.SecretViewTest.test_removing_a_stored_secret_returns_to_environment_or_unset
passed tests.test_settings_catalog.SecretViewTest.test_removing_a_stored_secret_returns_to_environment_or_unset (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002799, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_removing_a_stored_secret_returns_to_environment_or_unset", "type": "test_finish"}
running tests.test_settings_catalog.SecretViewTest.test_secret_status_reports_presence_and_source_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SecretViewTest.test_secret_status_reports_presence_and_source_only", "type": "test_start"}
passed tests.test_settings_catalog.SecretViewTest.test_secret_status_reports_presence_and_source_only (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002151, "status": "passed", "test": "tests.test_settings_catalog.SecretViewTest.test_secret_status_reports_presence_and_source_only", "type": "test_finish"}
running tests.test_settings_catalog.SourceVisibilityTest.test_an_environment_override_names_the_stored_value_beneath
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SourceVisibilityTest.test_an_environment_override_names_the_stored_value_beneath", "type": "test_start"}
passed tests.test_settings_catalog.SourceVisibilityTest.test_an_environment_override_names_the_stored_value_beneath (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002573, "status": "passed", "test": "tests.test_settings_catalog.SourceVisibilityTest.test_an_environment_override_names_the_stored_value_beneath", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.SourceVisibilityTest.test_listing_reports_every_source", "type": "test_start"}
running tests.test_settings_catalog.SourceVisibilityTest.test_listing_reports_every_source
passed tests.test_settings_catalog.SourceVisibilityTest.test_listing_reports_every_source (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011544, "status": "passed", "test": "tests.test_settings_catalog.SourceVisibilityTest.test_listing_reports_every_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_a_project_value_affects_only_its_own_project", "type": "test_start"}
running tests.test_settings_catalog.StorePersistenceTest.test_a_project_value_affects_only_its_own_project
passed tests.test_settings_catalog.StorePersistenceTest.test_a_project_value_affects_only_its_own_project (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00258, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_a_project_value_affects_only_its_own_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_a_stored_value_survives_a_restart", "type": "test_start"}
running tests.test_settings_catalog.StorePersistenceTest.test_a_stored_value_survives_a_restart
passed tests.test_settings_catalog.StorePersistenceTest.test_a_stored_value_survives_a_restart (0.008s)
running tests.test_settings_catalog.StorePersistenceTest.test_an_engine_wide_value_affects_the_whole_engine
FORGEL_TEST_EVENT {"duration": 0.007572, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_a_stored_value_survives_a_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_an_engine_wide_value_affects_the_whole_engine", "type": "test_start"}
passed tests.test_settings_catalog.StorePersistenceTest.test_an_engine_wide_value_affects_the_whole_engine (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002214, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_an_engine_wide_value_affects_the_whole_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_precedence_is_environment_over_stored_over_default", "type": "test_start"}
running tests.test_settings_catalog.StorePersistenceTest.test_precedence_is_environment_over_stored_over_default
passed tests.test_settings_catalog.StorePersistenceTest.test_precedence_is_environment_over_stored_over_default (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003963, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_precedence_is_environment_over_stored_over_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_removing_a_stored_value_returns_its_default", "type": "test_start"}
running tests.test_settings_catalog.StorePersistenceTest.test_removing_a_stored_value_returns_its_default
passed tests.test_settings_catalog.StorePersistenceTest.test_removing_a_stored_value_returns_its_default (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002887, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_removing_a_stored_value_returns_its_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StorePersistenceTest.test_removing_a_value_that_is_not_stored_changes_nothing", "type": "test_start"}
running tests.test_settings_catalog.StorePersistenceTest.test_removing_a_value_that_is_not_stored_changes_nothing
passed tests.test_settings_catalog.StorePersistenceTest.test_removing_a_value_that_is_not_stored_changes_nothing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001053, "status": "passed", "test": "tests.test_settings_catalog.StorePersistenceTest.test_removing_a_value_that_is_not_stored_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StoreRefusalTest.test_an_invalid_value_names_the_setting_and_the_rule", "type": "test_start"}
running tests.test_settings_catalog.StoreRefusalTest.test_an_invalid_value_names_the_setting_and_the_rule
passed tests.test_settings_catalog.StoreRefusalTest.test_an_invalid_value_names_the_setting_and_the_rule (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002746, "status": "passed", "test": "tests.test_settings_catalog.StoreRefusalTest.test_an_invalid_value_names_the_setting_and_the_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StoreRefusalTest.test_an_unknown_setting_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_settings_catalog.StoreRefusalTest.test_an_unknown_setting_is_refused_and_changes_nothing
passed tests.test_settings_catalog.StoreRefusalTest.test_an_unknown_setting_is_refused_and_changes_nothing (0.002s)
running tests.test_settings_catalog.StoreRefusalTest.test_stored_settings_contain_no_name_outside_the_catalog
FORGEL_TEST_EVENT {"duration": 0.002146, "status": "passed", "test": "tests.test_settings_catalog.StoreRefusalTest.test_an_unknown_setting_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings_catalog.StoreRefusalTest.test_stored_settings_contain_no_name_outside_the_catalog", "type": "test_start"}
passed tests.test_settings_catalog.StoreRefusalTest.test_stored_settings_contain_no_name_outside_the_catalog (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002408, "status": "passed", "test": "tests.test_settings_catalog.StoreRefusalTest.test_stored_settings_contain_no_name_outside_the_catalog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_bundled_registry_and_jurisdictions_are_found", "type": "test_start"}
running tests.test_settings.SettingsTest.test_bundled_registry_and_jurisdictions_are_found
passed tests.test_settings.SettingsTest.test_bundled_registry_and_jurisdictions_are_found (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001407, "status": "passed", "test": "tests.test_settings.SettingsTest.test_bundled_registry_and_jurisdictions_are_found", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_context_window_is_read_from_env", "type": "test_start"}
running tests.test_settings.SettingsTest.test_context_window_is_read_from_env
passed tests.test_settings.SettingsTest.test_context_window_is_read_from_env (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001237, "status": "passed", "test": "tests.test_settings.SettingsTest.test_context_window_is_read_from_env", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_docker_sandbox_is_accepted", "type": "test_start"}
running tests.test_settings.SettingsTest.test_docker_sandbox_is_accepted
passed tests.test_settings.SettingsTest.test_docker_sandbox_is_accepted (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001225, "status": "passed", "test": "tests.test_settings.SettingsTest.test_docker_sandbox_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_free_text_spec_defaults", "type": "test_start"}
running tests.test_settings.SettingsTest.test_free_text_spec_defaults
passed tests.test_settings.SettingsTest.test_free_text_spec_defaults (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001294, "status": "passed", "test": "tests.test_settings.SettingsTest.test_free_text_spec_defaults", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_invalid_context_window_is_rejected", "type": "test_start"}
running tests.test_settings.SettingsTest.test_invalid_context_window_is_rejected
passed tests.test_settings.SettingsTest.test_invalid_context_window_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001043, "status": "passed", "test": "tests.test_settings.SettingsTest.test_invalid_context_window_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_invalid_peak_settings_are_rejected", "type": "test_start"}
running tests.test_settings.SettingsTest.test_invalid_peak_settings_are_rejected
passed tests.test_settings.SettingsTest.test_invalid_peak_settings_are_rejected (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003285, "status": "passed", "test": "tests.test_settings.SettingsTest.test_invalid_peak_settings_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_invalid_sandbox_limits_are_rejected", "type": "test_start"}
running tests.test_settings.SettingsTest.test_invalid_sandbox_limits_are_rejected
passed tests.test_settings.SettingsTest.test_invalid_sandbox_limits_are_rejected (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005795, "status": "passed", "test": "tests.test_settings.SettingsTest.test_invalid_sandbox_limits_are_rejected", "type": "test_finish"}
running tests.test_settings.SettingsTest.test_local_sandbox_is_the_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_local_sandbox_is_the_default", "type": "test_start"}
passed tests.test_settings.SettingsTest.test_local_sandbox_is_the_default (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00138, "status": "passed", "test": "tests.test_settings.SettingsTest.test_local_sandbox_is_the_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_peak_policy_defaults_to_off_peak", "type": "test_start"}
running tests.test_settings.SettingsTest.test_peak_policy_defaults_to_off_peak
passed tests.test_settings.SettingsTest.test_peak_policy_defaults_to_off_peak (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001251, "status": "passed", "test": "tests.test_settings.SettingsTest.test_peak_policy_defaults_to_off_peak", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_peak_settings_are_read_from_env", "type": "test_start"}
running tests.test_settings.SettingsTest.test_peak_settings_are_read_from_env
passed tests.test_settings.SettingsTest.test_peak_settings_are_read_from_env (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001261, "status": "passed", "test": "tests.test_settings.SettingsTest.test_peak_settings_are_read_from_env", "type": "test_finish"}
running tests.test_settings.SettingsTest.test_retry_backoff_default_and_override
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_retry_backoff_default_and_override", "type": "test_start"}
passed tests.test_settings.SettingsTest.test_retry_backoff_default_and_override (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007187, "status": "passed", "test": "tests.test_settings.SettingsTest.test_retry_backoff_default_and_override", "type": "test_finish"}
running tests.test_settings.SettingsTest.test_sandbox_limits_and_policy_are_read_from_env
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_sandbox_limits_and_policy_are_read_from_env", "type": "test_start"}
passed tests.test_settings.SettingsTest.test_sandbox_limits_and_policy_are_read_from_env (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001304, "status": "passed", "test": "tests.test_settings.SettingsTest.test_sandbox_limits_and_policy_are_read_from_env", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_task_pipeline_defaults", "type": "test_start"}
running tests.test_settings.SettingsTest.test_task_pipeline_defaults
passed tests.test_settings.SettingsTest.test_task_pipeline_defaults (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001366, "status": "passed", "test": "tests.test_settings.SettingsTest.test_task_pipeline_defaults", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_settings.SettingsTest.test_unknown_sandbox_is_rejected", "type": "test_start"}
running tests.test_settings.SettingsTest.test_unknown_sandbox_is_rejected
passed tests.test_settings.SettingsTest.test_unknown_sandbox_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000819, "status": "passed", "test": "tests.test_settings.SettingsTest.test_unknown_sandbox_is_rejected", "type": "test_finish"}
running tests.test_config.ProjectConfigTest.test_context_window_is_configurable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_context_window_is_configurable", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_context_window_is_configurable (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001055, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_context_window_is_configurable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_e2e_flag_rejects_a_non_boolean", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_e2e_flag_rejects_a_non_boolean
passed tests.test_config.ProjectConfigTest.test_e2e_flag_rejects_a_non_boolean (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000748, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_e2e_flag_rejects_a_non_boolean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_e2e_is_enabled_by_default_and_can_be_disabled", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_e2e_is_enabled_by_default_and_can_be_disabled
passed tests.test_config.ProjectConfigTest.test_e2e_is_enabled_by_default_and_can_be_disabled (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001893, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_e2e_is_enabled_by_default_and_can_be_disabled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_git_defaults_and_overrides", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_git_defaults_and_overrides
passed tests.test_config.ProjectConfigTest.test_git_defaults_and_overrides (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001436, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_git_defaults_and_overrides", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_context_window_is_rejected", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_invalid_context_window_is_rejected
passed tests.test_config.ProjectConfigTest.test_invalid_context_window_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001136, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_context_window_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_git_values", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_invalid_git_values
passed tests.test_config.ProjectConfigTest.test_invalid_git_values (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001159, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_git_values", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_peak_policy_is_rejected", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_invalid_peak_policy_is_rejected
passed tests.test_config.ProjectConfigTest.test_invalid_peak_policy_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000775, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_peak_policy_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_runtime", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_invalid_runtime
passed tests.test_config.ProjectConfigTest.test_invalid_runtime (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000763, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_runtime", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_invalid_toml", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_invalid_toml
passed tests.test_config.ProjectConfigTest.test_invalid_toml (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000736, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_invalid_toml", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_missing_file", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_missing_file
passed tests.test_config.ProjectConfigTest.test_missing_file (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000361, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_missing_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_negative_budget", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_negative_budget
passed tests.test_config.ProjectConfigTest.test_negative_budget (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000788, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_negative_budget", "type": "test_finish"}
running tests.test_config.ProjectConfigTest.test_peak_policy_is_configurable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_peak_policy_is_configurable", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_peak_policy_is_configurable (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001058, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_peak_policy_is_configurable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_refactoring_overrides", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_refactoring_overrides
passed tests.test_config.ProjectConfigTest.test_refactoring_overrides (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000771, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_refactoring_overrides", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_release_flags", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_release_flags
passed tests.test_config.ProjectConfigTest.test_release_flags (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000754, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_release_flags", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_release_flags_must_be_boolean", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_release_flags_must_be_boolean
passed tests.test_config.ProjectConfigTest.test_release_flags_must_be_boolean (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000737, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_release_flags_must_be_boolean", "type": "test_finish"}
running tests.test_config.ProjectConfigTest.test_render_and_load
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_render_and_load", "type": "test_start"}
passed tests.test_config.ProjectConfigTest.test_render_and_load (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00105, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_render_and_load", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ProjectConfigTest.test_simplicity_overrides", "type": "test_start"}
running tests.test_config.ProjectConfigTest.test_simplicity_overrides
passed tests.test_config.ProjectConfigTest.test_simplicity_overrides (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00076, "status": "passed", "test": "tests.test_config.ProjectConfigTest.test_simplicity_overrides", "type": "test_finish"}
running tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001981, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off", "type": "test_start"}
running tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off
passed tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002357, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off", "type": "test_finish"}
running tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001142, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_set_valid_project_value", "type": "test_start"}
running tests.test_config_store.ConfigStoreTest.test_set_valid_project_value
passed tests.test_config_store.ConfigStoreTest.test_set_valid_project_value (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00247, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_set_valid_project_value", "type": "test_finish"}
running tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000971, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected", "type": "test_finish"}
running tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008618, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_create_missing_section", "type": "test_start"}
running tests.test_config_store.TomlEditTest.test_create_missing_section
passed tests.test_config_store.TomlEditTest.test_create_missing_section (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001439, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_create_missing_section", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_insert_into_existing_section", "type": "test_start"}
running tests.test_config_store.TomlEditTest.test_insert_into_existing_section
passed tests.test_config_store.TomlEditTest.test_insert_into_existing_section (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001442, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_insert_into_existing_section", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys", "type": "test_start"}
running tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys
passed tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001602, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys", "type": "test_finish"}
running tests.test_secrets.SecretsTest.test_delete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_delete", "type": "test_start"}
passed tests.test_secrets.SecretsTest.test_delete (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00201, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_delete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_environment_wins", "type": "test_start"}
running tests.test_secrets.SecretsTest.test_environment_wins
passed tests.test_secrets.SecretsTest.test_environment_wins (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001888, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_environment_wins", "type": "test_finish"}
running tests.test_secrets.SecretsTest.test_file_is_private_and_persistent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_file_is_private_and_persistent", "type": "test_start"}
passed tests.test_secrets.SecretsTest.test_file_is_private_and_persistent (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001117, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_file_is_private_and_persistent", "type": "test_finish"}
running tests.test_secrets.SecretsTest.test_status_reports_file_and_missing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_status_reports_file_and_missing", "type": "test_start"}
passed tests.test_secrets.SecretsTest.test_status_reports_file_and_missing (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001573, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_status_reports_file_and_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected", "type": "test_start"}
running tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected
passed tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000472, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected", "type": "test_finish"}

----------------------------------------------------------------------
Ran 82 tests in 0.195s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 82, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
