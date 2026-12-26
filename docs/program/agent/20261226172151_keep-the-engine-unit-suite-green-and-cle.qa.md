# Task QA: Keep the engine unit suite green and cleanly exiting

- Task: `20261226172151_keep-the-engine-unit-suite-green-and-cle`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-26T20:18:36+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env PYTHONPATH=src python3 -m unittest tests.test_suite_resources tests.test_storage_sessions tests.test_watchdog tests.test_model tests.test_conversation tests.test_ledger tests.test_command_forwarding tests.test_daemon_event_stream
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_suite_resources.FullRunEndsByItselfTest.test_full_run_ends_by_itself_with_no_background_work_surviving
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_suite_resources.FullRunEndsByItselfTest.test_full_run_ends_by_itself_with_no_background_work_surviving", "type": "test_start"}
passed tests.test_suite_resources.FullRunEndsByItselfTest.test_full_run_ends_by_itself_with_no_background_work_surviving (1.140s)
FORGEL_TEST_EVENT {"duration": 1.140425, "status": "passed", "test": "tests.test_suite_resources.FullRunEndsByItselfTest.test_full_run_ends_by_itself_with_no_background_work_surviving", "type": "test_finish"}
running tests.test_suite_resources.OpenResourcesStayBoundedTest.test_open_files_stay_bounded_over_a_long_sequence_of_tests
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_suite_resources.OpenResourcesStayBoundedTest.test_open_files_stay_bounded_over_a_long_sequence_of_tests", "type": "test_start"}
passed tests.test_suite_resources.OpenResourcesStayBoundedTest.test_open_files_stay_bounded_over_a_long_sequence_of_tests (1.752s)
FORGEL_TEST_EVENT {"duration": 1.75216, "status": "passed", "test": "tests.test_suite_resources.OpenResourcesStayBoundedTest.test_open_files_stay_bounded_over_a_long_sequence_of_tests", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim", "type": "test_start"}
running tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim
passed tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim (0.037s)
FORGEL_TEST_EVENT {"duration": 0.037312, "status": "passed", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim", "type": "test_finish"}
running tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim", "type": "test_start"}
passed tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037699, "status": "passed", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim", "type": "test_finish"}
running tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.008036, "status": "passed", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions", "type": "test_start"}
passed tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction (0.008s)
running tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions
passed tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056302, "status": "passed", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions", "type": "test_finish"}
running tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact", "type": "test_start"}
passed tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact (0.082s)
FORGEL_TEST_EVENT {"duration": 0.081911, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete
passed tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete (0.073s)
FORGEL_TEST_EVENT {"duration": 0.073084, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session
passed tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076016, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged
passed tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged (0.015s)
running tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent
FORGEL_TEST_EVENT {"duration": 0.015023, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent", "type": "test_start"}
passed tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent (0.052s)
FORGEL_TEST_EVENT {"duration": 0.05212, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_start"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade
passed tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023462, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_finish"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_start"}
passed tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038836, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist", "type": "test_start"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist
passed tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist (0.010s)
running tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist
FORGEL_TEST_EVENT {"duration": 0.010321, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist", "type": "test_start"}
passed tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019537, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends", "type": "test_start"}
running tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends
passed tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends (0.211s)
FORGEL_TEST_EVENT {"duration": 0.210577, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends", "type": "test_finish"}
running tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error (0.297s)
running tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error
FORGEL_TEST_EVENT {"duration": 0.297431, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error (0.309s)
FORGEL_TEST_EVENT {"duration": 0.309176, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step", "type": "test_start"}
running tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step
passed tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015919, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step", "type": "test_finish"}
running tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011714, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log", "type": "test_start"}
running tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056126, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time", "type": "test_start"}
running tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055301, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact", "type": "test_start"}
running tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact (0.139s)
FORGEL_TEST_EVENT {"duration": 0.138739, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000577, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001532, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.8e-05, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
FORGEL_TEST_EVENT {"duration": 0.000399, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000349, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.214s)
FORGEL_TEST_EVENT {"duration": 0.21423, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.233s)
FORGEL_TEST_EVENT {"duration": 0.232903, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001773, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000164, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000513, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001495, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000716, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.294s)
FORGEL_TEST_EVENT {"duration": 0.293607, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.559s)
FORGEL_TEST_EVENT {"duration": 0.558605, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.742s)
FORGEL_TEST_EVENT {"duration": 0.742128, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact
passed tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact (0.185s)
FORGEL_TEST_EVENT {"duration": 0.185404, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.189s)
FORGEL_TEST_EVENT {"duration": 0.188922, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.421s)
FORGEL_TEST_EVENT {"duration": 0.421418, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop (0.923s)
FORGEL_TEST_EVENT {"duration": 0.923268, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.795s)
FORGEL_TEST_EVENT {"duration": 0.795191, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.633s)
FORGEL_TEST_EVENT {"duration": 0.63254, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole (0.403s)
FORGEL_TEST_EVENT {"duration": 0.40256, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output (0.203s)
FORGEL_TEST_EVENT {"duration": 0.203155, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact
passed tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact (0.196s)
FORGEL_TEST_EVENT {"duration": 0.19606, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (1.066s)
FORGEL_TEST_EVENT {"duration": 1.066085, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.826s)
FORGEL_TEST_EVENT {"duration": 0.825949, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.969s)
FORGEL_TEST_EVENT {"duration": 0.9692, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.683s)
FORGEL_TEST_EVENT {"duration": 0.682836, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.593s)
FORGEL_TEST_EVENT {"duration": 0.593043, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.156s)
FORGEL_TEST_EVENT {"duration": 1.156051, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.487s)
FORGEL_TEST_EVENT {"duration": 1.48672, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.541s)
FORGEL_TEST_EVENT {"duration": 0.540634, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.426s)
FORGEL_TEST_EVENT {"duration": 0.425742, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.790s)
FORGEL_TEST_EVENT {"duration": 0.790462, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.464s)
FORGEL_TEST_EVENT {"duration": 0.4639, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.440s)
FORGEL_TEST_EVENT {"duration": 0.440419, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.410s)
FORGEL_TEST_EVENT {"duration": 0.41039, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.410s)
FORGEL_TEST_EVENT {"duration": 0.409748, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.958s)
FORGEL_TEST_EVENT {"duration": 0.958376, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.405s)
FORGEL_TEST_EVENT {"duration": 0.405084, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.970s)
FORGEL_TEST_EVENT {"duration": 0.970173, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.596s)
FORGEL_TEST_EVENT {"duration": 0.596338, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.995s)
FORGEL_TEST_EVENT {"duration": 0.995391, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (1.635s)
FORGEL_TEST_EVENT {"duration": 1.635347, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.303s)
FORGEL_TEST_EVENT {"duration": 0.302568, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.150s)
FORGEL_TEST_EVENT {"duration": 0.15011, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_model.AnnouncedModelBehaviourTest.test_a_driver_that_never_answers_usably_gives_up
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_a_driver_that_never_answers_usably_gives_up", "type": "test_start"}
passed tests.test_model.AnnouncedModelBehaviourTest.test_a_driver_that_never_answers_usably_gives_up (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086508, "status": "passed", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_a_driver_that_never_answers_usably_gives_up", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_a_local_run_is_served_by_a_driver_outside_the_engine", "type": "test_start"}
running tests.test_model.AnnouncedModelBehaviourTest.test_a_local_run_is_served_by_a_driver_outside_the_engine
passed tests.test_model.AnnouncedModelBehaviourTest.test_a_local_run_is_served_by_a_driver_outside_the_engine (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019284, "status": "passed", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_a_local_run_is_served_by_a_driver_outside_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_a_partly_written_answer_is_not_asked_again", "type": "test_start"}
running tests.test_model.AnnouncedModelBehaviourTest.test_a_partly_written_answer_is_not_asked_again
passed tests.test_model.AnnouncedModelBehaviourTest.test_a_partly_written_answer_is_not_asked_again (0.157s)
running tests.test_model.AnnouncedModelBehaviourTest.test_a_partly_written_streamed_answer_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.156715, "status": "passed", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_a_partly_written_answer_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_a_partly_written_streamed_answer_is_not_asked_again", "type": "test_start"}
passed tests.test_model.AnnouncedModelBehaviourTest.test_a_partly_written_streamed_answer_is_not_asked_again (0.160s)
running tests.test_model.AnnouncedModelBehaviourTest.test_an_empty_streamed_answer_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.160345, "status": "passed", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_a_partly_written_streamed_answer_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_an_empty_streamed_answer_is_asked_again", "type": "test_start"}
passed tests.test_model.AnnouncedModelBehaviourTest.test_an_empty_streamed_answer_is_asked_again (0.061s)
running tests.test_model.AnnouncedModelBehaviourTest.test_an_unusable_answer_from_the_local_driver_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.060668, "status": "passed", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_an_empty_streamed_answer_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_an_unusable_answer_from_the_local_driver_is_asked_again", "type": "test_start"}
passed tests.test_model.AnnouncedModelBehaviourTest.test_an_unusable_answer_from_the_local_driver_is_asked_again (0.290s)
FORGEL_TEST_EVENT {"duration": 0.290185, "status": "passed", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_an_unusable_answer_from_the_local_driver_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_one_text_answer_is_worked_from_without_tools", "type": "test_start"}
running tests.test_model.AnnouncedModelBehaviourTest.test_one_text_answer_is_worked_from_without_tools
passed tests.test_model.AnnouncedModelBehaviourTest.test_one_text_answer_is_worked_from_without_tools (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000511, "status": "passed", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_one_text_answer_is_worked_from_without_tools", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_the_run_cost_records_calls_tokens_and_cache_share", "type": "test_start"}
running tests.test_model.AnnouncedModelBehaviourTest.test_the_run_cost_records_calls_tokens_and_cache_share
passed tests.test_model.AnnouncedModelBehaviourTest.test_the_run_cost_records_calls_tokens_and_cache_share (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000237, "status": "passed", "test": "tests.test_model.AnnouncedModelBehaviourTest.test_the_run_cost_records_calls_tokens_and_cache_share", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.LocalAnswersTest.test_a_bridged_run_supplies_its_answers_locally", "type": "test_start"}
running tests.test_model.LocalAnswersTest.test_a_bridged_run_supplies_its_answers_locally
passed tests.test_model.LocalAnswersTest.test_a_bridged_run_supplies_its_answers_locally (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000361, "status": "passed", "test": "tests.test_model.LocalAnswersTest.test_a_bridged_run_supplies_its_answers_locally", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.LocalAnswersTest.test_a_provider_client_is_live_work", "type": "test_start"}
running tests.test_model.LocalAnswersTest.test_a_provider_client_is_live_work
passed tests.test_model.LocalAnswersTest.test_a_provider_client_is_live_work (0.000s)
running tests.test_model.LocalAnswersTest.test_a_scripted_run_supplies_its_answers_locally
FORGEL_TEST_EVENT {"duration": 0.00019, "status": "passed", "test": "tests.test_model.LocalAnswersTest.test_a_provider_client_is_live_work", "type": "test_finish"}
passed tests.test_model.LocalAnswersTest.test_a_scripted_run_supplies_its_answers_locally (0.000s)
running tests.test_model.LocalAnswersTest.test_a_watched_client_keeps_the_answers_of_the_client_it_wraps
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.LocalAnswersTest.test_a_scripted_run_supplies_its_answers_locally", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "tests.test_model.LocalAnswersTest.test_a_scripted_run_supplies_its_answers_locally", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.LocalAnswersTest.test_a_watched_client_keeps_the_answers_of_the_client_it_wraps", "type": "test_start"}
passed tests.test_model.LocalAnswersTest.test_a_watched_client_keeps_the_answers_of_the_client_it_wraps (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000155, "status": "passed", "test": "tests.test_model.LocalAnswersTest.test_a_watched_client_keeps_the_answers_of_the_client_it_wraps", "type": "test_finish"}
running tests.test_model.LocalAnswersTest.test_the_answering_mode_is_read_from_the_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.LocalAnswersTest.test_the_answering_mode_is_read_from_the_environment", "type": "test_start"}
passed tests.test_model.LocalAnswersTest.test_the_answering_mode_is_read_from_the_environment (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000266, "status": "passed", "test": "tests.test_model.LocalAnswersTest.test_the_answering_mode_is_read_from_the_environment", "type": "test_finish"}
running tests.test_model.ModelDeadlineTest.test_a_call_without_a_verdict_hits_its_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelDeadlineTest.test_a_call_without_a_verdict_hits_its_budget", "type": "test_start"}
passed tests.test_model.ModelDeadlineTest.test_a_call_without_a_verdict_hits_its_budget (0.000s)
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "tests.test_model.ModelDeadlineTest.test_a_call_without_a_verdict_hits_its_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelDeadlineTest.test_a_transport_failure_after_the_budget_is_unavailability", "type": "test_start"}
running tests.test_model.ModelDeadlineTest.test_a_transport_failure_after_the_budget_is_unavailability
passed tests.test_model.ModelDeadlineTest.test_a_transport_failure_after_the_budget_is_unavailability (0.000s)
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_model.ModelDeadlineTest.test_a_transport_failure_after_the_budget_is_unavailability", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelDeadlineTest.test_a_verdict_renews_the_budget", "type": "test_start"}
running tests.test_model.ModelDeadlineTest.test_a_verdict_renews_the_budget
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_model.ModelDeadlineTest.test_a_verdict_renews_the_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelDeadlineTest.test_each_call_starts_with_a_fresh_budget", "type": "test_start"}
passed tests.test_model.ModelDeadlineTest.test_a_verdict_renews_the_budget (0.000s)
running tests.test_model.ModelDeadlineTest.test_each_call_starts_with_a_fresh_budget
passed tests.test_model.ModelDeadlineTest.test_each_call_starts_with_a_fresh_budget (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000163, "status": "passed", "test": "tests.test_model.ModelDeadlineTest.test_each_call_starts_with_a_fresh_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelDeadlineTest.test_ordinary_handlers_do_not_swallow_the_stop", "type": "test_start"}
running tests.test_model.ModelDeadlineTest.test_ordinary_handlers_do_not_swallow_the_stop
passed tests.test_model.ModelDeadlineTest.test_ordinary_handlers_do_not_swallow_the_stop (0.000s)
running tests.test_model.ModelDeadlineTest.test_the_process_stops_with_the_reason
FORGEL_TEST_EVENT {"duration": 3.5e-05, "status": "passed", "test": "tests.test_model.ModelDeadlineTest.test_ordinary_handlers_do_not_swallow_the_stop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelDeadlineTest.test_the_process_stops_with_the_reason", "type": "test_start"}
passed tests.test_model.ModelDeadlineTest.test_the_process_stops_with_the_reason (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000506, "status": "passed", "test": "tests.test_model.ModelDeadlineTest.test_the_process_stops_with_the_reason", "type": "test_finish"}
running tests.test_model.ModelRetryTest.test_a_refused_response_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelRetryTest.test_a_refused_response_is_retried", "type": "test_start"}
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 503: 'Unavailable'>
  _warnings.warn(self.warn_message, ResourceWarning)
passed tests.test_model.ModelRetryTest.test_a_refused_response_is_retried (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001797, "status": "passed", "test": "tests.test_model.ModelRetryTest.test_a_refused_response_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelRetryTest.test_an_empty_answer_is_retried", "type": "test_start"}
running tests.test_model.ModelRetryTest.test_an_empty_answer_is_retried
passed tests.test_model.ModelRetryTest.test_an_empty_answer_is_retried (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00055, "status": "passed", "test": "tests.test_model.ModelRetryTest.test_an_empty_answer_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelRetryTest.test_an_incomplete_read_is_retried", "type": "test_start"}
running tests.test_model.ModelRetryTest.test_an_incomplete_read_is_retried
passed tests.test_model.ModelRetryTest.test_an_incomplete_read_is_retried (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000509, "status": "passed", "test": "tests.test_model.ModelRetryTest.test_an_incomplete_read_is_retried", "type": "test_finish"}
running tests.test_model.ModelRetryTest.test_auth_error_is_not_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelRetryTest.test_auth_error_is_not_retried", "type": "test_start"}
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/tempfile.py:484: ResourceWarning: Implicitly cleaning up <HTTPError 401: 'Unauthorized'>
  _warnings.warn(self.warn_message, ResourceWarning)
passed tests.test_model.ModelRetryTest.test_auth_error_is_not_retried (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000427, "status": "passed", "test": "tests.test_model.ModelRetryTest.test_auth_error_is_not_retried", "type": "test_finish"}
running tests.test_model.ModelRetryTest.test_invalid_json_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelRetryTest.test_invalid_json_is_retried", "type": "test_start"}
passed tests.test_model.ModelRetryTest.test_invalid_json_is_retried (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000407, "status": "passed", "test": "tests.test_model.ModelRetryTest.test_invalid_json_is_retried", "type": "test_finish"}
running tests.test_model.ModelRetryTest.test_one_timeout_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelRetryTest.test_one_timeout_is_retried", "type": "test_start"}
passed tests.test_model.ModelRetryTest.test_one_timeout_is_retried (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00038, "status": "passed", "test": "tests.test_model.ModelRetryTest.test_one_timeout_is_retried", "type": "test_finish"}
running tests.test_model.ModelRetryTest.test_repeated_empty_answers_become_infrastructure_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelRetryTest.test_repeated_empty_answers_become_infrastructure_error", "type": "test_start"}
passed tests.test_model.ModelRetryTest.test_repeated_empty_answers_become_infrastructure_error (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000439, "status": "passed", "test": "tests.test_model.ModelRetryTest.test_repeated_empty_answers_become_infrastructure_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelRetryTest.test_repeated_incomplete_reads_become_infrastructure_error", "type": "test_start"}
running tests.test_model.ModelRetryTest.test_repeated_incomplete_reads_become_infrastructure_error
passed tests.test_model.ModelRetryTest.test_repeated_incomplete_reads_become_infrastructure_error (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000397, "status": "passed", "test": "tests.test_model.ModelRetryTest.test_repeated_incomplete_reads_become_infrastructure_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelRetryTest.test_repeated_timeouts_become_infrastructure_error", "type": "test_start"}
running tests.test_model.ModelRetryTest.test_repeated_timeouts_become_infrastructure_error
passed tests.test_model.ModelRetryTest.test_repeated_timeouts_become_infrastructure_error (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000383, "status": "passed", "test": "tests.test_model.ModelRetryTest.test_repeated_timeouts_become_infrastructure_error", "type": "test_finish"}
running tests.test_model.ModelStreamTest.test_a_whole_body_is_still_one_answer_piece
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelStreamTest.test_a_whole_body_is_still_one_answer_piece", "type": "test_start"}
passed tests.test_model.ModelStreamTest.test_a_whole_body_is_still_one_answer_piece (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000299, "status": "passed", "test": "tests.test_model.ModelStreamTest.test_a_whole_body_is_still_one_answer_piece", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelStreamTest.test_one_stream_request_yields_the_source_s_own_pieces", "type": "test_start"}
running tests.test_model.ModelStreamTest.test_one_stream_request_yields_the_source_s_own_pieces
passed tests.test_model.ModelStreamTest.test_one_stream_request_yields_the_source_s_own_pieces (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000204, "status": "passed", "test": "tests.test_model.ModelStreamTest.test_one_stream_request_yields_the_source_s_own_pieces", "type": "test_finish"}
running tests.test_model.ModelStreamTest.test_the_bridge_hands_an_answer_over_in_parts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelStreamTest.test_the_bridge_hands_an_answer_over_in_parts", "type": "test_start"}
passed tests.test_model.ModelStreamTest.test_the_bridge_hands_an_answer_over_in_parts (0.227s)
FORGEL_TEST_EVENT {"duration": 0.22687, "status": "passed", "test": "tests.test_model.ModelStreamTest.test_the_bridge_hands_an_answer_over_in_parts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.ModelStreamTest.test_the_stream_cost_is_recorded_like_a_completed_call", "type": "test_start"}
running tests.test_model.ModelStreamTest.test_the_stream_cost_is_recorded_like_a_completed_call
passed tests.test_model.ModelStreamTest.test_the_stream_cost_is_recorded_like_a_completed_call (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001049, "status": "passed", "test": "tests.test_model.ModelStreamTest.test_the_stream_cost_is_recorded_like_a_completed_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_model.NativeToolCallTest.test_complete_with_tools_sends_tools_and_parses_calls", "type": "test_start"}
running tests.test_model.NativeToolCallTest.test_complete_with_tools_sends_tools_and_parses_calls
passed tests.test_model.NativeToolCallTest.test_complete_with_tools_sends_tools_and_parses_calls (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0004, "status": "passed", "test": "tests.test_model.NativeToolCallTest.test_complete_with_tools_sends_tools_and_parses_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_conversation.ConversationStreamTest.test_context_has_summary_and_a_page_manifest", "type": "test_start"}
running tests.test_conversation.ConversationStreamTest.test_context_has_summary_and_a_page_manifest
passed tests.test_conversation.ConversationStreamTest.test_context_has_summary_and_a_page_manifest (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033122, "status": "passed", "test": "tests.test_conversation.ConversationStreamTest.test_context_has_summary_and_a_page_manifest", "type": "test_finish"}
running tests.test_conversation.ConversationStreamTest.test_migration_imports_the_legacy_stream_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_conversation.ConversationStreamTest.test_migration_imports_the_legacy_stream_once", "type": "test_start"}
passed tests.test_conversation.ConversationStreamTest.test_migration_imports_the_legacy_stream_once (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024885, "status": "passed", "test": "tests.test_conversation.ConversationStreamTest.test_migration_imports_the_legacy_stream_once", "type": "test_finish"}
running tests.test_conversation.ConversationStreamTest.test_one_stream_ignores_client_sessions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_conversation.ConversationStreamTest.test_one_stream_ignores_client_sessions", "type": "test_start"}
passed tests.test_conversation.ConversationStreamTest.test_one_stream_ignores_client_sessions (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018254, "status": "passed", "test": "tests.test_conversation.ConversationStreamTest.test_one_stream_ignores_client_sessions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_conversation.ConversationStreamTest.test_window_is_recent_and_pages_reach_earlier", "type": "test_start"}
running tests.test_conversation.ConversationStreamTest.test_window_is_recent_and_pages_reach_earlier
passed tests.test_conversation.ConversationStreamTest.test_window_is_recent_and_pages_reach_earlier (0.208s)
FORGEL_TEST_EVENT {"duration": 0.208124, "status": "passed", "test": "tests.test_conversation.ConversationStreamTest.test_window_is_recent_and_pages_reach_earlier", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_ledger.LedgerTest.test_checkpoint", "type": "test_start"}
running tests.test_ledger.LedgerTest.test_checkpoint
passed tests.test_ledger.LedgerTest.test_checkpoint (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010208, "status": "passed", "test": "tests.test_ledger.LedgerTest.test_checkpoint", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_ledger.LedgerTest.test_completed_event_is_visible", "type": "test_start"}
running tests.test_ledger.LedgerTest.test_completed_event_is_visible
passed tests.test_ledger.LedgerTest.test_completed_event_is_visible (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008307, "status": "passed", "test": "tests.test_ledger.LedgerTest.test_completed_event_is_visible", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_ledger.LedgerTest.test_create_and_get_project", "type": "test_start"}
running tests.test_ledger.LedgerTest.test_create_and_get_project
passed tests.test_ledger.LedgerTest.test_create_and_get_project (0.009s)
running tests.test_ledger.LedgerTest.test_event_idempotency
FORGEL_TEST_EVENT {"duration": 0.009276, "status": "passed", "test": "tests.test_ledger.LedgerTest.test_create_and_get_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_ledger.LedgerTest.test_event_idempotency", "type": "test_start"}
passed tests.test_ledger.LedgerTest.test_event_idempotency (0.010s)
running tests.test_ledger.LedgerTest.test_failed_event_is_not_completed
FORGEL_TEST_EVENT {"duration": 0.010061, "status": "passed", "test": "tests.test_ledger.LedgerTest.test_event_idempotency", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_ledger.LedgerTest.test_failed_event_is_not_completed", "type": "test_start"}
passed tests.test_ledger.LedgerTest.test_failed_event_is_not_completed (0.009s)
running tests.test_ledger.LedgerTest.test_generation_scopes_completed_stages
FORGEL_TEST_EVENT {"duration": 0.008867, "status": "passed", "test": "tests.test_ledger.LedgerTest.test_failed_event_is_not_completed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_ledger.LedgerTest.test_generation_scopes_completed_stages", "type": "test_start"}
passed tests.test_ledger.LedgerTest.test_generation_scopes_completed_stages (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013495, "status": "passed", "test": "tests.test_ledger.LedgerTest.test_generation_scopes_completed_stages", "type": "test_finish"}
running tests.test_ledger.LedgerTest.test_generation_starts_at_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_ledger.LedgerTest.test_generation_starts_at_one", "type": "test_start"}
passed tests.test_ledger.LedgerTest.test_generation_starts_at_one (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00888, "status": "passed", "test": "tests.test_ledger.LedgerTest.test_generation_starts_at_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_ledger.LedgerTest.test_project_id_has_slug_prefix", "type": "test_start"}
running tests.test_ledger.LedgerTest.test_project_id_has_slug_prefix
passed tests.test_ledger.LedgerTest.test_project_id_has_slug_prefix (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011241, "status": "passed", "test": "tests.test_ledger.LedgerTest.test_project_id_has_slug_prefix", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon (1.627s)
FORGEL_TEST_EVENT {"duration": 1.626908, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine (2.003s)
FORGEL_TEST_EVENT {"duration": 2.002542, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged (1.529s)
FORGEL_TEST_EVENT {"duration": 1.528856, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input (4.132s)
FORGEL_TEST_EVENT {"duration": 4.131752, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it (2.334s)
FORGEL_TEST_EVENT {"duration": 2.333712, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it (3.495s)
FORGEL_TEST_EVENT {"duration": 3.495324, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (26.940s)
FORGEL_TEST_EVENT {"duration": 26.940433, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen
passed tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen (2.025s)
FORGEL_TEST_EVENT {"duration": 2.024801, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001032, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing
passed tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing (0.558s)
FORGEL_TEST_EVENT {"duration": 0.557738, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged (0.506s)
FORGEL_TEST_EVENT {"duration": 0.506313, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon (0.265s)
FORGEL_TEST_EVENT {"duration": 0.265129, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure
passed tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure (2.605s)
FORGEL_TEST_EVENT {"duration": 2.605024, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order (0.050s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message
FORGEL_TEST_EVENT {"duration": 0.04963, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011109, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018524, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state (1.573s)
FORGEL_TEST_EVENT {"duration": 1.573053, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once (0.113s)
FORGEL_TEST_EVENT {"duration": 0.113232, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop
passed tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop (2.183s)
FORGEL_TEST_EVENT {"duration": 2.182948, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order (0.222s)
FORGEL_TEST_EVENT {"duration": 0.221889, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085592, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022107, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs
passed tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012846, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one
passed tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one (0.406s)
FORGEL_TEST_EVENT {"duration": 0.406424, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_finish"}
running tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_start"}
passed tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000999, "status": "passed", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_finish"}
running tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_start"}
passed tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers (0.028s)
FORGEL_TEST_EVENT {"duration": 0.02831, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_finish"}
running tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_start"}
passed tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang (0.015s)
FORGEL_TEST_EVENT {"duration": 0.01513, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_finish"}
running tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_start"}
passed tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion (0.489s)
running tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every
FORGEL_TEST_EVENT {"duration": 0.48896, "status": "passed", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_start"}
passed tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every (0.883s)
FORGEL_TEST_EVENT {"duration": 0.882628, "status": "passed", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_finish"}
running tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_start"}
passed tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events (0.329s)
FORGEL_TEST_EVENT {"duration": 0.329437, "status": "passed", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_start"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events (0.304s)
FORGEL_TEST_EVENT {"duration": 0.304217, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_finish"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_start"}
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client (0.477s)
FORGEL_TEST_EVENT {"duration": 0.476981, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_start"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running (0.503s)
FORGEL_TEST_EVENT {"duration": 0.502598, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_finish"}
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_start"}
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly (0.391s)
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream
FORGEL_TEST_EVENT {"duration": 0.39109, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_start"}
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream (0.507s)
FORGEL_TEST_EVENT {"duration": 0.506726, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_finish"}

----------------------------------------------------------------------
Ran 149 tests in 84.829s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 149, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
