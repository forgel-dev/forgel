# Task QA: Stop cutting command output by character limit and keep full output of a failed command

- Task: `20261223163325_stop-cutting-command-output-by-character`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-23T17:42:02+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_controller tests.test_command_output tests.test_watchdog tests.test_sandbox tests.test_task_qa tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project tests.test_repo_init tests.test_adopt
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_controller.ControllerTest.test_a_decision_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_decision_is_parsed (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017041, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output (0.184s)
FORGEL_TEST_EVENT {"duration": 0.184265, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole
passed tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017378, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision (0.016s)
running tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again
FORGEL_TEST_EVENT {"duration": 0.016039, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013592, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix
passed tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007086, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking
passed tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007706, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019479, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_transport_error_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_transport_error_is_retried (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018656, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted
passed tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted (0.015s)
running tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.015192, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision (0.016s)
running tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again
FORGEL_TEST_EVENT {"duration": 0.016094, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013648, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013429, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013063, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again (0.015s)
running tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages
FORGEL_TEST_EVENT {"duration": 0.014747, "status": "passed", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages (0.008s)
running tests.test_controller.ControllerTest.test_finish_is_a_progress_operation
FORGEL_TEST_EVENT {"duration": 0.007545, "status": "passed", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_finish_is_a_progress_operation (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007173, "status": "passed", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_start"}
running tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request
passed tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012479, "status": "passed", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_start"}
running tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work
passed tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007374, "status": "passed", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014779, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_controller_can_page_the_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_page_the_context (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015653, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads
passed tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015081, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008086, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions
passed tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018434, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_start"}
running tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable
passed tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013211, "status": "passed", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_tool_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_tool_markup_is_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01379, "status": "passed", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_xml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_xml_markup_is_asked_again (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013491, "status": "passed", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_start"}
passed tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation (0.000s)
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_finish"}
running tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000106, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_finish"}
running tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output (0.000s)
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_finish"}
running tests.test_command_output.PagingTest.test_an_empty_output_is_one_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_an_empty_output_is_one_page (0.000s)
running tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_finish"}
passed tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_start"}
running tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail
passed tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output
passed tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001329, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003008, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000353, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001461, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page
passed tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002049, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001652, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.000s)
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
FORGEL_TEST_EVENT {"duration": 0.000269, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000851, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000238, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000295, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.173s)
FORGEL_TEST_EVENT {"duration": 0.172689, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.185s)
FORGEL_TEST_EVENT {"duration": 0.185295, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.001s)
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
FORGEL_TEST_EVENT {"duration": 0.001144, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
FORGEL_TEST_EVENT {"duration": 0.000266, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000433, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.000s)
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
FORGEL_TEST_EVENT {"duration": 0.00038, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.277s)
FORGEL_TEST_EVENT {"duration": 0.27656, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.494s)
FORGEL_TEST_EVENT {"duration": 0.493968, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.734s)
FORGEL_TEST_EVENT {"duration": 0.733967, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact
passed tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact (0.094s)
FORGEL_TEST_EVENT {"duration": 0.093569, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090529, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.417s)
FORGEL_TEST_EVENT {"duration": 0.416658, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop (0.920s)
FORGEL_TEST_EVENT {"duration": 0.92018, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.747s)
FORGEL_TEST_EVENT {"duration": 0.747125, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.632775, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.633s)
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole (0.201s)
FORGEL_TEST_EVENT {"duration": 0.201148, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (0.821s)
FORGEL_TEST_EVENT {"duration": 0.820689, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.712s)
FORGEL_TEST_EVENT {"duration": 0.71245, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.793s)
FORGEL_TEST_EVENT {"duration": 0.793145, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.667s)
FORGEL_TEST_EVENT {"duration": 0.667247, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.524s)
FORGEL_TEST_EVENT {"duration": 0.523507, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.119s)
FORGEL_TEST_EVENT {"duration": 1.119308, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.189s)
FORGEL_TEST_EVENT {"duration": 1.188547, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.276s)
FORGEL_TEST_EVENT {"duration": 0.276177, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.413s)
FORGEL_TEST_EVENT {"duration": 0.412644, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.714s)
FORGEL_TEST_EVENT {"duration": 0.714303, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.095s)
FORGEL_TEST_EVENT {"duration": 0.094683, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.414s)
FORGEL_TEST_EVENT {"duration": 0.413708, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.406s)
FORGEL_TEST_EVENT {"duration": 0.405968, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.412s)
FORGEL_TEST_EVENT {"duration": 0.411839, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.627s)
FORGEL_TEST_EVENT {"duration": 0.626583, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.406s)
FORGEL_TEST_EVENT {"duration": 0.405612, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.638s)
FORGEL_TEST_EVENT {"duration": 0.63788, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.427s)
FORGEL_TEST_EVENT {"duration": 0.426617, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.635s)
FORGEL_TEST_EVENT {"duration": 0.635064, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (0.980s)
FORGEL_TEST_EVENT {"duration": 0.980488, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.177s)
FORGEL_TEST_EVENT {"duration": 0.177252, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086829, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected (0.001s)
running tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path
FORGEL_TEST_EVENT {"duration": 0.001011, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001191, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_start"}
running tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home
passed tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000924, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_start"}
running tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded
passed tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded (0.001s)
running tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others
FORGEL_TEST_EVENT {"duration": 0.000538, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others (0.000s)
running tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required
FORGEL_TEST_EVENT {"duration": 0.0003, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000286, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker
passed tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001222, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced
passed tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000287, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_finish"}
running tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_start"}
passed tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000318, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_finish"}
running tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_start"}
passed tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000279, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000635, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output (0.100s)
FORGEL_TEST_EVENT {"duration": 0.099942, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code
FORGEL_TEST_EVENT {"duration": 0.001203, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container
FORGEL_TEST_EVENT {"duration": 0.00058, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container (0.001s)
running tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call
FORGEL_TEST_EVENT {"duration": 0.000613, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call (0.001s)
running tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic
FORGEL_TEST_EVENT {"duration": 0.001221, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic (0.002s)
running tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected
FORGEL_TEST_EVENT {"duration": 0.001889, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected (0.001s)
running tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository
FORGEL_TEST_EVENT {"duration": 0.000505, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository (0.001s)
running tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled
FORGEL_TEST_EVENT {"duration": 0.000639, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled (0.000s)
running tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container
FORGEL_TEST_EVENT {"duration": 0.000276, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container (0.001s)
running tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly
FORGEL_TEST_EVENT {"duration": 0.000548, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly (0.001s)
running tests.test_sandbox.SessionTest.test_read_only_can_be_disabled
FORGEL_TEST_EVENT {"duration": 0.000559, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_read_only_can_be_disabled (0.001s)
running tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands
FORGEL_TEST_EVENT {"duration": 0.000546, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands (0.001s)
running tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only
FORGEL_TEST_EVENT {"duration": 0.000608, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only (0.001s)
running tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit
FORGEL_TEST_EVENT {"duration": 0.001024, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit (0.001s)
running tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository
FORGEL_TEST_EVENT {"duration": 0.000558, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000532, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output (1.886s)
FORGEL_TEST_EVENT {"duration": 1.885957, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure (0.147s)
FORGEL_TEST_EVENT {"duration": 0.147111, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task
passed tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task (0.146s)
FORGEL_TEST_EVENT {"duration": 0.145863, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa
passed tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa (0.148s)
FORGEL_TEST_EVENT {"duration": 0.147982, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole (0.154s)
FORGEL_TEST_EVENT {"duration": 0.153581, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails (0.015s)
running tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository
FORGEL_TEST_EVENT {"duration": 0.014918, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository (0.192s)
FORGEL_TEST_EVENT {"duration": 0.19202, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder
passed tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder (0.150s)
FORGEL_TEST_EVENT {"duration": 0.150476, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure
passed tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure (0.014s)
running tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks
FORGEL_TEST_EVENT {"duration": 0.014266, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012653, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output
passed tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output (0.143s)
FORGEL_TEST_EVENT {"duration": 0.142742, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment (0.187s)
FORGEL_TEST_EVENT {"duration": 0.187145, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks (0.146s)
FORGEL_TEST_EVENT {"duration": 0.146464, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run (0.194s)
FORGEL_TEST_EVENT {"duration": 0.194413, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository
passed tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository (0.141s)
FORGEL_TEST_EVENT {"duration": 0.140527, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_executed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_executed (0.140s)
FORGEL_TEST_EVENT {"duration": 0.140424, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback (0.142s)
FORGEL_TEST_EVENT {"duration": 0.142247, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green (0.014s)
running tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code
FORGEL_TEST_EVENT {"duration": 0.014166, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code (0.080s)
FORGEL_TEST_EVENT {"duration": 0.079814, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped
passed tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014536, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole (0.502s)
FORGEL_TEST_EVENT {"duration": 0.502103, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project (0.356s)
FORGEL_TEST_EVENT {"duration": 0.355786, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_finish"}
running tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected (0.001s)
running tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite
FORGEL_TEST_EVENT {"duration": 0.001097, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite (0.180s)
FORGEL_TEST_EVENT {"duration": 0.179715, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted
passed tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted (0.091s)
FORGEL_TEST_EVENT {"duration": 0.091328, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command
passed tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093492, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command", "type": "test_finish"}
running tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written (0.001s)
running tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list
FORGEL_TEST_EVENT {"duration": 0.00101, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000493, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted (0.279s)
FORGEL_TEST_EVENT {"duration": 0.27924, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_add_repository_records_dependencies
passed tests.test_adopt.AdoptTest.test_add_repository_records_dependencies (0.749s)
FORGEL_TEST_EVENT {"duration": 0.748502, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths
passed tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths (0.252s)
FORGEL_TEST_EVENT {"duration": 0.251899, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place (0.271s)
FORGEL_TEST_EVENT {"duration": 0.271124, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent
passed tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent (0.227s)
FORGEL_TEST_EVENT {"duration": 0.226792, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback
passed tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback (0.697s)
FORGEL_TEST_EVENT {"duration": 0.69675, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006335, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared
passed tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared (0.562s)
FORGEL_TEST_EVENT {"duration": 0.562465, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected
passed tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected (0.419s)
FORGEL_TEST_EVENT {"duration": 0.41904, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back (0.752s)
FORGEL_TEST_EVENT {"duration": 0.751996, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_local_environment_content_is_refused
passed tests.test_adopt.AdoptTest.test_local_environment_content_is_refused (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062165, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin (0.237s)
FORGEL_TEST_EVENT {"duration": 0.236813, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent
passed tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent (0.236s)
FORGEL_TEST_EVENT {"duration": 0.235954, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos
passed tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos (0.420s)
FORGEL_TEST_EVENT {"duration": 0.419675, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder (0.258s)
FORGEL_TEST_EVENT {"duration": 0.257603, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent (0.253s)
FORGEL_TEST_EVENT {"duration": 0.253324, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository
passed tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository (0.511s)
FORGEL_TEST_EVENT {"duration": 0.510822, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories
passed tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065843, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_finish"}

----------------------------------------------------------------------
Ran 156 tests in 29.725s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 156, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
