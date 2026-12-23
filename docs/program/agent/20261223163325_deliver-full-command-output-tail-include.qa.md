# Task QA: Deliver full command output, tail included, to every role that reads it

- Task: `20261223163325_deliver-full-command-output-tail-include`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-23T18:04:47+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_command_output tests.test_context_window tests.test_session_context tests.test_web_tools tests.test_repo_tools tests.test_coding_agent tests.test_task_review tests.test_task_review_native tests.test_release_train tests.test_task_qa tests.test_sandbox tests.test_watchdog tests.test_controller
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.8e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_finish"}
passed tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error (0.000s)
running tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output
passed tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output (0.000s)
running tests.test_command_output.PagingTest.test_an_empty_output_is_one_page
passed tests.test_command_output.PagingTest.test_an_empty_output_is_one_page (0.000s)
running tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output
passed tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output (0.000s)
running tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail
passed tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output (0.002s)
running tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest
FORGEL_TEST_EVENT {"duration": 0.002422, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest (0.003s)
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records
FORGEL_TEST_EVENT {"duration": 0.003367, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it
FORGEL_TEST_EVENT {"duration": 0.0003, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it (0.002s)
running tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page
FORGEL_TEST_EVENT {"duration": 0.001697, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page (0.002s)
running tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts
FORGEL_TEST_EVENT {"duration": 0.001771, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001918, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated", "type": "test_start"}
running tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated
passed tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000184, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_page_text_is_one_based", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_page_text_is_one_based", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget", "type": "test_start"}
running tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error
passed tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error (0.000s)
running tests.test_context_window.ContextWindowTest.test_page_text_is_one_based
passed tests.test_context_window.ContextWindowTest.test_page_text_is_one_based (0.000s)
running tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget
passed tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000145, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget", "type": "test_finish"}
running tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_compaction_threshold", "type": "test_start"}
passed tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand (0.000s)
running tests.test_session_context.BudgetTest.test_compaction_threshold
passed tests.test_session_context.BudgetTest.test_compaction_threshold (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000598, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_compaction_threshold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap", "type": "test_start"}
running tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap", "type": "test_finish"}
passed tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap (0.000s)
running tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter", "type": "test_start"}
passed tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter (0.000s)
running tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic
passed tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic (0.000s)
running tests.test_session_context.EstimateTest.test_messages_tokens_sums_content
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.5e-05, "status": "passed", "test": "tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.EstimateTest.test_messages_tokens_sums_content", "type": "test_start"}
passed tests.test_session_context.EstimateTest.test_messages_tokens_sums_content (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000254, "status": "passed", "test": "tests.test_session_context.EstimateTest.test_messages_tokens_sums_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_a_long_observation_is_carried_whole", "type": "test_start"}
running tests.test_session_context.SessionStateTest.test_a_long_observation_is_carried_whole
passed tests.test_session_context.SessionStateTest.test_a_long_observation_is_carried_whole (0.126s)
running tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue
FORGEL_TEST_EVENT {"duration": 0.126387, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_a_long_observation_is_carried_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue (0.000s)
running tests.test_session_context.SessionStateTest.test_state_is_bounded
FORGEL_TEST_EVENT {"duration": 0.000195, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_state_is_bounded", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_state_is_bounded (0.003s)
running tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff
FORGEL_TEST_EVENT {"duration": 0.002695, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_state_is_bounded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff (0.000s)
running tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits
FORGEL_TEST_EVENT {"duration": 0.000211, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000487, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.DeepSeekProviderTest.test_fetch_uses_the_native_fetch_api", "type": "test_start"}
running tests.test_web_tools.DeepSeekProviderTest.test_fetch_uses_the_native_fetch_api
passed tests.test_web_tools.DeepSeekProviderTest.test_fetch_uses_the_native_fetch_api (0.000s)
running tests.test_web_tools.DeepSeekProviderTest.test_other_models_fall_back_to_the_public_web
FORGEL_TEST_EVENT {"duration": 0.000315, "status": "passed", "test": "tests.test_web_tools.DeepSeekProviderTest.test_fetch_uses_the_native_fetch_api", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.DeepSeekProviderTest.test_other_models_fall_back_to_the_public_web", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_web_tools.DeepSeekProviderTest.test_other_models_fall_back_to_the_public_web", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.DeepSeekProviderTest.test_search_uses_the_native_tools_api", "type": "test_start"}
passed tests.test_web_tools.DeepSeekProviderTest.test_other_models_fall_back_to_the_public_web (0.000s)
running tests.test_web_tools.DeepSeekProviderTest.test_search_uses_the_native_tools_api
passed tests.test_web_tools.DeepSeekProviderTest.test_search_uses_the_native_tools_api (0.000s)
running tests.test_web_tools.DeepSeekProviderTest.test_the_deepseek_profile_selects_the_native_provider
FORGEL_TEST_EVENT {"duration": 0.000127, "status": "passed", "test": "tests.test_web_tools.DeepSeekProviderTest.test_search_uses_the_native_tools_api", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.DeepSeekProviderTest.test_the_deepseek_profile_selects_the_native_provider", "type": "test_start"}
passed tests.test_web_tools.DeepSeekProviderTest.test_the_deepseek_profile_selects_the_native_provider (0.000s)
running tests.test_web_tools.WebToolsTest.test_fetch_delivers_the_whole_page_including_the_tail
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_web_tools.DeepSeekProviderTest.test_the_deepseek_profile_selects_the_native_provider", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_fetch_delivers_the_whole_page_including_the_tail", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_fetch_delivers_the_whole_page_including_the_tail (0.006s)
running tests.test_web_tools.WebToolsTest.test_fetch_strips_html_and_keeps_the_source
FORGEL_TEST_EVENT {"duration": 0.005781, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_fetch_delivers_the_whole_page_including_the_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_fetch_strips_html_and_keeps_the_source", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_fetch_strips_html_and_keeps_the_source (0.000s)
running tests.test_web_tools.WebToolsTest.test_private_hosts_are_refused
FORGEL_TEST_EVENT {"duration": 0.000376, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_fetch_strips_html_and_keeps_the_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_private_hosts_are_refused", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_private_hosts_are_refused (0.000s)
running tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_fetch
FORGEL_TEST_EVENT {"duration": 0.000146, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_private_hosts_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_fetch", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_fetch (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000369, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_fetch", "type": "test_finish"}
running tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_search
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_search", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_search (0.000s)
running tests.test_web_tools.WebToolsTest.test_repo_action_uses_the_selected_provider
FORGEL_TEST_EVENT {"duration": 0.000241, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_search", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_uses_the_selected_provider", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_uses_the_selected_provider", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_search_returns_title_url_and_snippet", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_repo_action_uses_the_selected_provider (0.000s)
running tests.test_web_tools.WebToolsTest.test_search_returns_title_url_and_snippet
passed tests.test_web_tools.WebToolsTest.test_search_returns_title_url_and_snippet (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000515, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_search_returns_title_url_and_snippet", "type": "test_finish"}
running tests.test_repo_tools.RepoToolsOutputTest.test_a_long_line_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_a_long_line_is_delivered_whole", "type": "test_start"}
passed tests.test_repo_tools.RepoToolsOutputTest.test_a_long_line_is_delivered_whole (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002323, "status": "passed", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_a_long_line_is_delivered_whole", "type": "test_finish"}
running tests.test_repo_tools.RepoToolsOutputTest.test_list_files_returns_every_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_list_files_returns_every_entry", "type": "test_start"}
passed tests.test_repo_tools.RepoToolsOutputTest.test_list_files_returns_every_entry (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052391, "status": "passed", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_list_files_returns_every_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_search_files_returns_every_match_and_full_lines", "type": "test_start"}
running tests.test_repo_tools.RepoToolsOutputTest.test_search_files_returns_every_match_and_full_lines
passed tests.test_repo_tools.RepoToolsOutputTest.test_search_files_returns_every_match_and_full_lines (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001451, "status": "passed", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_search_files_returns_every_match_and_full_lines", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole
passed tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole (0.484s)
FORGEL_TEST_EVENT {"duration": 0.483572, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit (0.446s)
FORGEL_TEST_EVENT {"duration": 0.445691, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project (0.368s)
FORGEL_TEST_EVENT {"duration": 0.36842, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output (0.461s)
FORGEL_TEST_EVENT {"duration": 0.460555, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files (0.435s)
FORGEL_TEST_EVENT {"duration": 0.434639, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository (0.745s)
FORGEL_TEST_EVENT {"duration": 0.745276, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded (0.540s)
FORGEL_TEST_EVENT {"duration": 0.540377, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt (0.709s)
FORGEL_TEST_EVENT {"duration": 0.708864, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task (0.472s)
FORGEL_TEST_EVENT {"duration": 0.472232, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over (0.372s)
FORGEL_TEST_EVENT {"duration": 0.371623, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt (0.475s)
FORGEL_TEST_EVENT {"duration": 0.475385, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call (0.278s)
FORGEL_TEST_EVENT {"duration": 0.277577, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions
passed tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions (0.558s)
FORGEL_TEST_EVENT {"duration": 0.558168, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt (0.549s)
FORGEL_TEST_EVENT {"duration": 0.548735, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work (0.433s)
FORGEL_TEST_EVENT {"duration": 0.433153, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show (0.274s)
FORGEL_TEST_EVENT {"duration": 0.273758, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done
passed tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done (0.469s)
FORGEL_TEST_EVENT {"duration": 0.46896, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share
passed tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share (0.984s)
FORGEL_TEST_EVENT {"duration": 0.983873, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected (0.274s)
FORGEL_TEST_EVENT {"duration": 0.274204, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size (0.280s)
FORGEL_TEST_EVENT {"duration": 0.279973, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why
passed tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why (0.275s)
FORGEL_TEST_EVENT {"duration": 0.274579, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config
passed tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config (0.275s)
FORGEL_TEST_EVENT {"duration": 0.275446, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens (0.281s)
FORGEL_TEST_EVENT {"duration": 0.280708, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions
passed tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions (0.973s)
FORGEL_TEST_EVENT {"duration": 0.97328, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task (0.985s)
FORGEL_TEST_EVENT {"duration": 0.985028, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them (0.973s)
FORGEL_TEST_EVENT {"duration": 0.972508, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded (0.542s)
FORGEL_TEST_EVENT {"duration": 0.541695, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers
passed tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers (0.278s)
FORGEL_TEST_EVENT {"duration": 0.278437, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit
passed tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit (0.277s)
FORGEL_TEST_EVENT {"duration": 0.276781, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha (0.281s)
FORGEL_TEST_EVENT {"duration": 0.281211, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files (0.591s)
FORGEL_TEST_EVENT {"duration": 0.591343, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell (0.281s)
FORGEL_TEST_EVENT {"duration": 0.280847, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured
passed tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured (0.612s)
FORGEL_TEST_EVENT {"duration": 0.611537, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files (0.656s)
FORGEL_TEST_EVENT {"duration": 0.656275, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work (0.722s)
FORGEL_TEST_EVENT {"duration": 0.722442, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact
passed tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact (0.665s)
FORGEL_TEST_EVENT {"duration": 0.665254, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files (0.637s)
FORGEL_TEST_EVENT {"duration": 0.637289, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues (0.563s)
[agent] 20261223180106_inspect-and-finish: context handoff to session 2 (~9746/3072 tokens)
FORGEL_TEST_EVENT {"duration": 0.563207, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task (1.175s)
FORGEL_TEST_EVENT {"duration": 1.174688, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed (0.438s)
FORGEL_TEST_EVENT {"duration": 0.43754, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed
passed tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed (0.326s)
FORGEL_TEST_EVENT {"duration": 0.32607, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files (0.714s)
FORGEL_TEST_EVENT {"duration": 0.714182, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails (0.528s)
FORGEL_TEST_EVENT {"duration": 0.528259, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost (1.728s)
FORGEL_TEST_EVENT {"duration": 1.727658, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change (0.326s)
FORGEL_TEST_EVENT {"duration": 0.325629, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text (0.283s)
FORGEL_TEST_EVENT {"duration": 0.282501, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash (0.325s)
FORGEL_TEST_EVENT {"duration": 0.325455, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable (0.322s)
FORGEL_TEST_EVENT {"duration": 0.321639, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration (0.296s)
FORGEL_TEST_EVENT {"duration": 0.296045, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs
passed tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs (1.159s)
FORGEL_TEST_EVENT {"duration": 1.15937, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step (0.815s)
[agent] 20261223180114_record-the-handoff: context handoff to session 2 (~6000/3072 tokens)
[agent] 20261223180114_record-the-handoff: context handoff to session 3 (~10345/3072 tokens)
FORGEL_TEST_EVENT {"duration": 0.814683, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session
passed tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session (1.114s)
FORGEL_TEST_EVENT {"duration": 1.114075, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry (0.512s)
FORGEL_TEST_EVENT {"duration": 0.511562, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary (0.441s)
FORGEL_TEST_EVENT {"duration": 0.440845, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected
passed tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected (0.700s)
FORGEL_TEST_EVENT {"duration": 0.700151, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed (0.446s)
FORGEL_TEST_EVENT {"duration": 0.446391, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_prompt_observation_is_delivered_in_full
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_prompt_observation_is_delivered_in_full", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_prompt_observation_is_delivered_in_full (0.439s)
FORGEL_TEST_EVENT {"duration": 0.438889, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_prompt_observation_is_delivered_in_full", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes (0.378s)
FORGEL_TEST_EVENT {"duration": 0.378277, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines (0.443s)
FORGEL_TEST_EVENT {"duration": 0.443262, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing (0.312s)
FORGEL_TEST_EVENT {"duration": 0.311908, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action (0.319s)
FORGEL_TEST_EVENT {"duration": 0.318636, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file (0.310s)
FORGEL_TEST_EVENT {"duration": 0.310332, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action (0.612s)
FORGEL_TEST_EVENT {"duration": 0.611797, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript
passed tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript (0.592s)
FORGEL_TEST_EVENT {"duration": 0.591662, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state (0.439s)
FORGEL_TEST_EVENT {"duration": 0.438739, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools (0.282s)
FORGEL_TEST_EVENT {"duration": 0.282492, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file (0.280s)
FORGEL_TEST_EVENT {"duration": 0.280446, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets
passed tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets (0.333s)
FORGEL_TEST_EVENT {"duration": 0.333013, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries (0.285s)
FORGEL_TEST_EVENT {"duration": 0.285316, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path (0.343s)
FORGEL_TEST_EVENT {"duration": 0.343494, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match
passed tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match (0.293s)
FORGEL_TEST_EVENT {"duration": 0.292976, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode (0.347s)
FORGEL_TEST_EVENT {"duration": 0.347241, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository (0.349s)
FORGEL_TEST_EVENT {"duration": 0.349481, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware (0.403s)
FORGEL_TEST_EVENT {"duration": 0.403173, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop (0.615s)
FORGEL_TEST_EVENT {"duration": 0.61511, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded
passed tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded (0.483s)
FORGEL_TEST_EVENT {"duration": 0.483297, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e (0.293s)
FORGEL_TEST_EVENT {"duration": 0.293246, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs
passed tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs (0.345s)
FORGEL_TEST_EVENT {"duration": 0.345221, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision (0.594s)
FORGEL_TEST_EVENT {"duration": 0.593808, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files (0.443s)
FORGEL_TEST_EVENT {"duration": 0.442724, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file (0.364s)
FORGEL_TEST_EVENT {"duration": 0.363849, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file (0.420s)
FORGEL_TEST_EVENT {"duration": 0.420182, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads
passed tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads (0.330s)
FORGEL_TEST_EVENT {"duration": 0.330406, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files (0.492s)
FORGEL_TEST_EVENT {"duration": 0.49166, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome (0.378s)
FORGEL_TEST_EVENT {"duration": 0.3784, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed (0.281s)
FORGEL_TEST_EVENT {"duration": 0.280731, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules (0.316s)
FORGEL_TEST_EVENT {"duration": 0.315996, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over (0.326s)
FORGEL_TEST_EVENT {"duration": 0.325674, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.444973, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried", "type": "test_finish"}
passed tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried (0.445s)
running tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file (0.284s)
FORGEL_TEST_EVENT {"duration": 0.283979, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change
passed tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change (0.280s)
FORGEL_TEST_EVENT {"duration": 0.279876, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read
passed tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read (0.277s)
FORGEL_TEST_EVENT {"duration": 0.277275, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read", "type": "test_finish"}
running tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_start"}
passed tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e (0.000s)
running tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned
passed tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned (0.178s)
FORGEL_TEST_EVENT {"duration": 0.178079, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported (0.319s)
FORGEL_TEST_EVENT {"duration": 0.318805, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review (0.290s)
FORGEL_TEST_EVENT {"duration": 0.290498, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task (0.248s)
FORGEL_TEST_EVENT {"duration": 0.247731, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance (0.351s)
FORGEL_TEST_EVENT {"duration": 0.350955, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record (0.356s)
FORGEL_TEST_EVENT {"duration": 0.35563, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished (0.343s)
FORGEL_TEST_EVENT {"duration": 0.343031, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly
passed tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly (0.459s)
FORGEL_TEST_EVENT {"duration": 0.459044, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait (0.353s)
FORGEL_TEST_EVENT {"duration": 0.352523, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy (0.351s)
FORGEL_TEST_EVENT {"duration": 0.350506, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task (0.351s)
FORGEL_TEST_EVENT {"duration": 0.351054, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.337325, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_finish"}
passed tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer (0.337s)
running tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task (0.164s)
FORGEL_TEST_EVENT {"duration": 0.164148, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path (0.082s)
FORGEL_TEST_EVENT {"duration": 0.081832, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict (0.187s)
FORGEL_TEST_EVENT {"duration": 0.186661, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings (0.188s)
FORGEL_TEST_EVENT {"duration": 0.187612, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict (0.180s)
FORGEL_TEST_EVENT {"duration": 0.18027, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed
passed tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed (0.401s)
FORGEL_TEST_EVENT {"duration": 0.401122, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected (0.178s)
FORGEL_TEST_EVENT {"duration": 0.177693, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted (0.178s)
FORGEL_TEST_EVENT {"duration": 0.177559, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again (0.180s)
FORGEL_TEST_EVENT {"duration": 0.179591, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review (0.104s)
FORGEL_TEST_EVENT {"duration": 0.10409, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected (0.176s)
FORGEL_TEST_EVENT {"duration": 0.175847, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected (0.176s)
FORGEL_TEST_EVENT {"duration": 0.175814, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected (0.180s)
FORGEL_TEST_EVENT {"duration": 0.179556, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again (0.188s)
FORGEL_TEST_EVENT {"duration": 0.187906, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104287, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks (1.022s)
FORGEL_TEST_EVENT {"duration": 1.022448, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review (0.108s)
FORGEL_TEST_EVENT {"duration": 0.107834, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict (0.178s)
FORGEL_TEST_EVENT {"duration": 0.177758, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion (0.179s)
FORGEL_TEST_EVENT {"duration": 0.178741, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun
passed tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun (0.216s)
FORGEL_TEST_EVENT {"duration": 0.216457, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted (0.353s)
FORGEL_TEST_EVENT {"duration": 0.353356, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task (1.138s)
FORGEL_TEST_EVENT {"duration": 1.137566, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits (0.504s)
FORGEL_TEST_EVENT {"duration": 0.503774, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event (0.284s)
FORGEL_TEST_EVENT {"duration": 0.283576, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record (0.282s)
FORGEL_TEST_EVENT {"duration": 0.282223, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance (0.353s)
FORGEL_TEST_EVENT {"duration": 0.352665, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed
passed tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067725, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task (0.349s)
FORGEL_TEST_EVENT {"duration": 0.349489, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task (0.177s)
FORGEL_TEST_EVENT {"duration": 0.177366, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_materials_carry_a_long_failed_command_tail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_materials_carry_a_long_failed_command_tail", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_materials_carry_a_long_failed_command_tail (0.228s)
FORGEL_TEST_EVENT {"duration": 0.228458, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_materials_carry_a_long_failed_command_tail", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded (0.179s)
FORGEL_TEST_EVENT {"duration": 0.179214, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state (0.142s)
FORGEL_TEST_EVENT {"duration": 0.142374, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files (0.177s)
FORGEL_TEST_EVENT {"duration": 0.177378, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict (0.181s)
FORGEL_TEST_EVENT {"duration": 0.180669, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_read_file_observation_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_read_file_observation_is_delivered_whole", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_read_file_observation_is_delivered_whole (0.187s)
FORGEL_TEST_EVENT {"duration": 0.187426, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_read_file_observation_is_delivered_whole", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup (0.185s)
FORGEL_TEST_EVENT {"duration": 0.184568, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role (0.131s)
FORGEL_TEST_EVENT {"duration": 0.130733, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone (0.082s)
FORGEL_TEST_EVENT {"duration": 0.082474, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work (0.250s)
FORGEL_TEST_EVENT {"duration": 0.249529, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts (0.475s)
FORGEL_TEST_EVENT {"duration": 0.47467, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role (0.139s)
FORGEL_TEST_EVENT {"duration": 0.138745, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs (0.130s)
FORGEL_TEST_EVENT {"duration": 0.130252, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass (0.180s)
FORGEL_TEST_EVENT {"duration": 0.179625, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_finish"}
running tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs", "type": "test_start"}
passed tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000143, "status": "passed", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions", "type": "test_start"}
running tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions
passed tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused (0.189s)
FORGEL_TEST_EVENT {"duration": 0.189078, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict (0.196s)
FORGEL_TEST_EVENT {"duration": 0.196026, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review (0.525s)
FORGEL_TEST_EVENT {"duration": 0.524569, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_reads_a_review_material_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_reads_a_review_material_page", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_reads_a_review_material_page (0.188s)
FORGEL_TEST_EVENT {"duration": 0.187809, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_reads_a_review_material_page", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose (0.184s)
FORGEL_TEST_EVENT {"duration": 0.184026, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action (0.181s)
FORGEL_TEST_EVENT {"duration": 0.180782, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision (0.184s)
FORGEL_TEST_EVENT {"duration": 0.184099, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking (0.214s)
FORGEL_TEST_EVENT {"duration": 0.214388, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes (0.296s)
FORGEL_TEST_EVENT {"duration": 0.296226, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository (0.578s)
FORGEL_TEST_EVENT {"duration": 0.57828, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing (0.568s)
FORGEL_TEST_EVENT {"duration": 0.567788, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task (0.589s)
FORGEL_TEST_EVENT {"duration": 0.589096, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release (0.976s)
FORGEL_TEST_EVENT {"duration": 0.975795, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate (0.612s)
FORGEL_TEST_EVENT {"duration": 0.612348, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation (0.616s)
FORGEL_TEST_EVENT {"duration": 0.61629, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active (0.535s)
FORGEL_TEST_EVENT {"duration": 0.535377, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied (0.535s)
FORGEL_TEST_EVENT {"duration": 0.534878, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits (0.994s)
FORGEL_TEST_EVENT {"duration": 0.993595, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned (0.574s)
FORGEL_TEST_EVENT {"duration": 0.57438, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned (0.573s)
FORGEL_TEST_EVENT {"duration": 0.572596, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes (0.974s)
FORGEL_TEST_EVENT {"duration": 0.974063, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication (5.221s)
FORGEL_TEST_EVENT {"duration": 5.220667, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped (0.547s)
FORGEL_TEST_EVENT {"duration": 0.547347, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work (0.559s)
FORGEL_TEST_EVENT {"duration": 0.558836, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.54488, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller (0.545s)
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff (0.523s)
FORGEL_TEST_EVENT {"duration": 0.522642, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work (0.530s)
FORGEL_TEST_EVENT {"duration": 0.530271, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks
passed tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks (0.567s)
FORGEL_TEST_EVENT {"duration": 0.567318, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task (0.537s)
FORGEL_TEST_EVENT {"duration": 0.537302, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task (0.599s)
FORGEL_TEST_EVENT {"duration": 0.598562, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only (0.580s)
FORGEL_TEST_EVENT {"duration": 0.579851, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available (1.099s)
FORGEL_TEST_EVENT {"duration": 1.098867, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly (0.568s)
FORGEL_TEST_EVENT {"duration": 0.56828, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused (0.524s)
FORGEL_TEST_EVENT {"duration": 0.524341, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence (0.582s)
FORGEL_TEST_EVENT {"duration": 0.581769, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision (0.542s)
FORGEL_TEST_EVENT {"duration": 0.541619, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported (0.582s)
FORGEL_TEST_EVENT {"duration": 0.582459, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository
passed tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository (0.537s)
FORGEL_TEST_EVENT {"duration": 0.537278, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned (0.569s)
FORGEL_TEST_EVENT {"duration": 0.569224, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned (0.589s)
FORGEL_TEST_EVENT {"duration": 0.588697, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor (0.576s)
FORGEL_TEST_EVENT {"duration": 0.575713, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned (0.599s)
FORGEL_TEST_EVENT {"duration": 0.599482, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository (0.967s)
FORGEL_TEST_EVENT {"duration": 0.967482, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it (0.543s)
FORGEL_TEST_EVENT {"duration": 0.543272, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited (0.543s)
FORGEL_TEST_EVENT {"duration": 0.54277, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work (0.621s)
FORGEL_TEST_EVENT {"duration": 0.620937, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed (0.524s)
FORGEL_TEST_EVENT {"duration": 0.524342, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves (1.005s)
FORGEL_TEST_EVENT {"duration": 1.004657, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication (0.584s)
FORGEL_TEST_EVENT {"duration": 0.58354, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation (0.901s)
FORGEL_TEST_EVENT {"duration": 0.900817, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest (1.181s)
FORGEL_TEST_EVENT {"duration": 1.18141, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks (0.525s)
FORGEL_TEST_EVENT {"duration": 0.525193, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled (0.557s)
FORGEL_TEST_EVENT {"duration": 0.556773, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason (0.524s)
FORGEL_TEST_EVENT {"duration": 0.523623, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped (0.590s)
FORGEL_TEST_EVENT {"duration": 0.590062, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both
passed tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both (1.368s)
FORGEL_TEST_EVENT {"duration": 1.367835, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task (0.593s)
FORGEL_TEST_EVENT {"duration": 0.592661, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task (0.541s)
FORGEL_TEST_EVENT {"duration": 0.540715, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait (0.543s)
FORGEL_TEST_EVENT {"duration": 0.54323, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work (0.569s)
FORGEL_TEST_EVENT {"duration": 0.569206, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state
passed tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state (0.522s)
FORGEL_TEST_EVENT {"duration": 0.522027, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding (0.576s)
FORGEL_TEST_EVENT {"duration": 0.5755, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train (0.537s)
FORGEL_TEST_EVENT {"duration": 0.537148, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task (0.537s)
FORGEL_TEST_EVENT {"duration": 0.537433, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release (0.497s)
FORGEL_TEST_EVENT {"duration": 0.496881, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision
passed tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision (0.662s)
FORGEL_TEST_EVENT {"duration": 0.662057, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit (0.603s)
FORGEL_TEST_EVENT {"duration": 0.603111, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused (1.098s)
FORGEL_TEST_EVENT {"duration": 1.097647, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit (0.572s)
FORGEL_TEST_EVENT {"duration": 0.572058, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding (0.587s)
FORGEL_TEST_EVENT {"duration": 0.587216, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running (0.580s)
FORGEL_TEST_EVENT {"duration": 0.57986, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round (0.583s)
FORGEL_TEST_EVENT {"duration": 0.583157, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller (0.577s)
FORGEL_TEST_EVENT {"duration": 0.577338, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused (0.549s)
FORGEL_TEST_EVENT {"duration": 0.548503, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused (0.578s)
FORGEL_TEST_EVENT {"duration": 0.57827, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context (0.596s)
FORGEL_TEST_EVENT {"duration": 0.595716, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately (0.663s)
FORGEL_TEST_EVENT {"duration": 0.662714, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected (0.588s)
FORGEL_TEST_EVENT {"duration": 0.587726, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents (0.561s)
FORGEL_TEST_EVENT {"duration": 0.561253, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks (0.487s)
FORGEL_TEST_EVENT {"duration": 0.487163, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller (0.630s)
FORGEL_TEST_EVENT {"duration": 0.630122, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused (0.526s)
FORGEL_TEST_EVENT {"duration": 0.526152, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used (0.980s)
FORGEL_TEST_EVENT {"duration": 0.979769, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried (0.544s)
FORGEL_TEST_EVENT {"duration": 0.543976, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor (0.581s)
FORGEL_TEST_EVENT {"duration": 0.580732, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request
passed tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request (0.607s)
FORGEL_TEST_EVENT {"duration": 0.607043, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap (0.617s)
FORGEL_TEST_EVENT {"duration": 0.616569, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity (0.554s)
FORGEL_TEST_EVENT {"duration": 0.554491, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure (0.562s)
FORGEL_TEST_EVENT {"duration": 0.561774, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog
passed tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog (0.515s)
FORGEL_TEST_EVENT {"duration": 0.514874, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks (0.499s)
FORGEL_TEST_EVENT {"duration": 0.499368, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set (0.559s)
FORGEL_TEST_EVENT {"duration": 0.559174, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event (0.546s)
FORGEL_TEST_EVENT {"duration": 0.546305, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task (15.049s)
FORGEL_TEST_EVENT {"duration": 15.049315, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings (15.957s)
FORGEL_TEST_EVENT {"duration": 15.957481, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees (0.605s)
FORGEL_TEST_EVENT {"duration": 0.604554, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files
passed tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files (1.106s)
FORGEL_TEST_EVENT {"duration": 1.105705, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework (0.588s)
FORGEL_TEST_EVENT {"duration": 0.587863, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only (0.649s)
FORGEL_TEST_EVENT {"duration": 0.648907, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set
passed tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set (0.490s)
FORGEL_TEST_EVENT {"duration": 0.490227, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller (0.549s)
FORGEL_TEST_EVENT {"duration": 0.549168, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository
passed tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository (1.601s)
FORGEL_TEST_EVENT {"duration": 1.600953, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains (0.663s)
FORGEL_TEST_EVENT {"duration": 0.663343, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing (1.093s)
FORGEL_TEST_EVENT {"duration": 1.093369, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused (0.538s)
FORGEL_TEST_EVENT {"duration": 0.537733, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing (0.552s)
FORGEL_TEST_EVENT {"duration": 0.55213, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan (0.516s)
FORGEL_TEST_EVENT {"duration": 0.515969, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release (1.418s)
FORGEL_TEST_EVENT {"duration": 1.418418, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code (0.582s)
FORGEL_TEST_EVENT {"duration": 0.581976, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings
passed tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings (0.961s)
FORGEL_TEST_EVENT {"duration": 0.960523, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line (0.529s)
FORGEL_TEST_EVENT {"duration": 0.528827, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck (0.619s)
FORGEL_TEST_EVENT {"duration": 0.619291, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan (0.553s)
FORGEL_TEST_EVENT {"duration": 0.552842, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict (0.589s)
FORGEL_TEST_EVENT {"duration": 0.589391, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits (0.551s)
FORGEL_TEST_EVENT {"duration": 0.550674, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer (0.600s)
FORGEL_TEST_EVENT {"duration": 0.599988, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings (0.626s)
FORGEL_TEST_EVENT {"duration": 0.626095, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state (0.506s)
FORGEL_TEST_EVENT {"duration": 0.505506, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default (0.497s)
FORGEL_TEST_EVENT {"duration": 0.497116, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement (0.497s)
FORGEL_TEST_EVENT {"duration": 0.497432, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action (0.578s)
FORGEL_TEST_EVENT {"duration": 0.578019, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page (0.578s)
FORGEL_TEST_EVENT {"duration": 0.577575, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap (0.637s)
FORGEL_TEST_EVENT {"duration": 0.636569, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix (0.507s)
FORGEL_TEST_EVENT {"duration": 0.506507, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors (0.582s)
FORGEL_TEST_EVENT {"duration": 0.582261, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged (0.598s)
FORGEL_TEST_EVENT {"duration": 0.597924, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs (0.627s)
FORGEL_TEST_EVENT {"duration": 0.627373, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict (0.585s)
FORGEL_TEST_EVENT {"duration": 0.585225, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release (0.593s)
FORGEL_TEST_EVENT {"duration": 0.593407, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix (0.578s)
FORGEL_TEST_EVENT {"duration": 0.578341, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context (0.572s)
FORGEL_TEST_EVENT {"duration": 0.571795, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.558325, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_finish"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement (0.558s)
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases (0.582s)
FORGEL_TEST_EVENT {"duration": 0.581661, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs (0.623s)
FORGEL_TEST_EVENT {"duration": 0.623179, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions (0.500s)
FORGEL_TEST_EVENT {"duration": 0.500045, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings (0.596s)
FORGEL_TEST_EVENT {"duration": 0.596167, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls (0.594s)
FORGEL_TEST_EVENT {"duration": 0.594295, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page (0.578s)
FORGEL_TEST_EVENT {"duration": 0.578103, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text (0.585s)
FORGEL_TEST_EVENT {"duration": 0.584815, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text (0.584s)
FORGEL_TEST_EVENT {"duration": 0.583659, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision (0.613s)
FORGEL_TEST_EVENT {"duration": 0.613175, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict (0.587s)
FORGEL_TEST_EVENT {"duration": 0.587449, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings (0.589s)
FORGEL_TEST_EVENT {"duration": 0.588588, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions (0.722s)
FORGEL_TEST_EVENT {"duration": 0.721751, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls (0.598s)
FORGEL_TEST_EVENT {"duration": 0.597929, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools (0.592s)
FORGEL_TEST_EVENT {"duration": 0.592143, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions (0.600s)
FORGEL_TEST_EVENT {"duration": 0.600299, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result (0.707s)
FORGEL_TEST_EVENT {"duration": 0.707267, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit (0.590s)
FORGEL_TEST_EVENT {"duration": 0.589893, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk (0.623s)
FORGEL_TEST_EVENT {"duration": 0.623079, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission (0.602s)
FORGEL_TEST_EVENT {"duration": 0.601769, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call (0.585s)
FORGEL_TEST_EVENT {"duration": 0.585287, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose (0.582s)
FORGEL_TEST_EVENT {"duration": 0.581611, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text (0.584s)
FORGEL_TEST_EVENT {"duration": 0.583658, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text (0.593s)
FORGEL_TEST_EVENT {"duration": 0.59299, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues (0.589s)
FORGEL_TEST_EVENT {"duration": 0.588712, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools (0.622s)
FORGEL_TEST_EVENT {"duration": 0.62236, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete
passed tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete (2.352s)
FORGEL_TEST_EVENT {"duration": 2.352363, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error (0.550s)
FORGEL_TEST_EVENT {"duration": 0.550331, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error (0.539s)
FORGEL_TEST_EVENT {"duration": 0.538922, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release (1.073s)
FORGEL_TEST_EVENT {"duration": 1.072846, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it (0.623s)
FORGEL_TEST_EVENT {"duration": 0.623145, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks (0.536s)
FORGEL_TEST_EVENT {"duration": 0.536105, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs (0.544s)
FORGEL_TEST_EVENT {"duration": 0.543651, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit (0.539s)
FORGEL_TEST_EVENT {"duration": 0.538825, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.53576, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_finish"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions (0.536s)
running tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree (18.391s)
FORGEL_TEST_EVENT {"duration": 18.390982, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state
passed tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state (1.068s)
FORGEL_TEST_EVENT {"duration": 1.067587, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.537216, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_finish"}
passed tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release (0.537s)
running tests.test_release_train.ReleaseTrainTest.test_version_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_version_rules (0.497s)
FORGEL_TEST_EVENT {"duration": 0.497194, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output (1.852s)
FORGEL_TEST_EVENT {"duration": 1.851717, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure (0.140s)
FORGEL_TEST_EVENT {"duration": 0.139513, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task (0.149s)
FORGEL_TEST_EVENT {"duration": 0.148687, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa (0.148s)
FORGEL_TEST_EVENT {"duration": 0.148277, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole (0.154s)
FORGEL_TEST_EVENT {"duration": 0.154, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014442, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository (0.203s)
FORGEL_TEST_EVENT {"duration": 0.202931, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder
passed tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder (0.146s)
FORGEL_TEST_EVENT {"duration": 0.146499, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure (0.015s)
running tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks
FORGEL_TEST_EVENT {"duration": 0.014787, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks (0.013s)
running tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output
FORGEL_TEST_EVENT {"duration": 0.012613, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output (0.145s)
FORGEL_TEST_EVENT {"duration": 0.144667, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment
passed tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment (0.139s)
FORGEL_TEST_EVENT {"duration": 0.138718, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks (0.146s)
FORGEL_TEST_EVENT {"duration": 0.146419, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run (0.202s)
FORGEL_TEST_EVENT {"duration": 0.20152, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository (0.146s)
FORGEL_TEST_EVENT {"duration": 0.145508, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_executed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_executed (0.146s)
FORGEL_TEST_EVENT {"duration": 0.146234, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback (0.144s)
FORGEL_TEST_EVENT {"duration": 0.144372, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green
passed tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014284, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code (0.084s)
FORGEL_TEST_EVENT {"duration": 0.083787, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped
passed tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01368, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_finish"}
running tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected (0.001s)
running tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path
FORGEL_TEST_EVENT {"duration": 0.000727, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001147, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_start"}
running tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home
passed tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home (0.001s)
running tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded
FORGEL_TEST_EVENT {"duration": 0.000753, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_start"}
passed tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000457, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_finish"}
running tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000295, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required
passed tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000335, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker
passed tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000986, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced
passed tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000282, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_finish"}
running tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_start"}
passed tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00032, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_start"}
running tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported
passed tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000277, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000649, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output (0.097s)
FORGEL_TEST_EVENT {"duration": 0.097457, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output
passed tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code
FORGEL_TEST_EVENT {"duration": 0.000807, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container
FORGEL_TEST_EVENT {"duration": 0.000576, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container (0.001s)
running tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call
FORGEL_TEST_EVENT {"duration": 0.000609, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call (0.001s)
running tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic
FORGEL_TEST_EVENT {"duration": 0.001111, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic (0.002s)
running tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected
FORGEL_TEST_EVENT {"duration": 0.001895, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected (0.001s)
running tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository
FORGEL_TEST_EVENT {"duration": 0.000508, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000652, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled (0.000s)
running tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container
FORGEL_TEST_EVENT {"duration": 0.000346, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000587, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly
passed tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly (0.001s)
running tests.test_sandbox.SessionTest.test_read_only_can_be_disabled
FORGEL_TEST_EVENT {"duration": 0.00057, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_read_only_can_be_disabled (0.001s)
running tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands
FORGEL_TEST_EVENT {"duration": 0.000611, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands (0.001s)
running tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only
FORGEL_TEST_EVENT {"duration": 0.000633, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only (0.001s)
running tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit
FORGEL_TEST_EVENT {"duration": 0.000872, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit (0.001s)
running tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository
FORGEL_TEST_EVENT {"duration": 0.000551, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000455, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000304, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000837, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000229, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000223, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.169s)
FORGEL_TEST_EVENT {"duration": 0.168921, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.175s)
FORGEL_TEST_EVENT {"duration": 0.174631, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.001s)
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
FORGEL_TEST_EVENT {"duration": 0.000822, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
FORGEL_TEST_EVENT {"duration": 0.000373, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.001s)
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
FORGEL_TEST_EVENT {"duration": 0.000518, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000297, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.278s)
FORGEL_TEST_EVENT {"duration": 0.277535, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.502s)
FORGEL_TEST_EVENT {"duration": 0.502497, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.742s)
FORGEL_TEST_EVENT {"duration": 0.741571, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact
passed tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact (0.098s)
FORGEL_TEST_EVENT {"duration": 0.098465, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104428, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.416s)
FORGEL_TEST_EVENT {"duration": 0.416171, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop (0.926s)
FORGEL_TEST_EVENT {"duration": 0.925963, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.746s)
FORGEL_TEST_EVENT {"duration": 0.745642, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.629s)
FORGEL_TEST_EVENT {"duration": 0.628856, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole (0.196s)
FORGEL_TEST_EVENT {"duration": 0.196034, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (0.898s)
FORGEL_TEST_EVENT {"duration": 0.897636, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.717s)
FORGEL_TEST_EVENT {"duration": 0.716543, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.819s)
FORGEL_TEST_EVENT {"duration": 0.818635, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.656s)
FORGEL_TEST_EVENT {"duration": 0.656285, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.543s)
FORGEL_TEST_EVENT {"duration": 0.543202, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.078s)
FORGEL_TEST_EVENT {"duration": 1.077698, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.197s)
FORGEL_TEST_EVENT {"duration": 1.196753, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.276s)
FORGEL_TEST_EVENT {"duration": 0.276376, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.411s)
FORGEL_TEST_EVENT {"duration": 0.411013, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.713s)
FORGEL_TEST_EVENT {"duration": 0.712905, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.095s)
FORGEL_TEST_EVENT {"duration": 0.094867, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.418s)
FORGEL_TEST_EVENT {"duration": 0.417964, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.410s)
FORGEL_TEST_EVENT {"duration": 0.409968, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.411s)
FORGEL_TEST_EVENT {"duration": 0.41068, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.628s)
FORGEL_TEST_EVENT {"duration": 0.6281, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.411s)
FORGEL_TEST_EVENT {"duration": 0.410916, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.625s)
FORGEL_TEST_EVENT {"duration": 0.624854, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.423s)
FORGEL_TEST_EVENT {"duration": 0.423487, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.628s)
FORGEL_TEST_EVENT {"duration": 0.628237, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (0.984s)
FORGEL_TEST_EVENT {"duration": 0.983969, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.186s)
FORGEL_TEST_EVENT {"duration": 0.185751, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.088s)
FORGEL_TEST_EVENT {"duration": 0.087825, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_decision_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_decision_is_parsed (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016707, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output (0.190s)
FORGEL_TEST_EVENT {"duration": 0.19028, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016063, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision
passed tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision (0.014s)
running tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again
FORGEL_TEST_EVENT {"duration": 0.013563, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014483, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix
passed tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix (0.010s)
running tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking
FORGEL_TEST_EVENT {"duration": 0.010227, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking (0.010s)
running tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec
FORGEL_TEST_EVENT {"duration": 0.010027, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec (0.021s)
running tests.test_controller.ControllerTest.test_a_transport_error_is_retried
FORGEL_TEST_EVENT {"duration": 0.02121, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_transport_error_is_retried (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016239, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted
passed tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017761, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision (0.018s)
running tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again
FORGEL_TEST_EVENT {"duration": 0.017599, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016205, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013968, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again
passed tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again (0.013s)
running tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.013099, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again (0.014s)
running tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages
FORGEL_TEST_EVENT {"duration": 0.013793, "status": "passed", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008995, "status": "passed", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_finish_is_a_progress_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_finish_is_a_progress_operation (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007807, "status": "passed", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_start"}
running tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request
passed tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013303, "status": "passed", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008505, "status": "passed", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file
passed tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014338, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_controller_can_page_the_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_page_the_context (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01403, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads
passed tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014615, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only
passed tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008162, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions
passed tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions (0.018s)
FORGEL_TEST_EVENT {"duration": 0.01753, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013943, "status": "passed", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_tool_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_tool_markup_is_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014384, "status": "passed", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_xml_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_xml_markup_is_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014084, "status": "passed", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_finish"}
passed tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation (0.000s)

----------------------------------------------------------------------
Ran 479 tests in 239.764s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 479, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
