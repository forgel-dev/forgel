# Task QA: Report the release audit and finalizer steps in the live activity stream again

- Task: `20261221100204_report-the-release-audit-and-finalizer-s`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-21T10:45:53+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_activity_stream
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own", "type": "test_start"}
passed tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own (0.817s)
FORGEL_TEST_EVENT {"duration": 0.817064, "status": "passed", "test": "tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own", "type": "test_finish"}
running tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed", "type": "test_start"}
passed tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed (0.316s)
FORGEL_TEST_EVENT {"duration": 0.316278, "status": "passed", "test": "tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed", "type": "test_finish"}
running tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state", "type": "test_start"}
passed tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state (0.112s)
FORGEL_TEST_EVENT {"duration": 0.112215, "status": "passed", "test": "tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state", "type": "test_finish"}
running tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts", "type": "test_start"}
passed tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts (0.739s)
FORGEL_TEST_EVENT {"duration": 0.738877, "status": "passed", "test": "tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported (0.308s)
FORGEL_TEST_EVENT {"duration": 0.30822, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress (0.537s)
FORGEL_TEST_EVENT {"duration": 0.537271, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live (0.327s)
FORGEL_TEST_EVENT {"duration": 0.326865, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking (0.220s)
FORGEL_TEST_EVENT {"duration": 0.220348, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking", "type": "test_finish"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_audit_and_finalizer_events_reach_both_followers_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_audit_and_finalizer_events_reach_both_followers_in_order", "type": "test_start"}
passed tests.test_activity_stream.ReleaseStageStreamTest.test_audit_and_finalizer_events_reach_both_followers_in_order (0.435s)
FORGEL_TEST_EVENT {"duration": 0.434969, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_audit_and_finalizer_events_reach_both_followers_in_order", "type": "test_finish"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_audit_error_conclusion_is_reported_as_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_audit_error_conclusion_is_reported_as_failure", "type": "test_start"}
passed tests.test_activity_stream.ReleaseStageStreamTest.test_audit_error_conclusion_is_reported_as_failure (0.341s)
FORGEL_TEST_EVENT {"duration": 0.340821, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_audit_error_conclusion_is_reported_as_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_audit_steps_reach_the_stream_while_the_audit_runs", "type": "test_start"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_audit_steps_reach_the_stream_while_the_audit_runs
passed tests.test_activity_stream.ReleaseStageStreamTest.test_audit_steps_reach_the_stream_while_the_audit_runs (0.545s)
FORGEL_TEST_EVENT {"duration": 0.545494, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_audit_steps_reach_the_stream_while_the_audit_runs", "type": "test_finish"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_failed_audit_conclusion_is_reported_as_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_failed_audit_conclusion_is_reported_as_failure", "type": "test_start"}
passed tests.test_activity_stream.ReleaseStageStreamTest.test_failed_audit_conclusion_is_reported_as_failure (0.343s)
FORGEL_TEST_EVENT {"duration": 0.343232, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_failed_audit_conclusion_is_reported_as_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_error_is_reported_as_failure", "type": "test_start"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_error_is_reported_as_failure
passed tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_error_is_reported_as_failure (0.383s)
FORGEL_TEST_EVENT {"duration": 0.382929, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_error_is_reported_as_failure", "type": "test_finish"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_steps_reach_the_stream_while_it_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_steps_reach_the_stream_while_it_runs", "type": "test_start"}
passed tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_steps_reach_the_stream_while_it_runs (0.582s)
FORGEL_TEST_EVENT {"duration": 0.582263, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_steps_reach_the_stream_while_it_runs", "type": "test_finish"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_without_a_change_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_without_a_change_is_reported", "type": "test_start"}
passed tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_without_a_change_is_reported (0.350s)
FORGEL_TEST_EVENT {"duration": 0.349941, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_without_a_change_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_split_and_reverification_steps_are_reported", "type": "test_start"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_split_and_reverification_steps_are_reported
passed tests.test_activity_stream.ReleaseStageStreamTest.test_split_and_reverification_steps_are_reported (0.348s)
FORGEL_TEST_EVENT {"duration": 0.348309, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_split_and_reverification_steps_are_reported", "type": "test_finish"}
running tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens", "type": "test_start"}
passed tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens (0.307s)
FORGEL_TEST_EVENT {"duration": 0.306533, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens", "type": "test_finish"}
running tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported", "type": "test_start"}
passed tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported (0.482s)
FORGEL_TEST_EVENT {"duration": 0.482483, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs", "type": "test_start"}
running tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs
passed tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs (0.352s)
FORGEL_TEST_EVENT {"duration": 0.351553, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result", "type": "test_start"}
running tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result
passed tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result (0.315s)
FORGEL_TEST_EVENT {"duration": 0.314601, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result", "type": "test_finish"}
running tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates", "type": "test_start"}
passed tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates (0.306s)
FORGEL_TEST_EVENT {"duration": 0.306001, "status": "passed", "test": "tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates", "type": "test_finish"}
running tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered", "type": "test_start"}
passed tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered (0.319s)
FORGEL_TEST_EVENT {"duration": 0.319307, "status": "passed", "test": "tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status", "type": "test_start"}
running tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status
passed tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status (0.345s)
FORGEL_TEST_EVENT {"duration": 0.344606, "status": "passed", "test": "tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status", "type": "test_finish"}

----------------------------------------------------------------------
Ran 23 tests in 9.134s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 23, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
