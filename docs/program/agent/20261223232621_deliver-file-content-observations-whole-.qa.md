# Task QA: Deliver file-content observations whole and page-reachable with no character cut

- Task: `20261223232621_deliver-file-content-observations-whole-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-24T04:31:42+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_file_content_read tests.test_coding_agent tests.test_controller_native tests.test_task_review_native
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_file_content_read.FileContentReadTest.test_a_file_content_observation_is_delivered_paged_and_complete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_file_content_read.FileContentReadTest.test_a_file_content_observation_is_delivered_paged_and_complete", "type": "test_start"}
passed tests.test_file_content_read.FileContentReadTest.test_a_file_content_observation_is_delivered_paged_and_complete (0.003s)
running tests.test_file_content_read.FileContentReadTest.test_a_file_that_fits_one_page_arrives_whole
FORGEL_TEST_EVENT {"duration": 0.002836, "status": "passed", "test": "tests.test_file_content_read.FileContentReadTest.test_a_file_content_observation_is_delivered_paged_and_complete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_file_content_read.FileContentReadTest.test_a_file_that_fits_one_page_arrives_whole", "type": "test_start"}
passed tests.test_file_content_read.FileContentReadTest.test_a_file_that_fits_one_page_arrives_whole (0.002s)
running tests.test_file_content_read.FileContentReadTest.test_a_long_line_is_obtainable_page_by_page_end_included
FORGEL_TEST_EVENT {"duration": 0.001779, "status": "passed", "test": "tests.test_file_content_read.FileContentReadTest.test_a_file_that_fits_one_page_arrives_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_file_content_read.FileContentReadTest.test_a_long_line_is_obtainable_page_by_page_end_included", "type": "test_start"}
passed tests.test_file_content_read.FileContentReadTest.test_a_long_line_is_obtainable_page_by_page_end_included (0.004s)
running tests.test_file_content_read.FileContentReadTest.test_numbering_and_extent_stay_correct_when_pages_split_a_line
FORGEL_TEST_EVENT {"duration": 0.00382, "status": "passed", "test": "tests.test_file_content_read.FileContentReadTest.test_a_long_line_is_obtainable_page_by_page_end_included", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_file_content_read.FileContentReadTest.test_numbering_and_extent_stay_correct_when_pages_split_a_line", "type": "test_start"}
passed tests.test_file_content_read.FileContentReadTest.test_numbering_and_extent_stay_correct_when_pages_split_a_line (0.003s)
running tests.test_file_content_read.FileContentReadTest.test_page_requests_do_not_repeat_the_read_and_versions_are_stable
FORGEL_TEST_EVENT {"duration": 0.003442, "status": "passed", "test": "tests.test_file_content_read.FileContentReadTest.test_numbering_and_extent_stay_correct_when_pages_split_a_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_file_content_read.FileContentReadTest.test_page_requests_do_not_repeat_the_read_and_versions_are_stable", "type": "test_start"}
passed tests.test_file_content_read.FileContentReadTest.test_page_requests_do_not_repeat_the_read_and_versions_are_stable (0.006s)
running tests.test_file_content_read.FileContentReadTest.test_read_only_role_gets_the_same_complete_content_as_reading_role
FORGEL_TEST_EVENT {"duration": 0.005671, "status": "passed", "test": "tests.test_file_content_read.FileContentReadTest.test_page_requests_do_not_repeat_the_read_and_versions_are_stable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_file_content_read.FileContentReadTest.test_read_only_role_gets_the_same_complete_content_as_reading_role", "type": "test_start"}
passed tests.test_file_content_read.FileContentReadTest.test_read_only_role_gets_the_same_complete_content_as_reading_role (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003501, "status": "passed", "test": "tests.test_file_content_read.FileContentReadTest.test_read_only_role_gets_the_same_complete_content_as_reading_role", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole
passed tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole (0.905s)
FORGEL_TEST_EVENT {"duration": 0.904718, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite (0.987s)
FORGEL_TEST_EVENT {"duration": 0.987057, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit (0.771s)
FORGEL_TEST_EVENT {"duration": 0.770916, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project (0.659s)
FORGEL_TEST_EVENT {"duration": 0.659218, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output (0.632s)
FORGEL_TEST_EVENT {"duration": 0.631755, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files (0.755s)
FORGEL_TEST_EVENT {"duration": 0.755218, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository (1.274s)
FORGEL_TEST_EVENT {"duration": 1.273506, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded (0.952s)
FORGEL_TEST_EVENT {"duration": 0.952286, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt (1.376s)
FORGEL_TEST_EVENT {"duration": 1.375599, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task (0.848s)
FORGEL_TEST_EVENT {"duration": 0.847852, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over (0.687s)
FORGEL_TEST_EVENT {"duration": 0.686582, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt (0.881s)
FORGEL_TEST_EVENT {"duration": 0.881309, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call (0.746s)
FORGEL_TEST_EVENT {"duration": 0.746409, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions (1.164s)
FORGEL_TEST_EVENT {"duration": 1.164149, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn (0.834s)
FORGEL_TEST_EVENT {"duration": 0.833909, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt (1.051s)
FORGEL_TEST_EVENT {"duration": 1.050638, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work (0.834s)
FORGEL_TEST_EVENT {"duration": 0.834168, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show (0.529s)
FORGEL_TEST_EVENT {"duration": 0.529335, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done (0.914s)
FORGEL_TEST_EVENT {"duration": 0.914214, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share (1.812s)
FORGEL_TEST_EVENT {"duration": 1.811872, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project (0.745s)
FORGEL_TEST_EVENT {"duration": 0.74463, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected (0.555s)
FORGEL_TEST_EVENT {"duration": 0.555057, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size (0.569s)
FORGEL_TEST_EVENT {"duration": 0.568713, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why (0.611s)
FORGEL_TEST_EVENT {"duration": 0.611449, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config (0.782s)
FORGEL_TEST_EVENT {"duration": 0.781804, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens (0.716s)
FORGEL_TEST_EVENT {"duration": 0.71599, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions (1.978s)
FORGEL_TEST_EVENT {"duration": 1.977907, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task (2.058s)
FORGEL_TEST_EVENT {"duration": 2.058083, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them (2.022s)
FORGEL_TEST_EVENT {"duration": 2.022082, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded (1.188s)
FORGEL_TEST_EVENT {"duration": 1.188408, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers (0.588s)
FORGEL_TEST_EVENT {"duration": 0.587626, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit (0.611s)
FORGEL_TEST_EVENT {"duration": 0.611119, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha
passed tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha (0.585s)
FORGEL_TEST_EVENT {"duration": 0.585484, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_oversized_observation_keeps_every_prompt_within_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_oversized_observation_keeps_every_prompt_within_budget", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_oversized_observation_keeps_every_prompt_within_budget (1.791s)
FORGEL_TEST_EVENT {"duration": 1.790601, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_oversized_observation_keeps_every_prompt_within_budget", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files (1.270s)
FORGEL_TEST_EVENT {"duration": 1.26961, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell (0.581s)
FORGEL_TEST_EVENT {"duration": 0.58085, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured (1.290s)
FORGEL_TEST_EVENT {"duration": 1.289848, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files (1.248s)
FORGEL_TEST_EVENT {"duration": 1.248449, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work (1.226s)
FORGEL_TEST_EVENT {"duration": 1.226426, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact (1.318s)
FORGEL_TEST_EVENT {"duration": 1.317647, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files (1.299s)
FORGEL_TEST_EVENT {"duration": 1.299034, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues (1.477s)
[agent] 20261224043032_inspect-and-finish: context handoff to session 2 (~7967/3072 tokens)
FORGEL_TEST_EVENT {"duration": 1.47731, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_context_page_returns_every_page_without_repeating_the_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_context_page_returns_every_page_without_repeating_the_action", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_context_page_returns_every_page_without_repeating_the_action (1.346s)
FORGEL_TEST_EVENT {"duration": 1.346281, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_context_page_returns_every_page_without_repeating_the_action", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task (2.395s)
FORGEL_TEST_EVENT {"duration": 2.395345, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed (0.612s)
FORGEL_TEST_EVENT {"duration": 0.611613, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed (0.621s)
FORGEL_TEST_EVENT {"duration": 0.621455, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files (1.310s)
FORGEL_TEST_EVENT {"duration": 1.310422, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails (0.972s)
FORGEL_TEST_EVENT {"duration": 0.971632, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost (3.148s)
FORGEL_TEST_EVENT {"duration": 3.147606, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change (0.652s)
FORGEL_TEST_EVENT {"duration": 0.651634, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text (0.668s)
FORGEL_TEST_EVENT {"duration": 0.667829, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash (0.653s)
FORGEL_TEST_EVENT {"duration": 0.652507, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable (0.647s)
FORGEL_TEST_EVENT {"duration": 0.647372, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration (0.649s)
FORGEL_TEST_EVENT {"duration": 0.649056, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs (2.349s)
FORGEL_TEST_EVENT {"duration": 2.349131, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step (1.702s)
[agent] 20261224043050_record-the-handoff: context handoff to session 2 (~6153/3072 tokens)
[agent] 20261224043050_record-the-handoff: context handoff to session 3 (~8572/3072 tokens)
FORGEL_TEST_EVENT {"duration": 1.701721, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_handoff_state_is_bounded_and_pages_survive_handover
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_state_is_bounded_and_pages_survive_handover", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_handoff_state_is_bounded_and_pages_survive_handover (1.665s)
[agent] 20261224043052_keep-the-handoff-state-bounded: context handoff to session 2 (~12242/9000 tokens)
FORGEL_TEST_EVENT {"duration": 1.665434, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_state_is_bounded_and_pages_survive_handover", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session (1.618s)
FORGEL_TEST_EVENT {"duration": 1.61766, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry (0.880s)
FORGEL_TEST_EVENT {"duration": 0.879738, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_long_step_observations_are_delivered_paged_in_the_prompt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_long_step_observations_are_delivered_paged_in_the_prompt", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_long_step_observations_are_delivered_paged_in_the_prompt (3.324s)
FORGEL_TEST_EVENT {"duration": 3.323542, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_long_step_observations_are_delivered_paged_in_the_prompt", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_native_context_page_reads_a_long_observation_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_native_context_page_reads_a_long_observation_page", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_native_context_page_reads_a_long_observation_page (1.234s)
FORGEL_TEST_EVENT {"duration": 1.233982, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_native_context_page_reads_a_long_observation_page", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary (0.713s)
FORGEL_TEST_EVENT {"duration": 0.712541, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected (1.225s)
FORGEL_TEST_EVENT {"duration": 1.224996, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed (0.672s)
FORGEL_TEST_EVENT {"duration": 0.672274, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_prompt_observation_pages_a_long_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_prompt_observation_pages_a_long_one", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_prompt_observation_pages_a_long_one (0.665s)
FORGEL_TEST_EVENT {"duration": 0.664675, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_prompt_observation_pages_a_long_one", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes (0.674s)
FORGEL_TEST_EVENT {"duration": 0.673637, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines (0.944s)
FORGEL_TEST_EVENT {"duration": 0.943898, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing (0.770s)
FORGEL_TEST_EVENT {"duration": 0.769601, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action (0.654s)
FORGEL_TEST_EVENT {"duration": 0.653757, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file (0.681s)
FORGEL_TEST_EVENT {"duration": 0.680895, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action (1.273s)
FORGEL_TEST_EVENT {"duration": 1.273119, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_recall_pages_a_long_step_and_reads_any_character_range
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_pages_a_long_step_and_reads_any_character_range", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_recall_pages_a_long_step_and_reads_any_character_range (1.266s)
FORGEL_TEST_EVENT {"duration": 1.265936, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_pages_a_long_step_and_reads_any_character_range", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript (1.320s)
FORGEL_TEST_EVENT {"duration": 1.319506, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_recall_reports_an_empty_range_past_the_recorded_steps
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reports_an_empty_range_past_the_recorded_steps", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_recall_reports_an_empty_range_past_the_recorded_steps (1.316s)
FORGEL_TEST_EVENT {"duration": 1.316282, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reports_an_empty_range_past_the_recorded_steps", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_recall_reports_when_selected_steps_exceed_one_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reports_when_selected_steps_exceed_one_page", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_recall_reports_when_selected_steps_exceed_one_page (1.376s)
FORGEL_TEST_EVENT {"duration": 1.376191, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reports_when_selected_steps_exceed_one_page", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state (1.040s)
FORGEL_TEST_EVENT {"duration": 1.04011, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools (0.892s)
FORGEL_TEST_EVENT {"duration": 0.891711, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file
passed tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file (0.746s)
FORGEL_TEST_EVENT {"duration": 0.745509, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets (0.794s)
FORGEL_TEST_EVENT {"duration": 0.794151, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries (0.680s)
FORGEL_TEST_EVENT {"duration": 0.679997, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path (0.823s)
FORGEL_TEST_EVENT {"duration": 0.822882, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match (0.689s)
FORGEL_TEST_EVENT {"duration": 0.689099, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode (0.825s)
FORGEL_TEST_EVENT {"duration": 0.824704, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository (0.748s)
FORGEL_TEST_EVENT {"duration": 0.747929, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware (0.833s)
FORGEL_TEST_EVENT {"duration": 0.832989, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop (1.134s)
FORGEL_TEST_EVENT {"duration": 1.134201, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded (1.026s)
FORGEL_TEST_EVENT {"duration": 1.025616, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e (0.654s)
FORGEL_TEST_EVENT {"duration": 0.654007, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs (0.751s)
FORGEL_TEST_EVENT {"duration": 0.750502, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision (1.609s)
FORGEL_TEST_EVENT {"duration": 1.609153, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files (0.996s)
FORGEL_TEST_EVENT {"duration": 0.99621, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file (0.815s)
FORGEL_TEST_EVENT {"duration": 0.815343, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file (0.922s)
FORGEL_TEST_EVENT {"duration": 0.921516, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads (0.628s)
FORGEL_TEST_EVENT {"duration": 0.627582, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files (1.127s)
FORGEL_TEST_EVENT {"duration": 1.12658, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome
passed tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome (0.917s)
FORGEL_TEST_EVENT {"duration": 0.917314, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed (0.638s)
FORGEL_TEST_EVENT {"duration": 0.638416, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules (0.652s)
FORGEL_TEST_EVENT {"duration": 0.651694, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over (0.663s)
FORGEL_TEST_EVENT {"duration": 0.662605, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried (1.032s)
FORGEL_TEST_EVENT {"duration": 1.031942, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file (0.680s)
FORGEL_TEST_EVENT {"duration": 0.679652, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change (0.842s)
FORGEL_TEST_EVENT {"duration": 0.842073, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read (0.647s)
FORGEL_TEST_EVENT {"duration": 0.647303, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues (0.035s)
FORGEL_TEST_EVENT {"duration": 0.035494, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision
passed tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033146, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018375, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017375, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision (0.072s)
FORGEL_TEST_EVENT {"duration": 0.071852, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support
passed tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support (0.034s)
running tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need
FORGEL_TEST_EVENT {"duration": 0.033628, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017964, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032408, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again (0.032s)
FORGEL_TEST_EVENT {"duration": 0.03204, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json
passed tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json (0.042s)
running tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry
FORGEL_TEST_EVENT {"duration": 0.042162, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry (0.045s)
FORGEL_TEST_EVENT {"duration": 0.044705, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped (0.056s)
running tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome
FORGEL_TEST_EVENT {"duration": 0.05617, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome (0.118s)
FORGEL_TEST_EVENT {"duration": 0.118308, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues
passed tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034022, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order
passed tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order (0.039s)
FORGEL_TEST_EVENT {"duration": 0.039238, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages
passed tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036406, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs", "type": "test_start"}
running tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs
passed tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000233, "status": "passed", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000137, "status": "passed", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused", "type": "test_start"}
running tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions
passed tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions (0.000s)
running tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused
passed tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused (0.391s)
FORGEL_TEST_EVENT {"duration": 0.390734, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict (0.410s)
FORGEL_TEST_EVENT {"duration": 0.410435, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review (1.104s)
FORGEL_TEST_EVENT {"duration": 1.103588, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose (0.391s)
FORGEL_TEST_EVENT {"duration": 0.391203, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action (0.393s)
FORGEL_TEST_EVENT {"duration": 0.39259, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision (0.396s)
FORGEL_TEST_EVENT {"duration": 0.395744, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking (0.465s)
FORGEL_TEST_EVENT {"duration": 0.465074, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes (0.628s)
FORGEL_TEST_EVENT {"duration": 0.627536, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes", "type": "test_finish"}

----------------------------------------------------------------------
Ran 135 tests in 111.808s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 135, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
