# Task QA: Remove the legacy built-in Telegram bot from the engine

- Task: `20261220111927_remove-the-legacy-built-in-telegram-bot-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-20T13:52:30+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env PYTHONPATH=src python3 -m unittest tests.test_chat_router tests.test_config_store tests.test_doctor tests.test_deploy tests.test_local_env tests.test_secrets tests.test_cli_entry tests.test_client tests.test_console tests.test_command_forwarding tests.test_git_ops tests.test_agent tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories (1.343s)
FORGEL_TEST_EVENT {"duration": 1.342837, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories
passed tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories (0.418s)
FORGEL_TEST_EVENT {"duration": 0.417864, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project (0.098s)
FORGEL_TEST_EVENT {"duration": 0.097672, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017196, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled
passed tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled (0.491s)
FORGEL_TEST_EVENT {"duration": 0.49051, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008815, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_help
passed tests.test_chat_router.RouterTest.test_help (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008519, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_list_and_status
passed tests.test_chat_router.RouterTest.test_list_and_status (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015049, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_creates_a_project
passed tests.test_chat_router.RouterTest.test_new_creates_a_project (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013453, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_without_name_derives_one
passed tests.test_chat_router.RouterTest.test_new_without_name_derives_one (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013557, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_pause_and_resume
passed tests.test_chat_router.RouterTest.test_pause_and_resume (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009613, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes
passed tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016816, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement
passed tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement (0.020s)
FORGEL_TEST_EVENT {"duration": 0.01963, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate
passed tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017147, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon
passed tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014691, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_staging_approval_through_chat
passed tests.test_chat_router.RouterTest.test_staging_approval_through_chat (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018345, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016154, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_unknown_project_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_unknown_project_is_reported (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009266, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work
passed tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work (0.081s)
FORGEL_TEST_EVENT {"duration": 0.080932, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects (0.096s)
FORGEL_TEST_EVENT {"duration": 0.096414, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060448, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058799, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure
passed tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure (0.074s)
FORGEL_TEST_EVENT {"duration": 0.074279, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints (0.011s)
FORGEL_TEST_EVENT {"duration": 0.01051, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set
passed tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041901, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language
passed tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015714, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause
passed tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055698, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010485, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message
passed tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message (0.072s)
FORGEL_TEST_EVENT {"duration": 0.071545, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015584, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action
passed tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060994, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017408, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text (0.016s)
FORGEL_TEST_EVENT {"duration": 0.01603, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action (0.076s)
FORGEL_TEST_EVENT {"duration": 0.075643, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065429, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action (0.071s)
FORGEL_TEST_EVENT {"duration": 0.070698, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action (0.075s)
FORGEL_TEST_EVENT {"duration": 0.075041, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069597, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review (0.072s)
FORGEL_TEST_EVENT {"duration": 0.072244, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action (0.067s)
FORGEL_TEST_EVENT {"duration": 0.06669, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059809, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog (0.015s)
running tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating
FORGEL_TEST_EVENT {"duration": 0.015111, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating (0.015s)
FORGEL_TEST_EVENT {"duration": 0.01525, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014179, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010351, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language
passed tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language (0.080s)
FORGEL_TEST_EVENT {"duration": 0.080099, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues (12.186s)
FORGEL_TEST_EVENT {"duration": 12.186379, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat
passed tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat (0.063s)
FORGEL_TEST_EVENT {"duration": 0.06303, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015155, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project
passed tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022405, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_finish"}
running tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003021, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_daemon_defaults_and_overrides", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off", "type": "test_start"}
running tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off
passed tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003641, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_e2e_flag_can_be_turned_off", "type": "test_finish"}
running tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file", "type": "test_start"}
passed tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001704, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_invalid_value_restores_the_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_set_valid_project_value", "type": "test_start"}
running tests.test_config_store.ConfigStoreTest.test_set_valid_project_value
passed tests.test_config_store.ConfigStoreTest.test_set_valid_project_value (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003268, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_set_valid_project_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected", "type": "test_start"}
running tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected
passed tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001168, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_unknown_key_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets", "type": "test_start"}
running tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets
passed tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010198, "status": "passed", "test": "tests.test_config_store.ConfigStoreTest.test_view_includes_sources_and_secrets", "type": "test_finish"}
running tests.test_config_store.TomlEditTest.test_create_missing_section
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_create_missing_section", "type": "test_start"}
passed tests.test_config_store.TomlEditTest.test_create_missing_section (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00174, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_create_missing_section", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_insert_into_existing_section", "type": "test_start"}
running tests.test_config_store.TomlEditTest.test_insert_into_existing_section
passed tests.test_config_store.TomlEditTest.test_insert_into_existing_section (0.002s)
running tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys
FORGEL_TEST_EVENT {"duration": 0.001776, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_insert_into_existing_section", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys", "type": "test_start"}
passed tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001826, "status": "passed", "test": "tests.test_config_store.TomlEditTest.test_replace_keeps_comments_and_other_keys", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation (0.231s)
FORGEL_TEST_EVENT {"duration": 0.230911, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030667, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_finish"}
running tests.test_deploy.DeployConfigTest.test_invalid_values
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployConfigTest.test_invalid_values", "type": "test_start"}
passed tests.test_deploy.DeployConfigTest.test_invalid_values (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003139, "status": "passed", "test": "tests.test_deploy.DeployConfigTest.test_invalid_values", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployConfigTest.test_parse_filters_deploy_keys", "type": "test_start"}
running tests.test_deploy.DeployConfigTest.test_parse_filters_deploy_keys
passed tests.test_deploy.DeployConfigTest.test_parse_filters_deploy_keys (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002004, "status": "passed", "test": "tests.test_deploy.DeployConfigTest.test_parse_filters_deploy_keys", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployConfigTest.test_ssh_user_port_and_key_are_optional", "type": "test_start"}
running tests.test_deploy.DeployConfigTest.test_ssh_user_port_and_key_are_optional
passed tests.test_deploy.DeployConfigTest.test_ssh_user_port_and_key_are_optional (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001461, "status": "passed", "test": "tests.test_deploy.DeployConfigTest.test_ssh_user_port_and_key_are_optional", "type": "test_finish"}
running tests.test_deploy.DeployFlowTest.test_init_and_backup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployFlowTest.test_init_and_backup", "type": "test_start"}
passed tests.test_deploy.DeployFlowTest.test_init_and_backup (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002471, "status": "passed", "test": "tests.test_deploy.DeployFlowTest.test_init_and_backup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployFlowTest.test_local_build_pushes_and_pulls", "type": "test_start"}
running tests.test_deploy.DeployFlowTest.test_local_build_pushes_and_pulls
passed tests.test_deploy.DeployFlowTest.test_local_build_pushes_and_pulls (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001405, "status": "passed", "test": "tests.test_deploy.DeployFlowTest.test_local_build_pushes_and_pulls", "type": "test_finish"}
running tests.test_deploy.DeployFlowTest.test_local_build_requires_push
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployFlowTest.test_local_build_requires_push", "type": "test_start"}
passed tests.test_deploy.DeployFlowTest.test_local_build_requires_push (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000207, "status": "passed", "test": "tests.test_deploy.DeployFlowTest.test_local_build_requires_push", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.DeployFlowTest.test_remote_build_uploads_context_and_starts", "type": "test_start"}
running tests.test_deploy.DeployFlowTest.test_remote_build_uploads_context_and_starts
passed tests.test_deploy.DeployFlowTest.test_remote_build_uploads_context_and_starts (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103805, "status": "passed", "test": "tests.test_deploy.DeployFlowTest.test_remote_build_uploads_context_and_starts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EntrypointTest.test_container_arguments_are_forgel_subcommands", "type": "test_start"}
running tests.test_deploy.EntrypointTest.test_container_arguments_are_forgel_subcommands
passed tests.test_deploy.EntrypointTest.test_container_arguments_are_forgel_subcommands (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000338, "status": "passed", "test": "tests.test_deploy.EntrypointTest.test_container_arguments_are_forgel_subcommands", "type": "test_finish"}
running tests.test_deploy.EntrypointTest.test_deployment_definitions_launch_the_daemon_not_a_bot
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EntrypointTest.test_deployment_definitions_launch_the_daemon_not_a_bot", "type": "test_start"}
passed tests.test_deploy.EntrypointTest.test_deployment_definitions_launch_the_daemon_not_a_bot (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000757, "status": "passed", "test": "tests.test_deploy.EntrypointTest.test_deployment_definitions_launch_the_daemon_not_a_bot", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EnvironmentTest.test_installs_compose_only", "type": "test_start"}
running tests.test_deploy.EnvironmentTest.test_installs_compose_only
passed tests.test_deploy.EnvironmentTest.test_installs_compose_only (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000237, "status": "passed", "test": "tests.test_deploy.EnvironmentTest.test_installs_compose_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EnvironmentTest.test_installs_docker_with_consent", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000147, "status": "passed", "test": "tests.test_deploy.EnvironmentTest.test_installs_docker_with_consent", "type": "test_finish"}
running tests.test_deploy.EnvironmentTest.test_installs_docker_with_consent
passed tests.test_deploy.EnvironmentTest.test_installs_docker_with_consent (0.000s)
running tests.test_deploy.EnvironmentTest.test_refuses_without_privileges
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EnvironmentTest.test_refuses_without_privileges", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "tests.test_deploy.EnvironmentTest.test_refuses_without_privileges", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EnvironmentTest.test_requires_consent_without_a_tty", "type": "test_start"}
passed tests.test_deploy.EnvironmentTest.test_refuses_without_privileges (0.000s)
running tests.test_deploy.EnvironmentTest.test_requires_consent_without_a_tty
passed tests.test_deploy.EnvironmentTest.test_requires_consent_without_a_tty (0.000s)
running tests.test_deploy.EnvironmentTest.test_uses_sudo_for_docker_access
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_deploy.EnvironmentTest.test_requires_consent_without_a_tty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_deploy.EnvironmentTest.test_uses_sudo_for_docker_access", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000106, "status": "passed", "test": "tests.test_deploy.EnvironmentTest.test_uses_sudo_for_docker_access", "type": "test_finish"}
passed tests.test_deploy.EnvironmentTest.test_uses_sudo_for_docker_access (0.000s)
running tests.test_local_env.InitEnvTest.test_creates_a_local_file_and_ignores_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.InitEnvTest.test_creates_a_local_file_and_ignores_it", "type": "test_start"}
passed tests.test_local_env.InitEnvTest.test_creates_a_local_file_and_ignores_it (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002298, "status": "passed", "test": "tests.test_local_env.InitEnvTest.test_creates_a_local_file_and_ignores_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.LoadEnvTest.test_local_file_wins_over_plain_env", "type": "test_start"}
running tests.test_local_env.LoadEnvTest.test_local_file_wins_over_plain_env
passed tests.test_local_env.LoadEnvTest.test_local_file_wins_over_plain_env (0.002s)
running tests.test_local_env.LoadEnvTest.test_process_environment_wins
FORGEL_TEST_EVENT {"duration": 0.001677, "status": "passed", "test": "tests.test_local_env.LoadEnvTest.test_local_file_wins_over_plain_env", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.LoadEnvTest.test_process_environment_wins", "type": "test_start"}
passed tests.test_local_env.LoadEnvTest.test_process_environment_wins (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001093, "status": "passed", "test": "tests.test_local_env.LoadEnvTest.test_process_environment_wins", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.LoadEnvTest.test_unrelated_keys_are_not_loaded", "type": "test_start"}
running tests.test_local_env.LoadEnvTest.test_unrelated_keys_are_not_loaded
passed tests.test_local_env.LoadEnvTest.test_unrelated_keys_are_not_loaded (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001412, "status": "passed", "test": "tests.test_local_env.LoadEnvTest.test_unrelated_keys_are_not_loaded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.ParseEnvFileTest.test_a_malformed_line_is_reported", "type": "test_start"}
running tests.test_local_env.ParseEnvFileTest.test_a_malformed_line_is_reported
passed tests.test_local_env.ParseEnvFileTest.test_a_malformed_line_is_reported (0.001s)
running tests.test_local_env.ParseEnvFileTest.test_comments_export_and_quotes
FORGEL_TEST_EVENT {"duration": 0.001024, "status": "passed", "test": "tests.test_local_env.ParseEnvFileTest.test_a_malformed_line_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_local_env.ParseEnvFileTest.test_comments_export_and_quotes", "type": "test_start"}
passed tests.test_local_env.ParseEnvFileTest.test_comments_export_and_quotes (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001137, "status": "passed", "test": "tests.test_local_env.ParseEnvFileTest.test_comments_export_and_quotes", "type": "test_finish"}
running tests.test_secrets.SecretsTest.test_delete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_delete", "type": "test_start"}
passed tests.test_secrets.SecretsTest.test_delete (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002666, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_delete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_environment_wins", "type": "test_start"}
running tests.test_secrets.SecretsTest.test_environment_wins
passed tests.test_secrets.SecretsTest.test_environment_wins (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001435, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_environment_wins", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_file_is_private_and_persistent", "type": "test_start"}
running tests.test_secrets.SecretsTest.test_file_is_private_and_persistent
passed tests.test_secrets.SecretsTest.test_file_is_private_and_persistent (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001591, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_file_is_private_and_persistent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_status_reports_file_and_missing", "type": "test_start"}
running tests.test_secrets.SecretsTest.test_status_reports_file_and_missing
passed tests.test_secrets.SecretsTest.test_status_reports_file_and_missing (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001856, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_status_reports_file_and_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected", "type": "test_start"}
running tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected
passed tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000581, "status": "passed", "test": "tests.test_secrets.SecretsTest.test_unknown_and_multiline_values_are_rejected", "type": "test_finish"}
running tests.test_cli_entry.NoRequestLaunchTest.test_a_launch_with_no_request_lists_operations_and_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_a_launch_with_no_request_lists_operations_and_fails", "type": "test_start"}
passed tests.test_cli_entry.NoRequestLaunchTest.test_a_launch_with_no_request_lists_operations_and_fails (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024381, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_a_launch_with_no_request_lists_operations_and_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal", "type": "test_start"}
running tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal
passed tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal (0.515s)
FORGEL_TEST_EVENT {"duration": 0.515306, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_a_no_request_launch_finishes_in_a_real_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_an_invalid_parameter_fails_without_a_session", "type": "test_start"}
running tests.test_cli_entry.NoRequestLaunchTest.test_an_invalid_parameter_fails_without_a_session
passed tests.test_cli_entry.NoRequestLaunchTest.test_an_invalid_parameter_fails_without_a_session (0.080s)
running tests.test_cli_entry.NoRequestLaunchTest.test_an_unrecognised_operation_fails_without_a_session
FORGEL_TEST_EVENT {"duration": 0.080327, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_an_invalid_parameter_fails_without_a_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_an_unrecognised_operation_fails_without_a_session", "type": "test_start"}
passed tests.test_cli_entry.NoRequestLaunchTest.test_an_unrecognised_operation_fails_without_a_session (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027625, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_an_unrecognised_operation_fails_without_a_session", "type": "test_finish"}
running tests.test_cli_entry.NoRequestLaunchTest.test_no_launch_path_starts_the_console
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_no_launch_path_starts_the_console", "type": "test_start"}
passed tests.test_cli_entry.NoRequestLaunchTest.test_no_launch_path_starts_the_console (0.050s)
FORGEL_TEST_EVENT {"duration": 0.050446, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_no_launch_path_starts_the_console", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_description_names_only_offered_operations", "type": "test_start"}
running tests.test_cli_entry.NoRequestLaunchTest.test_the_description_names_only_offered_operations
passed tests.test_cli_entry.NoRequestLaunchTest.test_the_description_names_only_offered_operations (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040144, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_description_names_only_offered_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_bot_operation_fails_as_unknown", "type": "test_start"}
running tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_bot_operation_fails_as_unknown
passed tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_bot_operation_fails_as_unknown (0.028s)
running tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project
FORGEL_TEST_EVENT {"duration": 0.028264, "status": "passed", "test": "tests.test_cli_entry.NoRequestLaunchTest.test_the_removed_bot_operation_fails_as_unknown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project", "type": "test_start"}
error: The session could not be continued: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055871, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero
error: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027684, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over
passed tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015386, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object
error: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027404, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation (0.035s)
FORGEL_TEST_EVENT {"duration": 0.034902, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029454, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpkh8x7ch6/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpkh8x7ch6/model-script.json does not exist
passed tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json (0.048s)
FORGEL_TEST_EVENT {"duration": 0.04823, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone
passed tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027377, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project
passed tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023323, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053304, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request
passed tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request (0.035s)
FORGEL_TEST_EVENT {"duration": 0.034806, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_answers_a_question
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_answers_a_question", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_say_answers_a_question (0.409s)
FORGEL_TEST_EVENT {"duration": 0.408592, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_answers_a_question", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds (0.513s)
FORGEL_TEST_EVENT {"duration": 0.513267, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself (0.051s)
FORGEL_TEST_EVENT {"duration": 0.050762, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request (0.904s)
FORGEL_TEST_EVENT {"duration": 0.903694, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner", "type": "test_start"}
[spec] task 1/1: writing
[plan] client-e1192496: 1 task(s) recorded and queued
passed tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner (1.473s)
FORGEL_TEST_EVENT {"duration": 1.472628, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope
error: say needs text: --text "..." or a trailing argument
passed tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030877, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session
passed tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056524, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others
passed tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others (0.076s)
FORGEL_TEST_EVENT {"duration": 0.075611, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look
passed tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look (0.106s)
running tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question
FORGEL_TEST_EVENT {"duration": 0.105692, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058679, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker (0.115s)
FORGEL_TEST_EVENT {"duration": 0.114578, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project (0.088s)
FORGEL_TEST_EVENT {"duration": 0.087654, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions
passed tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions (0.057s)
running tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions
FORGEL_TEST_EVENT {"duration": 0.056527, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041373, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on
passed tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on (0.044s)
FORGEL_TEST_EVENT {"duration": 0.044296, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart
passed tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart (0.031s)
running tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release
FORGEL_TEST_EVENT {"duration": 0.030588, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033461, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029115, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds (0.030s)
running tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload
FORGEL_TEST_EVENT {"duration": 0.030106, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025255, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release
passed tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031892, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_confirms_a_finished_task", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_task_accept_json_confirms_a_finished_task
passed tests.test_client.ClientCommandsTest.test_task_accept_json_confirms_a_finished_task (0.036s)
FORGEL_TEST_EVENT {"duration": 0.035977, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_confirms_a_finished_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_does_not_finish_unfinished_work", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_task_accept_json_does_not_finish_unfinished_work
error: task 20261220135007_broken-change is not complete (failed); its state is unchanged
passed tests.test_client.ClientCommandsTest.test_task_accept_json_does_not_finish_unfinished_work (0.035s)
FORGEL_TEST_EVENT {"duration": 0.035385, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_does_not_finish_unfinished_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason
error: task 20261220135007_add-a-health-endpoint needs --notes with the reason it is sent back
passed tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030895, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task
passed tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036287, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task (0.033s)
FORGEL_TEST_EVENT {"duration": 0.032996, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue
passed tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029637, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on
passed tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on (0.202s)
FORGEL_TEST_EVENT {"duration": 0.201616, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply (0.029s)
FORGEL_TEST_EVENT {"duration": 0.02907, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed
passed tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed (0.564s)
FORGEL_TEST_EVENT {"duration": 0.564027, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009045, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported
passed tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009066, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole
passed tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020064, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked
passed tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked (0.012s)
running tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command
FORGEL_TEST_EVENT {"duration": 0.012057, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023565, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text
passed tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065733, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole (0.075s)
FORGEL_TEST_EVENT {"duration": 0.074528, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009725, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks
passed tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023575, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018423, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line
passed tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017467, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner
passed tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner (0.077s)
FORGEL_TEST_EVENT {"duration": 0.077195, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open
passed tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open (0.093s)
FORGEL_TEST_EVENT {"duration": 0.092688, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061583, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_an_accepted_task_in_a_release_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_an_accepted_task_in_a_release_is_reported", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_an_accepted_task_in_a_release_is_reported (0.029s)
FORGEL_TEST_EVENT {"duration": 0.028737, "status": "passed", "test": "tests.test_console.ConsoleTest.test_an_accepted_task_in_a_release_is_reported", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_an_accepted_task_reports_only_the_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_an_accepted_task_reports_only_the_outcome", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_an_accepted_task_reports_only_the_outcome (0.028s)
FORGEL_TEST_EVENT {"duration": 0.028176, "status": "passed", "test": "tests.test_console.ConsoleTest.test_an_accepted_task_reports_only_the_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged", "type": "test_start"}
running tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged
passed tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020494, "status": "passed", "test": "tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output", "type": "test_start"}
running tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output
passed tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011931, "status": "passed", "test": "tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do", "type": "test_start"}
running tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do
passed tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014602, "status": "passed", "test": "tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open", "type": "test_start"}
running tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open
passed tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open (0.322s)
FORGEL_TEST_EVENT {"duration": 0.322107, "status": "passed", "test": "tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner (0.078s)
FORGEL_TEST_EVENT {"duration": 0.07773, "status": "passed", "test": "tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_help_puts_plain_language_first
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_help_puts_plain_language_first", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_help_puts_plain_language_first (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010732, "status": "passed", "test": "tests.test_console.ConsoleTest.test_help_puts_plain_language_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console", "type": "test_start"}
running tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console
passed tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console (0.037s)
FORGEL_TEST_EVENT {"duration": 0.037112, "status": "passed", "test": "tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request", "type": "test_start"}
running tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request
passed tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029043, "status": "passed", "test": "tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning", "type": "test_start"}
running tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning
passed tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning (0.015s)
running tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work
FORGEL_TEST_EVENT {"duration": 0.015, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016627, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015081, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work", "type": "test_start"}
running tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work
passed tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work (0.009s)
running tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console
FORGEL_TEST_EVENT {"duration": 0.009225, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010219, "status": "passed", "test": "tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_starts_with_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_starts_with_a_selected_project", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_starts_with_a_selected_project (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015361, "status": "passed", "test": "tests.test_console.ConsoleTest.test_starts_with_a_selected_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause", "type": "test_start"}
running tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause
passed tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016844, "status": "passed", "test": "tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag
passed tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019315, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered
passed tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059184, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan (0.016s)
running tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens
FORGEL_TEST_EVENT {"duration": 0.015892, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012476, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared
passed tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020064, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon (5.749s)
FORGEL_TEST_EVENT {"duration": 5.749276, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine (5.005s)
FORGEL_TEST_EVENT {"duration": 5.004665, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged (7.092s)
FORGEL_TEST_EVENT {"duration": 7.091666, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input (4.575s)
FORGEL_TEST_EVENT {"duration": 4.57531, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it (5.871s)
FORGEL_TEST_EVENT {"duration": 5.870846, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it (7.375s)
FORGEL_TEST_EVENT {"duration": 7.375098, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (46.834s)
FORGEL_TEST_EVENT {"duration": 46.834349, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen (2.840s)
FORGEL_TEST_EVENT {"duration": 2.840191, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001588, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing
passed tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing (0.668s)
FORGEL_TEST_EVENT {"duration": 0.668499, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged (0.624s)
FORGEL_TEST_EVENT {"duration": 0.623527, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon (0.319s)
FORGEL_TEST_EVENT {"duration": 0.318844, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure
passed tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure (2.786s)
FORGEL_TEST_EVENT {"duration": 2.786098, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state (4.469s)
FORGEL_TEST_EVENT {"duration": 4.46893, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop (3.274s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order
FORGEL_TEST_EVENT {"duration": 3.274492, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order (0.225s)
FORGEL_TEST_EVENT {"duration": 0.225414, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps (0.095s)
FORGEL_TEST_EVENT {"duration": 0.094603, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon
passed tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon (0.043s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs
FORGEL_TEST_EVENT {"duration": 0.043247, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014862, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one (0.405s)
FORGEL_TEST_EVENT {"duration": 0.404566, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_a_failed_https_push_falls_back_to_ssh", "type": "test_start"}
running tests.test_git_ops.GitOpsTest.test_a_failed_https_push_falls_back_to_ssh
passed tests.test_git_ops.GitOpsTest.test_a_failed_https_push_falls_back_to_ssh (0.330s)
FORGEL_TEST_EVENT {"duration": 0.330114, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_a_failed_https_push_falls_back_to_ssh", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_a_failed_token_falls_back_to_host_credentials", "type": "test_start"}
running tests.test_git_ops.GitOpsTest.test_a_failed_token_falls_back_to_host_credentials
passed tests.test_git_ops.GitOpsTest.test_a_failed_token_falls_back_to_host_credentials (0.407s)
FORGEL_TEST_EVENT {"duration": 0.407217, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_a_failed_token_falls_back_to_host_credentials", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_auth_env_does_not_contain_the_raw_token", "type": "test_start"}
running tests.test_git_ops.GitOpsTest.test_auth_env_does_not_contain_the_raw_token
passed tests.test_git_ops.GitOpsTest.test_auth_env_does_not_contain_the_raw_token (0.360s)
FORGEL_TEST_EVENT {"duration": 0.360389, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_auth_env_does_not_contain_the_raw_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_branch_commit_push_and_basics", "type": "test_start"}
running tests.test_git_ops.GitOpsTest.test_branch_commit_push_and_basics
passed tests.test_git_ops.GitOpsTest.test_branch_commit_push_and_basics (0.935s)
FORGEL_TEST_EVENT {"duration": 0.935409, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_branch_commit_push_and_basics", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_commit_paths_ignores_a_deleted_untracked_file", "type": "test_start"}
running tests.test_git_ops.GitOpsTest.test_commit_paths_ignores_a_deleted_untracked_file
passed tests.test_git_ops.GitOpsTest.test_commit_paths_ignores_a_deleted_untracked_file (0.438s)
FORGEL_TEST_EVENT {"duration": 0.438102, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_commit_paths_ignores_a_deleted_untracked_file", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_commit_paths_stages_a_tracked_deletion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_commit_paths_stages_a_tracked_deletion", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_commit_paths_stages_a_tracked_deletion (0.690s)
FORGEL_TEST_EVENT {"duration": 0.689792, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_commit_paths_stages_a_tracked_deletion", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_committing_unchanged_paths_is_not_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_committing_unchanged_paths_is_not_an_error", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_committing_unchanged_paths_is_not_an_error (0.613s)
FORGEL_TEST_EVENT {"duration": 0.61333, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_committing_unchanged_paths_is_not_an_error", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_diff_can_exclude_a_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_diff_can_exclude_a_path", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_diff_can_exclude_a_path (0.425s)
running tests.test_git_ops.GitOpsTest.test_example_env_templates_are_committed_but_real_env_files_refused
FORGEL_TEST_EVENT {"duration": 0.425343, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_diff_can_exclude_a_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_example_env_templates_are_committed_but_real_env_files_refused", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_example_env_templates_are_committed_but_real_env_files_refused (0.538s)
FORGEL_TEST_EVENT {"duration": 0.538355, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_example_env_templates_are_committed_but_real_env_files_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_existing_branch_is_not_recreated", "type": "test_start"}
running tests.test_git_ops.GitOpsTest.test_existing_branch_is_not_recreated
passed tests.test_git_ops.GitOpsTest.test_existing_branch_is_not_recreated (0.353s)
FORGEL_TEST_EVENT {"duration": 0.352904, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_existing_branch_is_not_recreated", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_remote_mismatch_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_remote_mismatch_is_rejected", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_remote_mismatch_is_rejected (0.356s)
FORGEL_TEST_EVENT {"duration": 0.356091, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_remote_mismatch_is_rejected", "type": "test_finish"}
running tests.test_git_ops.GitOpsTest.test_secret_files_are_not_committed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_git_ops.GitOpsTest.test_secret_files_are_not_committed", "type": "test_start"}
passed tests.test_git_ops.GitOpsTest.test_secret_files_are_not_committed (3.124s)
FORGEL_TEST_EVENT {"duration": 3.124128, "status": "passed", "test": "tests.test_git_ops.GitOpsTest.test_secret_files_are_not_committed", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run (0.046s)
FORGEL_TEST_EVENT {"duration": 0.045637, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled
passed tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled (0.035s)
running tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned
FORGEL_TEST_EVENT {"duration": 0.035126, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036945, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan
passed tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041447, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context
passed tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051665, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer
passed tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041394, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer
passed tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037743, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it
passed tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it (0.042s)
running tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded
FORGEL_TEST_EVENT {"duration": 0.04198, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded (6.043s)
FORGEL_TEST_EVENT {"duration": 6.043285, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action
passed tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056436, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031909, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact
passed tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact (0.034s)
FORGEL_TEST_EVENT {"duration": 0.033562, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open
passed tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011787, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer
passed tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036037, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work
passed tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031649, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer
passed tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00817, "status": "passed", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
running tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_start"}
passed tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository (0.031s)
running tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering
FORGEL_TEST_EVENT {"duration": 0.031431, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_start"}
passed tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering (0.038s)
FORGEL_TEST_EVENT {"duration": 0.038231, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_start"}
running tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued
passed tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014602, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer
passed tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer (0.031s)
running tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt
FORGEL_TEST_EVENT {"duration": 0.031033, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_start"}
passed tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031107, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_start"}
running tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop
passed tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop (0.054s)
FORGEL_TEST_EVENT {"duration": 0.05432, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_start"}
running tests.test_agent.AgentTest.test_broken_json_is_not_dumped
passed tests.test_agent.AgentTest.test_broken_json_is_not_dumped (6.045s)
FORGEL_TEST_EVENT {"duration": 6.044708, "status": "passed", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects
passed tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025828, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions
passed tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030587, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_finish"}
running tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker (0.014s)
running tests.test_agent.AgentTest.test_context_reads_only_tracked_documents
FORGEL_TEST_EVENT {"duration": 0.014424, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_reads_only_tracked_documents (0.134s)
FORGEL_TEST_EVENT {"duration": 0.134478, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping
passed tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping (0.014s)
running tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden
FORGEL_TEST_EVENT {"duration": 0.013632, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_start"}
passed tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden (0.009s)
running tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback
FORGEL_TEST_EVENT {"duration": 0.008514, "status": "passed", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_start"}
passed tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011647, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_start"}
running tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation
passed tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011743, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_start"}
running tests.test_agent.AgentTest.test_failure_is_explained_to_the_user
passed tests.test_agent.AgentTest.test_failure_is_explained_to_the_user (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012113, "status": "passed", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_start"}
running tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped
passed tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped (6.040s)
FORGEL_TEST_EVENT {"duration": 6.039684, "status": "passed", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_start"}
running tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash
FORGEL_TEST_EVENT {"duration": 6.041089, "status": "passed", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_finish"}
passed tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash (6.041s)
running tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_start"}
passed tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order (0.008s)
running tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out
FORGEL_TEST_EVENT {"duration": 0.008035, "status": "passed", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_start"}
passed tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out (0.011s)
running tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback
FORGEL_TEST_EVENT {"duration": 0.011111, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_start"}
passed tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012971, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_start"}
running tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump
passed tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump (6.021s)
FORGEL_TEST_EVENT {"duration": 6.020645, "status": "passed", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_start"}
running tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text
passed tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031402, "status": "passed", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_start"}
running tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary
passed tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051357, "status": "passed", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_start"}
running tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action
passed tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008353, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_start"}
running tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json
passed tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json (0.009s)
running tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed
FORGEL_TEST_EVENT {"duration": 0.008614, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_start"}
passed tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029828, "status": "passed", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_start"}
running tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts
passed tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011632, "status": "passed", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_start"}
running tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns
passed tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086993, "status": "passed", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_finish"}
running tests.test_agent.AgentTest.test_structured_reply_aliases_are_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_start"}
passed tests.test_agent.AgentTest.test_structured_reply_aliases_are_read (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007294, "status": "passed", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_start"}
running tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions
passed tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069997, "status": "passed", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake
passed tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009883, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository
passed tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058172, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan
passed tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054846, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions
passed tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008284, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_finish"}
running tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032067, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase
passed tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013545, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_start"}
running tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user
passed tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008082, "status": "passed", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_start"}
running tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status
passed tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036979, "status": "passed", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable (0.419s)
FORGEL_TEST_EVENT {"duration": 0.419427, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected (0.712s)
FORGEL_TEST_EVENT {"duration": 0.71242, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets (0.602s)
FORGEL_TEST_EVENT {"duration": 0.601958, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_finish"}

----------------------------------------------------------------------
Ran 260 tests in 164.657s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 260, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
