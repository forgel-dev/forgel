# Task QA: Add a shared native tool-calling foundation for engine roles

- Task: `20261215193637_add-a-shared-native-tool-calling-foundat`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-17T15:49:08+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_native_tools -v
# cwd: /Users/okalistratov/Documents/sites/metaharness
test_a_declaration_rejects_duplicate_or_empty_names (tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names) ... ok
test_client_without_tool_support_is_offered_no_actions (tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions) ... ok
test_declared_actions_are_offered_exactly_natively (tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively) ... ok
test_empty_declaration_uses_the_text_path (tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path) ... ok
test_external_answer_source_uses_the_text_path (tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path) ... ok
test_failed_calls_are_reported_and_the_work_continues (tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues) ... ok
test_native_and_text_paths_reach_the_same_outcome (tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome) ... ok
test_no_counter_or_hard_limit_ends_the_repetition (tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition) ... ok
test_one_native_call_is_carried_out_and_its_result_returned (tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned) ... ok
test_several_native_calls_run_in_order_with_a_result_each (tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each) ... ok
test_text_path_accepts_the_same_declared_action_set (tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.005s

OK

```
