# Task QA: Stream the daemon's live work-event feed with reconnection and a fresh snapshot

- Task: `20261226141929_stream-the-daemon-s-live-work-event-feed`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-26T15:14:25+00:00

## Checks

- task test command: pass (exit 0) [task sdk @ /Users/okalistratov/Documents/sites/sdk]

## Output

```
$ python3 -m unittest tests.test_work_events -v
# cwd: /Users/okalistratov/Documents/sites/sdk
running tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried (0.160s)
FORGEL_TEST_EVENT {"duration": 0.160088, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon", "type": "test_start"}
running tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon
passed tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon (0.054s)
running tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once
FORGEL_TEST_EVENT {"duration": 0.05407, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once (0.260s)
running tests.test_work_events.WorkEventRefusalTests.test_refused_subscriptions_keep_the_daemon_reason_and_are_not_retried
FORGEL_TEST_EVENT {"duration": 0.26013, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_refused_subscriptions_keep_the_daemon_reason_and_are_not_retried", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_refused_subscriptions_keep_the_daemon_reason_and_are_not_retried (0.155s)
FORGEL_TEST_EVENT {"duration": 0.15517, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_refused_subscriptions_keep_the_daemon_reason_and_are_not_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure", "type": "test_start"}
running tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure
passed tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054179, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream", "type": "test_start"}
running tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream
passed tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream (0.054s)
running tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure
FORGEL_TEST_EVENT {"duration": 0.054299, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure (0.104s)
running tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores
FORGEL_TEST_EVENT {"duration": 0.103657, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores (0.261s)
FORGEL_TEST_EVENT {"duration": 0.261093, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_snapshot", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_snapshot
passed tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_snapshot (0.261s)
running tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state
FORGEL_TEST_EVENT {"duration": 0.26138, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_snapshot", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state (0.257s)
running tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.257192, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait (0.464s)
running tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state
FORGEL_TEST_EVENT {"duration": 0.46377, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state (0.262s)
running tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection
FORGEL_TEST_EVENT {"duration": 0.261678, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056558, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection", "type": "test_finish"}
running tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt (0.156s)
running tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt
FORGEL_TEST_EVENT {"duration": 0.156397, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt (0.157s)
FORGEL_TEST_EVENT {"duration": 0.157344, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt", "type": "test_finish"}
running tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent", "type": "test_start"}
passed tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent (0.055s)
running tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge
FORGEL_TEST_EVENT {"duration": 0.055436, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge", "type": "test_start"}
passed tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge (0.056s)
running tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query
FORGEL_TEST_EVENT {"duration": 0.055821, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query", "type": "test_start"}
passed tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054478, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_active_tasks_and_releases_structurally", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_active_tasks_and_releases_structurally
passed tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_active_tasks_and_releases_structurally (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054798, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_active_tasks_and_releases_structurally", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally
passed tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally (0.054s)
running tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution
FORGEL_TEST_EVENT {"duration": 0.054057, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution", "type": "test_start"}
passed tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055831, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution", "type": "test_finish"}

----------------------------------------------------------------------
Ran 21 tests in 3.049s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 21, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
