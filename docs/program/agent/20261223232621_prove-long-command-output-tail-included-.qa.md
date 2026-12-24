# Task QA: Prove long command output, tail included, reaches the release auditor and the reviewer

- Task: `20261223232621_prove-long-command-output-tail-included-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-24T11:43:03+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_command_output tests.test_context_window tests.test_task_review tests.test_task_review_native tests.test_e2e_policy tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000282, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000263, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_withheld_tail_is_named_with_its_page", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000156, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_withheld_tail_is_named_with_its_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000109, "status": "passed", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error (0.000s)
running tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output
passed tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_the_closing_part_is_whole_when_it_fits_one_page", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "tests.test_command_output.PagingTest.test_the_closing_part_is_whole_when_it_fits_one_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_start"}
running tests.test_command_output.PagingTest.test_a_withheld_tail_is_named_with_its_page
passed tests.test_command_output.PagingTest.test_a_withheld_tail_is_named_with_its_page (0.000s)
running tests.test_command_output.PagingTest.test_an_empty_output_is_one_page
passed tests.test_command_output.PagingTest.test_an_empty_output_is_one_page (0.000s)
running tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output
passed tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output (0.000s)
running tests.test_command_output.PagingTest.test_the_closing_part_is_whole_when_it_fits_one_page
passed tests.test_command_output.PagingTest.test_the_closing_part_is_whole_when_it_fits_one_page (0.000s)
running tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail
passed tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output
passed tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006127, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_short_command_is_still_kept", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_a_failed_short_command_is_still_kept
passed tests.test_command_output.PreservedArtifactTest.test_a_failed_short_command_is_still_kept (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003655, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_short_command_is_still_kept", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_a_successful_long_command_keeps_its_complete_output
passed tests.test_command_output.PreservedArtifactTest.test_a_successful_long_command_keeps_its_complete_output (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004103, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_long_commands_record_outlives_the_run", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_a_successful_long_commands_record_outlives_the_run
passed tests.test_command_output.PreservedArtifactTest.test_a_successful_long_commands_record_outlives_the_run (0.005s)
running tests.test_command_output.PreservedArtifactTest.test_a_successful_short_command_leaves_no_record
FORGEL_TEST_EVENT {"duration": 0.00527, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_long_commands_record_outlives_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_short_command_leaves_no_record", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_a_successful_short_command_leaves_no_record (0.001s)
running tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest
FORGEL_TEST_EVENT {"duration": 0.000875, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_short_command_leaves_no_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007941, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records (0.001s)
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it
FORGEL_TEST_EVENT {"duration": 0.00088, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003713, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004937, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004653, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated", "type": "test_start"}
running tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated
passed tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00029, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error", "type": "test_start"}
running tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error
passed tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000156, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_named_tail_items_deliver_first_and_tail_with_the_manifest", "type": "test_start"}
running tests.test_context_window.ContextWindowTest.test_named_tail_items_deliver_first_and_tail_with_the_manifest
passed tests.test_context_window.ContextWindowTest.test_named_tail_items_deliver_first_and_tail_with_the_manifest (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000317, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_named_tail_items_deliver_first_and_tail_with_the_manifest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_page_text_is_one_based", "type": "test_start"}
running tests.test_context_window.ContextWindowTest.test_page_text_is_one_based
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_page_text_is_one_based", "type": "test_finish"}
passed tests.test_context_window.ContextWindowTest.test_page_text_is_one_based (0.000s)
running tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget", "type": "test_start"}
passed tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget (0.000s)
running tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.000198, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_start"}
passed tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e (0.000s)
running tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned
passed tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned (0.805s)
FORGEL_TEST_EVENT {"duration": 0.804891, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported (0.777s)
FORGEL_TEST_EVENT {"duration": 0.777027, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review (0.702s)
FORGEL_TEST_EVENT {"duration": 0.70246, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task (0.632s)
FORGEL_TEST_EVENT {"duration": 0.632252, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun (1.196s)
FORGEL_TEST_EVENT {"duration": 1.195661, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance (0.911s)
FORGEL_TEST_EVENT {"duration": 0.910653, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record (0.875s)
FORGEL_TEST_EVENT {"duration": 0.875173, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished (0.769s)
FORGEL_TEST_EVENT {"duration": 0.768996, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly (1.135s)
FORGEL_TEST_EVENT {"duration": 1.134884, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait (0.848s)
FORGEL_TEST_EVENT {"duration": 0.847619, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy (0.833s)
FORGEL_TEST_EVENT {"duration": 0.832627, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task (0.916s)
FORGEL_TEST_EVENT {"duration": 0.915639, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer (0.874s)
FORGEL_TEST_EVENT {"duration": 0.874124, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task (0.330s)
FORGEL_TEST_EVENT {"duration": 0.329868, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path (0.214s)
FORGEL_TEST_EVENT {"duration": 0.213682, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict (0.461s)
FORGEL_TEST_EVENT {"duration": 0.46057, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings (0.493s)
FORGEL_TEST_EVENT {"duration": 0.492597, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict (0.450s)
FORGEL_TEST_EVENT {"duration": 0.450145, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed (1.007s)
FORGEL_TEST_EVENT {"duration": 1.007206, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected (0.447s)
FORGEL_TEST_EVENT {"duration": 0.447194, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted (0.449s)
FORGEL_TEST_EVENT {"duration": 0.44862, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again (0.442s)
FORGEL_TEST_EVENT {"duration": 0.441633, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review (0.277s)
FORGEL_TEST_EVENT {"duration": 0.276622, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected (0.460s)
FORGEL_TEST_EVENT {"duration": 0.460182, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected (0.443s)
FORGEL_TEST_EVENT {"duration": 0.442783, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected (0.451s)
FORGEL_TEST_EVENT {"duration": 0.451144, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again (0.472s)
FORGEL_TEST_EVENT {"duration": 0.471953, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting (0.266s)
FORGEL_TEST_EVENT {"duration": 0.266184, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks (2.460s)
FORGEL_TEST_EVENT {"duration": 2.459995, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review (0.302s)
FORGEL_TEST_EVENT {"duration": 0.301542, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict (0.481s)
FORGEL_TEST_EVENT {"duration": 0.480978, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion (0.483s)
FORGEL_TEST_EVENT {"duration": 0.482852, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it (0.496s)
FORGEL_TEST_EVENT {"duration": 0.495856, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun (0.599s)
FORGEL_TEST_EVENT {"duration": 0.599013, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted (0.903s)
FORGEL_TEST_EVENT {"duration": 0.90345, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task (2.802s)
FORGEL_TEST_EVENT {"duration": 2.802325, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits (1.201s)
FORGEL_TEST_EVENT {"duration": 1.201485, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event (0.749s)
FORGEL_TEST_EVENT {"duration": 0.74907, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record (0.767s)
FORGEL_TEST_EVENT {"duration": 0.766982, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance (0.939s)
FORGEL_TEST_EVENT {"duration": 0.938989, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed (0.184s)
FORGEL_TEST_EVENT {"duration": 0.184492, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task (1.059s)
FORGEL_TEST_EVENT {"duration": 1.059462, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task (0.616s)
FORGEL_TEST_EVENT {"duration": 0.615887, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded (0.590s)
FORGEL_TEST_EVENT {"duration": 0.589687, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail (0.384s)
FORGEL_TEST_EVENT {"duration": 0.384184, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole (0.358s)
FORGEL_TEST_EVENT {"duration": 0.357738, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state (0.417s)
FORGEL_TEST_EVENT {"duration": 0.416526, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files (0.513s)
FORGEL_TEST_EVENT {"duration": 0.513417, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict (0.523s)
FORGEL_TEST_EVENT {"duration": 0.523361, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup (0.505s)
FORGEL_TEST_EVENT {"duration": 0.505498, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role (0.387s)
FORGEL_TEST_EVENT {"duration": 0.386836, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone (0.226s)
FORGEL_TEST_EVENT {"duration": 0.226133, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work (0.707s)
FORGEL_TEST_EVENT {"duration": 0.707353, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts (0.926s)
FORGEL_TEST_EVENT {"duration": 0.92563, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role (0.368s)
FORGEL_TEST_EVENT {"duration": 0.368428, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs (0.355s)
FORGEL_TEST_EVENT {"duration": 0.355461, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass (0.517s)
FORGEL_TEST_EVENT {"duration": 0.517028, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_finish"}
running tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs", "type": "test_start"}
passed tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs (0.000s)
running tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions
FORGEL_TEST_EVENT {"duration": 0.000376, "status": "passed", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions", "type": "test_start"}
passed tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000211, "status": "passed", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused", "type": "test_start"}
running tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused
passed tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused (0.524s)
FORGEL_TEST_EVENT {"duration": 0.524166, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict (0.625s)
FORGEL_TEST_EVENT {"duration": 0.625169, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review (1.516s)
FORGEL_TEST_EVENT {"duration": 1.515531, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_serves_a_failed_check_tail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_serves_a_failed_check_tail", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_serves_a_failed_check_tail (0.527s)
FORGEL_TEST_EVENT {"duration": 0.526731, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_serves_a_failed_check_tail", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose (0.518s)
FORGEL_TEST_EVENT {"duration": 0.517992, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action (0.551s)
FORGEL_TEST_EVENT {"duration": 0.551237, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision (0.526s)
FORGEL_TEST_EVENT {"duration": 0.526285, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking (0.568s)
FORGEL_TEST_EVENT {"duration": 0.568159, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes (0.809s)
FORGEL_TEST_EVENT {"duration": 0.808667, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes", "type": "test_finish"}
running tests.test_e2e_policy.AuditE2ETest.test_the_audit_recovers_a_recorded_e2e_failure_from_the_run_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_policy.AuditE2ETest.test_the_audit_recovers_a_recorded_e2e_failure_from_the_run_output", "type": "test_start"}
passed tests.test_e2e_policy.AuditE2ETest.test_the_audit_recovers_a_recorded_e2e_failure_from_the_run_output (0.361s)
FORGEL_TEST_EVENT {"duration": 0.360619, "status": "passed", "test": "tests.test_e2e_policy.AuditE2ETest.test_the_audit_recovers_a_recorded_e2e_failure_from_the_run_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_policy.AuditE2ETest.test_the_audit_runs_every_declared_command_whole", "type": "test_start"}
running tests.test_e2e_policy.AuditE2ETest.test_the_audit_runs_every_declared_command_whole
passed tests.test_e2e_policy.AuditE2ETest.test_the_audit_runs_every_declared_command_whole (0.665s)
FORGEL_TEST_EVENT {"duration": 0.664738, "status": "passed", "test": "tests.test_e2e_policy.AuditE2ETest.test_the_audit_runs_every_declared_command_whole", "type": "test_finish"}
running tests.test_e2e_policy.AuditUnitTest.test_the_audit_recovers_a_recorded_failure_from_the_run_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_policy.AuditUnitTest.test_the_audit_recovers_a_recorded_failure_from_the_run_output", "type": "test_start"}
passed tests.test_e2e_policy.AuditUnitTest.test_the_audit_recovers_a_recorded_failure_from_the_run_output (0.360s)
FORGEL_TEST_EVENT {"duration": 0.359933, "status": "passed", "test": "tests.test_e2e_policy.AuditUnitTest.test_the_audit_recovers_a_recorded_failure_from_the_run_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_policy.AuditUnitTest.test_the_audit_runs_every_declared_unit_suite_whole", "type": "test_start"}
running tests.test_e2e_policy.AuditUnitTest.test_the_audit_runs_every_declared_unit_suite_whole
passed tests.test_e2e_policy.AuditUnitTest.test_the_audit_runs_every_declared_unit_suite_whole (0.712s)
FORGEL_TEST_EVENT {"duration": 0.712418, "status": "passed", "test": "tests.test_e2e_policy.AuditUnitTest.test_the_audit_runs_every_declared_unit_suite_whole", "type": "test_finish"}
running tests.test_e2e_policy.ScenarioScopeTest.test_a_task_runs_only_its_scenarios
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_policy.ScenarioScopeTest.test_a_task_runs_only_its_scenarios", "type": "test_start"}
passed tests.test_e2e_policy.ScenarioScopeTest.test_a_task_runs_only_its_scenarios (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001508, "status": "passed", "test": "tests.test_e2e_policy.ScenarioScopeTest.test_a_task_runs_only_its_scenarios", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_policy.ScenarioScopeTest.test_a_task_without_a_scope_runs_no_e2e", "type": "test_start"}
running tests.test_e2e_policy.ScenarioScopeTest.test_a_task_without_a_scope_runs_no_e2e
passed tests.test_e2e_policy.ScenarioScopeTest.test_a_task_without_a_scope_runs_no_e2e (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001033, "status": "passed", "test": "tests.test_e2e_policy.ScenarioScopeTest.test_a_task_without_a_scope_runs_no_e2e", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e_policy.ScenarioScopeTest.test_the_contract_parses_named_scenarios", "type": "test_start"}
running tests.test_e2e_policy.ScenarioScopeTest.test_the_contract_parses_named_scenarios
passed tests.test_e2e_policy.ScenarioScopeTest.test_the_contract_parses_named_scenarios (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000499, "status": "passed", "test": "tests.test_e2e_policy.ScenarioScopeTest.test_the_contract_parses_named_scenarios", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail
passed tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail (1.719s)
FORGEL_TEST_EVENT {"duration": 1.719124, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun (1.840s)
FORGEL_TEST_EVENT {"duration": 1.839779, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it (1.752s)
FORGEL_TEST_EVENT {"duration": 1.751895, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it", "type": "test_finish"}

----------------------------------------------------------------------
Ran 101 tests in 52.406s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 101, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
