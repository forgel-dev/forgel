# Task QA: Deliver every inspection observation completely or page by page to the read-only roles

- Task: `20261224142159_deliver-every-inspection-observation-com`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-24T16:53:04+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_inspection_observation_delivery tests.test_planner_native tests.test_specs_native tests.test_product tests.test_agent_native tests.test_adoption_init_dependency_native tests.test_converted_roles_native
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_adoption_layout_pages_its_repository_listing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_adoption_layout_pages_its_repository_listing", "type": "test_start"}
passed tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_adoption_layout_pages_its_repository_listing (0.160s)
FORGEL_TEST_EVENT {"duration": 0.159662, "status": "passed", "test": "tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_adoption_layout_pages_its_repository_listing", "type": "test_finish"}
running tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_repository_init_pages_its_file_listing_and_reads_any_page_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_repository_init_pages_its_file_listing_and_reads_any_page_once", "type": "test_start"}
passed tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_repository_init_pages_its_file_listing_and_reads_any_page_once (0.131s)
FORGEL_TEST_EVENT {"duration": 0.131461, "status": "passed", "test": "tests.test_inspection_observation_delivery.AdoptionInspectionPagingTest.test_repository_init_pages_its_file_listing_and_reads_any_page_once", "type": "test_finish"}
running tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_agent_pages_an_inspection_and_serves_any_page_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_agent_pages_an_inspection_and_serves_any_page_once", "type": "test_start"}
passed tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_agent_pages_an_inspection_and_serves_any_page_once (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040387, "status": "passed", "test": "tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_agent_pages_an_inspection_and_serves_any_page_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_text_path_pages_an_inspection", "type": "test_start"}
running tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_text_path_pages_an_inspection
passed tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_text_path_pages_an_inspection (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038906, "status": "passed", "test": "tests.test_inspection_observation_delivery.ChatInspectionPagingTest.test_the_chat_text_path_pages_an_inspection", "type": "test_finish"}
running tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_pages_an_inspection_and_serves_any_page_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_pages_an_inspection_and_serves_any_page_once", "type": "test_start"}
passed tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_pages_an_inspection_and_serves_any_page_once (0.017s)
running tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_text_path_pages_an_inspection
FORGEL_TEST_EVENT {"duration": 0.016603, "status": "passed", "test": "tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_pages_an_inspection_and_serves_any_page_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_text_path_pages_an_inspection", "type": "test_start"}
passed tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_text_path_pages_an_inspection (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015477, "status": "passed", "test": "tests.test_inspection_observation_delivery.ControllerInspectionPagingTest.test_the_controller_text_path_pages_an_inspection", "type": "test_finish"}
running tests.test_inspection_observation_delivery.DependencyInspectionPagingTest.test_the_dependency_scout_pages_a_listing_and_reads_any_page_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.DependencyInspectionPagingTest.test_the_dependency_scout_pages_a_listing_and_reads_any_page_once", "type": "test_start"}
passed tests.test_inspection_observation_delivery.DependencyInspectionPagingTest.test_the_dependency_scout_pages_a_listing_and_reads_any_page_once (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009144, "status": "passed", "test": "tests.test_inspection_observation_delivery.DependencyInspectionPagingTest.test_the_dependency_scout_pages_a_listing_and_reads_any_page_once", "type": "test_finish"}
running tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_line_longer_than_one_page_is_reachable_end_included
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_line_longer_than_one_page_is_reachable_end_included", "type": "test_start"}
passed tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_line_longer_than_one_page_is_reachable_end_included (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000349, "status": "passed", "test": "tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_line_longer_than_one_page_is_reachable_end_included", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_small_observation_is_whole_and_a_large_one_is_paged", "type": "test_start"}
running tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_small_observation_is_whole_and_a_large_one_is_paged
passed tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_small_observation_is_whole_and_a_large_one_is_paged (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000155, "status": "passed", "test": "tests.test_inspection_observation_delivery.ObservationPagingTest.test_a_small_observation_is_whole_and_a_large_one_is_paged", "type": "test_finish"}
running tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_receives_a_paged_listing_and_reads_any_page_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_receives_a_paged_listing_and_reads_any_page_once", "type": "test_start"}
passed tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_receives_a_paged_listing_and_reads_any_page_once (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027625, "status": "passed", "test": "tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_receives_a_paged_listing_and_reads_any_page_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_text_path_pages_its_observation", "type": "test_start"}
running tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_text_path_pages_its_observation
passed tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_text_path_pages_its_observation (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027269, "status": "passed", "test": "tests.test_inspection_observation_delivery.PlannerInspectionPagingTest.test_the_planner_text_path_pages_its_observation", "type": "test_finish"}
running tests.test_inspection_observation_delivery.ProductInspectionPagingTest.test_the_product_agent_pages_a_listing_and_serves_any_page_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ProductInspectionPagingTest.test_the_product_agent_pages_a_listing_and_serves_any_page_once", "type": "test_start"}
passed tests.test_inspection_observation_delivery.ProductInspectionPagingTest.test_the_product_agent_pages_a_listing_and_serves_any_page_once (0.016s)
running tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_listing_returns_every_entry_without_a_hidden_remainder
FORGEL_TEST_EVENT {"duration": 0.015997, "status": "passed", "test": "tests.test_inspection_observation_delivery.ProductInspectionPagingTest.test_the_product_agent_pages_a_listing_and_serves_any_page_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_listing_returns_every_entry_without_a_hidden_remainder", "type": "test_start"}
passed tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_listing_returns_every_entry_without_a_hidden_remainder (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064922, "status": "passed", "test": "tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_listing_returns_every_entry_without_a_hidden_remainder", "type": "test_finish"}
running tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_search_returns_every_match_and_every_character_of_a_long_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_search_returns_every_match_and_every_character_of_a_long_line", "type": "test_start"}
passed tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_search_returns_every_match_and_every_character_of_a_long_line (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002914, "status": "passed", "test": "tests.test_inspection_observation_delivery.RepoInspectionBoundsTest.test_search_returns_every_match_and_every_character_of_a_long_line", "type": "test_finish"}
running tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_lists_and_pages_without_a_char_cut
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_lists_and_pages_without_a_char_cut", "type": "test_start"}
passed tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_lists_and_pages_without_a_char_cut (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014381, "status": "passed", "test": "tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_lists_and_pages_without_a_char_cut", "type": "test_finish"}
running tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_text_path_pages_its_observation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_text_path_pages_its_observation", "type": "test_start"}
passed tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_text_path_pages_its_observation (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014009, "status": "passed", "test": "tests.test_inspection_observation_delivery.RequirementsWriterInspectionPagingTest.test_the_requirements_writer_text_path_pages_its_observation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_inspection_observation_delivery.ReviewInspectionPagingTest.test_the_reviewer_pages_an_inspection_and_reads_any_page_once", "type": "test_start"}
running tests.test_inspection_observation_delivery.ReviewInspectionPagingTest.test_the_reviewer_pages_an_inspection_and_reads_any_page_once
passed tests.test_inspection_observation_delivery.ReviewInspectionPagingTest.test_the_reviewer_pages_an_inspection_and_reads_any_page_once (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007787, "status": "passed", "test": "tests.test_inspection_observation_delivery.ReviewInspectionPagingTest.test_the_reviewer_pages_an_inspection_and_reads_any_page_once", "type": "test_finish"}
running tests.test_planner_native.PlannerNativeCase.test_a_service_without_tool_support_keeps_the_text_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_a_service_without_tool_support_keeps_the_text_path", "type": "test_start"}
passed tests.test_planner_native.PlannerNativeCase.test_a_service_without_tool_support_keeps_the_text_path (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076289, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_a_service_without_tool_support_keeps_the_text_path", "type": "test_finish"}
running tests.test_planner_native.PlannerNativeCase.test_a_structured_plan_call_yields_the_text_path_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_a_structured_plan_call_yields_the_text_path_outcome", "type": "test_start"}
passed tests.test_planner_native.PlannerNativeCase.test_a_structured_plan_call_yields_the_text_path_outcome (0.081s)
FORGEL_TEST_EVENT {"duration": 0.081177, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_a_structured_plan_call_yields_the_text_path_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_a_text_plan_is_not_accepted_when_native_tools_are_available", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_a_text_plan_is_not_accepted_when_native_tools_are_available
passed tests.test_planner_native.PlannerNativeCase.test_a_text_plan_is_not_accepted_when_native_tools_are_available (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041874, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_a_text_plan_is_not_accepted_when_native_tools_are_available", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_continues_after_invalid_calls_without_limit", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_native_correction_continues_after_invalid_calls_without_limit
passed tests.test_planner_native.PlannerNativeCase.test_native_correction_continues_after_invalid_calls_without_limit (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054311, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_continues_after_invalid_calls_without_limit", "type": "test_finish"}
running tests.test_planner_native.PlannerNativeCase.test_native_correction_does_not_accept_fixed_json_action_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_does_not_accept_fixed_json_action_text", "type": "test_start"}
passed tests.test_planner_native.PlannerNativeCase.test_native_correction_does_not_accept_fixed_json_action_text (0.049s)
FORGEL_TEST_EVENT {"duration": 0.049211, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_does_not_accept_fixed_json_action_text", "type": "test_finish"}
running tests.test_planner_native.PlannerNativeCase.test_native_correction_respec_matches_the_text_path_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_respec_matches_the_text_path_outcome", "type": "test_start"}
passed tests.test_planner_native.PlannerNativeCase.test_native_correction_respec_matches_the_text_path_outcome (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103574, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_respec_matches_the_text_path_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_uses_recorded_owner_answers_and_questions", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_native_correction_uses_recorded_owner_answers_and_questions
passed tests.test_planner_native.PlannerNativeCase.test_native_correction_uses_recorded_owner_answers_and_questions (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065746, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_native_correction_uses_recorded_owner_answers_and_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_other_native_roles_keep_their_declarations", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_other_native_roles_keep_their_declarations
passed tests.test_planner_native.PlannerNativeCase.test_other_native_roles_keep_their_declarations (0.010s)
running tests.test_planner_native.PlannerNativeCase.test_planner_correction_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.009504, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_other_native_roles_keep_their_declarations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_planner_correction_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_planner_native.PlannerNativeCase.test_planner_correction_declares_only_its_stage_actions (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008718, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_planner_correction_declares_only_its_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_repeated_unusable_calls_do_not_stop_planning", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_repeated_unusable_calls_do_not_stop_planning
passed tests.test_planner_native.PlannerNativeCase.test_repeated_unusable_calls_do_not_stop_planning (0.045s)
FORGEL_TEST_EVENT {"duration": 0.044543, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_repeated_unusable_calls_do_not_stop_planning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_structured_research_runs_and_unknown_actions_are_rejected", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_structured_research_runs_and_unknown_actions_are_rejected
passed tests.test_planner_native.PlannerNativeCase.test_structured_research_runs_and_unknown_actions_are_rejected (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041873, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_structured_research_runs_and_unknown_actions_are_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_the_planner_asks_several_questions_natively_and_resumes", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_the_planner_asks_several_questions_natively_and_resumes
passed tests.test_planner_native.PlannerNativeCase.test_the_planner_asks_several_questions_natively_and_resumes (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062852, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_the_planner_asks_several_questions_natively_and_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner_native.PlannerNativeCase.test_the_planner_declares_only_its_stage_actions_natively", "type": "test_start"}
running tests.test_planner_native.PlannerNativeCase.test_the_planner_declares_only_its_stage_actions_natively
passed tests.test_planner_native.PlannerNativeCase.test_the_planner_declares_only_its_stage_actions_natively (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029214, "status": "passed", "test": "tests.test_planner_native.PlannerNativeCase.test_the_planner_declares_only_its_stage_actions_natively", "type": "test_finish"}
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_declares_only_its_stage_actions (0.009s)
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_invalid_disallowed_and_repeated_calls_continue_to_judgment
FORGEL_TEST_EVENT {"duration": 0.00887, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_declares_only_its_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_invalid_disallowed_and_repeated_calls_continue_to_judgment", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_invalid_disallowed_and_repeated_calls_continue_to_judgment (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020254, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_invalid_disallowed_and_repeated_calls_continue_to_judgment", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_calls_run_in_order_and_match_the_text_path", "type": "test_start"}
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_calls_run_in_order_and_match_the_text_path
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_calls_run_in_order_and_match_the_text_path (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016702, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_calls_run_in_order_and_match_the_text_path", "type": "test_finish"}
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_action_syntax_in_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_action_syntax_in_text", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_action_syntax_in_text (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013059, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_action_syntax_in_text", "type": "test_finish"}
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_fixed_json_review_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_fixed_json_review_text", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_fixed_json_review_text (0.013s)
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_rejects_an_ambiguity_closed_by_assumption
FORGEL_TEST_EVENT {"duration": 0.013189, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_does_not_accept_fixed_json_review_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_rejects_an_ambiguity_closed_by_assumption", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_rejects_an_ambiguity_closed_by_assumption (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014408, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_rejects_an_ambiguity_closed_by_assumption", "type": "test_finish"}
running tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_sees_all_recorded_owner_questions_and_answers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_sees_all_recorded_owner_questions_and_answers", "type": "test_start"}
passed tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_sees_all_recorded_owner_questions_and_answers (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016781, "status": "passed", "test": "tests.test_specs_native.ReleaseRequirementsGateNativeTest.test_native_gate_sees_all_recorded_owner_questions_and_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions
passed tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008038, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_declares_only_its_stage_actions", "type": "test_finish"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013676, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_native_request_offers_the_declared_actions_and_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls
passed tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls (0.021s)
running tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations
FORGEL_TEST_EVENT {"duration": 0.020947, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_no_counter_interrupts_repeated_unusable_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008323, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_other_roles_keep_their_stage_declarations", "type": "test_finish"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back (0.015s)
running tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist
FORGEL_TEST_EVENT {"duration": 0.014927, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_structured_calls_run_in_order_with_results_fed_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013886, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_actions_are_not_executed_when_native_tools_exist", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification", "type": "test_start"}
running tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification
passed tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification (0.018s)
running tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results
FORGEL_TEST_EVENT {"duration": 0.018447, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_text_fallback_produces_the_same_specification", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results", "type": "test_start"}
passed tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014438, "status": "passed", "test": "tests.test_specs_native.RequirementsWriterNativeTest.test_unknown_action_and_unusable_inputs_become_failure_results", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_free_text_undeclared_action_object_names_the_offered_actions", "type": "test_start"}
running tests.test_product.ProductNativeToolTest.test_a_free_text_undeclared_action_object_names_the_offered_actions
passed tests.test_product.ProductNativeToolTest.test_a_free_text_undeclared_action_object_names_the_offered_actions (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013438, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_free_text_undeclared_action_object_names_the_offered_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_contradiction_records_one_question_with_options", "type": "test_start"}
running tests.test_product.ProductNativeToolTest.test_a_native_contradiction_records_one_question_with_options
passed tests.test_product.ProductNativeToolTest.test_a_native_contradiction_records_one_question_with_options (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013158, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_contradiction_records_one_question_with_options", "type": "test_finish"}
running tests.test_product.ProductNativeToolTest.test_a_native_explicit_replacement_is_recorded_without_a_question
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_explicit_replacement_is_recorded_without_a_question", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_native_explicit_replacement_is_recorded_without_a_question (0.013s)
running tests.test_product.ProductNativeToolTest.test_a_native_product_update_records_the_same_state_as_free_text
FORGEL_TEST_EVENT {"duration": 0.013038, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_explicit_replacement_is_recorded_without_a_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_product_update_records_the_same_state_as_free_text", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_native_product_update_records_the_same_state_as_free_text (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022033, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_product_update_records_the_same_state_as_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_one_release_matches_the_free_text_path", "type": "test_start"}
running tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_one_release_matches_the_free_text_path
passed tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_one_release_matches_the_free_text_path (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022371, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_one_release_matches_the_free_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_several_releases_records_the_roadmap", "type": "test_start"}
running tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_several_releases_records_the_roadmap
passed tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_several_releases_records_the_roadmap (0.022s)
running tests.test_product.ProductNativeToolTest.test_a_native_update_cannot_rewrite_an_existing_decision
FORGEL_TEST_EVENT {"duration": 0.022305, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_sizing_as_several_releases_records_the_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_native_update_cannot_rewrite_an_existing_decision", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_native_update_cannot_rewrite_an_existing_decision (0.014s)
running tests.test_product.ProductNativeToolTest.test_a_service_without_tool_support_uses_structured_action_objects
FORGEL_TEST_EVENT {"duration": 0.014177, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_native_update_cannot_rewrite_an_existing_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_a_service_without_tool_support_uses_structured_action_objects", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_a_service_without_tool_support_uses_structured_action_objects (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029073, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_a_service_without_tool_support_uses_structured_action_objects", "type": "test_finish"}
running tests.test_product.ProductNativeToolTest.test_an_unoffered_or_unusable_call_is_reported_with_the_offered_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_an_unoffered_or_unusable_call_is_reported_with_the_offered_actions", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_an_unoffered_or_unusable_call_is_reported_with_the_offered_actions (0.013s)
running tests.test_product.ProductNativeToolTest.test_every_research_action_is_carried_out_natively_in_order
FORGEL_TEST_EVENT {"duration": 0.013253, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_an_unoffered_or_unusable_call_is_reported_with_the_offered_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_every_research_action_is_carried_out_natively_in_order", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_every_research_action_is_carried_out_natively_in_order (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016728, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_every_research_action_is_carried_out_natively_in_order", "type": "test_finish"}
running tests.test_product.ProductNativeToolTest.test_repeated_calls_continue_without_a_counter_until_the_model_decides
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_repeated_calls_continue_without_a_counter_until_the_model_decides", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_repeated_calls_continue_without_a_counter_until_the_model_decides (0.065s)
running tests.test_product.ProductNativeToolTest.test_the_offered_actions_are_the_product_stage_actions
FORGEL_TEST_EVENT {"duration": 0.065275, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_repeated_calls_continue_without_a_counter_until_the_model_decides", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductNativeToolTest.test_the_offered_actions_are_the_product_stage_actions", "type": "test_start"}
passed tests.test_product.ProductNativeToolTest.test_the_offered_actions_are_the_product_stage_actions (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017705, "status": "passed", "test": "tests.test_product.ProductNativeToolTest.test_the_offered_actions_are_the_product_stage_actions", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_compact_request_is_sized_as_one_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_compact_request_is_sized_as_one_release", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_compact_request_is_sized_as_one_release (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013447, "status": "passed", "test": "tests.test_product.ProductTest.test_a_compact_request_is_sized_as_one_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_contradiction_returns_a_question_and_keeps_the_list", "type": "test_start"}
running tests.test_product.ProductTest.test_a_contradiction_returns_a_question_and_keeps_the_list
passed tests.test_product.ProductTest.test_a_contradiction_returns_a_question_and_keeps_the_list (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012441, "status": "passed", "test": "tests.test_product.ProductTest.test_a_contradiction_returns_a_question_and_keeps_the_list", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_large_product_block_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_large_product_block_is_delivered_whole", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_large_product_block_is_delivered_whole (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009453, "status": "passed", "test": "tests.test_product.ProductTest.test_a_large_product_block_is_delivered_whole", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_later_release_has_its_own_bounded_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_later_release_has_its_own_bounded_scope", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_later_release_has_its_own_bounded_scope (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012814, "status": "passed", "test": "tests.test_product.ProductTest.test_a_later_release_has_its_own_bounded_scope", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_one_release_request_has_no_bounded_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_one_release_request_has_no_bounded_scope", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_one_release_request_has_no_bounded_scope (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012902, "status": "passed", "test": "tests.test_product.ProductTest.test_a_one_release_request_has_no_bounded_scope", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_one_release_request_records_no_later_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_one_release_request_records_no_later_release", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_one_release_request_records_no_later_release (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012644, "status": "passed", "test": "tests.test_product.ProductTest.test_a_one_release_request_records_no_later_release", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_recorded_split_sizing_reaches_the_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_recorded_split_sizing_reaches_the_roadmap", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_recorded_split_sizing_reaches_the_roadmap (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009552, "status": "passed", "test": "tests.test_product.ProductTest.test_a_recorded_split_sizing_reaches_the_roadmap", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_replacement_keeps_history_and_binds_only_the_new_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_replacement_keeps_history_and_binds_only_the_new_decision", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_replacement_keeps_history_and_binds_only_the_new_decision (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013355, "status": "passed", "test": "tests.test_product.ProductTest.test_a_replacement_keeps_history_and_binds_only_the_new_decision", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_request_that_needs_several_iterations_names_its_later_releases
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_request_that_needs_several_iterations_names_its_later_releases", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_request_that_needs_several_iterations_names_its_later_releases (0.013s)
FORGEL_TEST_EVENT {"duration": 0.01273, "status": "passed", "test": "tests.test_product.ProductTest.test_a_request_that_needs_several_iterations_names_its_later_releases", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_sized_request_keeps_its_sizing_until_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_sized_request_keeps_its_sizing_until_asked_again", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_sized_request_keeps_its_sizing_until_asked_again (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016641, "status": "passed", "test": "tests.test_product.ProductTest.test_a_sized_request_keeps_its_sizing_until_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_sizing_of_another_request_has_no_bounded_scope", "type": "test_start"}
running tests.test_product.ProductTest.test_a_sizing_of_another_request_has_no_bounded_scope
passed tests.test_product.ProductTest.test_a_sizing_of_another_request_has_no_bounded_scope (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013918, "status": "passed", "test": "tests.test_product.ProductTest.test_a_sizing_of_another_request_has_no_bounded_scope", "type": "test_finish"}
running tests.test_product.ProductTest.test_a_split_request_has_a_bounded_scope_per_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_split_request_has_a_bounded_scope_per_release", "type": "test_start"}
passed tests.test_product.ProductTest.test_a_split_request_has_a_bounded_scope_per_release (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013426, "status": "passed", "test": "tests.test_product.ProductTest.test_a_split_request_has_a_bounded_scope_per_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_a_split_request_records_its_later_releases_on_the_roadmap", "type": "test_start"}
running tests.test_product.ProductTest.test_a_split_request_records_its_later_releases_on_the_roadmap
passed tests.test_product.ProductTest.test_a_split_request_records_its_later_releases_on_the_roadmap (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013475, "status": "passed", "test": "tests.test_product.ProductTest.test_a_split_request_records_its_later_releases_on_the_roadmap", "type": "test_finish"}
running tests.test_product.ProductTest.test_an_explicit_owner_change_may_correct_a_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_an_explicit_owner_change_may_correct_a_decision", "type": "test_start"}
passed tests.test_product.ProductTest.test_an_explicit_owner_change_may_correct_a_decision (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013933, "status": "passed", "test": "tests.test_product.ProductTest.test_an_explicit_owner_change_may_correct_a_decision", "type": "test_finish"}
running tests.test_product.ProductTest.test_each_split_request_keeps_its_own_recorded_releases
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_each_split_request_keeps_its_own_recorded_releases", "type": "test_start"}
passed tests.test_product.ProductTest.test_each_split_request_keeps_its_own_recorded_releases (0.017s)
FORGEL_TEST_EVENT {"duration": 0.01711, "status": "passed", "test": "tests.test_product.ProductTest.test_each_split_request_keeps_its_own_recorded_releases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_every_part_of_a_split_request_belongs_to_one_release", "type": "test_start"}
running tests.test_product.ProductTest.test_every_part_of_a_split_request_belongs_to_one_release
passed tests.test_product.ProductTest.test_every_part_of_a_split_request_belongs_to_one_release (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013534, "status": "passed", "test": "tests.test_product.ProductTest.test_every_part_of_a_split_request_belongs_to_one_release", "type": "test_finish"}
running tests.test_product.ProductTest.test_project_creation_seeds_the_product
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_project_creation_seeds_the_product", "type": "test_start"}
passed tests.test_product.ProductTest.test_project_creation_seeds_the_product (0.009s)
running tests.test_product.ProductTest.test_resizing_a_split_request_as_one_release_clears_it
FORGEL_TEST_EVENT {"duration": 0.008744, "status": "passed", "test": "tests.test_product.ProductTest.test_project_creation_seeds_the_product", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_resizing_a_split_request_as_one_release_clears_it", "type": "test_start"}
passed tests.test_product.ProductTest.test_resizing_a_split_request_as_one_release_clears_it (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016506, "status": "passed", "test": "tests.test_product.ProductTest.test_resizing_a_split_request_as_one_release_clears_it", "type": "test_finish"}
running tests.test_product.ProductTest.test_several_unrelated_compact_features_stay_one_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_several_unrelated_compact_features_stay_one_release", "type": "test_start"}
passed tests.test_product.ProductTest.test_several_unrelated_compact_features_stay_one_release (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013304, "status": "passed", "test": "tests.test_product.ProductTest.test_several_unrelated_compact_features_stay_one_release", "type": "test_finish"}
running tests.test_product.ProductTest.test_sizing_the_same_request_again_keeps_one_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_sizing_the_same_request_again_keeps_one_record", "type": "test_start"}
passed tests.test_product.ProductTest.test_sizing_the_same_request_again_keeps_one_record (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017982, "status": "passed", "test": "tests.test_product.ProductTest.test_sizing_the_same_request_again_keeps_one_record", "type": "test_finish"}
running tests.test_product.ProductTest.test_the_bounded_scope_reads_the_current_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_bounded_scope_reads_the_current_roadmap", "type": "test_start"}
passed tests.test_product.ProductTest.test_the_bounded_scope_reads_the_current_roadmap (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014766, "status": "passed", "test": "tests.test_product.ProductTest.test_the_bounded_scope_reads_the_current_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_agent_appends_a_new_decision", "type": "test_start"}
running tests.test_product.ProductTest.test_the_product_agent_appends_a_new_decision
passed tests.test_product.ProductTest.test_the_product_agent_appends_a_new_decision (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014418, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_agent_appends_a_new_decision", "type": "test_finish"}
running tests.test_product.ProductTest.test_the_product_agent_cannot_change_a_recorded_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_agent_cannot_change_a_recorded_release", "type": "test_start"}
passed tests.test_product.ProductTest.test_the_product_agent_cannot_change_a_recorded_release (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018941, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_agent_cannot_change_a_recorded_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_agent_cannot_rewrite_history", "type": "test_start"}
running tests.test_product.ProductTest.test_the_product_agent_cannot_rewrite_history
passed tests.test_product.ProductTest.test_the_product_agent_cannot_rewrite_history (0.015s)
FORGEL_TEST_EVENT {"duration": 0.01504, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_agent_cannot_rewrite_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_description_shows_the_recorded_releases", "type": "test_start"}
running tests.test_product.ProductTest.test_the_product_description_shows_the_recorded_releases
passed tests.test_product.ProductTest.test_the_product_description_shows_the_recorded_releases (0.014s)
FORGEL_TEST_EVENT {"duration": 0.0136, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_description_shows_the_recorded_releases", "type": "test_finish"}
running tests.test_product.ProductTest.test_the_product_is_one_description_with_binding_decisions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_product_is_one_description_with_binding_decisions", "type": "test_start"}
passed tests.test_product.ProductTest.test_the_product_is_one_description_with_binding_decisions (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009001, "status": "passed", "test": "tests.test_product.ProductTest.test_the_product_is_one_description_with_binding_decisions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_recorded_releases_survive_reopening_the_project", "type": "test_start"}
running tests.test_product.ProductTest.test_the_recorded_releases_survive_reopening_the_project
passed tests.test_product.ProductTest.test_the_recorded_releases_survive_reopening_the_project (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014283, "status": "passed", "test": "tests.test_product.ProductTest.test_the_recorded_releases_survive_reopening_the_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_sizer_reads_the_project_before_deciding", "type": "test_start"}
running tests.test_product.ProductTest.test_the_sizer_reads_the_project_before_deciding
passed tests.test_product.ProductTest.test_the_sizer_reads_the_project_before_deciding (0.016s)
running tests.test_product.ProductTest.test_the_sizer_reads_the_public_web_before_deciding
FORGEL_TEST_EVENT {"duration": 0.016287, "status": "passed", "test": "tests.test_product.ProductTest.test_the_sizer_reads_the_project_before_deciding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_product.ProductTest.test_the_sizer_reads_the_public_web_before_deciding", "type": "test_start"}
passed tests.test_product.ProductTest.test_the_sizer_reads_the_public_web_before_deciding (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015051, "status": "passed", "test": "tests.test_product.ProductTest.test_the_sizer_reads_the_public_web_before_deciding", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path (0.026s)
FORGEL_TEST_EVENT {"duration": 0.026088, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available
passed tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022642, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023208, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021885, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.026604, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_finish"}
passed tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively (0.027s)
running tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023416, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020535, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023526, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome
passed tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome (0.047s)
FORGEL_TEST_EVENT {"duration": 0.047496, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021954, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat
passed tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat (0.048s)
FORGEL_TEST_EVENT {"duration": 0.047552, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped
passed tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped (0.127s)
FORGEL_TEST_EVENT {"duration": 0.126504, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model (0.027s)
FORGEL_TEST_EVENT {"duration": 0.026816, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023434, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021056, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_declaration_offers_only_adoption_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_declaration_offers_only_adoption_stage_actions", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_declaration_offers_only_adoption_stage_actions (0.001s)
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_and_text_paths_reach_the_same_choice
FORGEL_TEST_EVENT {"duration": 0.000666, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_declaration_offers_only_adoption_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_and_text_paths_reach_the_same_choice", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_and_text_paths_reach_the_same_choice (0.003s)
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_call_is_executed_and_free_text_is_ignored
FORGEL_TEST_EVENT {"duration": 0.002508, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_and_text_paths_reach_the_same_choice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_call_is_executed_and_free_text_is_ignored", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_call_is_executed_and_free_text_is_ignored (0.002s)
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again
FORGEL_TEST_EVENT {"duration": 0.002114, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_call_is_executed_and_free_text_is_ignored", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again (0.002s)
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_no_counter_stops_repeated_unusable_native_answers
FORGEL_TEST_EVENT {"duration": 0.002029, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_no_counter_stops_repeated_unusable_native_answers (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002376, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_out_of_stage_and_invalid_calls_are_rejected_then_corrected", "type": "test_start"}
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_out_of_stage_and_invalid_calls_are_rejected_then_corrected
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_out_of_stage_and_invalid_calls_are_rejected_then_corrected (0.002s)
running tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_text_path_for_a_service_without_native_support
FORGEL_TEST_EVENT {"duration": 0.002361, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_out_of_stage_and_invalid_calls_are_rejected_then_corrected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_text_path_for_a_service_without_native_support (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002091, "status": "passed", "test": "tests.test_adoption_init_dependency_native.AdoptionNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_declaration_offers_only_dependency_stage_actions", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_declaration_offers_only_dependency_stage_actions
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_declaration_offers_only_dependency_stage_actions (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009632, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_declaration_offers_only_dependency_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_and_text_paths_execute_the_same_stage_action", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_and_text_paths_execute_the_same_stage_action
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_and_text_paths_execute_the_same_stage_action (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013563, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_and_text_paths_execute_the_same_stage_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_calls_run_in_order_and_report_the_decision", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_calls_run_in_order_and_report_the_decision
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_calls_run_in_order_and_report_the_decision (0.017s)
FORGEL_TEST_EVENT {"duration": 0.01678, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_calls_run_in_order_and_report_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_service_markup_and_fixed_text_are_asked_again
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_service_markup_and_fixed_text_are_asked_again (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024946, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_no_counter_stops_repeated_unusable_native_answers
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_no_counter_stops_repeated_unusable_native_answers (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057808, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020192, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_scout_decision_is_recorded_on_both_paths
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_scout_decision_is_recorded_on_both_paths", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_scout_decision_is_recorded_on_both_paths (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013334, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_scout_decision_is_recorded_on_both_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_start"}
running tests.test_adoption_init_dependency_native.DependencyNativeTest.test_text_path_for_a_service_without_native_support
passed tests.test_adoption_init_dependency_native.DependencyNativeTest.test_text_path_for_a_service_without_native_support (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012313, "status": "passed", "test": "tests.test_adoption_init_dependency_native.DependencyNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000262, "status": "passed", "test": "tests.test_adoption_init_dependency_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_declaration_offers_only_repository_init_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_declaration_offers_only_repository_init_stage_actions", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_declaration_offers_only_repository_init_stage_actions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000648, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_declaration_offers_only_repository_init_stage_actions", "type": "test_finish"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_and_text_paths_reach_the_same_test_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_and_text_paths_reach_the_same_test_gate", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_and_text_paths_reach_the_same_test_gate (0.263s)
FORGEL_TEST_EVENT {"duration": 0.263402, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_and_text_paths_reach_the_same_test_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_calls_run_in_order_and_report_the_test_gate", "type": "test_start"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_calls_run_in_order_and_report_the_test_gate
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_calls_run_in_order_and_report_the_test_gate (0.123s)
FORGEL_TEST_EVENT {"duration": 0.123234, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_calls_run_in_order_and_report_the_test_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_start"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_service_markup_and_fixed_text_are_asked_again
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_service_markup_and_fixed_text_are_asked_again (0.110s)
FORGEL_TEST_EVENT {"duration": 0.109604, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_start"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_no_counter_stops_repeated_unusable_native_answers
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_no_counter_stops_repeated_unusable_native_answers (0.106s)
FORGEL_TEST_EVENT {"duration": 0.106429, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed", "type": "test_start"}
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed (0.001s)
running tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_text_path_for_a_service_without_native_support
FORGEL_TEST_EVENT {"duration": 0.001135, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_out_of_stage_and_invalid_calls_are_not_executed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_start"}
passed tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_text_path_for_a_service_without_native_support (0.106s)
FORGEL_TEST_EVENT {"duration": 0.106422, "status": "passed", "test": "tests.test_adoption_init_dependency_native.RepoInitNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_finish"}
running tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_a_removed_native_declaration_turns_the_check_red
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_a_removed_native_declaration_turns_the_check_red", "type": "test_start"}
passed tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_a_removed_native_declaration_turns_the_check_red (1.593s)
FORGEL_TEST_EVENT {"duration": 1.593168, "status": "passed", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_a_removed_native_declaration_turns_the_check_red", "type": "test_finish"}
running tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_accepting_markup_or_fixed_json_while_native_is_available_is_red
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_accepting_markup_or_fixed_json_while_native_is_available_is_red", "type": "test_start"}
passed tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_accepting_markup_or_fixed_json_while_native_is_available_is_red (1.534s)
FORGEL_TEST_EVENT {"duration": 1.534057, "status": "passed", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_accepting_markup_or_fixed_json_while_native_is_available_is_red", "type": "test_finish"}
running tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_adoption_check_is_green
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_adoption_check_is_green", "type": "test_start"}
passed tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_adoption_check_is_green (3.549s)
FORGEL_TEST_EVENT {"duration": 3.54914, "status": "passed", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_adoption_check_is_green", "type": "test_finish"}
running tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_scenario_is_declared_in_the_e2e_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_scenario_is_declared_in_the_e2e_set", "type": "test_start"}
passed tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_scenario_is_declared_in_the_e2e_set (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003732, "status": "passed", "test": "tests.test_converted_roles_native.ConvertedRolesScenarioTest.test_the_converted_roles_scenario_is_declared_in_the_e2e_set", "type": "test_finish"}

----------------------------------------------------------------------
Ran 128 tests in 10.221s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 128, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
