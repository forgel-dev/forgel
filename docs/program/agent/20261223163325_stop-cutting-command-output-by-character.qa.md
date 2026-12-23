# Task QA: Stop cutting command output by character limit and keep full output of a failed command

- Task: `20261223163325_stop-cutting-command-output-by-character`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-23T16:56:33+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_command_output tests.test_watchdog tests.test_sandbox tests.test_task_qa tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project tests.test_repo_init tests.test_adopt
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000135, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.7e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.9e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_start"}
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
passed tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002664, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest
passed tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005297, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000451, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002249, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003354, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts
passed tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003792, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000577, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001695, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000201, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
FORGEL_TEST_EVENT {"duration": 0.000421, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000549, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.172s)
FORGEL_TEST_EVENT {"duration": 0.171545, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.175s)
FORGEL_TEST_EVENT {"duration": 0.17516, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.001s)
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
FORGEL_TEST_EVENT {"duration": 0.001005, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000258, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.001s)
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
FORGEL_TEST_EVENT {"duration": 0.000593, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000278, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.246s)
FORGEL_TEST_EVENT {"duration": 0.246156, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.502s)
FORGEL_TEST_EVENT {"duration": 0.50161, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.740s)
FORGEL_TEST_EVENT {"duration": 0.740114, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact (0.093s)
FORGEL_TEST_EVENT {"duration": 0.092679, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090698, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.413s)
FORGEL_TEST_EVENT {"duration": 0.412763, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop (0.923s)
FORGEL_TEST_EVENT {"duration": 0.922916, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.753s)
FORGEL_TEST_EVENT {"duration": 0.752503, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.626s)
FORGEL_TEST_EVENT {"duration": 0.626048, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole (0.304s)
FORGEL_TEST_EVENT {"duration": 0.303508, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (0.707s)
FORGEL_TEST_EVENT {"duration": 0.706897, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.715s)
FORGEL_TEST_EVENT {"duration": 0.714533, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
FORGEL_TEST_EVENT {"duration": 0.652282, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.652s)
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.675s)
FORGEL_TEST_EVENT {"duration": 0.674538, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.443s)
FORGEL_TEST_EVENT {"duration": 0.44283, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.103s)
FORGEL_TEST_EVENT {"duration": 1.103389, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.127s)
FORGEL_TEST_EVENT {"duration": 1.127011, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.253s)
FORGEL_TEST_EVENT {"duration": 0.25271, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.420s)
FORGEL_TEST_EVENT {"duration": 0.420239, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.718s)
FORGEL_TEST_EVENT {"duration": 0.718343, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.100s)
FORGEL_TEST_EVENT {"duration": 0.100337, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.416s)
FORGEL_TEST_EVENT {"duration": 0.416208, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.411s)
FORGEL_TEST_EVENT {"duration": 0.410918, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.409s)
FORGEL_TEST_EVENT {"duration": 0.409158, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.638s)
FORGEL_TEST_EVENT {"duration": 0.637835, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.409s)
FORGEL_TEST_EVENT {"duration": 0.408874, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.629s)
FORGEL_TEST_EVENT {"duration": 0.62894, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.433s)
FORGEL_TEST_EVENT {"duration": 0.43259, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.634s)
FORGEL_TEST_EVENT {"duration": 0.633896, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (1.002s)
FORGEL_TEST_EVENT {"duration": 1.002229, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.191s)
FORGEL_TEST_EVENT {"duration": 0.190998, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.090s)
FORGEL_TEST_EVENT {"duration": 0.090365, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected (0.001s)
running tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path
FORGEL_TEST_EVENT {"duration": 0.001045, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001856, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_start"}
running tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home
passed tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001121, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_start"}
running tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded
passed tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001445, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others
passed tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000678, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required
passed tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000732, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker
passed tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker (0.002s)
running tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced
FORGEL_TEST_EVENT {"duration": 0.001586, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000534, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_finish"}
running tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_start"}
passed tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000625, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_start"}
running tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported
passed tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000431, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000976, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output
passed tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output (0.138s)
FORGEL_TEST_EVENT {"duration": 0.138226, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.001168, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code
passed tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container
FORGEL_TEST_EVENT {"duration": 0.00075, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000827, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001801, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00239, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001045, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository
passed tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000909, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled
passed tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000331, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container
passed tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container (0.001s)
running tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly
FORGEL_TEST_EVENT {"duration": 0.00068, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000653, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_read_only_can_be_disabled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_read_only_can_be_disabled (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000618, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands
passed tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000718, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only
passed tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003333, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit
passed tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000858, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004039, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output (1.999s)
FORGEL_TEST_EVENT {"duration": 1.998845, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure
passed tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure (0.143s)
FORGEL_TEST_EVENT {"duration": 0.143205, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task
passed tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task (0.146s)
FORGEL_TEST_EVENT {"duration": 0.146306, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa
passed tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa (0.144s)
FORGEL_TEST_EVENT {"duration": 0.144242, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole
passed tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole (0.152s)
FORGEL_TEST_EVENT {"duration": 0.151881, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails (0.014s)
running tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository
FORGEL_TEST_EVENT {"duration": 0.01447, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository (0.198s)
FORGEL_TEST_EVENT {"duration": 0.198093, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder (0.154s)
running tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure
FORGEL_TEST_EVENT {"duration": 0.153715, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure (0.015s)
running tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks
FORGEL_TEST_EVENT {"duration": 0.015195, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015056, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output
passed tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output (0.145s)
FORGEL_TEST_EVENT {"duration": 0.145113, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment
passed tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment (0.138s)
FORGEL_TEST_EVENT {"duration": 0.137595, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks (0.143s)
FORGEL_TEST_EVENT {"duration": 0.142719, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run
passed tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run (0.200s)
FORGEL_TEST_EVENT {"duration": 0.199551, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository (0.145s)
FORGEL_TEST_EVENT {"duration": 0.144906, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_executed
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_executed (0.240s)
FORGEL_TEST_EVENT {"duration": 0.240249, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback (0.144s)
FORGEL_TEST_EVENT {"duration": 0.144065, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green
passed tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013843, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code (0.084s)
FORGEL_TEST_EVENT {"duration": 0.083564, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped
passed tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01355, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole (0.471s)
FORGEL_TEST_EVENT {"duration": 0.470936, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project (0.377s)
FORGEL_TEST_EVENT {"duration": 0.376548, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_finish"}
running tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001333, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite
passed tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite (0.233s)
FORGEL_TEST_EVENT {"duration": 0.233279, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted
passed tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted (0.095s)
FORGEL_TEST_EVENT {"duration": 0.094642, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted", "type": "test_finish"}
running tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command (0.095s)
FORGEL_TEST_EVENT {"duration": 0.094967, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written
passed tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written (0.001s)
running tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list
FORGEL_TEST_EVENT {"duration": 0.001037, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000583, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted (0.290s)
FORGEL_TEST_EVENT {"duration": 0.289702, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_add_repository_records_dependencies
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_add_repository_records_dependencies (0.838s)
FORGEL_TEST_EVENT {"duration": 0.838426, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths
passed tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths (0.265s)
FORGEL_TEST_EVENT {"duration": 0.265212, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place (0.285s)
FORGEL_TEST_EVENT {"duration": 0.284722, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent
passed tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent (0.236s)
FORGEL_TEST_EVENT {"duration": 0.235514, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback (0.754s)
FORGEL_TEST_EVENT {"duration": 0.754451, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created
passed tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created (0.006s)
running tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared
FORGEL_TEST_EVENT {"duration": 0.005892, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared (0.566s)
FORGEL_TEST_EVENT {"duration": 0.565617, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected
passed tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected (0.421s)
FORGEL_TEST_EVENT {"duration": 0.421315, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back
passed tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back (0.725s)
FORGEL_TEST_EVENT {"duration": 0.724727, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_local_environment_content_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_local_environment_content_is_refused (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062733, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin (0.245s)
FORGEL_TEST_EVENT {"duration": 0.24474, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent
passed tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent (0.241s)
FORGEL_TEST_EVENT {"duration": 0.240634, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos
passed tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos (0.449s)
FORGEL_TEST_EVENT {"duration": 0.449481, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder
passed tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder (0.290s)
FORGEL_TEST_EVENT {"duration": 0.289926, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent (0.243s)
FORGEL_TEST_EVENT {"duration": 0.243034, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository
passed tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository (0.515s)
FORGEL_TEST_EVENT {"duration": 0.515039, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories (0.066s)
FORGEL_TEST_EVENT {"duration": 0.06625, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_finish"}

----------------------------------------------------------------------
Ran 128 tests in 29.435s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 128, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
