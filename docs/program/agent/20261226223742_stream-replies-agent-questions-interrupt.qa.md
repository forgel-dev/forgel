# Task QA: Stream replies, agent questions, interruption and live progress through the SDK

- Task: `20261226223742_stream-replies-agent-questions-interrupt`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-27T03:25:03+00:00

## Checks

- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ python3 -m unittest tests.test_work_feed
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated", "type": "test_start"}
passed tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated (0.091s)
running tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running
FORGEL_TEST_EVENT {"duration": 0.090621, "status": "passed", "test": "tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running", "type": "test_start"}
passed tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055175, "status": "passed", "test": "tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted", "type": "test_start"}
running tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted
passed tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063083, "status": "passed", "test": "tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged", "type": "test_start"}
running tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged
passed tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052661, "status": "passed", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text", "type": "test_start"}
running tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text
passed tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text (0.084s)
FORGEL_TEST_EVENT {"duration": 0.08423, "status": "passed", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only", "type": "test_start"}
running tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only
passed tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only (0.560s)
FORGEL_TEST_EVENT {"duration": 0.560216, "status": "passed", "test": "tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only", "type": "test_finish"}
running tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered", "type": "test_start"}
passed tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered (0.570s)
FORGEL_TEST_EVENT {"duration": 0.570254, "status": "passed", "test": "tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues", "type": "test_start"}
running tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues
passed tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071084, "status": "passed", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues", "type": "test_start"}
running tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues
passed tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues (0.122s)
FORGEL_TEST_EVENT {"duration": 0.121966, "status": "passed", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot", "type": "test_start"}
running tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot
passed tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot (0.389s)
FORGEL_TEST_EVENT {"duration": 0.389062, "status": "passed", "test": "tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion", "type": "test_start"}
running tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion
passed tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion (0.000s)
running tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed
FORGEL_TEST_EVENT {"duration": 0.000341, "status": "passed", "test": "tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed", "type": "test_start"}
passed tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000223, "status": "passed", "test": "tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it", "type": "test_start"}
running tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it
passed tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it (0.105s)
FORGEL_TEST_EVENT {"duration": 0.105341, "status": "passed", "test": "tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues", "type": "test_start"}
running tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues
passed tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071303, "status": "passed", "test": "tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues", "type": "test_start"}
running tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues
passed tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues (0.072s)
FORGEL_TEST_EVENT {"duration": 0.071716, "status": "passed", "test": "tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage", "type": "test_start"}
running tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage
passed tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage (0.864s)
FORGEL_TEST_EVENT {"duration": 0.864016, "status": "passed", "test": "tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task", "type": "test_start"}
running tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task
passed tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055073, "status": "passed", "test": "tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task", "type": "test_finish"}

----------------------------------------------------------------------
Ran 17 tests in 3.228s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 17, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
