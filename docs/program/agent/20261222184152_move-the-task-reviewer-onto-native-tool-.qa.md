# Task QA: Move the task reviewer onto native tool calling

- Task: `20261222184152_move-the-task-reviewer-onto-native-tool-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-22T20:45:49+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_task_review tests.test_task_review_native
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_start"}
passed tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e (0.000s)
running tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned
passed tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned (0.347s)
FORGEL_TEST_EVENT {"duration": 0.34733, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported (0.346s)
FORGEL_TEST_EVENT {"duration": 0.346365, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review (0.304s)
FORGEL_TEST_EVENT {"duration": 0.303541, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task (0.264s)
FORGEL_TEST_EVENT {"duration": 0.264115, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance (0.403s)
FORGEL_TEST_EVENT {"duration": 0.403155, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record (0.378s)
FORGEL_TEST_EVENT {"duration": 0.378078, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished (0.348s)
FORGEL_TEST_EVENT {"duration": 0.347869, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly (0.493s)
FORGEL_TEST_EVENT {"duration": 0.49336, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait (0.370s)
FORGEL_TEST_EVENT {"duration": 0.370485, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy (0.371s)
FORGEL_TEST_EVENT {"duration": 0.370937, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task
passed tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task (0.414s)
FORGEL_TEST_EVENT {"duration": 0.413929, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer (0.357s)
FORGEL_TEST_EVENT {"duration": 0.357101, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task (0.145s)
FORGEL_TEST_EVENT {"duration": 0.144552, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path (0.096s)
FORGEL_TEST_EVENT {"duration": 0.095766, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict (0.190s)
FORGEL_TEST_EVENT {"duration": 0.190346, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings (0.239s)
FORGEL_TEST_EVENT {"duration": 0.239422, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict (0.199s)
FORGEL_TEST_EVENT {"duration": 0.19856, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed
passed tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed (0.556s)
FORGEL_TEST_EVENT {"duration": 0.556377, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204365, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted (0.203s)
FORGEL_TEST_EVENT {"duration": 0.202578, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again (0.205s)
FORGEL_TEST_EVENT {"duration": 0.20483, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review
passed tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review (0.118s)
FORGEL_TEST_EVENT {"duration": 0.118315, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected (0.194s)
FORGEL_TEST_EVENT {"duration": 0.193532, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected (0.194s)
FORGEL_TEST_EVENT {"duration": 0.194376, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected (0.217s)
FORGEL_TEST_EVENT {"duration": 0.217192, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again (0.209s)
FORGEL_TEST_EVENT {"duration": 0.209393, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting
passed tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting (0.118s)
FORGEL_TEST_EVENT {"duration": 0.118038, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks
passed tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks (1.371s)
running tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 1.370759, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review (0.136s)
FORGEL_TEST_EVENT {"duration": 0.136472, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict (1.164s)
FORGEL_TEST_EVENT {"duration": 1.164136, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion (0.219s)
FORGEL_TEST_EVENT {"duration": 0.218589, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun
passed tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun (0.966s)
FORGEL_TEST_EVENT {"duration": 0.965559, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted
passed tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted (0.452s)
FORGEL_TEST_EVENT {"duration": 0.452211, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task (1.162s)
FORGEL_TEST_EVENT {"duration": 1.162019, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits
passed tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits (0.511s)
FORGEL_TEST_EVENT {"duration": 0.511003, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event
passed tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event (0.338s)
FORGEL_TEST_EVENT {"duration": 0.338473, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record (0.319s)
FORGEL_TEST_EVENT {"duration": 0.319233, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance (0.421s)
FORGEL_TEST_EVENT {"duration": 0.421091, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed
passed tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed (0.079s)
FORGEL_TEST_EVENT {"duration": 0.079464, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task (0.369s)
FORGEL_TEST_EVENT {"duration": 0.369487, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task (0.194s)
FORGEL_TEST_EVENT {"duration": 0.193646, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded
passed tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded (0.196s)
FORGEL_TEST_EVENT {"duration": 0.19592, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state
passed tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state (0.162s)
FORGEL_TEST_EVENT {"duration": 0.162148, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files (0.190s)
FORGEL_TEST_EVENT {"duration": 0.189836, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict
passed tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict (0.190s)
FORGEL_TEST_EVENT {"duration": 0.190339, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204346, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role
passed tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role (0.433s)
FORGEL_TEST_EVENT {"duration": 0.433039, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone (0.120s)
FORGEL_TEST_EVENT {"duration": 0.120211, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work (0.344s)
FORGEL_TEST_EVENT {"duration": 0.344139, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts (0.418s)
FORGEL_TEST_EVENT {"duration": 0.418029, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role (0.196s)
FORGEL_TEST_EVENT {"duration": 0.196234, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs (0.171s)
FORGEL_TEST_EVENT {"duration": 0.171468, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass (0.274s)
FORGEL_TEST_EVENT {"duration": 0.273777, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_finish"}
running tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs", "type": "test_start"}
passed tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000135, "status": "passed", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions", "type": "test_start"}
running tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions
passed tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00013, "status": "passed", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused (0.248s)
FORGEL_TEST_EVENT {"duration": 0.248395, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict (0.266s)
FORGEL_TEST_EVENT {"duration": 0.265813, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review", "type": "test_start"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review (0.732s)
FORGEL_TEST_EVENT {"duration": 0.731845, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose (0.214s)
FORGEL_TEST_EVENT {"duration": 0.213816, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action (0.252s)
FORGEL_TEST_EVENT {"duration": 0.252462, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision", "type": "test_start"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision (0.207s)
FORGEL_TEST_EVENT {"duration": 0.206852, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking (0.278s)
FORGEL_TEST_EVENT {"duration": 0.278185, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes (0.328s)
FORGEL_TEST_EVENT {"duration": 0.327759, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes", "type": "test_finish"}

----------------------------------------------------------------------
Ran 64 tests in 20.623s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 64, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
