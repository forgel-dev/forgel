# Task QA: Deliver full command output, tail included, to every role that reads it

- Task: `20261223163325_deliver-full-command-output-tail-include`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-23T21:27:27+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_session_context
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000134, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_compaction_threshold", "type": "test_start"}
passed tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand (0.000s)
running tests.test_session_context.BudgetTest.test_compaction_threshold
passed tests.test_session_context.BudgetTest.test_compaction_threshold (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000606, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_compaction_threshold", "type": "test_finish"}
running tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap
passed tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap", "type": "test_finish"}
running tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter
passed tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter (0.000s)
running tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.EstimateTest.test_messages_tokens_sums_content", "type": "test_start"}
passed tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic (0.000s)
running tests.test_session_context.EstimateTest.test_messages_tokens_sums_content
passed tests.test_session_context.EstimateTest.test_messages_tokens_sums_content (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000224, "status": "passed", "test": "tests.test_session_context.EstimateTest.test_messages_tokens_sums_content", "type": "test_finish"}
running tests.test_session_context.SessionStateTest.test_a_long_observation_is_a_bounded_reference
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_a_long_observation_is_a_bounded_reference", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_a_long_observation_is_a_bounded_reference (0.133s)
running tests.test_session_context.SessionStateTest.test_a_long_observation_is_carried_whole
FORGEL_TEST_EVENT {"duration": 0.132644, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_a_long_observation_is_a_bounded_reference", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_a_long_observation_is_carried_whole", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_a_long_observation_is_carried_whole (0.000s)
running tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue
FORGEL_TEST_EVENT {"duration": 0.000175, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_a_long_observation_is_carried_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue (0.000s)
running tests.test_session_context.SessionStateTest.test_state_is_bounded
FORGEL_TEST_EVENT {"duration": 0.00012, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_state_is_bounded", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_state_is_bounded (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002299, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_state_is_bounded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff", "type": "test_start"}
running tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff
passed tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000152, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits", "type": "test_start"}
running tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits
passed tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000475, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits", "type": "test_finish"}

----------------------------------------------------------------------
Ran 12 tests in 0.138s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 12, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
