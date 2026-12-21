# Task QA: Fix the watchdog verdict logic so a missing verdict is re-asked and only a missing answer stops the process

- Task: `20261220111927_fix-the-watchdog-verdict-logic-so-a-miss`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-21T00:23:55+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest discover -s tests -p test_watchdog.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
running test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
passed test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000315, "status": "passed", "test": "test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
running test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
passed test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002104, "status": "passed", "test": "test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
running test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
passed test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
running test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
passed test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000197, "status": "passed", "test": "test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
running test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
passed test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000234, "status": "passed", "test": "test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
running test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
passed test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.218s)
FORGEL_TEST_EVENT {"duration": 0.217744, "status": "passed", "test": "test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
running test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
passed test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.238s)
FORGEL_TEST_EVENT {"duration": 0.238405, "status": "passed", "test": "test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
running test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
passed test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001756, "status": "passed", "test": "test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
running test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
passed test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
running test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
FORGEL_TEST_EVENT {"duration": 0.000212, "status": "passed", "test": "test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
passed test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000638, "status": "passed", "test": "test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
running test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
passed test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003517, "status": "passed", "test": "test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
running test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
passed test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000735, "status": "passed", "test": "test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
running test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
passed test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.307s)
FORGEL_TEST_EVENT {"duration": 0.306814, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
running test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
passed test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.435s)
FORGEL_TEST_EVENT {"duration": 0.434825, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
running test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
passed test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.146s)
FORGEL_TEST_EVENT {"duration": 0.146435, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
running test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
passed test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.414s)
FORGEL_TEST_EVENT {"duration": 0.414428, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
running test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
passed test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.769s)
FORGEL_TEST_EVENT {"duration": 0.768933, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
running test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
passed test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.826s)
FORGEL_TEST_EVENT {"duration": 0.826311, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked", "type": "test_start"}
running test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked
passed test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked (0.322s)
FORGEL_TEST_EVENT {"duration": 0.322141, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked", "type": "test_finish"}
running test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
passed test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (1.231s)
FORGEL_TEST_EVENT {"duration": 1.231323, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
running test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
passed test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.769s)
FORGEL_TEST_EVENT {"duration": 0.769295, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
running test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
passed test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (1.170s)
running test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
FORGEL_TEST_EVENT {"duration": 1.170249, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
passed test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.920s)
FORGEL_TEST_EVENT {"duration": 0.919788, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
running test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
passed test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.742s)
FORGEL_TEST_EVENT {"duration": 0.742073, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
running test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
passed test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.189s)
FORGEL_TEST_EVENT {"duration": 1.189146, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
running test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
passed test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.843s)
FORGEL_TEST_EVENT {"duration": 1.843391, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
running test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
passed test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.289s)
FORGEL_TEST_EVENT {"duration": 0.288811, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
running test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
passed test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.414s)
FORGEL_TEST_EVENT {"duration": 0.41401, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
running test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
passed test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.715s)
FORGEL_TEST_EVENT {"duration": 0.715383, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
running test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
passed test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.139s)
FORGEL_TEST_EVENT {"duration": 0.138537, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
running test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
passed test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.412s)
FORGEL_TEST_EVENT {"duration": 0.412019, "status": "passed", "test": "test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.406s)
FORGEL_TEST_EVENT {"duration": 0.405922, "status": "passed", "test": "test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
running test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
passed test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.409s)
FORGEL_TEST_EVENT {"duration": 0.409328, "status": "passed", "test": "test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
running test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
passed test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (1.024s)
FORGEL_TEST_EVENT {"duration": 1.023548, "status": "passed", "test": "test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
running test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
passed test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.418s)
FORGEL_TEST_EVENT {"duration": 0.417913, "status": "passed", "test": "test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
running test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
passed test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (1.061s)
FORGEL_TEST_EVENT {"duration": 1.061021, "status": "passed", "test": "test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
running test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
passed test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.662s)
FORGEL_TEST_EVENT {"duration": 0.661521, "status": "passed", "test": "test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
running test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
passed test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (1.032s)
FORGEL_TEST_EVENT {"duration": 1.031636, "status": "passed", "test": "test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
running test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
passed test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (1.667s)
FORGEL_TEST_EVENT {"duration": 1.667246, "status": "passed", "test": "test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
running test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
passed test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.350s)
FORGEL_TEST_EVENT {"duration": 0.34986, "status": "passed", "test": "test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
running test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
passed test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.161s)
FORGEL_TEST_EVENT {"duration": 0.160876, "status": "passed", "test": "test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}

----------------------------------------------------------------------
Ran 41 tests in 20.727s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 41, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
