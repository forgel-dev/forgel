# Task QA: Deliver full command output, tail included, to every role that reads it

- Task: `20261223163325_deliver-full-command-output-tail-include`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-23T21:24:00+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_command_output tests.test_context_window tests.test_session_context tests.test_web_tools tests.test_repo_tools tests.test_coding_agent tests.test_task_review tests.test_task_review_native tests.test_release_train tests.test_task_qa tests.test_sandbox tests.test_watchdog tests.test_controller tests.test_controller_native
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000127, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.7e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error (0.000s)
running tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output
passed tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output (0.000s)
running tests.test_command_output.PagingTest.test_an_empty_output_is_one_page
passed tests.test_command_output.PagingTest.test_an_empty_output_is_one_page (0.000s)
running tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output
passed tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output (0.000s)
running tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output
passed tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output (0.002s)
running tests.test_command_output.PreservedArtifactTest.test_a_failed_short_command_is_still_kept
FORGEL_TEST_EVENT {"duration": 0.002485, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_short_command_is_still_kept", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_a_failed_short_command_is_still_kept (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001225, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_short_command_is_still_kept", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_a_successful_long_command_keeps_its_complete_output
passed tests.test_command_output.PreservedArtifactTest.test_a_successful_long_command_keeps_its_complete_output (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001603, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_long_commands_record_outlives_the_run", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_a_successful_long_commands_record_outlives_the_run
passed tests.test_command_output.PreservedArtifactTest.test_a_successful_long_commands_record_outlives_the_run (0.002s)
running tests.test_command_output.PreservedArtifactTest.test_a_successful_short_command_leaves_no_record
FORGEL_TEST_EVENT {"duration": 0.001799, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_long_commands_record_outlives_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_short_command_leaves_no_record", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_a_successful_short_command_leaves_no_record (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest
FORGEL_TEST_EVENT {"duration": 0.00031, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_short_command_leaves_no_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003504, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000331, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it (0.001s)
running tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page
FORGEL_TEST_EVENT {"duration": 0.001315, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001626, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001647, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_finish"}
running tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated", "type": "test_start"}
passed tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error", "type": "test_start"}
running tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error
passed tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error (0.000s)
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_page_text_is_one_based", "type": "test_start"}
running tests.test_context_window.ContextWindowTest.test_page_text_is_one_based
passed tests.test_context_window.ContextWindowTest.test_page_text_is_one_based (0.000s)
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_page_text_is_one_based", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget", "type": "test_start"}
running tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget
passed tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000105, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget", "type": "test_finish"}
running tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand", "type": "test_start"}
passed tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand (0.000s)
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_compaction_threshold", "type": "test_start"}
running tests.test_session_context.BudgetTest.test_compaction_threshold
passed tests.test_session_context.BudgetTest.test_compaction_threshold (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000503, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_compaction_threshold", "type": "test_finish"}
running tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap", "type": "test_start"}
passed tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap (0.000s)
FORGEL_TEST_EVENT {"duration": 3.9e-05, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap", "type": "test_finish"}
running tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.6e-05, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic", "type": "test_start"}
passed tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter (0.000s)
running tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic
FORGEL_TEST_EVENT {"duration": 3.4e-05, "status": "passed", "test": "tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic", "type": "test_finish"}
passed tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic (0.000s)
running tests.test_session_context.EstimateTest.test_messages_tokens_sums_content
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.EstimateTest.test_messages_tokens_sums_content", "type": "test_start"}
passed tests.test_session_context.EstimateTest.test_messages_tokens_sums_content (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000206, "status": "passed", "test": "tests.test_session_context.EstimateTest.test_messages_tokens_sums_content", "type": "test_finish"}
running tests.test_session_context.SessionStateTest.test_a_long_observation_is_a_bounded_reference
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_a_long_observation_is_a_bounded_reference", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_a_long_observation_is_a_bounded_reference (0.123s)
FORGEL_TEST_EVENT {"duration": 0.122804, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_a_long_observation_is_a_bounded_reference", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue", "type": "test_start"}
running tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue
passed tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue (0.000s)
running tests.test_session_context.SessionStateTest.test_state_is_bounded
FORGEL_TEST_EVENT {"duration": 0.00013, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_state_is_bounded", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_state_is_bounded (0.002s)
running tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff
FORGEL_TEST_EVENT {"duration": 0.002477, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_state_is_bounded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000154, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff", "type": "test_finish"}
running tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits (0.000s)
running tests.test_web_tools.DeepSeekProviderTest.test_fetch_uses_the_native_fetch_api
FORGEL_TEST_EVENT {"duration": 0.000475, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.DeepSeekProviderTest.test_fetch_uses_the_native_fetch_api", "type": "test_start"}
passed tests.test_web_tools.DeepSeekProviderTest.test_fetch_uses_the_native_fetch_api (0.000s)
running tests.test_web_tools.DeepSeekProviderTest.test_other_models_fall_back_to_the_public_web
FORGEL_TEST_EVENT {"duration": 0.000354, "status": "passed", "test": "tests.test_web_tools.DeepSeekProviderTest.test_fetch_uses_the_native_fetch_api", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.DeepSeekProviderTest.test_other_models_fall_back_to_the_public_web", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_web_tools.DeepSeekProviderTest.test_other_models_fall_back_to_the_public_web", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.DeepSeekProviderTest.test_search_uses_the_native_tools_api", "type": "test_start"}
passed tests.test_web_tools.DeepSeekProviderTest.test_other_models_fall_back_to_the_public_web (0.000s)
running tests.test_web_tools.DeepSeekProviderTest.test_search_uses_the_native_tools_api
passed tests.test_web_tools.DeepSeekProviderTest.test_search_uses_the_native_tools_api (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000203, "status": "passed", "test": "tests.test_web_tools.DeepSeekProviderTest.test_search_uses_the_native_tools_api", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.DeepSeekProviderTest.test_the_deepseek_profile_selects_the_native_provider", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_web_tools.DeepSeekProviderTest.test_the_deepseek_profile_selects_the_native_provider", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_fetch_delivers_the_whole_page_including_the_tail", "type": "test_start"}
running tests.test_web_tools.DeepSeekProviderTest.test_the_deepseek_profile_selects_the_native_provider
passed tests.test_web_tools.DeepSeekProviderTest.test_the_deepseek_profile_selects_the_native_provider (0.000s)
running tests.test_web_tools.WebToolsTest.test_fetch_delivers_the_whole_page_including_the_tail
passed tests.test_web_tools.WebToolsTest.test_fetch_delivers_the_whole_page_including_the_tail (0.006s)
running tests.test_web_tools.WebToolsTest.test_fetch_strips_html_and_keeps_the_source
FORGEL_TEST_EVENT {"duration": 0.005639, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_fetch_delivers_the_whole_page_including_the_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_fetch_strips_html_and_keeps_the_source", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_fetch_strips_html_and_keeps_the_source (0.000s)
running tests.test_web_tools.WebToolsTest.test_private_hosts_are_refused
FORGEL_TEST_EVENT {"duration": 0.000345, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_fetch_strips_html_and_keeps_the_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_private_hosts_are_refused", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_private_hosts_are_refused (0.000s)
running tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_fetch
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_private_hosts_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_fetch", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_fetch (0.000s)
running tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_search
FORGEL_TEST_EVENT {"duration": 0.000234, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_fetch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_search", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_search (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000206, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_search", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_uses_the_selected_provider", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_uses_the_selected_provider", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_search_returns_title_url_and_snippet", "type": "test_start"}
running tests.test_web_tools.WebToolsTest.test_repo_action_uses_the_selected_provider
passed tests.test_web_tools.WebToolsTest.test_repo_action_uses_the_selected_provider (0.000s)
running tests.test_web_tools.WebToolsTest.test_search_returns_title_url_and_snippet
passed tests.test_web_tools.WebToolsTest.test_search_returns_title_url_and_snippet (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000514, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_search_returns_title_url_and_snippet", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_a_long_line_is_delivered_whole", "type": "test_start"}
running tests.test_repo_tools.RepoToolsOutputTest.test_a_long_line_is_delivered_whole
passed tests.test_repo_tools.RepoToolsOutputTest.test_a_long_line_is_delivered_whole (0.002s)
running tests.test_repo_tools.RepoToolsOutputTest.test_list_files_returns_every_entry
FORGEL_TEST_EVENT {"duration": 0.002303, "status": "passed", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_a_long_line_is_delivered_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_list_files_returns_every_entry", "type": "test_start"}
passed tests.test_repo_tools.RepoToolsOutputTest.test_list_files_returns_every_entry (0.056s)
running tests.test_repo_tools.RepoToolsOutputTest.test_search_files_returns_every_match_and_full_lines
FORGEL_TEST_EVENT {"duration": 0.05648, "status": "passed", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_list_files_returns_every_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_search_files_returns_every_match_and_full_lines", "type": "test_start"}
passed tests.test_repo_tools.RepoToolsOutputTest.test_search_files_returns_every_match_and_full_lines (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001412, "status": "passed", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_search_files_returns_every_match_and_full_lines", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole
passed tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole (0.475s)
FORGEL_TEST_EVENT {"duration": 0.475289, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite (0.440s)
FORGEL_TEST_EVENT {"duration": 0.440286, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit (0.566s)
FORGEL_TEST_EVENT {"duration": 0.565529, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project (0.394s)
FORGEL_TEST_EVENT {"duration": 0.394412, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output (0.385s)
FORGEL_TEST_EVENT {"duration": 0.385424, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files (0.465s)
FORGEL_TEST_EVENT {"duration": 0.46463, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository
passed tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository (0.744s)
FORGEL_TEST_EVENT {"duration": 0.744419, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded (0.558s)
FORGEL_TEST_EVENT {"duration": 0.558278, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt (0.708s)
FORGEL_TEST_EVENT {"duration": 0.708074, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task (0.476s)
FORGEL_TEST_EVENT {"duration": 0.476207, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over (0.379s)
FORGEL_TEST_EVENT {"duration": 0.379482, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt (0.473s)
FORGEL_TEST_EVENT {"duration": 0.473262, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call
passed tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call (0.287s)
FORGEL_TEST_EVENT {"duration": 0.287128, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions (0.567s)
FORGEL_TEST_EVENT {"duration": 0.567159, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn (0.455s)
FORGEL_TEST_EVENT {"duration": 0.454946, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt (0.541s)
FORGEL_TEST_EVENT {"duration": 0.54095, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work (0.436s)
FORGEL_TEST_EVENT {"duration": 0.43556, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show (0.273s)
FORGEL_TEST_EVENT {"duration": 0.273146, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done (0.509s)
FORGEL_TEST_EVENT {"duration": 0.508604, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share (0.995s)
FORGEL_TEST_EVENT {"duration": 0.994925, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project
passed tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project (0.390s)
FORGEL_TEST_EVENT {"duration": 0.390479, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected (0.277s)
FORGEL_TEST_EVENT {"duration": 0.277231, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size
passed tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size (0.305s)
FORGEL_TEST_EVENT {"duration": 0.304735, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why
passed tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why (0.298s)
FORGEL_TEST_EVENT {"duration": 0.298114, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config
passed tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config (0.296s)
FORGEL_TEST_EVENT {"duration": 0.295763, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens (0.298s)
FORGEL_TEST_EVENT {"duration": 0.297565, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions (1.010s)
FORGEL_TEST_EVENT {"duration": 1.009679, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task
passed tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task (1.075s)
FORGEL_TEST_EVENT {"duration": 1.074581, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them (0.991s)
FORGEL_TEST_EVENT {"duration": 0.99122, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded (0.579s)
FORGEL_TEST_EVENT {"duration": 0.578868, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers (0.312s)
FORGEL_TEST_EVENT {"duration": 0.312152, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit (0.317s)
FORGEL_TEST_EVENT {"duration": 0.316957, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha (0.322s)
FORGEL_TEST_EVENT {"duration": 0.322358, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_oversized_observation_keeps_every_prompt_within_budget", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_an_oversized_observation_keeps_every_prompt_within_budget
FORGEL_TEST_EVENT {"duration": 0.749354, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_oversized_observation_keeps_every_prompt_within_budget", "type": "test_finish"}
passed tests.test_coding_agent.CodingAgentTest.test_an_oversized_observation_keeps_every_prompt_within_budget (0.749s)
running tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files (0.629s)
FORGEL_TEST_EVENT {"duration": 0.628574, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell (0.298s)
FORGEL_TEST_EVENT {"duration": 0.298305, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured
passed tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured (0.683s)
FORGEL_TEST_EVENT {"duration": 0.683242, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files
passed tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files (0.601s)
FORGEL_TEST_EVENT {"duration": 0.601303, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work (0.665s)
FORGEL_TEST_EVENT {"duration": 0.665015, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact (0.626s)
FORGEL_TEST_EVENT {"duration": 0.626217, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files (0.638s)
FORGEL_TEST_EVENT {"duration": 0.638269, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues (0.598s)
[agent] 20261223212009_inspect-and-finish: context handoff to session 2 (~7963/3072 tokens)
FORGEL_TEST_EVENT {"duration": 0.598488, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_context_page_returns_every_page_without_repeating_the_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_context_page_returns_every_page_without_repeating_the_action", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_context_page_returns_every_page_without_repeating_the_action (0.611s)
FORGEL_TEST_EVENT {"duration": 0.610933, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_context_page_returns_every_page_without_repeating_the_action", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task (1.134s)
FORGEL_TEST_EVENT {"duration": 1.134152, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed (0.334s)
FORGEL_TEST_EVENT {"duration": 0.333629, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed (0.314s)
FORGEL_TEST_EVENT {"duration": 0.314306, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files (0.621s)
FORGEL_TEST_EVENT {"duration": 0.620869, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails (0.444s)
FORGEL_TEST_EVENT {"duration": 0.443839, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost
passed tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost (1.351s)
FORGEL_TEST_EVENT {"duration": 1.350687, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change (0.283s)
FORGEL_TEST_EVENT {"duration": 0.283209, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text (0.301s)
FORGEL_TEST_EVENT {"duration": 0.301019, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash (0.291s)
FORGEL_TEST_EVENT {"duration": 0.291249, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable
passed tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable (0.303s)
FORGEL_TEST_EVENT {"duration": 0.302799, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration
passed tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration (0.294s)
FORGEL_TEST_EVENT {"duration": 0.294371, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs
passed tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs (1.097s)
FORGEL_TEST_EVENT {"duration": 1.097491, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step (0.747s)
[agent] 20261223212017_record-the-handoff: context handoff to session 2 (~6149/3072 tokens)
[agent] 20261223212017_record-the-handoff: context handoff to session 3 (~8568/3072 tokens)
FORGEL_TEST_EVENT {"duration": 0.747204, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_handoff_state_is_bounded_and_pages_survive_handover
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_state_is_bounded_and_pages_survive_handover", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_handoff_state_is_bounded_and_pages_survive_handover (0.693s)
[agent] 20261223212018_keep-the-handoff-state-bounded: context handoff to session 2 (~12235/9000 tokens)
FORGEL_TEST_EVENT {"duration": 0.692599, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_state_is_bounded_and_pages_survive_handover", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session
passed tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session (0.565s)
FORGEL_TEST_EVENT {"duration": 0.565315, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry (0.361s)
FORGEL_TEST_EVENT {"duration": 0.361135, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_long_step_observations_are_delivered_paged_in_the_prompt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_long_step_observations_are_delivered_paged_in_the_prompt", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_long_step_observations_are_delivered_paged_in_the_prompt (1.446s)
FORGEL_TEST_EVENT {"duration": 1.446097, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_long_step_observations_are_delivered_paged_in_the_prompt", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_native_context_page_reads_a_long_observation_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_native_context_page_reads_a_long_observation_page", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_native_context_page_reads_a_long_observation_page (0.683s)
FORGEL_TEST_EVENT {"duration": 0.682604, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_native_context_page_reads_a_long_observation_page", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary (0.303s)
FORGEL_TEST_EVENT {"duration": 0.303214, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected (0.556s)
FORGEL_TEST_EVENT {"duration": 0.555586, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.323425, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed", "type": "test_finish"}
passed tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed (0.323s)
running tests.test_coding_agent.CodingAgentTest.test_prompt_observation_pages_a_long_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_prompt_observation_pages_a_long_one", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_prompt_observation_pages_a_long_one (0.302s)
FORGEL_TEST_EVENT {"duration": 0.301912, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_prompt_observation_pages_a_long_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes
passed tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes (0.305s)
FORGEL_TEST_EVENT {"duration": 0.304584, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines (0.310s)
FORGEL_TEST_EVENT {"duration": 0.310145, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing (0.298s)
FORGEL_TEST_EVENT {"duration": 0.298417, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action (0.297s)
FORGEL_TEST_EVENT {"duration": 0.296733, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file (0.313s)
FORGEL_TEST_EVENT {"duration": 0.313142, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action (0.550s)
FORGEL_TEST_EVENT {"duration": 0.549548, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_pages_a_long_step_and_reads_any_character_range", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_recall_pages_a_long_step_and_reads_any_character_range
passed tests.test_coding_agent.CodingAgentTest.test_recall_pages_a_long_step_and_reads_any_character_range (0.540s)
FORGEL_TEST_EVENT {"duration": 0.539929, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_pages_a_long_step_and_reads_any_character_range", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript (0.592s)
FORGEL_TEST_EVENT {"duration": 0.592217, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reports_when_selected_steps_exceed_one_page", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_recall_reports_when_selected_steps_exceed_one_page
passed tests.test_coding_agent.CodingAgentTest.test_recall_reports_when_selected_steps_exceed_one_page (0.672s)
FORGEL_TEST_EVENT {"duration": 0.672318, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reports_when_selected_steps_exceed_one_page", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state (0.493s)
FORGEL_TEST_EVENT {"duration": 0.492796, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools (0.297s)
FORGEL_TEST_EVENT {"duration": 0.297333, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file
passed tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file (0.281s)
FORGEL_TEST_EVENT {"duration": 0.281482, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets
passed tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets (0.336s)
FORGEL_TEST_EVENT {"duration": 0.335533, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries (0.294s)
FORGEL_TEST_EVENT {"duration": 0.294436, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path (0.357s)
FORGEL_TEST_EVENT {"duration": 0.356603, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match (0.293s)
FORGEL_TEST_EVENT {"duration": 0.29288, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode (0.356s)
FORGEL_TEST_EVENT {"duration": 0.355683, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository (0.321s)
FORGEL_TEST_EVENT {"duration": 0.320891, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware (0.389s)
FORGEL_TEST_EVENT {"duration": 0.389345, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop (0.511s)
FORGEL_TEST_EVENT {"duration": 0.510952, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded (0.464s)
FORGEL_TEST_EVENT {"duration": 0.464007, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.315886, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e (0.316s)
running tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs
passed tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs (0.344s)
FORGEL_TEST_EVENT {"duration": 0.343866, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision (0.591s)
FORGEL_TEST_EVENT {"duration": 0.590584, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files (0.452s)
FORGEL_TEST_EVENT {"duration": 0.451521, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file (0.420s)
FORGEL_TEST_EVENT {"duration": 0.420414, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file (0.445s)
FORGEL_TEST_EVENT {"duration": 0.445403, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads (0.287s)
FORGEL_TEST_EVENT {"duration": 0.28716, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files
passed tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files (0.507s)
FORGEL_TEST_EVENT {"duration": 0.506645, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome (0.409s)
FORGEL_TEST_EVENT {"duration": 0.408582, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed (0.288s)
FORGEL_TEST_EVENT {"duration": 0.288008, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules (0.311s)
FORGEL_TEST_EVENT {"duration": 0.311074, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over (0.309s)
FORGEL_TEST_EVENT {"duration": 0.309266, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried (0.495s)
FORGEL_TEST_EVENT {"duration": 0.495048, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file (0.299s)
FORGEL_TEST_EVENT {"duration": 0.298922, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change
passed tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change (0.288s)
FORGEL_TEST_EVENT {"duration": 0.288409, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read
passed tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read (0.358s)
FORGEL_TEST_EVENT {"duration": 0.357892, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read", "type": "test_finish"}
running tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_start"}
passed tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000123, "status": "passed", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.212684, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_finish"}
passed tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned (0.213s)
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported (0.368s)
FORGEL_TEST_EVENT {"duration": 0.367967, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review (0.281s)
FORGEL_TEST_EVENT {"duration": 0.280985, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task (0.253s)
FORGEL_TEST_EVENT {"duration": 0.253339, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance (0.386s)
FORGEL_TEST_EVENT {"duration": 0.385574, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record (0.381s)
FORGEL_TEST_EVENT {"duration": 0.381271, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished (0.331s)
FORGEL_TEST_EVENT {"duration": 0.330646, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly (0.451s)
FORGEL_TEST_EVENT {"duration": 0.450974, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait (0.349s)
FORGEL_TEST_EVENT {"duration": 0.34895, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy (0.350s)
FORGEL_TEST_EVENT {"duration": 0.350286, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task (0.350s)
FORGEL_TEST_EVENT {"duration": 0.349815, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer (0.357s)
FORGEL_TEST_EVENT {"duration": 0.357291, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task
passed tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task (0.142s)
FORGEL_TEST_EVENT {"duration": 0.141893, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085734, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict (0.184s)
FORGEL_TEST_EVENT {"duration": 0.183888, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings (0.181s)
FORGEL_TEST_EVENT {"duration": 0.181123, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict (0.200s)
FORGEL_TEST_EVENT {"duration": 0.200478, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed (0.493s)
FORGEL_TEST_EVENT {"duration": 0.492767, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected (0.191s)
FORGEL_TEST_EVENT {"duration": 0.191228, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted (0.182s)
FORGEL_TEST_EVENT {"duration": 0.181831, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again (0.190s)
FORGEL_TEST_EVENT {"duration": 0.189663, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review (0.113s)
FORGEL_TEST_EVENT {"duration": 0.113261, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected (0.190s)
FORGEL_TEST_EVENT {"duration": 0.189511, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected (0.194s)
FORGEL_TEST_EVENT {"duration": 0.193766, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected (0.184s)
FORGEL_TEST_EVENT {"duration": 0.184405, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again (0.202s)
FORGEL_TEST_EVENT {"duration": 0.201862, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting (0.123s)
FORGEL_TEST_EVENT {"duration": 0.123407, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks (1.055s)
FORGEL_TEST_EVENT {"duration": 1.055482, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review (0.126s)
FORGEL_TEST_EVENT {"duration": 0.125907, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict (0.194s)
FORGEL_TEST_EVENT {"duration": 0.193957, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion (0.184s)
FORGEL_TEST_EVENT {"duration": 0.184187, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun (0.210s)
FORGEL_TEST_EVENT {"duration": 0.210323, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted (0.383s)
FORGEL_TEST_EVENT {"duration": 0.38254, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task (1.143s)
FORGEL_TEST_EVENT {"duration": 1.143266, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits (0.518s)
FORGEL_TEST_EVENT {"duration": 0.517742, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event (0.285s)
FORGEL_TEST_EVENT {"duration": 0.284528, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record
passed tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record (0.356s)
FORGEL_TEST_EVENT {"duration": 0.356027, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance
passed tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance (0.356s)
FORGEL_TEST_EVENT {"duration": 0.355927, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069279, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task (0.355s)
FORGEL_TEST_EVENT {"duration": 0.354552, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task (0.181s)
FORGEL_TEST_EVENT {"duration": 0.180909, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_materials_carry_a_long_failed_command_tail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_materials_carry_a_long_failed_command_tail", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_materials_carry_a_long_failed_command_tail (0.231s)
FORGEL_TEST_EVENT {"duration": 0.230787, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_materials_carry_a_long_failed_command_tail", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded (0.180s)
FORGEL_TEST_EVENT {"duration": 0.180407, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state (0.144s)
FORGEL_TEST_EVENT {"duration": 0.144192, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files (0.180s)
FORGEL_TEST_EVENT {"duration": 0.180379, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict (0.180s)
FORGEL_TEST_EVENT {"duration": 0.17969, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_read_file_observation_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_read_file_observation_is_delivered_whole", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_read_file_observation_is_delivered_whole (0.183s)
FORGEL_TEST_EVENT {"duration": 0.183446, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_read_file_observation_is_delivered_whole", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup (0.180s)
FORGEL_TEST_EVENT {"duration": 0.180087, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role (0.129s)
FORGEL_TEST_EVENT {"duration": 0.128962, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone (0.085s)
FORGEL_TEST_EVENT {"duration": 0.085029, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work (0.302s)
FORGEL_TEST_EVENT {"duration": 0.302321, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts (0.324s)
FORGEL_TEST_EVENT {"duration": 0.324114, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role (0.128s)
FORGEL_TEST_EVENT {"duration": 0.128453, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs (0.131s)
FORGEL_TEST_EVENT {"duration": 0.130516, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass (0.184s)
FORGEL_TEST_EVENT {"duration": 0.184318, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_finish"}
running tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs", "type": "test_start"}
passed tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs (0.000s)
running tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions
FORGEL_TEST_EVENT {"duration": 0.000143, "status": "passed", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions", "type": "test_start"}
passed tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused (0.184s)
FORGEL_TEST_EVENT {"duration": 0.184057, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict (0.185s)
FORGEL_TEST_EVENT {"duration": 0.185112, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review", "type": "test_start"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review (0.509s)
FORGEL_TEST_EVENT {"duration": 0.508767, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_reads_a_review_material_page", "type": "test_start"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_reads_a_review_material_page
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_reads_a_review_material_page (0.195s)
FORGEL_TEST_EVENT {"duration": 0.194837, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_reads_a_review_material_page", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose (0.183s)
FORGEL_TEST_EVENT {"duration": 0.183018, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action", "type": "test_start"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action (0.181s)
FORGEL_TEST_EVENT {"duration": 0.181403, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision (0.191s)
FORGEL_TEST_EVENT {"duration": 0.190569, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking (0.201s)
FORGEL_TEST_EVENT {"duration": 0.201298, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes (0.307s)
FORGEL_TEST_EVENT {"duration": 0.307182, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository (0.589s)
FORGEL_TEST_EVENT {"duration": 0.589009, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing (0.607s)
FORGEL_TEST_EVENT {"duration": 0.606618, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task (0.697s)
FORGEL_TEST_EVENT {"duration": 0.696656, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release (0.988s)
FORGEL_TEST_EVENT {"duration": 0.98754, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.577693, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_finish"}
passed tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate (0.578s)
running tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation (0.625s)
FORGEL_TEST_EVENT {"duration": 0.625037, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active (0.555s)
FORGEL_TEST_EVENT {"duration": 0.555328, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied (0.558s)
FORGEL_TEST_EVENT {"duration": 0.557882, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits (1.032s)
FORGEL_TEST_EVENT {"duration": 1.032076, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned (0.626s)
FORGEL_TEST_EVENT {"duration": 0.626021, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned (0.597s)
FORGEL_TEST_EVENT {"duration": 0.597166, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes (1.028s)
FORGEL_TEST_EVENT {"duration": 1.027929, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication (2.667s)
FORGEL_TEST_EVENT {"duration": 2.666521, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped (0.596s)
FORGEL_TEST_EVENT {"duration": 0.595681, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work (0.666s)
FORGEL_TEST_EVENT {"duration": 0.665779, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller (0.573s)
FORGEL_TEST_EVENT {"duration": 0.572732, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff (0.549s)
FORGEL_TEST_EVENT {"duration": 0.549057, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work (0.544s)
FORGEL_TEST_EVENT {"duration": 0.543906, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks (0.582s)
FORGEL_TEST_EVENT {"duration": 0.582354, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task (0.535s)
FORGEL_TEST_EVENT {"duration": 0.53485, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task (0.527s)
FORGEL_TEST_EVENT {"duration": 0.526889, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only
passed tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only (0.580s)
FORGEL_TEST_EVENT {"duration": 0.579641, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available (1.132s)
FORGEL_TEST_EVENT {"duration": 1.132488, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly (0.613s)
FORGEL_TEST_EVENT {"duration": 0.612637, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused (0.533s)
FORGEL_TEST_EVENT {"duration": 0.532819, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence (0.593s)
FORGEL_TEST_EVENT {"duration": 0.593047, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision (0.558s)
FORGEL_TEST_EVENT {"duration": 0.558332, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported (0.585s)
FORGEL_TEST_EVENT {"duration": 0.584668, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository
passed tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository (0.540s)
FORGEL_TEST_EVENT {"duration": 0.540079, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned (0.573s)
FORGEL_TEST_EVENT {"duration": 0.573389, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned (0.624s)
FORGEL_TEST_EVENT {"duration": 0.623975, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor (0.623s)
FORGEL_TEST_EVENT {"duration": 0.622853, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned (0.587s)
FORGEL_TEST_EVENT {"duration": 0.587178, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository (0.982s)
FORGEL_TEST_EVENT {"duration": 0.982362, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it (0.556s)
FORGEL_TEST_EVENT {"duration": 0.555548, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited (0.546s)
FORGEL_TEST_EVENT {"duration": 0.545778, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work (0.601s)
FORGEL_TEST_EVENT {"duration": 0.600793, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed (0.530s)
FORGEL_TEST_EVENT {"duration": 0.52954, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves (1.051s)
FORGEL_TEST_EVENT {"duration": 1.050754, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication (0.587s)
FORGEL_TEST_EVENT {"duration": 0.587443, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation (0.931s)
FORGEL_TEST_EVENT {"duration": 0.931485, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest (1.221s)
FORGEL_TEST_EVENT {"duration": 1.220867, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks (0.531s)
FORGEL_TEST_EVENT {"duration": 0.530536, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled (0.536s)
FORGEL_TEST_EVENT {"duration": 0.536158, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason (0.528s)
FORGEL_TEST_EVENT {"duration": 0.52773, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped (0.614s)
FORGEL_TEST_EVENT {"duration": 0.614053, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both
passed tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both (1.426s)
FORGEL_TEST_EVENT {"duration": 1.425694, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task (0.554s)
FORGEL_TEST_EVENT {"duration": 0.553563, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task (0.546s)
FORGEL_TEST_EVENT {"duration": 0.546048, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.539526, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait (0.540s)
running tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work
passed tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work (0.543s)
FORGEL_TEST_EVENT {"duration": 0.542791, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state
passed tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state (0.535s)
FORGEL_TEST_EVENT {"duration": 0.535297, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding (0.589s)
FORGEL_TEST_EVENT {"duration": 0.588856, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.539616, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_finish"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train (0.540s)
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task (0.531s)
FORGEL_TEST_EVENT {"duration": 0.531045, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release
passed tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release (0.675s)
FORGEL_TEST_EVENT {"duration": 0.675378, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision (0.710s)
FORGEL_TEST_EVENT {"duration": 0.709808, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit (0.594s)
FORGEL_TEST_EVENT {"duration": 0.59395, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused
passed tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused (1.087s)
FORGEL_TEST_EVENT {"duration": 1.086552, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit (0.651s)
FORGEL_TEST_EVENT {"duration": 0.651219, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding (0.715s)
FORGEL_TEST_EVENT {"duration": 0.714691, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running (0.603s)
FORGEL_TEST_EVENT {"duration": 0.602785, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round (0.637s)
FORGEL_TEST_EVENT {"duration": 0.636842, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller (0.591s)
FORGEL_TEST_EVENT {"duration": 0.591062, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused (0.628s)
FORGEL_TEST_EVENT {"duration": 0.627915, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused (0.773s)
FORGEL_TEST_EVENT {"duration": 0.772529, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context (0.722s)
FORGEL_TEST_EVENT {"duration": 0.72163, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately (0.873s)
FORGEL_TEST_EVENT {"duration": 0.873411, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected
passed tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected (0.741s)
FORGEL_TEST_EVENT {"duration": 0.741483, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents (0.682s)
FORGEL_TEST_EVENT {"duration": 0.681951, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks (0.553s)
FORGEL_TEST_EVENT {"duration": 0.552781, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.689979, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_finish"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller (0.690s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused
passed tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused (0.537s)
FORGEL_TEST_EVENT {"duration": 0.536967, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used
passed tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used (0.997s)
FORGEL_TEST_EVENT {"duration": 0.996649, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried (0.580s)
FORGEL_TEST_EVENT {"duration": 0.580163, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor (0.621s)
FORGEL_TEST_EVENT {"duration": 0.621094, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request (0.616s)
FORGEL_TEST_EVENT {"duration": 0.615806, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap (0.591s)
FORGEL_TEST_EVENT {"duration": 0.591365, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity (0.604s)
FORGEL_TEST_EVENT {"duration": 0.604374, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure (0.577s)
FORGEL_TEST_EVENT {"duration": 0.576568, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog (0.521s)
FORGEL_TEST_EVENT {"duration": 0.52102, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks (0.514s)
FORGEL_TEST_EVENT {"duration": 0.514341, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set (0.578s)
FORGEL_TEST_EVENT {"duration": 0.578344, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event
passed tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event (0.533s)
FORGEL_TEST_EVENT {"duration": 0.532523, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task (16.452s)
FORGEL_TEST_EVENT {"duration": 16.452069, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings (17.573s)
FORGEL_TEST_EVENT {"duration": 17.573166, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees (0.636s)
FORGEL_TEST_EVENT {"duration": 0.635572, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files
passed tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files (1.093s)
FORGEL_TEST_EVENT {"duration": 1.092985, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework (0.607s)
FORGEL_TEST_EVENT {"duration": 0.606693, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only (0.698s)
FORGEL_TEST_EVENT {"duration": 0.697848, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set
passed tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set (0.536s)
FORGEL_TEST_EVENT {"duration": 0.536177, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller (0.714s)
FORGEL_TEST_EVENT {"duration": 0.714324, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository (1.708s)
FORGEL_TEST_EVENT {"duration": 1.708046, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains (0.726s)
FORGEL_TEST_EVENT {"duration": 0.725613, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing (1.125s)
FORGEL_TEST_EVENT {"duration": 1.124783, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused (0.580s)
FORGEL_TEST_EVENT {"duration": 0.579853, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing (0.563s)
FORGEL_TEST_EVENT {"duration": 0.563083, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan (0.509s)
FORGEL_TEST_EVENT {"duration": 0.509251, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release (1.450s)
FORGEL_TEST_EVENT {"duration": 1.450272, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code (0.586s)
FORGEL_TEST_EVENT {"duration": 0.586072, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings (1.012s)
FORGEL_TEST_EVENT {"duration": 1.01221, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line
passed tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line (0.491s)
FORGEL_TEST_EVENT {"duration": 0.491332, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck (0.618s)
FORGEL_TEST_EVENT {"duration": 0.617884, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan (0.526s)
FORGEL_TEST_EVENT {"duration": 0.526049, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict (0.568s)
FORGEL_TEST_EVENT {"duration": 0.56826, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits (0.538s)
FORGEL_TEST_EVENT {"duration": 0.537575, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer (0.611s)
FORGEL_TEST_EVENT {"duration": 0.610556, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings (0.624s)
FORGEL_TEST_EVENT {"duration": 0.623639, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state (0.498s)
FORGEL_TEST_EVENT {"duration": 0.498235, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default (0.500s)
FORGEL_TEST_EVENT {"duration": 0.500093, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement (0.490s)
FORGEL_TEST_EVENT {"duration": 0.489974, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action (0.572s)
FORGEL_TEST_EVENT {"duration": 0.57173, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page (0.613s)
FORGEL_TEST_EVENT {"duration": 0.613471, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap (0.568s)
FORGEL_TEST_EVENT {"duration": 0.568424, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix (0.483s)
FORGEL_TEST_EVENT {"duration": 0.482706, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors (0.598s)
FORGEL_TEST_EVENT {"duration": 0.598001, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged (0.572s)
FORGEL_TEST_EVENT {"duration": 0.571844, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs (0.614s)
FORGEL_TEST_EVENT {"duration": 0.614433, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict (0.571s)
FORGEL_TEST_EVENT {"duration": 0.570889, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release (0.564s)
FORGEL_TEST_EVENT {"duration": 0.563682, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix (0.541s)
FORGEL_TEST_EVENT {"duration": 0.541208, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context (0.534s)
FORGEL_TEST_EVENT {"duration": 0.534098, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement (0.550s)
FORGEL_TEST_EVENT {"duration": 0.550078, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases (0.576s)
FORGEL_TEST_EVENT {"duration": 0.576355, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs (0.636s)
FORGEL_TEST_EVENT {"duration": 0.635823, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions (0.507s)
FORGEL_TEST_EVENT {"duration": 0.506988, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings (0.621s)
FORGEL_TEST_EVENT {"duration": 0.620828, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls (0.589s)
FORGEL_TEST_EVENT {"duration": 0.588935, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page (0.572s)
FORGEL_TEST_EVENT {"duration": 0.572022, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text (0.577s)
FORGEL_TEST_EVENT {"duration": 0.576952, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text (0.568s)
FORGEL_TEST_EVENT {"duration": 0.567805, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision (0.570s)
FORGEL_TEST_EVENT {"duration": 0.570248, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict (0.572s)
FORGEL_TEST_EVENT {"duration": 0.572099, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings (0.622s)
FORGEL_TEST_EVENT {"duration": 0.621861, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions (0.591s)
FORGEL_TEST_EVENT {"duration": 0.591155, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls (0.582s)
FORGEL_TEST_EVENT {"duration": 0.582244, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools (0.589s)
FORGEL_TEST_EVENT {"duration": 0.588569, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions (0.575s)
FORGEL_TEST_EVENT {"duration": 0.575334, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result (0.655s)
FORGEL_TEST_EVENT {"duration": 0.65548, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit (0.596s)
FORGEL_TEST_EVENT {"duration": 0.596382, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk (0.614s)
FORGEL_TEST_EVENT {"duration": 0.614153, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission (0.615s)
FORGEL_TEST_EVENT {"duration": 0.61502, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call (0.578s)
FORGEL_TEST_EVENT {"duration": 0.578293, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose (0.639s)
FORGEL_TEST_EVENT {"duration": 0.638628, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text (0.633s)
FORGEL_TEST_EVENT {"duration": 0.63293, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text (0.591s)
FORGEL_TEST_EVENT {"duration": 0.591301, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues (0.601s)
FORGEL_TEST_EVENT {"duration": 0.600583, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools (0.615s)
FORGEL_TEST_EVENT {"duration": 0.614879, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete (2.447s)
FORGEL_TEST_EVENT {"duration": 2.44729, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error (0.545s)
FORGEL_TEST_EVENT {"duration": 0.54497, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error (0.541s)
FORGEL_TEST_EVENT {"duration": 0.540902, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release (0.962s)
FORGEL_TEST_EVENT {"duration": 0.962173, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.588286, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_finish"}
passed tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it (0.588s)
running tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks (0.521s)
FORGEL_TEST_EVENT {"duration": 0.520777, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs (0.549s)
FORGEL_TEST_EVENT {"duration": 0.548977, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit
passed tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit (0.558s)
FORGEL_TEST_EVENT {"duration": 0.557751, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions (0.526s)
FORGEL_TEST_EVENT {"duration": 0.525513, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree (18.084s)
FORGEL_TEST_EVENT {"duration": 18.084471, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state (1.000s)
FORGEL_TEST_EVENT {"duration": 1.00034, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release (0.527s)
FORGEL_TEST_EVENT {"duration": 0.526642, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_version_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_version_rules (0.486s)
FORGEL_TEST_EVENT {"duration": 0.485635, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output (1.860s)
FORGEL_TEST_EVENT {"duration": 1.860392, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure (0.150s)
FORGEL_TEST_EVENT {"duration": 0.149783, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task
passed tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task (0.139s)
FORGEL_TEST_EVENT {"duration": 0.139165, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa (0.145s)
FORGEL_TEST_EVENT {"duration": 0.144504, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole
passed tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole (0.152s)
FORGEL_TEST_EVENT {"duration": 0.152403, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails
passed tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails (0.016s)
running tests.test_task_qa.TaskQATest.test_a_successful_test_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.016211, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_successful_test_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_successful_test_command_keeps_its_complete_output (1.853s)
FORGEL_TEST_EVENT {"duration": 1.853172, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_successful_test_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository
passed tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository (0.196s)
FORGEL_TEST_EVENT {"duration": 0.195729, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder (0.198s)
FORGEL_TEST_EVENT {"duration": 0.197608, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure (0.017s)
running tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks
FORGEL_TEST_EVENT {"duration": 0.017086, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks (0.013s)
running tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output
FORGEL_TEST_EVENT {"duration": 0.012656, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output (0.145s)
FORGEL_TEST_EVENT {"duration": 0.145153, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment (0.146s)
FORGEL_TEST_EVENT {"duration": 0.145501, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks (0.148s)
FORGEL_TEST_EVENT {"duration": 0.147599, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run (0.203s)
FORGEL_TEST_EVENT {"duration": 0.203268, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository (0.145s)
FORGEL_TEST_EVENT {"duration": 0.145048, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_executed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_executed (0.149s)
FORGEL_TEST_EVENT {"duration": 0.149042, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback (0.143s)
FORGEL_TEST_EVENT {"duration": 0.143486, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green (0.015s)
running tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code
FORGEL_TEST_EVENT {"duration": 0.014565, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code (0.082s)
FORGEL_TEST_EVENT {"duration": 0.082311, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014171, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_finish"}
running tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000712, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_start"}
running tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path
passed tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001143, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_finish"}
running tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_start"}
passed tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000679, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_finish"}
running tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_start"}
passed tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000372, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_finish"}
running tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000293, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required
passed tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00028, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker
passed tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000983, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced
passed tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00028, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_start"}
running tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported
passed tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000313, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_start"}
running tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported
passed tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000284, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000648, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output (0.097s)
FORGEL_TEST_EVENT {"duration": 0.097364, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output
passed tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000931, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code
passed tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container
FORGEL_TEST_EVENT {"duration": 0.000584, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container (0.001s)
running tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call
FORGEL_TEST_EVENT {"duration": 0.000611, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call (0.001s)
running tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic
FORGEL_TEST_EVENT {"duration": 0.001053, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00194, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_successful_sandbox_command_keeps_its_complete_output", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_successful_sandbox_command_keeps_its_complete_output
passed tests.test_sandbox.SessionTest.test_a_successful_sandbox_command_keeps_its_complete_output (0.101s)
FORGEL_TEST_EVENT {"duration": 0.100925, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_successful_sandbox_command_keeps_its_complete_output", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_successful_start_with_long_output_keeps_it_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_successful_start_with_long_output_keeps_it_whole", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_successful_start_with_long_output_keeps_it_whole (0.002s)
running tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected
FORGEL_TEST_EVENT {"duration": 0.002154, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_successful_start_with_long_output_keeps_it_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected (0.001s)
running tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository
FORGEL_TEST_EVENT {"duration": 0.000535, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository (0.001s)
running tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled
FORGEL_TEST_EVENT {"duration": 0.000654, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled (0.000s)
running tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container
FORGEL_TEST_EVENT {"duration": 0.00028, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container (0.001s)
running tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly
FORGEL_TEST_EVENT {"duration": 0.000557, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly (0.001s)
running tests.test_sandbox.SessionTest.test_read_only_can_be_disabled
FORGEL_TEST_EVENT {"duration": 0.000566, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_read_only_can_be_disabled (0.001s)
running tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands
FORGEL_TEST_EVENT {"duration": 0.000566, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands (0.001s)
running tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only
FORGEL_TEST_EVENT {"duration": 0.000647, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only (0.001s)
running tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit
FORGEL_TEST_EVENT {"duration": 0.000877, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit (0.001s)
running tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository
FORGEL_TEST_EVENT {"duration": 0.000551, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000448, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000313, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.001s)
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
FORGEL_TEST_EVENT {"duration": 0.000854, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.1e-05, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000237, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000219, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.213s)
FORGEL_TEST_EVENT {"duration": 0.213447, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.218s)
FORGEL_TEST_EVENT {"duration": 0.218394, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.001s)
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
FORGEL_TEST_EVENT {"duration": 0.000742, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000423, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000414, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000314, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.272s)
FORGEL_TEST_EVENT {"duration": 0.271695, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.495s)
FORGEL_TEST_EVENT {"duration": 0.495254, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.743s)
FORGEL_TEST_EVENT {"duration": 0.742961, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact
passed tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095495, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.101s)
FORGEL_TEST_EVENT {"duration": 0.101481, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.422s)
FORGEL_TEST_EVENT {"duration": 0.421597, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop (0.921s)
FORGEL_TEST_EVENT {"duration": 0.920578, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.756s)
FORGEL_TEST_EVENT {"duration": 0.756006, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.633s)
FORGEL_TEST_EVENT {"duration": 0.632939, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole (0.191s)
FORGEL_TEST_EVENT {"duration": 0.190516, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output (0.101s)
FORGEL_TEST_EVENT {"duration": 0.100549, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact
passed tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact (0.097s)
FORGEL_TEST_EVENT {"duration": 0.096728, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (0.892s)
FORGEL_TEST_EVENT {"duration": 0.891659, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.714s)
FORGEL_TEST_EVENT {"duration": 0.714027, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.815s)
FORGEL_TEST_EVENT {"duration": 0.814695, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.663s)
FORGEL_TEST_EVENT {"duration": 0.662799, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.518s)
FORGEL_TEST_EVENT {"duration": 0.518231, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.100s)
FORGEL_TEST_EVENT {"duration": 1.099505, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.118s)
FORGEL_TEST_EVENT {"duration": 1.11801, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.275s)
FORGEL_TEST_EVENT {"duration": 0.275189, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.417s)
FORGEL_TEST_EVENT {"duration": 0.417169, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.717s)
FORGEL_TEST_EVENT {"duration": 0.717104, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.097s)
FORGEL_TEST_EVENT {"duration": 0.096851, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.415s)
FORGEL_TEST_EVENT {"duration": 0.415198, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.404s)
FORGEL_TEST_EVENT {"duration": 0.404045, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.412s)
FORGEL_TEST_EVENT {"duration": 0.411525, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.982s)
FORGEL_TEST_EVENT {"duration": 0.98212, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.407s)
FORGEL_TEST_EVENT {"duration": 0.406522, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.973s)
FORGEL_TEST_EVENT {"duration": 0.973104, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.585s)
FORGEL_TEST_EVENT {"duration": 0.584958, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.999s)
FORGEL_TEST_EVENT {"duration": 0.999031, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (1.634s)
FORGEL_TEST_EVENT {"duration": 1.634181, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.184s)
FORGEL_TEST_EVENT {"duration": 0.183765, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090798, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_decision_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_decision_is_parsed (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016606, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output (0.195s)
FORGEL_TEST_EVENT {"duration": 0.195415, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017474, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013932, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again
passed tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013456, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00766, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007731, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec (0.018s)
running tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.018117, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output (0.193s)
FORGEL_TEST_EVENT {"duration": 0.193162, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_transport_error_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_transport_error_is_retried (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016761, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted
passed tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014071, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013143, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again
passed tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013293, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision (0.015s)
running tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.014508, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014004, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014101, "status": "passed", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007752, "status": "passed", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_finish_is_a_progress_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_finish_is_a_progress_operation (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008955, "status": "passed", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request (0.015s)
running tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work
FORGEL_TEST_EVENT {"duration": 0.014822, "status": "passed", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007952, "status": "passed", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file
passed tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file (0.015s)
running tests.test_controller.ControllerTest.test_the_controller_can_page_the_context
FORGEL_TEST_EVENT {"duration": 0.015395, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_page_the_context (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015664, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015355, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007805, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions
passed tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018029, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_start"}
running tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable
passed tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable (0.015s)
running tests.test_controller.ControllerTest.test_tool_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.01525, "status": "passed", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_tool_markup_is_asked_again (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016487, "status": "passed", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_xml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_xml_markup_is_asked_again (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014521, "status": "passed", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_start"}
running tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation
passed tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation (0.000s)
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014489, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision
passed tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014415, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008005, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007834, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision (0.032s)
FORGEL_TEST_EVENT {"duration": 0.03245, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support
passed tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014491, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need
passed tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008048, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013972, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013544, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017878, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018859, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped
passed tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024581, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05271, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues
passed tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues (0.016s)
running tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order
FORGEL_TEST_EVENT {"duration": 0.0162, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018296, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages
passed tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015544, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_finish"}

----------------------------------------------------------------------
Ran 515 tests in 252.496s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 515, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
