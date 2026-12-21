# Task QA: Extend the shared native tool-calling layer to single-shot decision roles

- Task: `20261221232049_extend-the-shared-native-tool-calling-la`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-21T23:27:58+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_native_tools
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001023, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions", "type": "test_finish"}
running tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path
FORGEL_TEST_EVENT {"duration": 0.00013, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively", "type": "test_finish"}
passed tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000163, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path (0.000s)
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues
passed tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000193, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome
passed tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition
passed tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition (0.001s)
FORGEL_TEST_EVENT {"duration": 0.0007, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details
passed tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000153, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned
passed tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each
FORGEL_TEST_EVENT {"duration": 0.000211, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set
FORGEL_TEST_EVENT {"duration": 0.000251, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed
FORGEL_TEST_EVENT {"duration": 0.000198, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000127, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed", "type": "test_finish"}
passed tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed (0.000s)
running tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000557, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000145, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text
passed tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text (0.000s)
running tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths
passed tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000207, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions
passed tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000166, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit
passed tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000823, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions
passed tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000225, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration
passed tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000158, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths
passed tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000223, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again
passed tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again (0.000s)
FORGEL_TEST_EVENT {"duration": 9.2e-05, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000143, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again", "type": "test_finish"}

----------------------------------------------------------------------
Ran 24 tests in 0.007s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 24, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
