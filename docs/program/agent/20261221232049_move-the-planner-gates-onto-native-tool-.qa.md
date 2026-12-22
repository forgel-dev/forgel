# Task QA: Move the planner gates onto native tool calling

- Task: `20261221232049_move-the-planner-gates-onto-native-tool-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-22T00:26:57+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env PYTHONPATH=src python3 -m unittest tests.test_specs_native tests.test_planner_native tests.test_question_native tests.test_native_tools tests.test_e2e.DeclaredE2ETest tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_declares_only_its_stage_actions (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013823, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_declares_only_its_stage_actions", "type": "test_finish"}
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_invalid_disallowed_and_repeated_calls_continue_to_judgment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_invalid_disallowed_and_repeated_calls_continue_to_judgment", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_invalid_disallowed_and_repeated_calls_continue_to_judgment (0.027s)
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_calls_run_in_order_and_match_the_text_path
FORGEL_TEST_EVENT {"duration": 0.026878, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_invalid_disallowed_and_repeated_calls_continue_to_judgment", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_calls_run_in_order_and_match_the_text_path", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_calls_run_in_order_and_match_the_text_path (0.021s)
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_action_syntax_in_text
FORGEL_TEST_EVENT {"duration": 0.021272, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_calls_run_in_order_and_match_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_action_syntax_in_text", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_action_syntax_in_text (0.017s)
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_fixed_json_review_text
FORGEL_TEST_EVENT {"duration": 0.017265, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_action_syntax_in_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_fixed_json_review_text", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_fixed_json_review_text (0.018s)
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_rejects_an_ambiguity_closed_by_assumption
FORGEL_TEST_EVENT {"duration": 0.017731, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_fixed_json_review_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_rejects_an_ambiguity_closed_by_assumption", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_rejects_an_ambiguity_closed_by_assumption (0.017s)
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_sees_all_recorded_owner_questions_and_answers
FORGEL_TEST_EVENT {"duration": 0.017019, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_rejects_an_ambiguity_closed_by_assumption", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_sees_all_recorded_owner_questions_and_answers", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_sees_all_recorded_owner_questions_and_answers (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020569, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_sees_all_recorded_owner_questions_and_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions
passed tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions (0.011s)
running tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt
FORGEL_TEST_EVENT {"duration": 0.011239, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018962, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls
passed tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls (0.028s)
running tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations
FORGEL_TEST_EVENT {"duration": 0.028061, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011922, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations", "type": "test_finish"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020594, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist
passed tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist (0.021s)
running tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification
FORGEL_TEST_EVENT {"duration": 0.02095, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024577, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification", "type": "test_finish"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018757, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_a_service_without_tool_support_keeps_the_text_path", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_a_service_without_tool_support_keeps_the_text_path
passed tests.test_planner_native.PlannerNativeCase.test_a_service_without_tool_support_keeps_the_text_path (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093477, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_a_service_without_tool_support_keeps_the_text_path", "type": "test_finish"}
running tests.test_planner_native.PlannerNativeCase.test_a_structured_plan_call_yields_the_text_path_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_a_structured_plan_call_yields_the_text_path_outcome", "type": "test_start"}
passed tests.test_planner_native.PlannerNativeCase.test_a_structured_plan_call_yields_the_text_path_outcome (0.098s)
FORGEL_TEST_EVENT {"duration": 0.097951, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_a_structured_plan_call_yields_the_text_path_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_a_text_plan_is_not_accepted_when_native_tools_are_available", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_a_text_plan_is_not_accepted_when_native_tools_are_available
passed tests.test_planner_native.PlannerNativeCase.test_a_text_plan_is_not_accepted_when_native_tools_are_available (0.051s)
FORGEL_TEST_EVENT {"duration": 0.050815, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_a_text_plan_is_not_accepted_when_native_tools_are_available", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_continues_after_invalid_calls_without_limit", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_native_correction_continues_after_invalid_calls_without_limit
passed tests.test_planner_native.PlannerNativeCase.test_native_correction_continues_after_invalid_calls_without_limit (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068979, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_continues_after_invalid_calls_without_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_does_not_accept_fixed_json_action_text", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_native_correction_does_not_accept_fixed_json_action_text
passed tests.test_planner_native.PlannerNativeCase.test_native_correction_does_not_accept_fixed_json_action_text (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059312, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_does_not_accept_fixed_json_action_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_respec_matches_the_text_path_outcome", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_native_correction_respec_matches_the_text_path_outcome
passed tests.test_planner_native.PlannerNativeCase.test_native_correction_respec_matches_the_text_path_outcome (0.126s)
FORGEL_TEST_EVENT {"duration": 0.125511, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_respec_matches_the_text_path_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_uses_recorded_owner_answers_and_questions", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_native_correction_uses_recorded_owner_answers_and_questions
passed tests.test_planner_native.PlannerNativeCase.test_native_correction_uses_recorded_owner_answers_and_questions (0.082s)
FORGEL_TEST_EVENT {"duration": 0.082239, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_uses_recorded_owner_answers_and_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_other_native_roles_keep_their_declarations", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_other_native_roles_keep_their_declarations
passed tests.test_planner_native.PlannerNativeCase.test_other_native_roles_keep_their_declarations (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010981, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_other_native_roles_keep_their_declarations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_planner_correction_declares_only_its_stage_actions", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_planner_correction_declares_only_its_stage_actions
passed tests.test_planner_native.PlannerNativeCase.test_planner_correction_declares_only_its_stage_actions (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010642, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_planner_correction_declares_only_its_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_repeated_unusable_calls_do_not_stop_planning", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_repeated_unusable_calls_do_not_stop_planning
passed tests.test_planner_native.PlannerNativeCase.test_repeated_unusable_calls_do_not_stop_planning (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058147, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_repeated_unusable_calls_do_not_stop_planning", "type": "test_finish"}
running tests.test_planner_native.PlannerNativeCase.test_structured_research_runs_and_unknown_actions_are_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_structured_research_runs_and_unknown_actions_are_rejected", "type": "test_start"}
passed tests.test_planner_native.PlannerNativeCase.test_structured_research_runs_and_unknown_actions_are_rejected (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051742, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_structured_research_runs_and_unknown_actions_are_rejected", "type": "test_finish"}
running tests.test_planner_native.PlannerNativeCase.test_the_planner_asks_several_questions_natively_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_the_planner_asks_several_questions_natively_and_resumes", "type": "test_start"}
passed tests.test_planner_native.PlannerNativeCase.test_the_planner_asks_several_questions_natively_and_resumes (0.077s)
FORGEL_TEST_EVENT {"duration": 0.076993, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_the_planner_asks_several_questions_natively_and_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_the_planner_declares_only_its_stage_actions_natively", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_the_planner_declares_only_its_stage_actions_natively
passed tests.test_planner_native.PlannerNativeCase.test_the_planner_declares_only_its_stage_actions_natively (0.035s)
FORGEL_TEST_EVENT {"duration": 0.035041, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_the_planner_declares_only_its_stage_actions_natively", "type": "test_finish"}
running tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending", "type": "test_start"}
passed tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016849, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit", "type": "test_start"}
running tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit
passed tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit (0.021s)
running tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action
FORGEL_TEST_EVENT {"duration": 0.021296, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action", "type": "test_start"}
passed tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action (0.011s)
FORGEL_TEST_EVENT {"duration": 0.01078, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan", "type": "test_start"}
running tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan
passed tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan (0.038s)
FORGEL_TEST_EVENT {"duration": 0.038255, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan", "type": "test_finish"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes", "type": "test_start"}
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069019, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native", "type": "test_start"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034062, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions", "type": "test_start"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033099, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions", "type": "test_finish"}
running tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically", "type": "test_start"}
passed tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically (0.048s)
running tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question
FORGEL_TEST_EVENT {"duration": 0.047723, "status": "passed", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question", "type": "test_start"}
passed tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017175, "status": "passed", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action", "type": "test_start"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016354, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action", "type": "test_finish"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice", "type": "test_start"}
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021248, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native", "type": "test_start"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020563, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer", "type": "test_start"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029469, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes", "type": "test_start"}
running tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes
passed tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes (0.032s)
FORGEL_TEST_EVENT {"duration": 0.03245, "status": "passed", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes", "type": "test_start"}
running tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes
passed tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024594, "status": "passed", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes", "type": "test_finish"}
running tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_a_declaration_rejects_duplicate_or_empty_names", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions
passed tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000204, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_client_without_tool_support_is_offered_no_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively
passed tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_declared_actions_are_offered_exactly_natively", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path
passed tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path (0.000s)
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_empty_declaration_uses_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path
passed tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000168, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_external_answer_source_uses_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues
passed tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000252, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_failed_calls_are_reported_and_the_work_continues", "type": "test_finish"}
running tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000224, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_native_and_text_paths_reach_the_same_outcome", "type": "test_finish"}
running tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000596, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_no_counter_or_hard_limit_ends_the_repetition", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details", "type": "test_start"}
running tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details
passed tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details (0.000s)
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_offered_tools_carry_exact_declared_details", "type": "test_finish"}
running tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned (0.000s)
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_one_native_call_is_carried_out_and_its_result_returned", "type": "test_finish"}
running tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each (0.000s)
running tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set
FORGEL_TEST_EVENT {"duration": 0.000161, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_several_native_calls_run_in_order_with_a_result_each", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000159, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_text_path_accepts_the_same_declared_action_set", "type": "test_finish"}
running tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed", "type": "test_start"}
passed tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed (0.000s)
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "tests.test_native_tools.NativeToolFoundationTest.test_tool_capable_markup_text_is_asked_again_not_parsed", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000397, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_action_rounds_without_a_limit_reach_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text
passed tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text (0.000s)
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_actions_without_a_decision_action_parse_the_text", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000172, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_complete_absence_of_answer_is_identical_on_both_paths", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000163, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_accepts_only_declared_actions", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000809, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_decision_role_asks_again_without_a_limit", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.7e-05, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_declaration_marks_only_its_decision_actions (0.000s)
running tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions
passed tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000349, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_owner_message_takes_control_between_executed_actions", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000179, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_path_selection_follows_support_and_declaration", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00022, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_same_decision_and_action_results_on_both_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again", "type": "test_start"}
running tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again
passed tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000116, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_tool_capable_markup_decision_text_is_asked_again", "type": "test_finish"}
running tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again", "type": "test_start"}
passed tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000142, "status": "passed", "test": "tests.test_native_tools.SingleDecisionRoleTest.test_unusable_decision_calls_are_reported_and_asked_again", "type": "test_finish"}
running tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present", "type": "test_start"}
passed tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001957, "status": "passed", "test": "tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions (0.557s)
FORGEL_TEST_EVENT {"duration": 0.556509, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions (0.821s)
FORGEL_TEST_EVENT {"duration": 0.821241, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls (0.679s)
FORGEL_TEST_EVENT {"duration": 0.67872, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls (0.707s)
FORGEL_TEST_EVENT {"duration": 0.706738, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text (0.812s)
FORGEL_TEST_EVENT {"duration": 0.81195, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text (0.687s)
FORGEL_TEST_EVENT {"duration": 0.687382, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_finish"}

----------------------------------------------------------------------
Ran 74 tests in 5.821s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 74, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
