# Task QA: Move the product agent onto native tool calling

- Task: `20261221232049_move-the-product-agent-onto-native-tool-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-21T23:48:04+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_product tests.test_question_native
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_product.ProductNativeToolTest.test_a_free_text_undeclared_action_object_names_the_offered_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_free_text_undeclared_action_object_names_the_offered_actions", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_free_text_undeclared_action_object_names_the_offered_actions (0.023s)
running tests.test_product.ProductNativeToolTest.test_a_native_contradiction_records_one_question_with_options
FORGEL_TEST_EVENT {"duration": 0.023202, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_free_text_undeclared_action_object_names_the_offered_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_contradiction_records_one_question_with_options", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_native_contradiction_records_one_question_with_options (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019373, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_contradiction_records_one_question_with_options", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_explicit_replacement_is_recorded_without_a_question", "type": "test_start"}
running tests.test_product.ProductNativeToolTest.test_a_native_explicit_replacement_is_recorded_without_a_question
passed tests.test_product.ProductNativeToolTest.test_a_native_explicit_replacement_is_recorded_without_a_question (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019475, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_explicit_replacement_is_recorded_without_a_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_product_update_records_the_same_state_as_free_text", "type": "test_start"}
running tests.test_product.ProductNativeToolTest.test_a_native_product_update_records_the_same_state_as_free_text
passed tests.test_product.ProductNativeToolTest.test_a_native_product_update_records_the_same_state_as_free_text (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030792, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_product_update_records_the_same_state_as_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_one_release_matches_the_free_text_path", "type": "test_start"}
running tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_one_release_matches_the_free_text_path
passed tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_one_release_matches_the_free_text_path (0.032s)
running tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_several_releases_records_the_roadmap
FORGEL_TEST_EVENT {"duration": 0.031626, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_one_release_matches_the_free_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_several_releases_records_the_roadmap", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_several_releases_records_the_roadmap (0.032s)
running tests.test_product.ProductNativeToolTest.test_a_native_update_cannot_rewrite_an_existing_decision
FORGEL_TEST_EVENT {"duration": 0.031851, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_several_releases_records_the_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_update_cannot_rewrite_an_existing_decision", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_native_update_cannot_rewrite_an_existing_decision (0.021s)
running tests.test_product.ProductNativeToolTest.test_a_service_without_tool_support_uses_structured_action_objects
FORGEL_TEST_EVENT {"duration": 0.020836, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_update_cannot_rewrite_an_existing_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_service_without_tool_support_uses_structured_action_objects", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_service_without_tool_support_uses_structured_action_objects (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045201, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_service_without_tool_support_uses_structured_action_objects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_an_unoffered_or_unusable_call_is_reported_with_the_offered_actions", "type": "test_start"}
running tests.test_product.ProductNativeToolTest.test_an_unoffered_or_unusable_call_is_reported_with_the_offered_actions
passed tests.test_product.ProductNativeToolTest.test_an_unoffered_or_unusable_call_is_reported_with_the_offered_actions (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017892, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_an_unoffered_or_unusable_call_is_reported_with_the_offered_actions", "type": "test_finish"}
running tests.test_product.ProductNativeToolTest.test_every_research_action_is_carried_out_natively_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_every_research_action_is_carried_out_natively_in_order", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_every_research_action_is_carried_out_natively_in_order (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023303, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_every_research_action_is_carried_out_natively_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_repeated_calls_continue_without_a_counter_until_the_model_decides", "type": "test_start"}
running tests.test_product.ProductNativeToolTest.test_repeated_calls_continue_without_a_counter_until_the_model_decides
passed tests.test_product.ProductNativeToolTest.test_repeated_calls_continue_without_a_counter_until_the_model_decides (0.077s)
running tests.test_product.ProductNativeToolTest.test_the_offered_actions_are_the_product_stage_actions
FORGEL_TEST_EVENT {"duration": 0.077265, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_repeated_calls_continue_without_a_counter_until_the_model_decides", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_the_offered_actions_are_the_product_stage_actions", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_the_offered_actions_are_the_product_stage_actions (0.021s)
FORGEL_TEST_EVENT {"duration": 0.02124, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_the_offered_actions_are_the_product_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_compact_request_is_sized_as_one_release", "type": "test_start"}
running tests.test_product.ProductTest.test_a_compact_request_is_sized_as_one_release
passed tests.test_product.ProductTest.test_a_compact_request_is_sized_as_one_release (0.020s)
running tests.test_product.ProductTest.test_a_contradiction_returns_a_question_and_keeps_the_list
FORGEL_TEST_EVENT {"duration": 0.019546, "status": "passed", "test": "tests.test_product.ProductTest.test_a_compact_request_is_sized_as_one_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_contradiction_returns_a_question_and_keeps_the_list", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_contradiction_returns_a_question_and_keeps_the_list (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018311, "status": "passed", "test": "tests.test_product.ProductTest.test_a_contradiction_returns_a_question_and_keeps_the_list", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_large_product_block_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_large_product_block_is_delivered_whole", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_large_product_block_is_delivered_whole (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011847, "status": "passed", "test": "tests.test_product.ProductTest.test_a_large_product_block_is_delivered_whole", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_later_release_has_its_own_bounded_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_later_release_has_its_own_bounded_scope", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_later_release_has_its_own_bounded_scope (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016369, "status": "passed", "test": "tests.test_product.ProductTest.test_a_later_release_has_its_own_bounded_scope", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_one_release_request_has_no_bounded_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_one_release_request_has_no_bounded_scope", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_one_release_request_has_no_bounded_scope (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018293, "status": "passed", "test": "tests.test_product.ProductTest.test_a_one_release_request_has_no_bounded_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_one_release_request_records_no_later_release", "type": "test_start"}
running tests.test_product.ProductTest.test_a_one_release_request_records_no_later_release
passed tests.test_product.ProductTest.test_a_one_release_request_records_no_later_release (0.018s)
FORGEL_TEST_EVENT {"duration": 0.01762, "status": "passed", "test": "tests.test_product.ProductTest.test_a_one_release_request_records_no_later_release", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_recorded_split_sizing_reaches_the_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_recorded_split_sizing_reaches_the_roadmap", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_recorded_split_sizing_reaches_the_roadmap (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011793, "status": "passed", "test": "tests.test_product.ProductTest.test_a_recorded_split_sizing_reaches_the_roadmap", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_replacement_keeps_history_and_binds_only_the_new_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_replacement_keeps_history_and_binds_only_the_new_decision", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_replacement_keeps_history_and_binds_only_the_new_decision (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015797, "status": "passed", "test": "tests.test_product.ProductTest.test_a_replacement_keeps_history_and_binds_only_the_new_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_request_that_needs_several_iterations_names_its_later_releases", "type": "test_start"}
running tests.test_product.ProductTest.test_a_request_that_needs_several_iterations_names_its_later_releases
passed tests.test_product.ProductTest.test_a_request_that_needs_several_iterations_names_its_later_releases (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014911, "status": "passed", "test": "tests.test_product.ProductTest.test_a_request_that_needs_several_iterations_names_its_later_releases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_sized_request_keeps_its_sizing_until_asked_again", "type": "test_start"}
running tests.test_product.ProductTest.test_a_sized_request_keeps_its_sizing_until_asked_again
passed tests.test_product.ProductTest.test_a_sized_request_keeps_its_sizing_until_asked_again (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024708, "status": "passed", "test": "tests.test_product.ProductTest.test_a_sized_request_keeps_its_sizing_until_asked_again", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_sizing_of_another_request_has_no_bounded_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_sizing_of_another_request_has_no_bounded_scope", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_sizing_of_another_request_has_no_bounded_scope (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051418, "status": "passed", "test": "tests.test_product.ProductTest.test_a_sizing_of_another_request_has_no_bounded_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_split_request_has_a_bounded_scope_per_release", "type": "test_start"}
running tests.test_product.ProductTest.test_a_split_request_has_a_bounded_scope_per_release
passed tests.test_product.ProductTest.test_a_split_request_has_a_bounded_scope_per_release (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030636, "status": "passed", "test": "tests.test_product.ProductTest.test_a_split_request_has_a_bounded_scope_per_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_split_request_records_its_later_releases_on_the_roadmap", "type": "test_start"}
running tests.test_product.ProductTest.test_a_split_request_records_its_later_releases_on_the_roadmap
passed tests.test_product.ProductTest.test_a_split_request_records_its_later_releases_on_the_roadmap (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021405, "status": "passed", "test": "tests.test_product.ProductTest.test_a_split_request_records_its_later_releases_on_the_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_an_explicit_owner_change_may_correct_a_decision", "type": "test_start"}
running tests.test_product.ProductTest.test_an_explicit_owner_change_may_correct_a_decision
passed tests.test_product.ProductTest.test_an_explicit_owner_change_may_correct_a_decision (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022166, "status": "passed", "test": "tests.test_product.ProductTest.test_an_explicit_owner_change_may_correct_a_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_each_split_request_keeps_its_own_recorded_releases", "type": "test_start"}
running tests.test_product.ProductTest.test_each_split_request_keeps_its_own_recorded_releases
passed tests.test_product.ProductTest.test_each_split_request_keeps_its_own_recorded_releases (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031211, "status": "passed", "test": "tests.test_product.ProductTest.test_each_split_request_keeps_its_own_recorded_releases", "type": "test_finish"}
running tests.test_product.ProductTest.test_every_part_of_a_split_request_belongs_to_one_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_every_part_of_a_split_request_belongs_to_one_release", "type": "test_start"}
passed tests.test_product.ProductTest.test_every_part_of_a_split_request_belongs_to_one_release (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021806, "status": "passed", "test": "tests.test_product.ProductTest.test_every_part_of_a_split_request_belongs_to_one_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_project_creation_seeds_the_product", "type": "test_start"}
running tests.test_product.ProductTest.test_project_creation_seeds_the_product
passed tests.test_product.ProductTest.test_project_creation_seeds_the_product (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012194, "status": "passed", "test": "tests.test_product.ProductTest.test_project_creation_seeds_the_product", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_resizing_a_split_request_as_one_release_clears_it", "type": "test_start"}
running tests.test_product.ProductTest.test_resizing_a_split_request_as_one_release_clears_it
passed tests.test_product.ProductTest.test_resizing_a_split_request_as_one_release_clears_it (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021737, "status": "passed", "test": "tests.test_product.ProductTest.test_resizing_a_split_request_as_one_release_clears_it", "type": "test_finish"}
running tests.test_product.ProductTest.test_several_unrelated_compact_features_stay_one_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_several_unrelated_compact_features_stay_one_release", "type": "test_start"}
passed tests.test_product.ProductTest.test_several_unrelated_compact_features_stay_one_release (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016067, "status": "passed", "test": "tests.test_product.ProductTest.test_several_unrelated_compact_features_stay_one_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_sizing_the_same_request_again_keeps_one_record", "type": "test_start"}
running tests.test_product.ProductTest.test_sizing_the_same_request_again_keeps_one_record
passed tests.test_product.ProductTest.test_sizing_the_same_request_again_keeps_one_record (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022458, "status": "passed", "test": "tests.test_product.ProductTest.test_sizing_the_same_request_again_keeps_one_record", "type": "test_finish"}
running tests.test_product.ProductTest.test_the_bounded_scope_reads_the_current_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_bounded_scope_reads_the_current_roadmap", "type": "test_start"}
passed tests.test_product.ProductTest.test_the_bounded_scope_reads_the_current_roadmap (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021526, "status": "passed", "test": "tests.test_product.ProductTest.test_the_bounded_scope_reads_the_current_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_agent_appends_a_new_decision", "type": "test_start"}
running tests.test_product.ProductTest.test_the_product_agent_appends_a_new_decision
passed tests.test_product.ProductTest.test_the_product_agent_appends_a_new_decision (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019115, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_agent_appends_a_new_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_agent_cannot_change_a_recorded_release", "type": "test_start"}
running tests.test_product.ProductTest.test_the_product_agent_cannot_change_a_recorded_release
passed tests.test_product.ProductTest.test_the_product_agent_cannot_change_a_recorded_release (0.023s)
running tests.test_product.ProductTest.test_the_product_agent_cannot_rewrite_history
FORGEL_TEST_EVENT {"duration": 0.022642, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_agent_cannot_change_a_recorded_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_agent_cannot_rewrite_history", "type": "test_start"}
passed tests.test_product.ProductTest.test_the_product_agent_cannot_rewrite_history (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020435, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_agent_cannot_rewrite_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_description_shows_the_recorded_releases", "type": "test_start"}
running tests.test_product.ProductTest.test_the_product_description_shows_the_recorded_releases
passed tests.test_product.ProductTest.test_the_product_description_shows_the_recorded_releases (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021054, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_description_shows_the_recorded_releases", "type": "test_finish"}
running tests.test_product.ProductTest.test_the_product_is_one_description_with_binding_decisions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_is_one_description_with_binding_decisions", "type": "test_start"}
passed tests.test_product.ProductTest.test_the_product_is_one_description_with_binding_decisions (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015275, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_is_one_description_with_binding_decisions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_recorded_releases_survive_reopening_the_project", "type": "test_start"}
running tests.test_product.ProductTest.test_the_recorded_releases_survive_reopening_the_project
passed tests.test_product.ProductTest.test_the_recorded_releases_survive_reopening_the_project (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019375, "status": "passed", "test": "tests.test_product.ProductTest.test_the_recorded_releases_survive_reopening_the_project", "type": "test_finish"}
running tests.test_product.ProductTest.test_the_sizer_reads_the_project_before_deciding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_sizer_reads_the_project_before_deciding", "type": "test_start"}
passed tests.test_product.ProductTest.test_the_sizer_reads_the_project_before_deciding (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017461, "status": "passed", "test": "tests.test_product.ProductTest.test_the_sizer_reads_the_project_before_deciding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_sizer_reads_the_public_web_before_deciding", "type": "test_start"}
running tests.test_product.ProductTest.test_the_sizer_reads_the_public_web_before_deciding
passed tests.test_product.ProductTest.test_the_sizer_reads_the_public_web_before_deciding (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018516, "status": "passed", "test": "tests.test_product.ProductTest.test_the_sizer_reads_the_public_web_before_deciding", "type": "test_finish"}
running tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending", "type": "test_start"}
passed tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017559, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_an_invalid_single_answer_for_several_options_stays_pending", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit", "type": "test_start"}
running tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit
passed tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit (0.023s)
FORGEL_TEST_EVENT {"duration": 0.02329, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_invalid_answers_leave_the_question_pending_without_a_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action", "type": "test_start"}
running tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action
passed tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action (0.011s)
running tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan
FORGEL_TEST_EVENT {"duration": 0.011382, "status": "passed", "test": "tests.test_question_native.NativeQuestionMechanismTest.test_only_entitled_roles_are_offered_the_owner_question_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan", "type": "test_start"}
passed tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037559, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_a_requirements_writer_question_pauses_the_plan", "type": "test_finish"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes", "type": "test_start"}
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes (0.077s)
FORGEL_TEST_EVENT {"duration": 0.076819, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_asks_by_a_declared_action_and_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native", "type": "test_start"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034396, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_does_not_interpret_a_text_question_when_native", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions", "type": "test_start"}
running tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions
passed tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033091, "status": "passed", "test": "tests.test_question_native.PlannerQuestionNativeTest.test_the_planner_plain_text_fallback_records_several_questions", "type": "test_finish"}
running tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically", "type": "test_start"}
passed tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically (0.048s)
FORGEL_TEST_EVENT {"duration": 0.048306, "status": "passed", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_native_and_plain_text_paths_record_and_resume_identically", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question", "type": "test_start"}
running tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question
passed tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017924, "status": "passed", "test": "tests.test_question_native.ProductQuestionFallbackTest.test_plain_text_fallback_records_a_single_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action", "type": "test_start"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action (0.019s)
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice
FORGEL_TEST_EVENT {"duration": 0.018656, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_asks_by_a_declared_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice", "type": "test_start"}
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice (0.024s)
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native
FORGEL_TEST_EVENT {"duration": 0.023929, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_ask_a_question_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native", "type": "test_start"}
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018211, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_does_not_use_a_text_question_when_native", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer", "type": "test_start"}
running tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer
passed tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer (0.022s)
FORGEL_TEST_EVENT {"duration": 0.02232, "status": "passed", "test": "tests.test_question_native.ProductQuestionNativeTest.test_the_product_agent_resumes_from_the_recorded_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes", "type": "test_start"}
running tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes
passed tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes (0.032s)
running tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes
FORGEL_TEST_EVENT {"duration": 0.031769, "status": "passed", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_asks_by_a_declared_action_and_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes", "type": "test_start"}
passed tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024356, "status": "passed", "test": "tests.test_question_native.RequirementsWriterQuestionNativeTest.test_the_requirements_writer_plain_text_fallback_records_and_resumes", "type": "test_finish"}

----------------------------------------------------------------------
Ran 56 tests in 1.403s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 56, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
