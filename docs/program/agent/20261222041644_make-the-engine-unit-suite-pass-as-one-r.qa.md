# Task QA: Make the engine unit suite pass as one run

- Task: `20261222041644_make-the-engine-unit-suite-pass-as-one-r`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-22T14:04:22+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_tasks tests.test_watchdog tests.test_project_test_environment tests.test_planner tests.test_daemon_api_e2e
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_start"}
passed tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002238, "status": "passed", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task
passed tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015103, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time
passed tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time (0.012s)
running tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded
FORGEL_TEST_EVENT {"duration": 0.01164, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013374, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review
passed tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review (0.014s)
running tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks
FORGEL_TEST_EVENT {"duration": 0.013522, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014386, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task
passed tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task (0.015s)
running tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.015058, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported (0.013s)
running tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage
FORGEL_TEST_EVENT {"duration": 0.013021, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage (0.021s)
running tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported
FORGEL_TEST_EVENT {"duration": 0.020947, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016748, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting
passed tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting (0.013s)
running tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task
FORGEL_TEST_EVENT {"duration": 0.01294, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013923, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance (0.013s)
running tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation
FORGEL_TEST_EVENT {"duration": 0.012886, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012676, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result
passed tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013093, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed
passed tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010928, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012012, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source", "type": "test_start"}
running tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source
passed tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013112, "status": "passed", "test": "tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done (0.011s)
running tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count
FORGEL_TEST_EVENT {"duration": 0.01103, "status": "passed", "test": "tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010485, "status": "passed", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_cancel_a_pending_task
passed tests.test_tasks.TasksTest.test_cancel_a_pending_task (0.013s)
running tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts
FORGEL_TEST_EVENT {"duration": 0.012644, "status": "passed", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts (0.108s)
FORGEL_TEST_EVENT {"duration": 0.107815, "status": "passed", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_create_list_and_update
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_create_list_and_update (0.013s)
running tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task
FORGEL_TEST_EVENT {"duration": 0.0127, "status": "passed", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012451, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task
passed tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task (0.014s)
running tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name
FORGEL_TEST_EVENT {"duration": 0.013602, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.012274, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name (0.012s)
running tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued
passed tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued (0.016s)
running tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff
FORGEL_TEST_EVENT {"duration": 0.015831, "status": "passed", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011482, "status": "passed", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014142, "status": "passed", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_start"}
running tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order
passed tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011645, "status": "passed", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_start"}
running tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked
passed tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked (0.012s)
running tests.test_tasks.TasksTest.test_project_state_tracks_tasks
FORGEL_TEST_EVENT {"duration": 0.011734, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_project_state_tracks_tasks (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014752, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description
passed tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011492, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task
passed tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011196, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference
passed tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference (0.011s)
running tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time
FORGEL_TEST_EVENT {"duration": 0.011076, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011084, "status": "passed", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_start"}
running tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped
passed tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015186, "status": "passed", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_start"}
running tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause
passed tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause (0.014s)
running tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance
FORGEL_TEST_EVENT {"duration": 0.01381, "status": "passed", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010547, "status": "passed", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_start"}
running tests.test_tasks.TasksTest.test_tasks_run_in_creation_order
passed tests.test_tasks.TasksTest.test_tasks_run_in_creation_order (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013447, "status": "passed", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013563, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011893, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012345, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_start"}
running tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable
passed tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014001, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000467, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001046, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000338, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000284, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.181s)
FORGEL_TEST_EVENT {"duration": 0.181082, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.187s)
FORGEL_TEST_EVENT {"duration": 0.187273, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.001s)
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
FORGEL_TEST_EVENT {"duration": 0.000732, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
FORGEL_TEST_EVENT {"duration": 0.000309, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.001s)
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
FORGEL_TEST_EVENT {"duration": 0.000584, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000317, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.267s)
FORGEL_TEST_EVENT {"duration": 0.267073, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.511s)
FORGEL_TEST_EVENT {"duration": 0.511246, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.754s)
FORGEL_TEST_EVENT {"duration": 0.754174, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.114s)
FORGEL_TEST_EVENT {"duration": 0.114333, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.419s)
FORGEL_TEST_EVENT {"duration": 0.419306, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.774s)
FORGEL_TEST_EVENT {"duration": 0.774093, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.635s)
FORGEL_TEST_EVENT {"duration": 0.634811, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked (0.219s)
FORGEL_TEST_EVENT {"duration": 0.219138, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (0.785s)
FORGEL_TEST_EVENT {"duration": 0.78511, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.727s)
FORGEL_TEST_EVENT {"duration": 0.72672, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.699s)
FORGEL_TEST_EVENT {"duration": 0.699457, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.682s)
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
FORGEL_TEST_EVENT {"duration": 0.682239, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.481s)
FORGEL_TEST_EVENT {"duration": 0.480761, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.113s)
FORGEL_TEST_EVENT {"duration": 1.113215, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.220s)
FORGEL_TEST_EVENT {"duration": 1.22046, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.254s)
FORGEL_TEST_EVENT {"duration": 0.253903, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.414s)
FORGEL_TEST_EVENT {"duration": 0.41373, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.736s)
FORGEL_TEST_EVENT {"duration": 0.73625, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.110s)
FORGEL_TEST_EVENT {"duration": 0.110404, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.418s)
FORGEL_TEST_EVENT {"duration": 0.418423, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.417s)
FORGEL_TEST_EVENT {"duration": 0.416519, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.415s)
FORGEL_TEST_EVENT {"duration": 0.41517, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.663s)
FORGEL_TEST_EVENT {"duration": 0.662611, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.419s)
FORGEL_TEST_EVENT {"duration": 0.419291, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.659s)
FORGEL_TEST_EVENT {"duration": 0.659138, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.459s)
FORGEL_TEST_EVENT {"duration": 0.458924, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.651s)
FORGEL_TEST_EVENT {"duration": 0.650877, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (1.020s)
FORGEL_TEST_EVENT {"duration": 1.019681, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.202s)
FORGEL_TEST_EVENT {"duration": 0.201785, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103629, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run (0.000s)
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child
FORGEL_TEST_EVENT {"duration": 0.000257, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062297, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_start"}
running tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter
passed tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_start"}
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025236, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_start"}
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005947, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_finish"}
running tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_start"}
passed tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001852, "status": "passed", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper (0.342s)
FORGEL_TEST_EVENT {"duration": 0.342206, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper (1.129s)
FORGEL_TEST_EVENT {"duration": 1.129355, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation (0.000s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.000318, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end (1.941s)
FORGEL_TEST_EVENT {"duration": 1.940573, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated (0.120s)
FORGEL_TEST_EVENT {"duration": 0.1199, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none (1.644s)
FORGEL_TEST_EVENT {"duration": 1.643947, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events (0.938s)
FORGEL_TEST_EVENT {"duration": 0.93769, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario (0.002s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay
FORGEL_TEST_EVENT {"duration": 0.00227, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay (0.000s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own
FORGEL_TEST_EVENT {"duration": 0.000271, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own (0.131s)
FORGEL_TEST_EVENT {"duration": 0.130609, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail (0.177s)
FORGEL_TEST_EVENT {"duration": 0.177205, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress (0.966s)
FORGEL_TEST_EVENT {"duration": 0.965964, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner (0.171s)
FORGEL_TEST_EVENT {"duration": 0.170531, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary (0.964s)
FORGEL_TEST_EVENT {"duration": 0.964409, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result (0.183s)
FORGEL_TEST_EVENT {"duration": 0.18296, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_finish"}
running tests.test_planner.PlanCoverageTest.test_the_plan_and_coverage_share_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlanCoverageTest.test_the_plan_and_coverage_share_the_release", "type": "test_start"}
passed tests.test_planner.PlanCoverageTest.test_the_plan_and_coverage_share_the_release (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063026, "status": "passed", "test": "tests.test_planner.PlanCoverageTest.test_the_plan_and_coverage_share_the_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_dependency_respec_carries_the_controller_reason", "type": "test_start"}
running tests.test_planner.PlannerTest.test_a_dependency_respec_carries_the_controller_reason
passed tests.test_planner.PlannerTest.test_a_dependency_respec_carries_the_controller_reason (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061478, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_dependency_respec_carries_the_controller_reason", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_mobile_project_requires_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_mobile_project_requires_e2e", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_mobile_project_requires_e2e (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058408, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_mobile_project_requires_e2e", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_one_release_sizing_plans_the_whole_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_one_release_sizing_plans_the_whole_request", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_one_release_sizing_plans_the_whole_request (0.051s)
FORGEL_TEST_EVENT {"duration": 0.05115, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_one_release_sizing_plans_the_whole_request", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_plan_that_adds_an_interacting_repository_requires_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_plan_that_adds_an_interacting_repository_requires_e2e", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_plan_that_adds_an_interacting_repository_requires_e2e (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051474, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_plan_that_adds_an_interacting_repository_requires_e2e", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_recorded_sizing_is_not_decided_again", "type": "test_start"}
running tests.test_planner.PlannerTest.test_a_recorded_sizing_is_not_decided_again
passed tests.test_planner.PlannerTest.test_a_recorded_sizing_is_not_decided_again (0.054s)
FORGEL_TEST_EVENT {"duration": 0.05427, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_recorded_sizing_is_not_decided_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap", "type": "test_start"}
running tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap
passed tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap (0.102s)
FORGEL_TEST_EVENT {"duration": 0.102251, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_spec_failure_is_recorded_as_a_blocked_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_spec_failure_is_recorded_as_a_blocked_task", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_spec_failure_is_recorded_as_a_blocked_task (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045209, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_spec_failure_is_recorded_as_a_blocked_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_split_dry_run_specs_cover_the_first_release_only", "type": "test_start"}
running tests.test_planner.PlannerTest.test_a_split_dry_run_specs_cover_the_first_release_only
passed tests.test_planner.PlannerTest.test_a_split_dry_run_specs_cover_the_first_release_only (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040438, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_split_dry_run_specs_cover_the_first_release_only", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_split_plan_revision_stays_on_the_first_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_split_plan_revision_stays_on_the_first_release", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.055501, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_split_plan_revision_stays_on_the_first_release", "type": "test_finish"}
passed tests.test_planner.PlannerTest.test_a_split_plan_revision_stays_on_the_first_release (0.056s)
running tests.test_planner.PlannerTest.test_a_split_plan_states_the_release_it_covers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_split_plan_states_the_release_it_covers", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_split_plan_states_the_release_it_covers (0.050s)
FORGEL_TEST_EVENT {"duration": 0.050233, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_split_plan_states_the_release_it_covers", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_split_request_plans_only_its_first_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_split_request_plans_only_its_first_release", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_split_request_plans_only_its_first_release (0.046s)
FORGEL_TEST_EVENT {"duration": 0.045827, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_split_request_plans_only_its_first_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_split_respec_stays_on_the_first_release", "type": "test_start"}
running tests.test_planner.PlannerTest.test_a_split_respec_stays_on_the_first_release
passed tests.test_planner.PlannerTest.test_a_split_respec_stays_on_the_first_release (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055067, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_split_respec_stays_on_the_first_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_stopped_task_does_not_hold_the_rest_of_its_milestone", "type": "test_start"}
running tests.test_planner.PlannerTest.test_a_stopped_task_does_not_hold_the_rest_of_its_milestone
passed tests.test_planner.PlannerTest.test_a_stopped_task_does_not_hold_the_rest_of_its_milestone (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022927, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_stopped_task_does_not_hold_the_rest_of_its_milestone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_an_existing_interacting_project_requires_e2e", "type": "test_start"}
running tests.test_planner.PlannerTest.test_an_existing_interacting_project_requires_e2e
passed tests.test_planner.PlannerTest.test_an_existing_interacting_project_requires_e2e (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055006, "status": "passed", "test": "tests.test_planner.PlannerTest.test_an_existing_interacting_project_requires_e2e", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_an_invalid_plan_is_corrected_by_the_model", "type": "test_start"}
running tests.test_planner.PlannerTest.test_an_invalid_plan_is_corrected_by_the_model
passed tests.test_planner.PlannerTest.test_an_invalid_plan_is_corrected_by_the_model (0.043s)
FORGEL_TEST_EVENT {"duration": 0.043353, "status": "passed", "test": "tests.test_planner.PlannerTest.test_an_invalid_plan_is_corrected_by_the_model", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_an_unavailable_dependency_stops_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_an_unavailable_dependency_stops_the_plan", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_an_unavailable_dependency_stops_the_plan (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057632, "status": "passed", "test": "tests.test_planner.PlannerTest.test_an_unavailable_dependency_stops_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_an_unsplit_request_is_planned_as_a_whole", "type": "test_start"}
running tests.test_planner.PlannerTest.test_an_unsplit_request_is_planned_as_a_whole
passed tests.test_planner.PlannerTest.test_an_unsplit_request_is_planned_as_a_whole (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051521, "status": "passed", "test": "tests.test_planner.PlannerTest.test_an_unsplit_request_is_planned_as_a_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_dry_run_creates_nothing", "type": "test_start"}
running tests.test_planner.PlannerTest.test_dry_run_creates_nothing
passed tests.test_planner.PlannerTest.test_dry_run_creates_nothing (0.043s)
FORGEL_TEST_EVENT {"duration": 0.042903, "status": "passed", "test": "tests.test_planner.PlannerTest.test_dry_run_creates_nothing", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_locally_answered_planning_runs_while_the_pause_holds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_locally_answered_planning_runs_while_the_pause_holds", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_locally_answered_planning_runs_while_the_pause_holds (0.051s)
FORGEL_TEST_EVENT {"duration": 0.050926, "status": "passed", "test": "tests.test_planner.PlannerTest.test_locally_answered_planning_runs_while_the_pause_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_peak_hours_defer_planning", "type": "test_start"}
running tests.test_planner.PlannerTest.test_peak_hours_defer_planning
passed tests.test_planner.PlannerTest.test_peak_hours_defer_planning (0.013s)
running tests.test_planner.PlannerTest.test_plan_can_add_a_repository_before_tasks
FORGEL_TEST_EVENT {"duration": 0.012726, "status": "passed", "test": "tests.test_planner.PlannerTest.test_peak_hours_defer_planning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_plan_can_add_a_repository_before_tasks", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_plan_can_add_a_repository_before_tasks (0.044s)
FORGEL_TEST_EVENT {"duration": 0.043748, "status": "passed", "test": "tests.test_planner.PlannerTest.test_plan_can_add_a_repository_before_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_plan_creates_ordered_tasks", "type": "test_start"}
running tests.test_planner.PlannerTest.test_plan_creates_ordered_tasks
passed tests.test_planner.PlannerTest.test_plan_creates_ordered_tasks (0.049s)
FORGEL_TEST_EVENT {"duration": 0.049321, "status": "passed", "test": "tests.test_planner.PlannerTest.test_plan_creates_ordered_tasks", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_plan_research_cannot_escape_the_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_plan_research_cannot_escape_the_repository", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_plan_research_cannot_escape_the_repository (0.630s)
FORGEL_TEST_EVENT {"duration": 0.629953, "status": "passed", "test": "tests.test_planner.PlannerTest.test_plan_research_cannot_escape_the_repository", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_plan_status_follows_its_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_plan_status_follows_its_tasks", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_plan_status_follows_its_tasks (0.056s)
FORGEL_TEST_EVENT {"duration": 0.05551, "status": "passed", "test": "tests.test_planner.PlannerTest.test_plan_status_follows_its_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_plan_works_for_an_adopted_linked_project", "type": "test_start"}
running tests.test_planner.PlannerTest.test_plan_works_for_an_adopted_linked_project
passed tests.test_planner.PlannerTest.test_plan_works_for_an_adopted_linked_project (0.596s)
FORGEL_TEST_EVENT {"duration": 0.595995, "status": "passed", "test": "tests.test_planner.PlannerTest.test_plan_works_for_an_adopted_linked_project", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_plan_writes_formal_specs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_plan_writes_formal_specs", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_plan_writes_formal_specs (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052962, "status": "passed", "test": "tests.test_planner.PlannerTest.test_plan_writes_formal_specs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_planner_handles_a_batch_of_actions", "type": "test_start"}
running tests.test_planner.PlannerTest.test_planner_handles_a_batch_of_actions
passed tests.test_planner.PlannerTest.test_planner_handles_a_batch_of_actions (0.045s)
FORGEL_TEST_EVENT {"duration": 0.044536, "status": "passed", "test": "tests.test_planner.PlannerTest.test_planner_handles_a_batch_of_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_planner_records_external_dependencies", "type": "test_start"}
running tests.test_planner.PlannerTest.test_planner_records_external_dependencies
passed tests.test_planner.PlannerTest.test_planner_records_external_dependencies (0.052s)
FORGEL_TEST_EVENT {"duration": 0.05194, "status": "passed", "test": "tests.test_planner.PlannerTest.test_planner_records_external_dependencies", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_planner_retries_after_tool_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_planner_retries_after_tool_markup", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_planner_retries_after_tool_markup (0.044s)
FORGEL_TEST_EVENT {"duration": 0.043675, "status": "passed", "test": "tests.test_planner.PlannerTest.test_planner_retries_after_tool_markup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan", "type": "test_start"}
running tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan
passed tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan (0.417s)
FORGEL_TEST_EVENT {"duration": 0.417107, "status": "passed", "test": "tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_planning_the_same_recorded_release_twice_keeps_one_scope", "type": "test_start"}
running tests.test_planner.PlannerTest.test_planning_the_same_recorded_release_twice_keeps_one_scope
passed tests.test_planner.PlannerTest.test_planning_the_same_recorded_release_twice_keeps_one_scope (0.201s)
FORGEL_TEST_EVENT {"duration": 0.200597, "status": "passed", "test": "tests.test_planner.PlannerTest.test_planning_the_same_recorded_release_twice_keeps_one_scope", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_release_review_blocks_after_one_correction
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_release_review_blocks_after_one_correction", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_release_review_blocks_after_one_correction (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063142, "status": "passed", "test": "tests.test_planner.PlannerTest.test_release_review_blocks_after_one_correction", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_release_review_can_page_a_specification", "type": "test_start"}
running tests.test_planner.PlannerTest.test_release_review_can_page_a_specification
passed tests.test_planner.PlannerTest.test_release_review_can_page_a_specification (0.019s)
running tests.test_planner.PlannerTest.test_release_review_can_revise_the_plan
FORGEL_TEST_EVENT {"duration": 0.019092, "status": "passed", "test": "tests.test_planner.PlannerTest.test_release_review_can_page_a_specification", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_release_review_can_revise_the_plan", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_release_review_can_revise_the_plan (0.272s)
FORGEL_TEST_EVENT {"duration": 0.27207, "status": "passed", "test": "tests.test_planner.PlannerTest.test_release_review_can_revise_the_plan", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_release_review_keeps_every_context_page_it_reads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_release_review_keeps_every_context_page_it_reads", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_release_review_keeps_every_context_page_it_reads (0.028s)
running tests.test_planner.PlannerTest.test_release_review_respecs_only_the_defective_task
FORGEL_TEST_EVENT {"duration": 0.027634, "status": "passed", "test": "tests.test_planner.PlannerTest.test_release_review_keeps_every_context_page_it_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_release_review_respecs_only_the_defective_task", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_release_review_respecs_only_the_defective_task (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062656, "status": "passed", "test": "tests.test_planner.PlannerTest.test_release_review_respecs_only_the_defective_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_release_review_sees_every_spec_field", "type": "test_start"}
running tests.test_planner.PlannerTest.test_release_review_sees_every_spec_field
passed tests.test_planner.PlannerTest.test_release_review_sees_every_spec_field (0.018s)
running tests.test_planner.PlannerTest.test_sizing_happens_before_the_planner_and_is_recorded
FORGEL_TEST_EVENT {"duration": 0.018122, "status": "passed", "test": "tests.test_planner.PlannerTest.test_release_review_sees_every_spec_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_sizing_happens_before_the_planner_and_is_recorded", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_sizing_happens_before_the_planner_and_is_recorded (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054434, "status": "passed", "test": "tests.test_planner.PlannerTest.test_sizing_happens_before_the_planner_and_is_recorded", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_spec_writer_handles_a_batch_of_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_spec_writer_handles_a_batch_of_actions", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_spec_writer_handles_a_batch_of_actions (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019379, "status": "passed", "test": "tests.test_planner.PlannerTest.test_spec_writer_handles_a_batch_of_actions", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_spec_writer_recovers_from_tool_call_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_spec_writer_recovers_from_tool_call_markup", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_spec_writer_recovers_from_tool_call_markup (0.045s)
FORGEL_TEST_EVENT {"duration": 0.04541, "status": "passed", "test": "tests.test_planner.PlannerTest.test_spec_writer_recovers_from_tool_call_markup", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_the_coverage_matrix_is_written_for_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_coverage_matrix_is_written_for_the_release", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_the_coverage_matrix_is_written_for_the_release (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012245, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_coverage_matrix_is_written_for_the_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_first_change_is_planned_without_a_unit_test_step", "type": "test_start"}
running tests.test_planner.PlannerTest.test_the_first_change_is_planned_without_a_unit_test_step
passed tests.test_planner.PlannerTest.test_the_first_change_is_planned_without_a_unit_test_step (0.081s)
FORGEL_TEST_EVENT {"duration": 0.081488, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_first_change_is_planned_without_a_unit_test_step", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_the_owner_hears_the_sizing_before_any_plan_exists
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_owner_hears_the_sizing_before_any_plan_exists", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_the_owner_hears_the_sizing_before_any_plan_exists (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052777, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_owner_hears_the_sizing_before_any_plan_exists", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_plan_carries_product_intent_and_experience", "type": "test_start"}
running tests.test_planner.PlannerTest.test_the_plan_carries_product_intent_and_experience
passed tests.test_planner.PlannerTest.test_the_plan_carries_product_intent_and_experience (0.051s)
FORGEL_TEST_EVENT {"duration": 0.050624, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_plan_carries_product_intent_and_experience", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_planner_prompt_requires_real_e2e", "type": "test_start"}
running tests.test_planner.PlannerTest.test_the_planner_prompt_requires_real_e2e
passed tests.test_planner.PlannerTest.test_the_planner_prompt_requires_real_e2e (0.011s)
running tests.test_planner.PlannerTest.test_the_project_flag_skips_e2e_planning
FORGEL_TEST_EVENT {"duration": 0.011182, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_planner_prompt_requires_real_e2e", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_project_flag_skips_e2e_planning", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_the_project_flag_skips_e2e_planning (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052208, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_project_flag_skips_e2e_planning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_release_gate_rejects_an_ambiguity_closed_by_assumption", "type": "test_start"}
running tests.test_planner.PlannerTest.test_the_release_gate_rejects_an_ambiguity_closed_by_assumption
passed tests.test_planner.PlannerTest.test_the_release_gate_rejects_an_ambiguity_closed_by_assumption (0.017s)
running tests.test_planner.PlannerTest.test_the_release_gate_sees_every_recorded_question_and_answer
FORGEL_TEST_EVENT {"duration": 0.016515, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_release_gate_rejects_an_ambiguity_closed_by_assumption", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_release_gate_sees_every_recorded_question_and_answer", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_the_release_gate_sees_every_recorded_question_and_answer (0.020s)
running tests.test_planner.PlannerTest.test_too_many_tasks_are_rejected
FORGEL_TEST_EVENT {"duration": 0.020163, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_release_gate_sees_every_recorded_question_and_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_too_many_tasks_are_rejected", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_too_many_tasks_are_rejected (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032469, "status": "passed", "test": "tests.test_planner.PlannerTest.test_too_many_tasks_are_rejected", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_unknown_repository_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_unknown_repository_is_rejected", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_unknown_repository_is_rejected (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031712, "status": "passed", "test": "tests.test_planner.PlannerTest.test_unknown_repository_is_rejected", "type": "test_finish"}
running tests.test_planner.ReviewMarkupTest.test_the_review_recovers_from_tool_call_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.ReviewMarkupTest.test_the_review_recovers_from_tool_call_markup", "type": "test_start"}
passed tests.test_planner.ReviewMarkupTest.test_the_review_recovers_from_tool_call_markup (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017369, "status": "passed", "test": "tests.test_planner.ReviewMarkupTest.test_the_review_recovers_from_tool_call_markup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
FORGEL_TEST_EVENT {"duration": 0.000926, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003639, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001986, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00149, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001144, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.00128, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001165, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001559, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001011, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001014, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.001074, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.001s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
FORGEL_TEST_EVENT {"duration": 0.00117, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.002s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
FORGEL_TEST_EVENT {"duration": 0.001722, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.001s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.001004, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.001s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
FORGEL_TEST_EVENT {"duration": 0.001044, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.001s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.001023, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000982, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.001s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
FORGEL_TEST_EVENT {"duration": 0.001142, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.002s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
FORGEL_TEST_EVENT {"duration": 0.001774, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.001s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.000939, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.001s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
FORGEL_TEST_EVENT {"duration": 0.001029, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001078, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}

----------------------------------------------------------------------
Ran 181 tests in 30.444s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 181, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
