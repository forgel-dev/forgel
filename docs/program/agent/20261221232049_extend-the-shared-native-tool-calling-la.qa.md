# Task QA: Extend the shared native tool-calling layer to single-shot decision roles

- Task: `20261221232049_extend-the-shared-native-tool-calling-la`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-22T04:17:36+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_native_tools
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions
passed tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001008, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.8e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.1e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively
passed tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path
passed tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path
passed tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues
FORGEL_TEST_EVENT {"duration": 0.000173, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0002, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome
passed tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000144, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition
passed tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000615, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details
passed tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned
passed tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000157, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set
passed tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed (0.000s)
running tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision
passed tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision (0.000s)
running tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text
FORGEL_TEST_EVENT {"duration": 0.000428, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text (0.000s)
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00032, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_only_role_reasks_markup_and_plain_answers", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_decision_only_role_reasks_markup_and_plain_answers
passed tests.test_native_tools.SingleDecisionRoleTest.test_decision_only_role_reasks_markup_and_plain_answers (0.000s)
running tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions
FORGEL_TEST_EVENT {"duration": 0.00019, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_only_role_reasks_markup_and_plain_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000176, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit (0.001s)
running tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions
FORGEL_TEST_EVENT {"duration": 0.000737, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_no_decision_action_role_asks_for_the_required_form", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions (0.000s)
running tests.test_native_tools.SingleDecisionRoleTest.test_no_decision_action_role_asks_for_the_required_form
passed tests.test_native_tools.SingleDecisionRoleTest.test_no_decision_action_role_asks_for_the_required_form (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_no_decision_action_role_asks_for_the_required_form", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions
passed tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00021, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration
passed tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000234, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0002, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again (0.000s)
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again
passed tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000142, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again", "type": "test_finish"}

----------------------------------------------------------------------
Ran 26 tests in 0.007s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 26, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
