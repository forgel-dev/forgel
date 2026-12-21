# Task QA: Give the shared owner-question mechanism native tool declarations

- Task: `20261221232049_give-the-shared-owner-question-mechanism`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-21T23:38:37+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_question_native
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending", "type": "test_start"}
passed tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020133, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit", "type": "test_start"}
running tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit
passed tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023525, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action", "type": "test_start"}
running tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action
passed tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011224, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan", "type": "test_start"}
running tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan
passed tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040543, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes", "type": "test_start"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes (0.088s)
FORGEL_TEST_EVENT {"duration": 0.088097, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native", "type": "test_start"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native (0.043s)
FORGEL_TEST_EVENT {"duration": 0.04337, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native", "type": "test_finish"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions", "type": "test_start"}
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036645, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions", "type": "test_finish"}
running tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically", "type": "test_start"}
passed tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052691, "status": "passed", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question", "type": "test_start"}
running tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question
passed tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question (0.018s)
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action
FORGEL_TEST_EVENT {"duration": 0.017649, "status": "passed", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action", "type": "test_start"}
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017893, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice", "type": "test_start"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023183, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native", "type": "test_start"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native (0.018s)
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer
FORGEL_TEST_EVENT {"duration": 0.017891, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer", "type": "test_start"}
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022656, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes", "type": "test_start"}
running tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes
passed tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes (0.028s)
running tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes
FORGEL_TEST_EVENT {"duration": 0.028365, "status": "passed", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes", "type": "test_start"}
passed tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes (0.027s)
FORGEL_TEST_EVENT {"duration": 0.026645, "status": "passed", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes", "type": "test_finish"}

----------------------------------------------------------------------
Ran 15 tests in 0.472s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 15, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
