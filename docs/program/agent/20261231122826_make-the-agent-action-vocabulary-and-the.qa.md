# Task QA: Make the agent action vocabulary and the controlling agent's operations match what is handled

- Task: `20261231122826_make-the-agent-action-vocabulary-and-the`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-31T13:35:25+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_controller tests.test_controller_native tests.test_agent tests.test_agent_native tests.test_chat_router tests.test_daemon tests.test_release_train
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_controller.ControllerTest.test_a_decision_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_decision_is_parsed (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021833, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output (0.284s)
FORGEL_TEST_EVENT {"duration": 0.283674, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole
passed tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022801, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision
passed tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021141, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again
passed tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031615, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix
passed tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012883, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking
passed tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020976, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec
passed tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042472, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output (0.415s)
FORGEL_TEST_EVENT {"duration": 0.415366, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_transport_error_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_transport_error_is_retried (0.035s)
FORGEL_TEST_EVENT {"duration": 0.034671, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework
passed tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework (0.028s)
FORGEL_TEST_EVENT {"duration": 0.028426, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted
passed tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030585, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision (0.032s)
FORGEL_TEST_EVENT {"duration": 0.03244, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_operation_offered_at_another_stop_is_refused_here
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_operation_offered_at_another_stop_is_refused_here", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_operation_offered_at_another_stop_is_refused_here (0.033s)
FORGEL_TEST_EVENT {"duration": 0.03323, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_operation_offered_at_another_stop_is_refused_here", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again
passed tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042074, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision (0.041s)
running tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.040762, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again (0.048s)
FORGEL_TEST_EVENT {"duration": 0.048343, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again (0.042s)
FORGEL_TEST_EVENT {"duration": 0.04166, "status": "passed", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_start"}
running tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages
passed tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015784, "status": "passed", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_start"}
running tests.test_controller.ControllerTest.test_finish_is_a_progress_operation
passed tests.test_controller.ControllerTest.test_finish_is_a_progress_operation (0.017s)
running tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request
FORGEL_TEST_EVENT {"duration": 0.017253, "status": "passed", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request (0.033s)
FORGEL_TEST_EVENT {"duration": 0.032893, "status": "passed", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_start"}
running tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work
passed tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022181, "status": "passed", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file
passed tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file (0.037s)
FORGEL_TEST_EVENT {"duration": 0.03719, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_can_page_the_context
passed tests.test_controller.ControllerTest.test_the_controller_can_page_the_context (0.046s)
FORGEL_TEST_EVENT {"duration": 0.046328, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads
passed tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads (0.047s)
FORGEL_TEST_EVENT {"duration": 0.0468, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only
passed tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019359, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions
passed tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068278, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_start"}
running tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable
passed tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable (0.063s)
FORGEL_TEST_EVENT {"duration": 0.06254, "status": "passed", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_tool_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_tool_markup_is_asked_again (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042159, "status": "passed", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_xml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_xml_markup_is_asked_again (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033483, "status": "passed", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_start"}
passed tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation (0.000s)
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051555, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision
passed tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030175, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015264, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016344, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision
passed tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066729, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support
passed tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029872, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need
passed tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need (0.017s)
FORGEL_TEST_EVENT {"duration": 0.0172, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029107, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again (0.026s)
FORGEL_TEST_EVENT {"duration": 0.026138, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json
passed tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034158, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry
passed tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065436, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered
passed tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015839, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped
passed tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042047, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome (0.082s)
FORGEL_TEST_EVENT {"duration": 0.082326, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues
passed tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022276, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order
passed tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023788, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages
passed tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024064, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061298, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled
passed tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled (0.043s)
FORGEL_TEST_EVENT {"duration": 0.043491, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned (0.059s)
running tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan
FORGEL_TEST_EVENT {"duration": 0.059424, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan (0.051s)
FORGEL_TEST_EVENT {"duration": 0.050689, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context
passed tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048572, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer (0.056s)
running tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer
FORGEL_TEST_EVENT {"duration": 0.056457, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040984, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it
passed tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it (0.043s)
FORGEL_TEST_EVENT {"duration": 0.042613, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded
passed tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded (6.049s)
FORGEL_TEST_EVENT {"duration": 6.048696, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action
passed tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089362, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions
passed tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions (0.044s)
FORGEL_TEST_EVENT {"duration": 0.044087, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact
passed tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041541, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open
passed tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open (0.010s)
running tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer
FORGEL_TEST_EVENT {"duration": 0.009907, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033378, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work
passed tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042469, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_finish"}
running tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007095, "status": "passed", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_start"}
running tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository
passed tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository (0.044s)
FORGEL_TEST_EVENT {"duration": 0.043531, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_finish"}
running tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_start"}
passed tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering (0.044s)
FORGEL_TEST_EVENT {"duration": 0.043585, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_finish"}
running tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_start"}
passed tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013363, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer
passed tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer (0.045s)
FORGEL_TEST_EVENT {"duration": 0.044578, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_start"}
running tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt
passed tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt (0.035s)
FORGEL_TEST_EVENT {"duration": 0.034686, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_start"}
running tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop
passed tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop (0.073s)
FORGEL_TEST_EVENT {"duration": 0.073131, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_finish"}
running tests.test_agent.AgentTest.test_broken_json_is_not_dumped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_start"}
passed tests.test_agent.AgentTest.test_broken_json_is_not_dumped (6.043s)
FORGEL_TEST_EVENT {"duration": 6.043439, "status": "passed", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects
passed tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022425, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions
passed tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030521, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_finish"}
running tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011155, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_reads_only_tracked_documents
passed tests.test_agent.AgentTest.test_context_reads_only_tracked_documents (0.140s)
FORGEL_TEST_EVENT {"duration": 0.140366, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_finish"}
running tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011769, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_start"}
running tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden
passed tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007068, "status": "passed", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_finish"}
running tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_start"}
passed tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012475, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_start"}
running tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation
passed tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011685, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_start"}
running tests.test_agent.AgentTest.test_failure_is_explained_to_the_user
passed tests.test_agent.AgentTest.test_failure_is_explained_to_the_user (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010081, "status": "passed", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_start"}
running tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped
passed tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped (6.078s)
FORGEL_TEST_EVENT {"duration": 6.07813, "status": "passed", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_finish"}
running tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_start"}
passed tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash (6.063s)
running tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order
FORGEL_TEST_EVENT {"duration": 6.06312, "status": "passed", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_start"}
passed tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order (0.007s)
running tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out
FORGEL_TEST_EVENT {"duration": 0.007273, "status": "passed", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_start"}
passed tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00917, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_finish"}
running tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_start"}
passed tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010606, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_start"}
running tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump
passed tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump (6.023s)
FORGEL_TEST_EVENT {"duration": 6.023172, "status": "passed", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_start"}
running tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text
passed tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067709, "status": "passed", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_start"}
running tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary
passed tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary (0.098s)
FORGEL_TEST_EVENT {"duration": 0.098173, "status": "passed", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_start"}
running tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action
passed tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011126, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_start"}
running tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json
passed tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json (0.012s)
running tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed
FORGEL_TEST_EVENT {"duration": 0.011953, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_start"}
passed tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed (0.048s)
running tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts
FORGEL_TEST_EVENT {"duration": 0.047618, "status": "passed", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_start"}
passed tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts (0.012s)
running tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns
FORGEL_TEST_EVENT {"duration": 0.012486, "status": "passed", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_start"}
passed tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns (0.171s)
FORGEL_TEST_EVENT {"duration": 0.170671, "status": "passed", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_start"}
running tests.test_agent.AgentTest.test_structured_reply_aliases_are_read
passed tests.test_agent.AgentTest.test_structured_reply_aliases_are_read (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013299, "status": "passed", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_start"}
running tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions
passed tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions (0.131s)
FORGEL_TEST_EVENT {"duration": 0.131414, "status": "passed", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake
passed tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012002, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository
passed tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository (0.110s)
FORGEL_TEST_EVENT {"duration": 0.109676, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_finish"}
running tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056849, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule
passed tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007251, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions
passed tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007091, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup
passed tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup (0.035s)
running tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase
FORGEL_TEST_EVENT {"duration": 0.034561, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase (0.010s)
running tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user
FORGEL_TEST_EVENT {"duration": 0.009653, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_start"}
passed tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007394, "status": "passed", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_finish"}
running tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_start"}
passed tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status (0.037s)
FORGEL_TEST_EVENT {"duration": 0.037271, "status": "passed", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path
passed tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path (0.043s)
running tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available
FORGEL_TEST_EVENT {"duration": 0.043034, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available (0.037s)
FORGEL_TEST_EVENT {"duration": 0.037447, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported (0.038s)
FORGEL_TEST_EVENT {"duration": 0.03765, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them
passed tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them (0.035s)
FORGEL_TEST_EVENT {"duration": 0.03507, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework
passed tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006628, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_reject_and_no_deploy_guidance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_reject_and_no_deploy_guidance", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_reject_and_no_deploy_guidance (0.008s)
running tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively
FORGEL_TEST_EVENT {"duration": 0.007699, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_reject_and_no_deploy_guidance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034247, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again
passed tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again (0.036s)
FORGEL_TEST_EVENT {"duration": 0.03615, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.059746, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_finish"}
passed tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again (0.060s)
running tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054093, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome
passed tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome (0.095s)
FORGEL_TEST_EVENT {"duration": 0.09496, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape
passed tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape (0.034s)
running tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat
FORGEL_TEST_EVENT {"duration": 0.034029, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069775, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped
passed tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped (0.293s)
FORGEL_TEST_EVENT {"duration": 0.293174, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model
passed tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model (0.084s)
FORGEL_TEST_EVENT {"duration": 0.083662, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields
passed tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069697, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues
passed tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049824, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories (1.457s)
FORGEL_TEST_EVENT {"duration": 1.456657, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created
passed tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created (0.398s)
FORGEL_TEST_EVENT {"duration": 0.398497, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories
passed tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories (0.469s)
FORGEL_TEST_EVENT {"duration": 0.468715, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project (0.141s)
FORGEL_TEST_EVENT {"duration": 0.141316, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands (0.024s)
running tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled
FORGEL_TEST_EVENT {"duration": 0.024319, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled (0.707s)
FORGEL_TEST_EVENT {"duration": 0.706969, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016292, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_help
FORGEL_TEST_EVENT {"duration": 0.015336, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_finish"}
passed tests.test_chat_router.RouterTest.test_help (0.015s)
running tests.test_chat_router.RouterTest.test_list_and_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_list_and_status (0.018s)
running tests.test_chat_router.RouterTest.test_new_creates_a_project
FORGEL_TEST_EVENT {"duration": 0.018416, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_new_creates_a_project (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017919, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_without_name_derives_one
passed tests.test_chat_router.RouterTest.test_new_without_name_derives_one (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022411, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_pause_and_resume
passed tests.test_chat_router.RouterTest.test_pause_and_resume (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011696, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes
passed tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024596, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement
passed tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030385, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate
passed tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023289, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon
passed tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016199, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_staging_approval_through_chat
passed tests.test_chat_router.RouterTest.test_staging_approval_through_chat (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017763, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace
passed tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012075, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_unknown_project_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_unknown_project_is_reported (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00829, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069608, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067299, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work
passed tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work (0.085s)
FORGEL_TEST_EVENT {"duration": 0.084619, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects (0.168s)
FORGEL_TEST_EVENT {"duration": 0.1676, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results (0.118s)
FORGEL_TEST_EVENT {"duration": 0.117953, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out (0.098s)
FORGEL_TEST_EVENT {"duration": 0.097899, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure
passed tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure (0.123s)
FORGEL_TEST_EVENT {"duration": 0.122649, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023051, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints
passed tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010842, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set
passed tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set (0.045s)
FORGEL_TEST_EVENT {"duration": 0.044885, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language
passed tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017509, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause
passed tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause (0.086s)
FORGEL_TEST_EVENT {"duration": 0.086217, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported
passed tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014825, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message
passed tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message (0.105s)
FORGEL_TEST_EVENT {"duration": 0.105427, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023698, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action
passed tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action (0.108s)
FORGEL_TEST_EVENT {"duration": 0.107548, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027627, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text (0.021s)
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action
FORGEL_TEST_EVENT {"duration": 0.021001, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action (0.105s)
FORGEL_TEST_EVENT {"duration": 0.10463, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action (0.095s)
FORGEL_TEST_EVENT {"duration": 0.094623, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action (0.083s)
FORGEL_TEST_EVENT {"duration": 0.082749, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action (0.065s)
FORGEL_TEST_EVENT {"duration": 0.06486, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065921, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review (0.078s)
FORGEL_TEST_EVENT {"duration": 0.078118, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action (0.069s)
FORGEL_TEST_EVENT {"duration": 0.0686, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent (0.086s)
FORGEL_TEST_EVENT {"duration": 0.086459, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017999, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016911, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017778, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014191, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language
passed tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language (0.135s)
FORGEL_TEST_EVENT {"duration": 0.134665, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work
passed tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021295, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues
passed tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues (12.202s)
FORGEL_TEST_EVENT {"duration": 12.201837, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework
passed tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework (0.100s)
FORGEL_TEST_EVENT {"duration": 0.100023, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat (0.096s)
FORGEL_TEST_EVENT {"duration": 0.095917, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan
passed tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan (0.021s)
FORGEL_TEST_EVENT {"duration": 0.02056, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project
passed tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project (0.027s)
FORGEL_TEST_EVENT {"duration": 0.026797, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032213, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source
passed tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041851, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started
passed tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started (0.018s)
running tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable
FORGEL_TEST_EVENT {"duration": 0.018157, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable (0.024s)
running tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task
FORGEL_TEST_EVENT {"duration": 0.024274, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019742, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work
passed tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038537, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable
passed tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable (0.033s)
FORGEL_TEST_EVENT {"duration": 0.032707, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it
passed tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it (0.029s)
running tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped
FORGEL_TEST_EVENT {"duration": 0.02905, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040015, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review
passed tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review (0.033s)
FORGEL_TEST_EVENT {"duration": 0.03267, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework
passed tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036202, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started
passed tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017825, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure
passed tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure (0.000s)
running tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller (0.028s)
running tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller
FORGEL_TEST_EVENT {"duration": 0.027831, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016633, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_an_unoffered_controller_operation_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_unoffered_controller_operation_changes_nothing", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_an_unoffered_controller_operation_changes_nothing (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025491, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_unoffered_controller_operation_changes_nothing", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_an_unoffered_progress_decision_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_unoffered_progress_decision_changes_nothing", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_an_unoffered_progress_decision_changes_nothing (0.014s)
running tests.test_daemon.DaemonTest.test_done_project_is_not_rerun
FORGEL_TEST_EVENT {"duration": 0.013771, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_unoffered_progress_decision_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_done_project_is_not_rerun", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_done_project_is_not_rerun (1.720s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.720098, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_done_project_is_not_rerun", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped
passed tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped (0.047s)
FORGEL_TEST_EVENT {"duration": 0.046611, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state
passed tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state (0.419s)
FORGEL_TEST_EVENT {"duration": 0.419125, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds
passed tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052503, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry
passed tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry (0.021s)
running tests.test_daemon.DaemonTest.test_once_processes_a_pending_project
FORGEL_TEST_EVENT {"duration": 0.021284, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_once_processes_a_pending_project", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_once_processes_a_pending_project (1.863s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.863127, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_once_processes_a_pending_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work
passed tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031032, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000325, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output (0.000s)
running tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed
passed tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed (0.083s)
FORGEL_TEST_EVENT {"duration": 0.082651, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort
passed tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053738, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053536, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite
passed tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite (0.045s)
running tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable
FORGEL_TEST_EVENT {"duration": 0.045342, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable (0.049s)
FORGEL_TEST_EVENT {"duration": 0.049438, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty
passed tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053495, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository (1.029s)
FORGEL_TEST_EVENT {"duration": 1.029087, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing (1.169s)
FORGEL_TEST_EVENT {"duration": 1.169045, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task (1.167s)
FORGEL_TEST_EVENT {"duration": 1.167351, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release
passed tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release (1.766s)
FORGEL_TEST_EVENT {"duration": 1.765905, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate
passed tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate (1.115s)
FORGEL_TEST_EVENT {"duration": 1.114851, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation (0.910s)
FORGEL_TEST_EVENT {"duration": 0.909915, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_conflicting_tag_is_moved_to_the_current_release_commit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_conflicting_tag_is_moved_to_the_current_release_commit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_conflicting_tag_is_moved_to_the_current_release_commit (2.332s)
FORGEL_TEST_EVENT {"duration": 2.332336, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_conflicting_tag_is_moved_to_the_current_release_commit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active (0.977s)
FORGEL_TEST_EVENT {"duration": 0.977242, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied (1.055s)
FORGEL_TEST_EVENT {"duration": 1.055493, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits (1.549s)
FORGEL_TEST_EVENT {"duration": 1.54927, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned (0.850s)
FORGEL_TEST_EVENT {"duration": 0.849829, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned (0.870s)
FORGEL_TEST_EVENT {"duration": 0.869965, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes (1.583s)
FORGEL_TEST_EVENT {"duration": 1.583237, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication (4.299s)
FORGEL_TEST_EVENT {"duration": 4.298514, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped (0.872s)
FORGEL_TEST_EVENT {"duration": 0.872291, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work (1.036s)
FORGEL_TEST_EVENT {"duration": 1.035741, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller (0.757s)
FORGEL_TEST_EVENT {"duration": 0.757369, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff (0.872s)
FORGEL_TEST_EVENT {"duration": 0.871777, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work (1.044s)
FORGEL_TEST_EVENT {"duration": 1.04357, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks
passed tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks (0.971s)
FORGEL_TEST_EVENT {"duration": 0.970949, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task (1.079s)
FORGEL_TEST_EVENT {"duration": 1.079389, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task (0.936s)
FORGEL_TEST_EVENT {"duration": 0.935962, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only
passed tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only (1.005s)
FORGEL_TEST_EVENT {"duration": 1.005398, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available (2.014s)
FORGEL_TEST_EVENT {"duration": 2.014161, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly (1.077s)
FORGEL_TEST_EVENT {"duration": 1.077292, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused
passed tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused (0.821s)
FORGEL_TEST_EVENT {"duration": 0.820779, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun
passed tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun (1.157s)
FORGEL_TEST_EVENT {"duration": 1.156759, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail
passed tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail (1.156s)
FORGEL_TEST_EVENT {"duration": 1.155908, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision
passed tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision (0.789s)
FORGEL_TEST_EVENT {"duration": 0.788903, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported
passed tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported (1.069s)
FORGEL_TEST_EVENT {"duration": 1.069343, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository
passed tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository (0.973s)
FORGEL_TEST_EVENT {"duration": 0.972767, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned (0.855s)
FORGEL_TEST_EVENT {"duration": 0.855045, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned (0.887s)
FORGEL_TEST_EVENT {"duration": 0.887, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor (1.037s)
FORGEL_TEST_EVENT {"duration": 1.037327, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned (0.979s)
FORGEL_TEST_EVENT {"duration": 0.979077, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository (1.484s)
FORGEL_TEST_EVENT {"duration": 1.483779, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it (0.818s)
FORGEL_TEST_EVENT {"duration": 0.818048, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited (0.889s)
FORGEL_TEST_EVENT {"duration": 0.888937, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work (1.190s)
FORGEL_TEST_EVENT {"duration": 1.189911, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed (1.095s)
FORGEL_TEST_EVENT {"duration": 1.095018, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves (1.736s)
FORGEL_TEST_EVENT {"duration": 1.735978, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication (1.151s)
FORGEL_TEST_EVENT {"duration": 1.151091, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation (1.451s)
FORGEL_TEST_EVENT {"duration": 1.450525, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest (1.983s)
FORGEL_TEST_EVENT {"duration": 1.983333, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks (0.862s)
FORGEL_TEST_EVENT {"duration": 0.862371, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled (0.864s)
FORGEL_TEST_EVENT {"duration": 0.86438, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason
passed tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason (0.886s)
FORGEL_TEST_EVENT {"duration": 0.886026, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped (0.985s)
FORGEL_TEST_EVENT {"duration": 0.985468, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both
passed tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both (2.206s)
FORGEL_TEST_EVENT {"duration": 2.206121, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task (0.912s)
FORGEL_TEST_EVENT {"duration": 0.911617, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task
passed tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task (0.852s)
FORGEL_TEST_EVENT {"duration": 0.852474, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait (0.848s)
FORGEL_TEST_EVENT {"duration": 0.848468, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work
passed tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work (0.854s)
FORGEL_TEST_EVENT {"duration": 0.854081, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state
passed tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state (0.863s)
FORGEL_TEST_EVENT {"duration": 0.863389, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding (0.904s)
FORGEL_TEST_EVENT {"duration": 0.903789, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train (0.821s)
FORGEL_TEST_EVENT {"duration": 0.821367, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task (0.829s)
FORGEL_TEST_EVENT {"duration": 0.829161, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release (0.989s)
FORGEL_TEST_EVENT {"duration": 0.988727, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it (0.911s)
FORGEL_TEST_EVENT {"duration": 0.9108, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision (1.078s)
FORGEL_TEST_EVENT {"duration": 1.077685, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit
passed tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit (1.137s)
FORGEL_TEST_EVENT {"duration": 1.136878, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit
passed tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit (1.352s)
FORGEL_TEST_EVENT {"duration": 1.352272, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding (1.153s)
FORGEL_TEST_EVENT {"duration": 1.152544, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running (1.155s)
FORGEL_TEST_EVENT {"duration": 1.154633, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round (1.147s)
FORGEL_TEST_EVENT {"duration": 1.146502, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller (1.214s)
FORGEL_TEST_EVENT {"duration": 1.2137, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused (1.086s)
FORGEL_TEST_EVENT {"duration": 1.086169, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused (1.062s)
FORGEL_TEST_EVENT {"duration": 1.06207, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context (1.318s)
FORGEL_TEST_EVENT {"duration": 1.318418, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately (1.320s)
FORGEL_TEST_EVENT {"duration": 1.31961, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected
passed tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected (1.118s)
FORGEL_TEST_EVENT {"duration": 1.117639, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents (1.067s)
FORGEL_TEST_EVENT {"duration": 1.067261, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks (0.985s)
FORGEL_TEST_EVENT {"duration": 0.985274, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing
passed tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing (1.008s)
FORGEL_TEST_EVENT {"duration": 1.008334, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_audit_decision_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing
passed tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing (0.878s)
FORGEL_TEST_EVENT {"duration": 0.878441, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unoffered_failed_task_decision_changes_nothing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller (1.163s)
FORGEL_TEST_EVENT {"duration": 1.162974, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused (1.024s)
FORGEL_TEST_EVENT {"duration": 1.023638, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used (1.911s)
FORGEL_TEST_EVENT {"duration": 1.910891, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried
passed tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried (1.036s)
FORGEL_TEST_EVENT {"duration": 1.035824, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor (1.051s)
FORGEL_TEST_EVENT {"duration": 1.05109, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request
passed tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request (1.209s)
FORGEL_TEST_EVENT {"duration": 1.208846, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap (0.868s)
FORGEL_TEST_EVENT {"duration": 0.868403, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity (0.798s)
FORGEL_TEST_EVENT {"duration": 0.798433, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure (0.823s)
FORGEL_TEST_EVENT {"duration": 0.822753, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog (0.747s)
FORGEL_TEST_EVENT {"duration": 0.746907, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks (0.729s)
FORGEL_TEST_EVENT {"duration": 0.728802, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set (0.778s)
FORGEL_TEST_EVENT {"duration": 0.778049, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event
passed tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event (0.756s)
FORGEL_TEST_EVENT {"duration": 0.756097, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task (27.845s)
FORGEL_TEST_EVENT {"duration": 27.84523, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings (31.222s)
FORGEL_TEST_EVENT {"duration": 31.221779, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees (1.126s)
FORGEL_TEST_EVENT {"duration": 1.126004, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files (2.175s)
FORGEL_TEST_EVENT {"duration": 2.174901, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_finalization_discards_task_transcripts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_discards_task_transcripts", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_finalization_discards_task_transcripts (1.739s)
FORGEL_TEST_EVENT {"duration": 1.738692, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_discards_task_transcripts", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework (1.340s)
FORGEL_TEST_EVENT {"duration": 1.339786, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only (1.309s)
FORGEL_TEST_EVENT {"duration": 1.309373, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set (1.021s)
FORGEL_TEST_EVENT {"duration": 1.020609, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller
passed tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller (1.086s)
FORGEL_TEST_EVENT {"duration": 1.086467, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository (2.959s)
FORGEL_TEST_EVENT {"duration": 2.958505, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains
passed tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains (1.461s)
FORGEL_TEST_EVENT {"duration": 1.460544, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing (2.131s)
FORGEL_TEST_EVENT {"duration": 2.131492, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused (1.220s)
FORGEL_TEST_EVENT {"duration": 1.220403, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing
passed tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing (1.130s)
FORGEL_TEST_EVENT {"duration": 1.130256, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan (1.015s)
FORGEL_TEST_EVENT {"duration": 1.01491, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release (2.909s)
FORGEL_TEST_EVENT {"duration": 2.908627, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code (1.178s)
FORGEL_TEST_EVENT {"duration": 1.178064, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings (1.904s)
FORGEL_TEST_EVENT {"duration": 1.904305, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line (1.007s)
FORGEL_TEST_EVENT {"duration": 1.006753, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck (1.165s)
FORGEL_TEST_EVENT {"duration": 1.165353, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan (0.964s)
FORGEL_TEST_EVENT {"duration": 0.964064, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict (1.264s)
FORGEL_TEST_EVENT {"duration": 1.264432, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits (1.009s)
FORGEL_TEST_EVENT {"duration": 1.009447, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer (0.874s)
FORGEL_TEST_EVENT {"duration": 0.873913, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings (1.028s)
FORGEL_TEST_EVENT {"duration": 1.028156, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state (0.805s)
FORGEL_TEST_EVENT {"duration": 0.80452, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default (0.784s)
FORGEL_TEST_EVENT {"duration": 0.784304, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement (0.688s)
FORGEL_TEST_EVENT {"duration": 0.688435, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action (0.891s)
FORGEL_TEST_EVENT {"duration": 0.891317, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page (0.982s)
FORGEL_TEST_EVENT {"duration": 0.982137, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap (0.979s)
FORGEL_TEST_EVENT {"duration": 0.979367, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix (0.739s)
FORGEL_TEST_EVENT {"duration": 0.739124, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors (0.853s)
FORGEL_TEST_EVENT {"duration": 0.852504, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged (0.823s)
FORGEL_TEST_EVENT {"duration": 0.822801, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs (0.865s)
FORGEL_TEST_EVENT {"duration": 0.864793, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict (0.833s)
FORGEL_TEST_EVENT {"duration": 0.83266, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release (0.865s)
FORGEL_TEST_EVENT {"duration": 0.865251, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix (0.976s)
FORGEL_TEST_EVENT {"duration": 0.976172, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context (0.925s)
FORGEL_TEST_EVENT {"duration": 0.924826, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement (0.907s)
FORGEL_TEST_EVENT {"duration": 0.907031, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases (0.926s)
FORGEL_TEST_EVENT {"duration": 0.926397, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs (1.081s)
FORGEL_TEST_EVENT {"duration": 1.081245, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions (0.845s)
FORGEL_TEST_EVENT {"duration": 0.845435, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings (1.035s)
FORGEL_TEST_EVENT {"duration": 1.034723, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls (1.115s)
FORGEL_TEST_EVENT {"duration": 1.114704, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page (0.931s)
FORGEL_TEST_EVENT {"duration": 0.931457, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text (0.933s)
FORGEL_TEST_EVENT {"duration": 0.933003, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text (0.935s)
FORGEL_TEST_EVENT {"duration": 0.93454, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision (1.039s)
FORGEL_TEST_EVENT {"duration": 1.039274, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict (1.040s)
FORGEL_TEST_EVENT {"duration": 1.039848, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings (0.883s)
FORGEL_TEST_EVENT {"duration": 0.883063, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions (0.924s)
FORGEL_TEST_EVENT {"duration": 0.923765, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls (0.878s)
FORGEL_TEST_EVENT {"duration": 0.878133, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools (0.833s)
FORGEL_TEST_EVENT {"duration": 0.832792, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions (0.843s)
FORGEL_TEST_EVENT {"duration": 0.842801, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result (1.084s)
FORGEL_TEST_EVENT {"duration": 1.083939, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit (0.893s)
FORGEL_TEST_EVENT {"duration": 0.892522, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk (1.072s)
FORGEL_TEST_EVENT {"duration": 1.072429, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission (0.824s)
FORGEL_TEST_EVENT {"duration": 0.824322, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call (0.874s)
FORGEL_TEST_EVENT {"duration": 0.873814, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose (0.845s)
FORGEL_TEST_EVENT {"duration": 0.845181, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text (1.030s)
FORGEL_TEST_EVENT {"duration": 1.030026, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text (1.135s)
FORGEL_TEST_EVENT {"duration": 1.134511, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues (0.964s)
FORGEL_TEST_EVENT {"duration": 0.963627, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools (0.838s)
FORGEL_TEST_EVENT {"duration": 0.837601, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete
passed tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete (3.385s)
FORGEL_TEST_EVENT {"duration": 3.385413, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error (0.804s)
FORGEL_TEST_EVENT {"duration": 0.804474, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error (0.940s)
FORGEL_TEST_EVENT {"duration": 0.940179, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release
passed tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release (1.480s)
FORGEL_TEST_EVENT {"duration": 1.479812, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it
passed tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it (0.854s)
FORGEL_TEST_EVENT {"duration": 0.853825, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks (0.877s)
FORGEL_TEST_EVENT {"duration": 0.876511, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs
passed tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs (1.018s)
FORGEL_TEST_EVENT {"duration": 1.018197, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit (0.847s)
FORGEL_TEST_EVENT {"duration": 0.846717, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions (0.898s)
FORGEL_TEST_EVENT {"duration": 0.897653, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree (34.918s)
FORGEL_TEST_EVENT {"duration": 34.918304, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state (1.848s)
FORGEL_TEST_EVENT {"duration": 1.848244, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release (1.062s)
FORGEL_TEST_EVENT {"duration": 1.061918, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_version_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_version_rules (0.940s)
FORGEL_TEST_EVENT {"duration": 0.939666, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_finish"}

----------------------------------------------------------------------
Ran 374 tests in 336.643s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 374, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
