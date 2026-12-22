# Task QA: Move the adoption, repository-init and dependency roles onto native tool calling

- Task: `20261222184152_move-the-adoption-repository-init-and-de`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-22T19:58:54+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_adoption_init_dependency_native
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_declaration_offers_only_adoption_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_declaration_offers_only_adoption_stage_actions", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_declaration_offers_only_adoption_stage_actions (0.002s)
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_and_text_paths_reach_the_same_choice
FORGEL_TEST_EVENT {"duration": 0.001621, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_declaration_offers_only_adoption_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_and_text_paths_reach_the_same_choice", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_and_text_paths_reach_the_same_choice (0.003s)
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_call_is_executed_and_free_text_is_ignored
FORGEL_TEST_EVENT {"duration": 0.003074, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_and_text_paths_reach_the_same_choice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_call_is_executed_and_free_text_is_ignored", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_call_is_executed_and_free_text_is_ignored (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002907, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_call_is_executed_and_free_text_is_ignored", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_start"}
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002779, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_start"}
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_no_counter_stops_repeated_unusable_native_answers
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_no_counter_stops_repeated_unusable_native_answers (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002737, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_out_of_stage_and_invalid_calls_are_rejected_then_corrected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_out_of_stage_and_invalid_calls_are_rejected_then_corrected", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_out_of_stage_and_invalid_calls_are_rejected_then_corrected (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002976, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_out_of_stage_and_invalid_calls_are_rejected_then_corrected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_start"}
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_text_path_for_a_service_without_native_support
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_text_path_for_a_service_without_native_support (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003516, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_declaration_offers_only_dependency_stage_actions", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_declaration_offers_only_dependency_stage_actions
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_declaration_offers_only_dependency_stage_actions (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014084, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_declaration_offers_only_dependency_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_and_text_paths_execute_the_same_stage_action", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_and_text_paths_execute_the_same_stage_action
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_and_text_paths_execute_the_same_stage_action (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017053, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_and_text_paths_execute_the_same_stage_action", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_calls_run_in_order_and_report_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_calls_run_in_order_and_report_the_decision", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_calls_run_in_order_and_report_the_decision (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015463, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_calls_run_in_order_and_report_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_service_markup_and_fixed_text_are_asked_again
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_service_markup_and_fixed_text_are_asked_again (0.012s)
FORGEL_TEST_EVENT {"duration": 0.01235, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_no_counter_stops_repeated_unusable_native_answers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_no_counter_stops_repeated_unusable_native_answers (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011687, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed (0.011s)
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_text_path_for_a_service_without_native_support
FORGEL_TEST_EVENT {"duration": 0.010709, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_text_path_for_a_service_without_native_support (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012672, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force", "type": "test_start"}
running tests.test_adoption_init_dependency_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force
passed tests.test_adoption_init_dependency_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000296, "status": "passed", "test": "tests.test_adoption_init_dependency_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_declaration_offers_only_repository_init_stage_actions", "type": "test_start"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_declaration_offers_only_repository_init_stage_actions
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_declaration_offers_only_repository_init_stage_actions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001022, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_declaration_offers_only_repository_init_stage_actions", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_and_text_paths_reach_the_same_test_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_and_text_paths_reach_the_same_test_gate", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_and_text_paths_reach_the_same_test_gate (0.310s)
FORGEL_TEST_EVENT {"duration": 0.310339, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_and_text_paths_reach_the_same_test_gate", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_calls_run_in_order_and_report_the_test_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_calls_run_in_order_and_report_the_test_gate", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_calls_run_in_order_and_report_the_test_gate (0.136s)
FORGEL_TEST_EVENT {"duration": 0.136207, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_calls_run_in_order_and_report_the_test_gate", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_service_markup_and_fixed_text_are_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_service_markup_and_fixed_text_are_asked_again (0.140s)
FORGEL_TEST_EVENT {"duration": 0.140143, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_start"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_no_counter_stops_repeated_unusable_native_answers
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_no_counter_stops_repeated_unusable_native_answers (0.135s)
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed
FORGEL_TEST_EVENT {"duration": 0.134562, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed (0.001s)
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_text_path_for_a_service_without_native_support
FORGEL_TEST_EVENT {"duration": 0.001358, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_text_path_for_a_service_without_native_support (0.127s)
FORGEL_TEST_EVENT {"duration": 0.127389, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_finish"}

----------------------------------------------------------------------
Ran 22 tests in 0.967s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 22, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
