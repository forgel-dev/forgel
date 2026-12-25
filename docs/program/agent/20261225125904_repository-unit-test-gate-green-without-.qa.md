# Task QA: Repository unit test gate green without external network access

- Task: `20261225125904_repository-unit-test-gate-green-without-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-25T13:13:06+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_adopt tests.test_chat_router tests.test_e2e_layout tests.test_repo_create tests.test_free_text_spec tests.test_i18n
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted (0.367s)
FORGEL_TEST_EVENT {"duration": 0.366759, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_add_repository_records_dependencies
passed tests.test_adopt.AdoptTest.test_add_repository_records_dependencies (0.855s)
FORGEL_TEST_EVENT {"duration": 0.85454, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths (0.270s)
FORGEL_TEST_EVENT {"duration": 0.269725, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place
passed tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place (0.299s)
FORGEL_TEST_EVENT {"duration": 0.298959, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_is_unreachable", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_is_unreachable
passed tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_is_unreachable (0.264s)
FORGEL_TEST_EVENT {"duration": 0.264121, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_is_unreachable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_refuses_the_request", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_refuses_the_request
passed tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_refuses_the_request (0.259s)
FORGEL_TEST_EVENT {"duration": 0.259063, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adoption_completes_local_when_github_refuses_the_request", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_adoption_records_the_created_remote
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adoption_records_the_created_remote", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_adoption_records_the_created_remote (0.471s)
FORGEL_TEST_EVENT {"duration": 0.470923, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adoption_records_the_created_remote", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent (0.247s)
FORGEL_TEST_EVENT {"duration": 0.24737, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback
passed tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback (0.748s)
FORGEL_TEST_EVENT {"duration": 0.747969, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_control_extraction_completes_locally_when_github_is_unusable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_control_extraction_completes_locally_when_github_is_unusable", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_control_extraction_completes_locally_when_github_is_unusable (0.530s)
FORGEL_TEST_EVENT {"duration": 0.530398, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_control_extraction_completes_locally_when_github_is_unusable", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007221, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared (0.580s)
FORGEL_TEST_EVENT {"duration": 0.580014, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected
passed tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected (0.430s)
FORGEL_TEST_EVENT {"duration": 0.429892, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back (0.773s)
FORGEL_TEST_EVENT {"duration": 0.773295, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_local_environment_content_is_refused
passed tests.test_adopt.AdoptTest.test_local_environment_content_is_refused (0.070s)
FORGEL_TEST_EVENT {"duration": 0.07027, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin (0.272s)
FORGEL_TEST_EVENT {"duration": 0.271814, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent (0.290s)
FORGEL_TEST_EVENT {"duration": 0.29031, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos
passed tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos (0.512s)
FORGEL_TEST_EVENT {"duration": 0.512485, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder (0.309s)
FORGEL_TEST_EVENT {"duration": 0.309132, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent (0.268s)
FORGEL_TEST_EVENT {"duration": 0.268038, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository (0.546s)
FORGEL_TEST_EVENT {"duration": 0.546485, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories
passed tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068777, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories (0.718s)
FORGEL_TEST_EVENT {"duration": 0.718443, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created (0.270s)
FORGEL_TEST_EVENT {"duration": 0.269934, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories
passed tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories (0.294s)
FORGEL_TEST_EVENT {"duration": 0.294141, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070005, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011814, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled (0.365s)
FORGEL_TEST_EVENT {"duration": 0.365445, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007796, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_help
passed tests.test_chat_router.RouterTest.test_help (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005422, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_list_and_status
passed tests.test_chat_router.RouterTest.test_list_and_status (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009607, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_new_creates_a_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_new_creates_a_project (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008339, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_new_without_name_derives_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_new_without_name_derives_one (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008077, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_pause_and_resume
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_pause_and_resume (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006194, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010796, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011517, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate
passed tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate (0.009s)
running tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon
FORGEL_TEST_EVENT {"duration": 0.009374, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008437, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_staging_approval_through_chat
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_staging_approval_through_chat (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010127, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.008849, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_finish"}
passed tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace (0.009s)
running tests.test_chat_router.RouterTest.test_unknown_project_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_unknown_project_is_reported (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005975, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release (0.043s)
FORGEL_TEST_EVENT {"duration": 0.042552, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan
passed tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan (0.043s)
running tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work
FORGEL_TEST_EVENT {"duration": 0.042628, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041976, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects
passed tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065585, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results (0.042s)
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out
FORGEL_TEST_EVENT {"duration": 0.041753, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out (0.039s)
FORGEL_TEST_EVENT {"duration": 0.039072, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure
passed tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure (0.048s)
FORGEL_TEST_EVENT {"duration": 0.047597, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints (0.006s)
FORGEL_TEST_EVENT {"duration": 0.00595, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set
passed tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022772, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language
passed tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009288, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause
passed tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036247, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported
passed tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005738, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message
passed tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041048, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project (0.009s)
running tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action
FORGEL_TEST_EVENT {"duration": 0.008951, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040054, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011442, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009084, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action (0.040s)
FORGEL_TEST_EVENT {"duration": 0.039916, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041218, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action (0.040s)
FORGEL_TEST_EVENT {"duration": 0.0395, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040747, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action (0.039s)
FORGEL_TEST_EVENT {"duration": 0.039212, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042017, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040117, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036013, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011472, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010284, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008255, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006002, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language
passed tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054811, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues (12.116s)
running tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat
FORGEL_TEST_EVENT {"duration": 12.116002, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042206, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan
passed tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008967, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project
passed tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project (0.012s)
FORGEL_TEST_EVENT {"duration": 0.01224, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070436, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_control_keeps_e2e_in_its_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration
passed tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069549, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_layout_keeps_its_declaration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder
passed tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068005, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_combined_project_uses_the_e2e_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used
passed tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used (0.071s)
FORGEL_TEST_EVENT {"duration": 0.0712, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_configured_e2e_folder_is_used", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified (0.202s)
FORGEL_TEST_EVENT {"duration": 0.201841, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_acceptance_declaration_is_used_and_verified", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration
passed tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010446, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_container_project_reads_its_contract_without_a_declaration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance
passed tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance (0.091s)
FORGEL_TEST_EVENT {"duration": 0.09147, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_missing_acceptance_declaration_fails_with_guidance", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration (0.319s)
FORGEL_TEST_EVENT {"duration": 0.319361, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_new_e2e_repository_receives_the_launch_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076388, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_non_extracted_project_keeps_its_contract_without_declaration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository
passed tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository (0.250s)
FORGEL_TEST_EVENT {"duration": 0.249879, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separate_control_project_gets_an_e2e_repository", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source (0.093s)
FORGEL_TEST_EVENT {"duration": 0.092594, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_a_separated_acceptance_declaration_is_the_only_e2e_source", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails (0.096s)
FORGEL_TEST_EVENT {"duration": 0.095574, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_an_incomplete_or_unreadable_acceptance_declaration_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration
passed tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration (0.487s)
FORGEL_TEST_EVENT {"duration": 0.486741, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_carries_the_complete_launch_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder (0.255s)
FORGEL_TEST_EVENT {"duration": 0.254911, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_a_configured_control_folder", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository (0.494s)
FORGEL_TEST_EVENT {"duration": 0.493914, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_control_extraction_moves_e2e_to_its_own_repository", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location (0.073s)
FORGEL_TEST_EVENT {"duration": 0.073052, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_disabled_e2e_creates_no_location", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration (0.317s)
FORGEL_TEST_EVENT {"duration": 0.316646, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_preparing_the_same_project_again_keeps_one_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration (0.737s)
FORGEL_TEST_EVENT {"duration": 0.736615, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration", "type": "test_finish"}
running tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios", "type": "test_start"}
passed tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009337, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_control_extraction_unit_declares_its_scenarios", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified", "type": "test_start"}
running tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified
passed tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007303, "status": "passed", "test": "tests.test_e2e_layout.E2ELayoutTest.test_the_named_installed_engine_version_is_verified", "type": "test_finish"}
running tests.test_repo_create.LinkedRepoCreateTest.test_a_linked_project_can_create_new_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.LinkedRepoCreateTest.test_a_linked_project_can_create_new_repositories", "type": "test_start"}
passed tests.test_repo_create.LinkedRepoCreateTest.test_a_linked_project_can_create_new_repositories (0.466s)
FORGEL_TEST_EVENT {"duration": 0.46621, "status": "passed", "test": "tests.test_repo_create.LinkedRepoCreateTest.test_a_linked_project_can_create_new_repositories", "type": "test_finish"}
running tests.test_repo_create.RepoCreateTest.test_an_existing_remote_name_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_an_existing_remote_name_is_reported", "type": "test_start"}
passed tests.test_repo_create.RepoCreateTest.test_an_existing_remote_name_is_reported (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009622, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_an_existing_remote_name_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_app_credentials_require_an_org", "type": "test_start"}
running tests.test_repo_create.RepoCreateTest.test_app_credentials_require_an_org
passed tests.test_repo_create.RepoCreateTest.test_app_credentials_require_an_org (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009325, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_app_credentials_require_an_org", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_create_repository_creates_remote_local_repo_and_entry", "type": "test_start"}
running tests.test_repo_create.RepoCreateTest.test_create_repository_creates_remote_local_repo_and_entry
passed tests.test_repo_create.RepoCreateTest.test_create_repository_creates_remote_local_repo_and_entry (0.254s)
FORGEL_TEST_EVENT {"duration": 0.254193, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_create_repository_creates_remote_local_repo_and_entry", "type": "test_finish"}
running tests.test_repo_create.RepoCreateTest.test_create_repository_records_a_verified_test_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_create_repository_records_a_verified_test_command", "type": "test_start"}
passed tests.test_repo_create.RepoCreateTest.test_create_repository_records_a_verified_test_command (0.351s)
FORGEL_TEST_EVENT {"duration": 0.350703, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_create_repository_records_a_verified_test_command", "type": "test_finish"}
running tests.test_repo_create.RepoCreateTest.test_create_uses_the_user_login_without_an_org
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_create_uses_the_user_login_without_an_org", "type": "test_start"}
passed tests.test_repo_create.RepoCreateTest.test_create_uses_the_user_login_without_an_org (0.235s)
FORGEL_TEST_EVENT {"duration": 0.235037, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_create_uses_the_user_login_without_an_org", "type": "test_finish"}
running tests.test_repo_create.RepoCreateTest.test_duplicate_repository_id_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_duplicate_repository_id_is_rejected", "type": "test_start"}
passed tests.test_repo_create.RepoCreateTest.test_duplicate_repository_id_is_rejected (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009759, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_duplicate_repository_id_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_publish_repository_creates_the_remote_and_updates_the_entry", "type": "test_start"}
running tests.test_repo_create.RepoCreateTest.test_publish_repository_creates_the_remote_and_updates_the_entry
passed tests.test_repo_create.RepoCreateTest.test_publish_repository_creates_the_remote_and_updates_the_entry (0.187s)
FORGEL_TEST_EVENT {"duration": 0.186745, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_publish_repository_creates_the_remote_and_updates_the_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_publishing_an_already_published_repo_is_rejected", "type": "test_start"}
running tests.test_repo_create.RepoCreateTest.test_publishing_an_already_published_repo_is_rejected
passed tests.test_repo_create.RepoCreateTest.test_publishing_an_already_published_repo_is_rejected (0.011s)
running tests.test_repo_create.RepoCreateTest.test_the_project_github_owner_is_inferred
FORGEL_TEST_EVENT {"duration": 0.010516, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_publishing_an_already_published_repo_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_create.RepoCreateTest.test_the_project_github_owner_is_inferred", "type": "test_start"}
passed tests.test_repo_create.RepoCreateTest.test_the_project_github_owner_is_inferred (0.238s)
FORGEL_TEST_EVENT {"duration": 0.237619, "status": "passed", "test": "tests.test_repo_create.RepoCreateTest.test_the_project_github_owner_is_inferred", "type": "test_finish"}
running tests.test_free_text_spec.FreeTextSpecTest.test_a_free_text_task_gets_a_formal_spec_before_coding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_free_text_spec.FreeTextSpecTest.test_a_free_text_task_gets_a_formal_spec_before_coding", "type": "test_start"}
passed tests.test_free_text_spec.FreeTextSpecTest.test_a_free_text_task_gets_a_formal_spec_before_coding (0.903s)
FORGEL_TEST_EVENT {"duration": 0.902597, "status": "passed", "test": "tests.test_free_text_spec.FreeTextSpecTest.test_a_free_text_task_gets_a_formal_spec_before_coding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_free_text_spec.FreeTextSpecTest.test_an_unavailable_dependency_blocks_the_task", "type": "test_start"}
running tests.test_free_text_spec.FreeTextSpecTest.test_an_unavailable_dependency_blocks_the_task
passed tests.test_free_text_spec.FreeTextSpecTest.test_an_unavailable_dependency_blocks_the_task (0.356s)
FORGEL_TEST_EVENT {"duration": 0.356488, "status": "passed", "test": "tests.test_free_text_spec.FreeTextSpecTest.test_an_unavailable_dependency_blocks_the_task", "type": "test_finish"}
running tests.test_i18n.LocalizationTest.test_locale_files_have_the_same_keys
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_i18n.LocalizationTest.test_locale_files_have_the_same_keys", "type": "test_start"}
passed tests.test_i18n.LocalizationTest.test_locale_files_have_the_same_keys (0.000s)
running tests.test_i18n.LocalizationTest.test_russian_and_english_lookup
FORGEL_TEST_EVENT {"duration": 0.000232, "status": "passed", "test": "tests.test_i18n.LocalizationTest.test_locale_files_have_the_same_keys", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_i18n.LocalizationTest.test_russian_and_english_lookup", "type": "test_start"}
passed tests.test_i18n.LocalizationTest.test_russian_and_english_lookup (0.000s)
running tests.test_i18n.LocalizationTest.test_unknown_language_and_missing_key_fall_back
passed tests.test_i18n.LocalizationTest.test_unknown_language_and_missing_key_fall_back (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000108, "status": "passed", "test": "tests.test_i18n.LocalizationTest.test_russian_and_english_lookup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_i18n.LocalizationTest.test_unknown_language_and_missing_key_fall_back", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_i18n.LocalizationTest.test_unknown_language_and_missing_key_fall_back", "type": "test_finish"}

----------------------------------------------------------------------
Ran 110 tests in 30.216s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 110, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
