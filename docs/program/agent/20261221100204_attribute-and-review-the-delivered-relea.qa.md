# Task QA: Attribute and review the delivered release-audit gate and reviewer flow

- Task: `20261221100204_attribute-and-review-the-delivered-relea`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-21T10:33:23+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_verdict_gate tests.test_prerelease tests.test_task_review tests.test_task_review_own_change tests.test_release_version_timing tests.test_activity_stream tests.test_release_train
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000139, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected", "type": "test_finish"}
passed tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid", "type": "test_start"}
running tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid
passed tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid
passed tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.000125, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid", "type": "test_finish"}
passed tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected", "type": "test_start"}
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected
FORGEL_TEST_EVENT {"duration": 3.6e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000194, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected", "type": "test_start"}
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected", "type": "test_finish"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prerelease.PrereleaseTest.test_a_reviewed_feature_gets_an_alpha_version_and_tag", "type": "test_start"}
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected (0.000s)
running tests.test_prerelease.PrereleaseTest.test_a_reviewed_feature_gets_an_alpha_version_and_tag
passed tests.test_prerelease.PrereleaseTest.test_a_reviewed_feature_gets_an_alpha_version_and_tag (0.630s)
FORGEL_TEST_EVENT {"duration": 0.630106, "status": "passed", "test": "tests.test_prerelease.PrereleaseTest.test_a_reviewed_feature_gets_an_alpha_version_and_tag", "type": "test_finish"}
running tests.test_prerelease.PrereleaseTest.test_discover_base_ignores_internal_alphas
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prerelease.PrereleaseTest.test_discover_base_ignores_internal_alphas", "type": "test_start"}
passed tests.test_prerelease.PrereleaseTest.test_discover_base_ignores_internal_alphas (0.285s)
FORGEL_TEST_EVENT {"duration": 0.2846, "status": "passed", "test": "tests.test_prerelease.PrereleaseTest.test_discover_base_ignores_internal_alphas", "type": "test_finish"}
running tests.test_prerelease.PrereleaseTest.test_the_finalizer_replaces_every_internal_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prerelease.PrereleaseTest.test_the_finalizer_replaces_every_internal_version", "type": "test_start"}
passed tests.test_prerelease.PrereleaseTest.test_the_finalizer_replaces_every_internal_version (0.798s)
FORGEL_TEST_EVENT {"duration": 0.79846, "status": "passed", "test": "tests.test_prerelease.PrereleaseTest.test_the_finalizer_replaces_every_internal_version", "type": "test_finish"}
running tests.test_prerelease.PrereleaseTest.test_the_scan_ignores_tests_and_untracked_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prerelease.PrereleaseTest.test_the_scan_ignores_tests_and_untracked_files", "type": "test_start"}
passed tests.test_prerelease.PrereleaseTest.test_the_scan_ignores_tests_and_untracked_files (0.260s)
FORGEL_TEST_EVENT {"duration": 0.260472, "status": "passed", "test": "tests.test_prerelease.PrereleaseTest.test_the_scan_ignores_tests_and_untracked_files", "type": "test_finish"}
running tests.test_prerelease.PrereleaseTest.test_the_version_context_names_the_internal_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prerelease.PrereleaseTest.test_the_version_context_names_the_internal_version", "type": "test_start"}
passed tests.test_prerelease.PrereleaseTest.test_the_version_context_names_the_internal_version (0.597s)
FORGEL_TEST_EVENT {"duration": 0.596542, "status": "passed", "test": "tests.test_prerelease.PrereleaseTest.test_the_version_context_names_the_internal_version", "type": "test_finish"}
running tests.test_prerelease.PrereleaseTest.test_versions_parse_and_compare
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prerelease.PrereleaseTest.test_versions_parse_and_compare", "type": "test_start"}
passed tests.test_prerelease.PrereleaseTest.test_versions_parse_and_compare (0.220s)
FORGEL_TEST_EVENT {"duration": 0.21962, "status": "passed", "test": "tests.test_prerelease.PrereleaseTest.test_versions_parse_and_compare", "type": "test_finish"}
running tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_start"}
passed tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e (0.000s)
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported (0.365s)
FORGEL_TEST_EVENT {"duration": 0.364984, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review (0.317s)
FORGEL_TEST_EVENT {"duration": 0.317004, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task (0.327s)
FORGEL_TEST_EVENT {"duration": 0.327169, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance (0.417s)
FORGEL_TEST_EVENT {"duration": 0.417162, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record (0.399s)
FORGEL_TEST_EVENT {"duration": 0.399101, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished (0.513s)
FORGEL_TEST_EVENT {"duration": 0.51288, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly (0.545s)
FORGEL_TEST_EVENT {"duration": 0.545279, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait (0.462s)
FORGEL_TEST_EVENT {"duration": 0.462246, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy (1.003s)
FORGEL_TEST_EVENT {"duration": 1.00346, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task (0.564s)
FORGEL_TEST_EVENT {"duration": 0.564492, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer (1.788s)
running tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task
FORGEL_TEST_EVENT {"duration": 1.788147, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task (0.227s)
FORGEL_TEST_EVENT {"duration": 0.227245, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path (0.186s)
FORGEL_TEST_EVENT {"duration": 0.185579, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed (0.963s)
FORGEL_TEST_EVENT {"duration": 0.963472, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected (0.277s)
FORGEL_TEST_EVENT {"duration": 0.276619, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted (0.276s)
FORGEL_TEST_EVENT {"duration": 0.275535, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again (0.354s)
FORGEL_TEST_EVENT {"duration": 0.353568, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review (0.225s)
FORGEL_TEST_EVENT {"duration": 0.22512, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected (0.274s)
FORGEL_TEST_EVENT {"duration": 0.273945, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected (0.276s)
FORGEL_TEST_EVENT {"duration": 0.27638, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected (0.279s)
FORGEL_TEST_EVENT {"duration": 0.279369, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again (0.373s)
FORGEL_TEST_EVENT {"duration": 0.373308, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting (0.190s)
FORGEL_TEST_EVENT {"duration": 0.189721, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks (1.353s)
FORGEL_TEST_EVENT {"duration": 1.35297, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review (0.142s)
FORGEL_TEST_EVENT {"duration": 0.14163, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion (0.231s)
FORGEL_TEST_EVENT {"duration": 0.231052, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun (0.273s)
FORGEL_TEST_EVENT {"duration": 0.273051, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted (0.480s)
FORGEL_TEST_EVENT {"duration": 0.479665, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task (1.281s)
FORGEL_TEST_EVENT {"duration": 1.280667, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits (0.580s)
FORGEL_TEST_EVENT {"duration": 0.580401, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event (0.393s)
FORGEL_TEST_EVENT {"duration": 0.392974, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance (0.482s)
FORGEL_TEST_EVENT {"duration": 0.481979, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed (0.083s)
FORGEL_TEST_EVENT {"duration": 0.083438, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task (0.556s)
FORGEL_TEST_EVENT {"duration": 0.55561, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task (0.225s)
FORGEL_TEST_EVENT {"duration": 0.224715, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded (0.271s)
FORGEL_TEST_EVENT {"duration": 0.271206, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state (0.189s)
FORGEL_TEST_EVENT {"duration": 0.189086, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files (0.239s)
FORGEL_TEST_EVENT {"duration": 0.238813, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict (0.238s)
FORGEL_TEST_EVENT {"duration": 0.23789, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup (0.234s)
FORGEL_TEST_EVENT {"duration": 0.234355, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role (0.163s)
FORGEL_TEST_EVENT {"duration": 0.162929, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone (0.111s)
FORGEL_TEST_EVENT {"duration": 0.11062, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work (0.316s)
FORGEL_TEST_EVENT {"duration": 0.316195, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts (0.420s)
FORGEL_TEST_EVENT {"duration": 0.420176, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role (0.160s)
FORGEL_TEST_EVENT {"duration": 0.160285, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs (0.160s)
FORGEL_TEST_EVENT {"duration": 0.159722, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass (0.223s)
FORGEL_TEST_EVENT {"duration": 0.223444, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_a_task_inside_its_requirements_passes_around_other_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_a_task_inside_its_requirements_passes_around_other_work", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_a_task_inside_its_requirements_passes_around_other_work (1.574s)
FORGEL_TEST_EVENT {"duration": 1.573993, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_a_task_inside_its_requirements_passes_around_other_work", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_a_task_without_own_work_is_reviewed_as_an_empty_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_a_task_without_own_work_is_reviewed_as_an_empty_change", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_a_task_without_own_work_is_reviewed_as_an_empty_change (0.247s)
FORGEL_TEST_EVENT {"duration": 0.246959, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_a_task_without_own_work_is_reviewed_as_an_empty_change", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_reviewing_the_same_task_twice_shows_the_same_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_reviewing_the_same_task_twice_shows_the_same_change", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_reviewing_the_same_task_twice_shows_the_same_change (1.738s)
FORGEL_TEST_EVENT {"duration": 1.738408, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_reviewing_the_same_task_twice_shows_the_same_change", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_lists_the_task_s_own_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_lists_the_task_s_own_files", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_lists_the_task_s_own_files (0.115s)
FORGEL_TEST_EVENT {"duration": 0.114787, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_lists_the_task_s_own_files", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_says_when_the_task_has_no_own_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_says_when_the_task_has_no_own_change", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_says_when_the_task_has_no_own_change (0.109s)
FORGEL_TEST_EVENT {"duration": 0.109012, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_says_when_the_task_has_no_own_change", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_the_own_change_is_the_net_of_the_task_s_commits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_own_change_is_the_net_of_the_task_s_commits", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_the_own_change_is_the_net_of_the_task_s_commits (0.985s)
FORGEL_TEST_EVENT {"duration": 0.985147, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_own_change_is_the_net_of_the_task_s_commits", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_the_report_names_the_file_of_an_unrelated_own_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_report_names_the_file_of_an_unrelated_own_change", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_the_report_names_the_file_of_an_unrelated_own_change (0.876s)
FORGEL_TEST_EVENT {"duration": 0.875661, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_report_names_the_file_of_an_unrelated_own_change", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_the_reviewed_change_leaves_out_work_between_its_commits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_reviewed_change_leaves_out_work_between_its_commits", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_the_reviewed_change_leaves_out_work_between_its_commits (1.544s)
FORGEL_TEST_EVENT {"duration": 1.544108, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_reviewed_change_leaves_out_work_between_its_commits", "type": "test_finish"}
running tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_newer_published_version_replaces_the_planning_value
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_newer_published_version_replaces_the_planning_value", "type": "test_start"}
passed tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_newer_published_version_replaces_the_planning_value (0.511s)
FORGEL_TEST_EVENT {"duration": 0.510659, "status": "passed", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_newer_published_version_replaces_the_planning_value", "type": "test_finish"}
running tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_stopped_before_work_begins_fixes_its_version_on_resume
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_stopped_before_work_begins_fixes_its_version_on_resume", "type": "test_start"}
passed tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_stopped_before_work_begins_fixes_its_version_on_resume (0.432s)
FORGEL_TEST_EVENT {"duration": 0.432433, "status": "passed", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_stopped_before_work_begins_fixes_its_version_on_resume", "type": "test_finish"}
running tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_that_never_starts_presents_no_released_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_that_never_starts_presents_no_released_version", "type": "test_start"}
passed tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_that_never_starts_presents_no_released_version (0.324s)
FORGEL_TEST_EVENT {"duration": 0.323504, "status": "passed", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_that_never_starts_presents_no_released_version", "type": "test_finish"}
running tests.test_release_version_timing.ReleaseVersionTimingTest.test_active_work_begins_with_the_version_from_the_latest_available
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_active_work_begins_with_the_version_from_the_latest_available", "type": "test_start"}
passed tests.test_release_version_timing.ReleaseVersionTimingTest.test_active_work_begins_with_the_version_from_the_latest_available (0.332s)
FORGEL_TEST_EVENT {"duration": 0.331705, "status": "passed", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_active_work_begins_with_the_version_from_the_latest_available", "type": "test_finish"}
running tests.test_release_version_timing.ReleaseVersionTimingTest.test_pause_and_resume_keep_the_version_fixed_at_start
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_pause_and_resume_keep_the_version_fixed_at_start", "type": "test_start"}
passed tests.test_release_version_timing.ReleaseVersionTimingTest.test_pause_and_resume_keep_the_version_fixed_at_start (0.476s)
FORGEL_TEST_EVENT {"duration": 0.476492, "status": "passed", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_pause_and_resume_keep_the_version_fixed_at_start", "type": "test_finish"}
running tests.test_release_version_timing.ReleaseVersionTimingTest.test_the_fixed_version_stays_for_the_rest_of_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_the_fixed_version_stays_for_the_rest_of_the_release", "type": "test_start"}
passed tests.test_release_version_timing.ReleaseVersionTimingTest.test_the_fixed_version_stays_for_the_rest_of_the_release (1.015s)
FORGEL_TEST_EVENT {"duration": 1.015417, "status": "passed", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_the_fixed_version_stays_for_the_rest_of_the_release", "type": "test_finish"}
running tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own", "type": "test_start"}
passed tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own (0.830s)
FORGEL_TEST_EVENT {"duration": 0.830062, "status": "passed", "test": "tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own", "type": "test_finish"}
running tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed", "type": "test_start"}
passed tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed (0.323s)
FORGEL_TEST_EVENT {"duration": 0.323441, "status": "passed", "test": "tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed", "type": "test_finish"}
running tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state", "type": "test_start"}
passed tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state (0.115s)
FORGEL_TEST_EVENT {"duration": 0.114611, "status": "passed", "test": "tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state", "type": "test_finish"}
running tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts", "type": "test_start"}
passed tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts (0.538s)
FORGEL_TEST_EVENT {"duration": 0.538175, "status": "passed", "test": "tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported (0.309s)
FORGEL_TEST_EVENT {"duration": 0.308916, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress (0.567s)
FORGEL_TEST_EVENT {"duration": 0.566518, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live (0.311s)
FORGEL_TEST_EVENT {"duration": 0.310874, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking (0.173s)
FORGEL_TEST_EVENT {"duration": 0.172701, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking", "type": "test_finish"}
running tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens", "type": "test_start"}
passed tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens (0.319s)
FORGEL_TEST_EVENT {"duration": 0.318742, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens", "type": "test_finish"}
running tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported", "type": "test_start"}
passed tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported (0.491s)
FORGEL_TEST_EVENT {"duration": 0.491108, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported", "type": "test_finish"}
running tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs", "type": "test_start"}
passed tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs (0.316s)
FORGEL_TEST_EVENT {"duration": 0.315976, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs", "type": "test_finish"}
running tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result", "type": "test_start"}
passed tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result (1.149s)
FORGEL_TEST_EVENT {"duration": 1.148927, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result", "type": "test_finish"}
running tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates", "type": "test_start"}
passed tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates (0.440s)
FORGEL_TEST_EVENT {"duration": 0.440158, "status": "passed", "test": "tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates", "type": "test_finish"}
running tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered", "type": "test_start"}
passed tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered (0.310s)
FORGEL_TEST_EVENT {"duration": 0.309945, "status": "passed", "test": "tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered", "type": "test_finish"}
running tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status", "type": "test_start"}
passed tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status (0.341s)
FORGEL_TEST_EVENT {"duration": 0.341274, "status": "passed", "test": "tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository (0.750s)
FORGEL_TEST_EVENT {"duration": 0.74988, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing (0.681s)
FORGEL_TEST_EVENT {"duration": 0.680763, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task (0.708s)
FORGEL_TEST_EVENT {"duration": 0.707578, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release (1.302s)
FORGEL_TEST_EVENT {"duration": 1.30237, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate (3.911s)
FORGEL_TEST_EVENT {"duration": 3.910697, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation (1.016s)
FORGEL_TEST_EVENT {"duration": 1.016068, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active (1.549s)
FORGEL_TEST_EVENT {"duration": 1.549476, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied (0.788s)
FORGEL_TEST_EVENT {"duration": 0.788475, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits (1.846s)
FORGEL_TEST_EVENT {"duration": 1.846171, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned (0.966s)
FORGEL_TEST_EVENT {"duration": 0.965639, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned (0.857s)
FORGEL_TEST_EVENT {"duration": 0.856603, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes (1.256s)
FORGEL_TEST_EVENT {"duration": 1.256207, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped (0.732s)
FORGEL_TEST_EVENT {"duration": 0.731855, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work (0.747s)
FORGEL_TEST_EVENT {"duration": 0.747464, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller (0.729s)
FORGEL_TEST_EVENT {"duration": 0.729433, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff (0.679s)
FORGEL_TEST_EVENT {"duration": 0.679342, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work (0.683s)
FORGEL_TEST_EVENT {"duration": 0.682715, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks (0.702s)
FORGEL_TEST_EVENT {"duration": 0.702475, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task (0.783s)
FORGEL_TEST_EVENT {"duration": 0.783236, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task (1.898s)
running tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only
FORGEL_TEST_EVENT {"duration": 1.897503, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only (1.076s)
FORGEL_TEST_EVENT {"duration": 1.076251, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available (1.601s)
FORGEL_TEST_EVENT {"duration": 1.600695, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly (0.729s)
FORGEL_TEST_EVENT {"duration": 0.728834, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused (0.671s)
FORGEL_TEST_EVENT {"duration": 0.670746, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision
passed tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision (0.803s)
FORGEL_TEST_EVENT {"duration": 0.803093, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported (0.722s)
FORGEL_TEST_EVENT {"duration": 0.722134, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository (0.644s)
FORGEL_TEST_EVENT {"duration": 0.643567, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned (0.701s)
FORGEL_TEST_EVENT {"duration": 0.701394, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned (0.705s)
FORGEL_TEST_EVENT {"duration": 0.705432, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor (0.685s)
FORGEL_TEST_EVENT {"duration": 0.684634, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned (0.820s)
FORGEL_TEST_EVENT {"duration": 0.820314, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository (1.567s)
FORGEL_TEST_EVENT {"duration": 1.567103, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it (0.802s)
FORGEL_TEST_EVENT {"duration": 0.802482, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited (0.741s)
FORGEL_TEST_EVENT {"duration": 0.740699, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work (0.761s)
FORGEL_TEST_EVENT {"duration": 0.761348, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed (0.674s)
FORGEL_TEST_EVENT {"duration": 0.674396, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves
passed tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves (1.650s)
FORGEL_TEST_EVENT {"duration": 1.650324, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation (1.391s)
FORGEL_TEST_EVENT {"duration": 1.390864, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest (1.388s)
FORGEL_TEST_EVENT {"duration": 1.388228, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks (0.803s)
FORGEL_TEST_EVENT {"duration": 0.802704, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled (0.646s)
FORGEL_TEST_EVENT {"duration": 0.64612, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason (0.666s)
FORGEL_TEST_EVENT {"duration": 0.665662, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both
passed tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both (1.714s)
FORGEL_TEST_EVENT {"duration": 1.714336, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task (0.641s)
FORGEL_TEST_EVENT {"duration": 0.641281, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task (0.611s)
FORGEL_TEST_EVENT {"duration": 0.611274, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait (0.603s)
FORGEL_TEST_EVENT {"duration": 0.602693, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work (0.589s)
FORGEL_TEST_EVENT {"duration": 0.588819, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding (0.628s)
FORGEL_TEST_EVENT {"duration": 0.627674, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train (0.655s)
FORGEL_TEST_EVENT {"duration": 0.655303, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task (0.582s)
FORGEL_TEST_EVENT {"duration": 0.582351, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release (0.534s)
FORGEL_TEST_EVENT {"duration": 0.533514, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision (0.767s)
FORGEL_TEST_EVENT {"duration": 0.767386, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit (0.658s)
FORGEL_TEST_EVENT {"duration": 0.65821, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused (1.145s)
FORGEL_TEST_EVENT {"duration": 1.145143, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit (0.630s)
FORGEL_TEST_EVENT {"duration": 0.630455, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding (0.666s)
FORGEL_TEST_EVENT {"duration": 0.66623, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running (0.649s)
FORGEL_TEST_EVENT {"duration": 0.64883, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round (0.640s)
FORGEL_TEST_EVENT {"duration": 0.639678, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller (0.706s)
FORGEL_TEST_EVENT {"duration": 0.705585, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused (0.786s)
FORGEL_TEST_EVENT {"duration": 0.786362, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused (0.740s)
FORGEL_TEST_EVENT {"duration": 0.740043, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context (0.728s)
FORGEL_TEST_EVENT {"duration": 0.728193, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately (0.742s)
FORGEL_TEST_EVENT {"duration": 0.74184, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected
passed tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected (0.680s)
FORGEL_TEST_EVENT {"duration": 0.679943, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents (0.719s)
FORGEL_TEST_EVENT {"duration": 0.719094, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks (0.616s)
FORGEL_TEST_EVENT {"duration": 0.616375, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller (0.810s)
FORGEL_TEST_EVENT {"duration": 0.810458, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused (2.925s)
FORGEL_TEST_EVENT {"duration": 2.924812, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used (3.164s)
FORGEL_TEST_EVENT {"duration": 3.163771, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried
passed tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried (0.696s)
FORGEL_TEST_EVENT {"duration": 0.695631, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor (0.652s)
FORGEL_TEST_EVENT {"duration": 0.651729, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request (0.704s)
FORGEL_TEST_EVENT {"duration": 0.70444, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap (0.684s)
FORGEL_TEST_EVENT {"duration": 0.684256, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity (0.655s)
FORGEL_TEST_EVENT {"duration": 0.655317, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure (0.655s)
FORGEL_TEST_EVENT {"duration": 0.654859, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog
passed tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog (0.567s)
FORGEL_TEST_EVENT {"duration": 0.566511, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks (0.544s)
FORGEL_TEST_EVENT {"duration": 0.544477, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set (0.609s)
FORGEL_TEST_EVENT {"duration": 0.609225, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event (0.591s)
FORGEL_TEST_EVENT {"duration": 0.590889, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task (18.428s)
FORGEL_TEST_EVENT {"duration": 18.428105, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings (18.981s)
FORGEL_TEST_EVENT {"duration": 18.981438, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees
passed tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees (0.663s)
FORGEL_TEST_EVENT {"duration": 0.662725, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files
passed tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files (1.218s)
FORGEL_TEST_EVENT {"duration": 1.217811, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework (0.658s)
FORGEL_TEST_EVENT {"duration": 0.658307, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only
passed tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only (0.732s)
FORGEL_TEST_EVENT {"duration": 0.731739, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set (0.570s)
FORGEL_TEST_EVENT {"duration": 0.570082, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller (0.613s)
FORGEL_TEST_EVENT {"duration": 0.613118, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused (0.606s)
FORGEL_TEST_EVENT {"duration": 0.606141, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing (0.620s)
FORGEL_TEST_EVENT {"duration": 0.620046, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan (0.580s)
FORGEL_TEST_EVENT {"duration": 0.579659, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release (1.668s)
FORGEL_TEST_EVENT {"duration": 1.668226, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code (0.699s)
FORGEL_TEST_EVENT {"duration": 0.698737, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings (1.131s)
FORGEL_TEST_EVENT {"duration": 1.130522, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line
passed tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line (0.636s)
FORGEL_TEST_EVENT {"duration": 0.636095, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck (0.761s)
FORGEL_TEST_EVENT {"duration": 0.760726, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict (0.708s)
FORGEL_TEST_EVENT {"duration": 0.708365, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits (0.647s)
FORGEL_TEST_EVENT {"duration": 0.647293, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer (0.718s)
FORGEL_TEST_EVENT {"duration": 0.718309, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings (0.739s)
FORGEL_TEST_EVENT {"duration": 0.73869, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state (0.572s)
FORGEL_TEST_EVENT {"duration": 0.572035, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default (0.567s)
FORGEL_TEST_EVENT {"duration": 0.566984, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement (0.570s)
FORGEL_TEST_EVENT {"duration": 0.57006, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action (0.693s)
FORGEL_TEST_EVENT {"duration": 0.69323, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page (0.721s)
FORGEL_TEST_EVENT {"duration": 0.721258, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap (0.712s)
FORGEL_TEST_EVENT {"duration": 0.711975, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix (0.572s)
FORGEL_TEST_EVENT {"duration": 0.572017, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors (0.653s)
FORGEL_TEST_EVENT {"duration": 0.652508, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged (0.663s)
FORGEL_TEST_EVENT {"duration": 0.662935, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs (0.786s)
FORGEL_TEST_EVENT {"duration": 0.786218, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict (0.662s)
FORGEL_TEST_EVENT {"duration": 0.661705, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release (0.668s)
FORGEL_TEST_EVENT {"duration": 0.668246, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix (0.629s)
FORGEL_TEST_EVENT {"duration": 0.629246, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context (0.658s)
FORGEL_TEST_EVENT {"duration": 0.658183, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement (0.623s)
FORGEL_TEST_EVENT {"duration": 0.623429, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases (0.662s)
FORGEL_TEST_EVENT {"duration": 0.66222, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs (0.668s)
FORGEL_TEST_EVENT {"duration": 0.667901, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings (0.652s)
FORGEL_TEST_EVENT {"duration": 0.652095, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page (0.646s)
FORGEL_TEST_EVENT {"duration": 0.6459, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision (0.633s)
FORGEL_TEST_EVENT {"duration": 0.632514, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict (0.646s)
FORGEL_TEST_EVENT {"duration": 0.646202, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools (0.642s)
FORGEL_TEST_EVENT {"duration": 0.642106, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk (0.670s)
FORGEL_TEST_EVENT {"duration": 0.669963, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission (0.634s)
FORGEL_TEST_EVENT {"duration": 0.633634, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text (0.660s)
FORGEL_TEST_EVENT {"duration": 0.66034, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools (0.738s)
FORGEL_TEST_EVENT {"duration": 0.737534, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error (0.662s)
FORGEL_TEST_EVENT {"duration": 0.661537, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error (0.622s)
FORGEL_TEST_EVENT {"duration": 0.622152, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release (1.125s)
FORGEL_TEST_EVENT {"duration": 1.125473, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it (0.670s)
FORGEL_TEST_EVENT {"duration": 0.669676, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks (0.602s)
FORGEL_TEST_EVENT {"duration": 0.601995, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs
passed tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs (0.619s)
FORGEL_TEST_EVENT {"duration": 0.618927, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit (0.637s)
FORGEL_TEST_EVENT {"duration": 0.637172, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions (0.629s)
FORGEL_TEST_EVENT {"duration": 0.628832, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree (23.923s)
running tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state
FORGEL_TEST_EVENT {"duration": 23.923136, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state (1.172s)
FORGEL_TEST_EVENT {"duration": 1.1724, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release (0.620s)
FORGEL_TEST_EVENT {"duration": 0.61977, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_version_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_version_rules (0.583s)
FORGEL_TEST_EVENT {"duration": 0.582527, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_finish"}

----------------------------------------------------------------------
Ran 239 tests in 212.815s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 239, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
