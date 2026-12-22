# Task QA: Move the requirements writer onto native tool calling

- Task: `20261221232049_move-the-requirements-writer-onto-native`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-22T00:01:43+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m forgel.test_wrapper --adapter forgel-e2e -- env FORGEL_MODEL_MODE=script PYTHONPATH=src python tests/e2e/run_self_hosting_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_self_hosting_e2e.py::self_hosting ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_self_hosting_e2e.py::self_hosting", "type": "test_start"}
SCENARIO run_self_hosting_e2e.py::self_hosting ... passed in 6.009s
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
[model] script mode: /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-selfhost-e2e-hkdve8lk/model-script.json does not exist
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
FORGEL_TEST_EVENT {"duration": 6.008874, "status": "passed", "test": "run_self_hosting_e2e.py::self_hosting", "type": "test_finish"}
=== SELF-HOSTING E2E ===
PASS a milestone was planned [1]
PASS the daemon ran the task [['selfhost-c04e1100', 'selfhost-c04e1100']]
PASS FORGEL_MODEL_MODE=script [script]
PASS the task completed after its green review [done]
PASS task QA passed [pass]
PASS task review passed [pass]
PASS there is no separate acceptance record [{}]
PASS the project never reached done [None]
PASS one pass reaches the staging approval gate [approval]
PASS every stage up to the gate started once, in order [intake, jurisdiction, recipe, architecture, repo_plan, feature_plan, spec, spec_review, dev, review, qa, acceptance, audit, approval]
PASS waiting at the gate starts no stage
PASS the project stays parked without a decision [approval]
PASS a recorded decision runs the remaining stages [approval, done]
PASS each stage of the cycle completed once, in order [intake, jurisdiction, recipe, architecture, repo_plan, feature_plan, spec, spec_review, dev, review, qa, acceptance, audit, approval, done]
PASS the cycle never returned to its first stage [1]
PASS the run ended green at the cycle's outcome [done]
PASS a settled project starts no stage on its own
PASS a settled project reports the outcome it reached [done]
PASS self-hosting gate is green: every stage once, then settled
FORGEL_TEST_EVENT {"failed": 0, "passed": 1, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_specs_native tests.test_question_native tests.test_specs
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013649, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt
passed tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018445, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls
passed tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030313, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls", "type": "test_finish"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations (0.013s)
FORGEL_TEST_EVENT {"duration": 0.01346, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back
passed tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021539, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist
passed tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019478, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist", "type": "test_finish"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025695, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results
passed tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020633, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results", "type": "test_finish"}
running tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending", "type": "test_start"}
passed tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018181, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit", "type": "test_start"}
running tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit
passed tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit (0.027s)
FORGEL_TEST_EVENT {"duration": 0.026763, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action", "type": "test_start"}
running tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action
passed tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013389, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan", "type": "test_start"}
running tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan
passed tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan (0.052s)
FORGEL_TEST_EVENT {"duration": 0.05237, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan", "type": "test_finish"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes", "type": "test_start"}
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes (0.090s)
FORGEL_TEST_EVENT {"duration": 0.090404, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes", "type": "test_finish"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native", "type": "test_start"}
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048836, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native", "type": "test_finish"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions", "type": "test_start"}
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions (0.040s)
FORGEL_TEST_EVENT {"duration": 0.03962, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions", "type": "test_finish"}
running tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically", "type": "test_start"}
passed tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054095, "status": "passed", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically", "type": "test_finish"}
running tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question", "type": "test_start"}
passed tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016605, "status": "passed", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question", "type": "test_finish"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action", "type": "test_start"}
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018363, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action", "type": "test_finish"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice", "type": "test_start"}
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025832, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice", "type": "test_finish"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native", "type": "test_start"}
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020603, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native", "type": "test_finish"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer", "type": "test_start"}
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025604, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer", "type": "test_finish"}
running tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes", "type": "test_start"}
passed tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030234, "status": "passed", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes", "type": "test_start"}
running tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes
passed tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031267, "status": "passed", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.DocumentationRuleTest.test_a_code_task_is_clean", "type": "test_start"}
running tests.test_specs.DocumentationRuleTest.test_a_code_task_is_clean
passed tests.test_specs.DocumentationRuleTest.test_a_code_task_is_clean (0.000s)
running tests.test_specs.DocumentationRuleTest.test_a_documentation_task_rejects_a_documentation_test
FORGEL_TEST_EVENT {"duration": 0.000133, "status": "passed", "test": "tests.test_specs.DocumentationRuleTest.test_a_code_task_is_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.DocumentationRuleTest.test_a_documentation_task_rejects_a_documentation_test", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "tests.test_specs.DocumentationRuleTest.test_a_documentation_task_rejects_a_documentation_test", "type": "test_finish"}
passed tests.test_specs.DocumentationRuleTest.test_a_documentation_task_rejects_a_documentation_test (0.000s)
running tests.test_specs.DocumentationRuleTest.test_a_documentation_task_without_tests_is_clean
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.DocumentationRuleTest.test_a_documentation_task_without_tests_is_clean", "type": "test_start"}
passed tests.test_specs.DocumentationRuleTest.test_a_documentation_task_without_tests_is_clean (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_specs.DocumentationRuleTest.test_a_documentation_task_without_tests_is_clean", "type": "test_finish"}
running tests.test_specs.EndToEndPromptTest.test_the_writer_and_gate_define_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.EndToEndPromptTest.test_the_writer_and_gate_define_real_e2e", "type": "test_start"}
passed tests.test_specs.EndToEndPromptTest.test_the_writer_and_gate_define_real_e2e (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000734, "status": "passed", "test": "tests.test_specs.EndToEndPromptTest.test_the_writer_and_gate_define_real_e2e", "type": "test_finish"}
running tests.test_specs.ImplementationDetailTest.test_behavior_text_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.ImplementationDetailTest.test_behavior_text_is_accepted", "type": "test_start"}
passed tests.test_specs.ImplementationDetailTest.test_behavior_text_is_accepted (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000197, "status": "passed", "test": "tests.test_specs.ImplementationDetailTest.test_behavior_text_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.ImplementationDetailTest.test_behaviour_only_requirements_are_accepted", "type": "test_start"}
running tests.test_specs.ImplementationDetailTest.test_behaviour_only_requirements_are_accepted
passed tests.test_specs.ImplementationDetailTest.test_behaviour_only_requirements_are_accepted (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000116, "status": "passed", "test": "tests.test_specs.ImplementationDetailTest.test_behaviour_only_requirements_are_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.ImplementationDetailTest.test_commands_files_and_runtime_steps_are_rejected", "type": "test_start"}
running tests.test_specs.ImplementationDetailTest.test_commands_files_and_runtime_steps_are_rejected
passed tests.test_specs.ImplementationDetailTest.test_commands_files_and_runtime_steps_are_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000126, "status": "passed", "test": "tests.test_specs.ImplementationDetailTest.test_commands_files_and_runtime_steps_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.ImplementationDetailTest.test_process_incompatible_requirements_are_rejected", "type": "test_start"}
running tests.test_specs.ImplementationDetailTest.test_process_incompatible_requirements_are_rejected
passed tests.test_specs.ImplementationDetailTest.test_process_incompatible_requirements_are_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000174, "status": "passed", "test": "tests.test_specs.ImplementationDetailTest.test_process_incompatible_requirements_are_rejected", "type": "test_finish"}
running tests.test_specs.LanguageRuleTest.test_the_artifact_language_is_explicit_and_checked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.LanguageRuleTest.test_the_artifact_language_is_explicit_and_checked", "type": "test_start"}
passed tests.test_specs.LanguageRuleTest.test_the_artifact_language_is_explicit_and_checked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000246, "status": "passed", "test": "tests.test_specs.LanguageRuleTest.test_the_artifact_language_is_explicit_and_checked", "type": "test_finish"}
running tests.test_specs.WorkPackageTest.test_a_large_spec_without_a_partition_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_a_large_spec_without_a_partition_is_rejected", "type": "test_start"}
passed tests.test_specs.WorkPackageTest.test_a_large_spec_without_a_partition_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000139, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_a_large_spec_without_a_partition_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_a_missing_partition_defaults_to_one_package", "type": "test_start"}
running tests.test_specs.WorkPackageTest.test_a_missing_partition_defaults_to_one_package
passed tests.test_specs.WorkPackageTest.test_a_missing_partition_defaults_to_one_package (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000134, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_a_missing_partition_defaults_to_one_package", "type": "test_finish"}
running tests.test_specs.WorkPackageTest.test_a_package_over_four_acceptance_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_a_package_over_four_acceptance_is_rejected", "type": "test_start"}
passed tests.test_specs.WorkPackageTest.test_a_package_over_four_acceptance_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000234, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_a_package_over_four_acceptance_is_rejected", "type": "test_finish"}
running tests.test_specs.WorkPackageTest.test_integer_like_package_indices_are_normalized
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_integer_like_package_indices_are_normalized", "type": "test_start"}
passed tests.test_specs.WorkPackageTest.test_integer_like_package_indices_are_normalized (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000428, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_integer_like_package_indices_are_normalized", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_non_integral_package_indices_are_rejected", "type": "test_start"}
running tests.test_specs.WorkPackageTest.test_non_integral_package_indices_are_rejected
passed tests.test_specs.WorkPackageTest.test_non_integral_package_indices_are_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000229, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_non_integral_package_indices_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_rendered_spec_carries_the_work_packages", "type": "test_start"}
running tests.test_specs.WorkPackageTest.test_rendered_spec_carries_the_work_packages
passed tests.test_specs.WorkPackageTest.test_rendered_spec_carries_the_work_packages (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000609, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_rendered_spec_carries_the_work_packages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_work_packages_must_cover_every_item_once", "type": "test_start"}
running tests.test_specs.WorkPackageTest.test_work_packages_must_cover_every_item_once
passed tests.test_specs.WorkPackageTest.test_work_packages_must_cover_every_item_once (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000245, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_work_packages_must_cover_every_item_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs.WorkPackageTest.test_work_packages_partition_requirements_and_acceptance", "type": "test_start"}
running tests.test_specs.WorkPackageTest.test_work_packages_partition_requirements_and_acceptance
passed tests.test_specs.WorkPackageTest.test_work_packages_partition_requirements_and_acceptance (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000177, "status": "passed", "test": "tests.test_specs.WorkPackageTest.test_work_packages_partition_requirements_and_acceptance", "type": "test_finish"}

----------------------------------------------------------------------
Ran 40 tests in 0.684s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 40, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
