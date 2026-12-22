# Task QA: Move the watchdog judge and selection agent onto native tool calling

- Task: `20261222184152_move-the-watchdog-judge-and-selection-ag`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2026-12-22T21:00:39+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: fail (exit 1) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=selection_multi_releases,selection_multi_roadmap,selection_release_and_roadmap,selection_criterion_dependency,selection_criterion_continuation,selection_criterion_importance python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_release_session_e2e.py::selection_multi_releases ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::selection_multi_releases", "type": "test_start"}
SCENARIO run_release_session_e2e.py::selection_multi_releases ... passed in 1.147s
SCENARIO run_release_session_e2e.py::selection_multi_roadmap ... started
FORGEL_TEST_EVENT {"duration": 1.147402, "status": "passed", "test": "run_release_session_e2e.py::selection_multi_releases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::selection_multi_roadmap", "type": "test_start"}
SCENARIO run_release_session_e2e.py::selection_multi_roadmap ... passed in 1.490s
SCENARIO run_release_session_e2e.py::selection_release_and_roadmap ... started
FORGEL_TEST_EVENT {"duration": 1.489546, "status": "passed", "test": "run_release_session_e2e.py::selection_multi_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::selection_release_and_roadmap", "type": "test_start"}
SCENARIO run_release_session_e2e.py::selection_release_and_roadmap ... passed in 1.578s
FORGEL_TEST_EVENT {"duration": 1.57828, "status": "passed", "test": "run_release_session_e2e.py::selection_release_and_roadmap", "type": "test_finish"}
SCENARIO run_release_session_e2e.py::selection_criterion_dependency ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::selection_criterion_dependency", "type": "test_start"}
SCENARIO run_release_session_e2e.py::selection_criterion_dependency ... passed in 1.223s
SCENARIO run_release_session_e2e.py::selection_criterion_continuation ... started
FORGEL_TEST_EVENT {"duration": 1.223088, "status": "passed", "test": "run_release_session_e2e.py::selection_criterion_dependency", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::selection_criterion_continuation", "type": "test_start"}
SCENARIO run_release_session_e2e.py::selection_criterion_continuation ... passed in 3.298s
SCENARIO run_release_session_e2e.py::selection_criterion_importance ... started
FORGEL_TEST_EVENT {"duration": 3.29754, "status": "passed", "test": "run_release_session_e2e.py::selection_criterion_continuation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::selection_criterion_importance", "type": "test_start"}
SCENARIO run_release_session_e2e.py::selection_criterion_importance ... passed in 1.585s
FORGEL_TEST_EVENT {"duration": 1.585019, "status": "passed", "test": "run_release_session_e2e.py::selection_criterion_importance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::selection_criterion_importance", "type": "test_start"}
SCENARIO run_release_session_e2e.py::selection_criterion_importance ... started
SCENARIO run_release_session_e2e.py::selection_criterion_importance ... passed in 1.326s
SCENARIO run_release_session_e2e.py::selection_criterion_continuation ... started
FORGEL_TEST_EVENT {"duration": 1.326054, "status": "passed", "test": "run_release_session_e2e.py::selection_criterion_importance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::selection_criterion_continuation", "type": "test_start"}
SCENARIO run_release_session_e2e.py::selection_criterion_continuation ... passed in 1.962s
FORGEL_TEST_EVENT {"duration": 1.961611, "status": "passed", "test": "run_release_session_e2e.py::selection_criterion_continuation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::selection_criterion_dependency", "type": "test_start"}
SCENARIO run_release_session_e2e.py::selection_criterion_dependency ... started
SCENARIO run_release_session_e2e.py::selection_criterion_dependency ... passed in 1.177s
SCENARIO run_release_session_e2e.py::selection_release_and_roadmap ... started
FORGEL_TEST_EVENT {"duration": 1.177072, "status": "passed", "test": "run_release_session_e2e.py::selection_criterion_dependency", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::selection_release_and_roadmap", "type": "test_start"}
SCENARIO run_release_session_e2e.py::selection_release_and_roadmap ... passed in 1.713s
FORGEL_TEST_EVENT {"duration": 1.71283, "status": "passed", "test": "run_release_session_e2e.py::selection_release_and_roadmap", "type": "test_finish"}
SCENARIO run_release_session_e2e.py::selection_multi_roadmap ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::selection_multi_roadmap", "type": "test_start"}
SCENARIO run_release_session_e2e.py::selection_multi_roadmap ... passed in 1.814s
SCENARIO run_release_session_e2e.py::selection_multi_releases ... started
FORGEL_TEST_EVENT {"duration": 1.814068, "status": "passed", "test": "run_release_session_e2e.py::selection_multi_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::selection_multi_releases", "type": "test_start"}
SCENARIO run_release_session_e2e.py::selection_multi_releases ... passed in 3.400s
FORGEL_TEST_EVENT {"duration": 3.399671, "status": "passed", "test": "run_release_session_e2e.py::selection_multi_releases", "type": "test_finish"}
=== RELEASE SESSION E2E ===
PASS with several pending planned releases, the selection agent chooses and the earliest in queue order becomes the active release [every checked fact holds; chosen First pending release by queue order]
PASS with several unplanned roadmap entries, the selection agent chooses one and only that entry becomes the active release [every checked fact holds]
PASS with a pending release and a roadmap entry both offered, the selection agent chooses the dependency-free roadmap entry and it becomes the active release with its description planned [every checked fact holds]
PASS among candidates the criterion 'dependency-free' selects 'Independent candidate' as the active release [the selection record shows dependency-free choosing Independent candidate; 'Dependent candidate' is planned and 'Independent candidate' is running; selection-agent requests: 1]
PASS among candidates the criterion 'direct continuation' selects 'Continuation candidate' as the active release [the selection record shows direct continuation choosing Continuation candidate; 'Unrelated candidate' is planned and 'Continuation candidate' is running; selection-agent requests: 1]
PASS among candidates the criterion 'importance' selects 'High importance candidate' as the active release [the selection record shows importance choosing High importance candidate; 'Low importance candidate' is planned and 'High importance candidate' is running; selection-agent requests: 1]
PASS selection_multi_releases: repeated in another order gives the same outcome [first run: {'exit': 0, 'selection_source': 'model', 'selection_criterion': 'queue order', 'chosen_title': 'First pending release', 'statuses': {'First pending release': 'running', 'Second pending release': 'planned'}, 'selection_agent_prompts': 1, 'criteria_in_order': True}; repeated run: {'exit': 0, 'selection_source': 'model', 'selection_criterion': 'queue order', 'chosen_title': 'First pending release', 'statuses': {'First pending release': 'running', 'Second pending release': 'planned'}, 'selection_agent_prompts': 1, 'criteria_in_order': True}]
PASS selection_multi_roadmap: repeated in another order gives the same outcome [first run: {'exit': 0, 'selection_source': 'model', 'selection_criterion': 'queue order', 'chosen_title': 'First roadmap entry', 'active_title': 'First roadmap entry', 'active_request': 'First roadmap entry functionality.', 'roadmap_after': ['Second roadmap entry'], 'selection_agent_prompts': 1}; repeated run: {'exit': 0, 'selection_source': 'model', 'selection_criterion': 'queue order', 'chosen_title': 'First roadmap entry', 'active_title': 'First roadmap entry', 'active_request': 'First roadmap entry functionality.', 'roadmap_after': ['Second roadmap entry'], 'selection_agent_prompts': 1}]
PASS selection_release_and_roadmap: repeated in another order gives the same outcome [first run: {'exit': 0, 'selection_source': 'model', 'selection_criterion': 'dependency-free', 'chosen_kind': 'roadmap_entry', 'chosen_title': 'Roadmap piece', 'active_title': 'Roadmap piece', 'active_request': 'The roadmap piece reaches the planner and shapes its plan.', 'dependent_status': 'planned', 'roadmap_after': [], 'planner_got_description': True, 'planning_reflects_description': True}; repeated run: {'exit': 0, 'selection_source': 'model', 'selection_criterion': 'dependency-free', 'chosen_kind': 'roadmap_entry', 'chosen_title': 'Roadmap piece', 'active_title': 'Roadmap piece', 'active_request': 'The roadmap piece reaches the planner and shapes its plan.', 'dependent_status': 'planned', 'roadmap_after': [], 'planner_got_description': True, 'planning_reflects_description': True}]
PASS selection_criterion_dependency: repeated in another order gives the same outcome [first run: {'exit': 0, 'selection_source': 'model', 'selection_criterion': 'dependency-free', 'chosen_title': 'Independent candidate', 'statuses': {'Dependent candidate': 'planned', 'Independent candidate': 'running'}, 'selection_agent_prompts': 1}; repeated run: {'exit': 0, 'selection_source': 'model', 'selection_criterion': 'dependency-free', 'chosen_title': 'Independent candidate', 'statuses': {'Dependent candidate': 'planned', 'Independent candidate': 'running'}, 'selection_agent_prompts': 1}]
PASS selection_criterion_continuation: repeated in another order gives the same outcome [first run: {'exit': 0, 'selection_source': 'model', 'selection_criterion': 'direct continuation', 'chosen_title': 'Continuation candidate', 'statuses': {'Unrelated candidate': 'planned', 'Continuation candidate': 'running'}, 'selection_agent_prompts': 1}; repeated run: {'exit': 0, 'selection_source': 'model', 'selection_criterion': 'direct continuation', 'chosen_title': 'Continuation candidate', 'statuses': {'Unrelated candidate': 'planned', 'Continuation candidate': 'running'}, 'selection_agent_prompts': 1}]
PASS selection_criterion_importance: repeated in another order gives the same outcome [first run: {'exit': 0, 'selection_source': 'model', 'selection_criterion': 'importance', 'chosen_title': 'High importance candidate', 'statuses': {'Low importance candidate': 'planned', 'High importance candidate': 'running'}, 'selection_agent_prompts': 1}; repeated run: {'exit': 0, 'selection_source': 'model', 'selection_criterion': 'importance', 'chosen_title': 'High importance candidate', 'statuses': {'Low importance candidate': 'planned', 'High importance candidate': 'running'}, 'selection_agent_prompts': 1}]
PASS state reset: every scenario starts from a fresh project state and the reset stays proportionate [the scenarios ran 6 time(s) in two orders taking 21.7s and their fresh-state reset took 7.01s (limit 16.28s)]
PASS release session e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 12, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_watchdog_selection_native tests.test_next_release_selection tests.test_watchdog tests.test_release_selection_gate
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_watchdog_selection_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force
passed tests.test_watchdog_selection_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force (0.001s)
running tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_a_fallback_to_free_text_while_native_is_available_is_red
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000814, "status": "passed", "test": "tests.test_watchdog_selection_native.ExistingNativeRolesUnchangedTest.test_existing_native_declarations_stay_in_force", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_a_fallback_to_free_text_while_native_is_available_is_red", "type": "test_start"}
passed tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_a_fallback_to_free_text_while_native_is_available_is_red (1.207s)
FORGEL_TEST_EVENT {"duration": 1.207049, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_a_fallback_to_free_text_while_native_is_available_is_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_the_selection_scenario_is_declared_in_the_e2e_set", "type": "test_start"}
running tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_the_selection_scenario_is_declared_in_the_e2e_set
passed tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_the_selection_scenario_is_declared_in_the_e2e_set (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004275, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeScenarioTest.test_the_selection_scenario_is_declared_in_the_e2e_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_declaration_offers_only_selection_stage_actions", "type": "test_start"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_declaration_offers_only_selection_stage_actions
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_declaration_offers_only_selection_stage_actions (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011651, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_declaration_offers_only_selection_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_native_and_text_paths_record_the_same_selection", "type": "test_start"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_native_and_text_paths_record_the_same_selection
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_native_and_text_paths_record_the_same_selection (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038862, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_native_and_text_paths_record_the_same_selection", "type": "test_finish"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_native_call_is_executed_and_free_text_is_ignored
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_native_call_is_executed_and_free_text_is_ignored", "type": "test_start"}
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_native_call_is_executed_and_free_text_is_ignored (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020151, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_native_call_is_executed_and_free_text_is_ignored", "type": "test_finish"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_start"}
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019831, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_native_service_markup_and_fixed_text_are_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_start"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_no_counter_stops_repeated_unusable_native_answers
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_no_counter_stops_repeated_unusable_native_answers (0.029s)
FORGEL_TEST_EVENT {"duration": 0.028609, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_no_counter_stops_repeated_unusable_native_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_out_of_stage_action_is_answered_back_and_never_executed", "type": "test_start"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_out_of_stage_action_is_answered_back_and_never_executed
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_out_of_stage_action_is_answered_back_and_never_executed (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021186, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_out_of_stage_action_is_answered_back_and_never_executed", "type": "test_finish"}
running tests.test_watchdog_selection_native.SelectionNativeTest.test_text_answers_without_a_usable_choice_are_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_text_answers_without_a_usable_choice_are_asked_again", "type": "test_start"}
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_text_answers_without_a_usable_choice_are_asked_again (0.025s)
running tests.test_watchdog_selection_native.SelectionNativeTest.test_text_path_for_a_service_without_native_support
FORGEL_TEST_EVENT {"duration": 0.025022, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_text_answers_without_a_usable_choice_are_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_start"}
passed tests.test_watchdog_selection_native.SelectionNativeTest.test_text_path_for_a_service_without_native_support (0.027s)
FORGEL_TEST_EVENT {"duration": 0.02679, "status": "passed", "test": "tests.test_watchdog_selection_native.SelectionNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_declaration_offers_only_judge_stage_actions", "type": "test_start"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_declaration_offers_only_judge_stage_actions
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_declaration_offers_only_judge_stage_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000278, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_declaration_offers_only_judge_stage_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_alive_verdict_keeps_its_meaning", "type": "test_start"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_alive_verdict_keeps_its_meaning
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_alive_verdict_keeps_its_meaning (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000641, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_alive_verdict_keeps_its_meaning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_verdict_action_states_the_verdict_unchanged", "type": "test_start"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_verdict_action_states_the_verdict_unchanged
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_verdict_action_states_the_verdict_unchanged (0.001s)
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_no_counter_stops_repeated_unusable_native_replies
FORGEL_TEST_EVENT {"duration": 0.000636, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_native_verdict_action_states_the_verdict_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_no_counter_stops_repeated_unusable_native_replies", "type": "test_start"}
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_no_counter_stops_repeated_unusable_native_replies (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004342, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_no_counter_stops_repeated_unusable_native_replies", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_out_of_stage_and_invalid_calls_are_answered_back", "type": "test_start"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_out_of_stage_and_invalid_calls_are_answered_back
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_out_of_stage_and_invalid_calls_are_answered_back (0.001s)
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_repeated_text_answers_without_a_verdict_never_stop_a_command
FORGEL_TEST_EVENT {"duration": 0.001191, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_out_of_stage_and_invalid_calls_are_answered_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_repeated_text_answers_without_a_verdict_never_stop_a_command", "type": "test_start"}
failed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_repeated_text_answers_without_a_verdict_never_stop_a_command (0.896s)
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_markup_or_fixed_json_is_not_accepted_as_a_verdict
FORGEL_TEST_EVENT {"duration": 0.895802, "status": "failed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_repeated_text_answers_without_a_verdict_never_stop_a_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_markup_or_fixed_json_is_not_accepted_as_a_verdict", "type": "test_start"}
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_markup_or_fixed_json_is_not_accepted_as_a_verdict (0.001s)
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_path_for_a_service_without_native_support
FORGEL_TEST_EVENT {"duration": 0.00115, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_markup_or_fixed_json_is_not_accepted_as_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_start"}
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_path_for_a_service_without_native_support (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000288, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_text_path_for_a_service_without_native_support", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_the_converted_judge_stopped_a_hung_command", "type": "test_start"}
running tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_the_converted_judge_stopped_a_hung_command
passed tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_the_converted_judge_stopped_a_hung_command (0.420s)
FORGEL_TEST_EVENT {"duration": 0.419652, "status": "passed", "test": "tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_the_converted_judge_stopped_a_hung_command", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_a_choice_outside_the_offered_candidates_is_never_applied
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_a_choice_outside_the_offered_candidates_is_never_applied", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_a_choice_outside_the_offered_candidates_is_never_applied (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019545, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_a_choice_outside_the_offered_candidates_is_never_applied", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_a_roadmap_entry_whose_planning_fails_stays_on_the_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_a_roadmap_entry_whose_planning_fails_stays_on_the_roadmap", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_a_roadmap_entry_whose_planning_fails_stays_on_the_roadmap (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053378, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_a_roadmap_entry_whose_planning_fails_stays_on_the_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_happens_once_and_survives_a_restart", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_happens_once_and_survives_a_restart
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_happens_once_and_survives_a_restart (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084071, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_happens_once_and_survives_a_restart", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_keeps_other_entries_candidates_and_existing_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_keeps_other_entries_candidates_and_existing_tasks", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_keeps_other_entries_candidates_and_existing_tasks (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071435, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_activation_keeps_other_entries_candidates_and_existing_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_activates_a_single_roadmap_entry_on_start", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_activates_a_single_roadmap_entry_on_start
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_activates_a_single_roadmap_entry_on_start (0.106s)
FORGEL_TEST_EVENT {"duration": 0.106031, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_activates_a_single_roadmap_entry_on_start", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selection_runs_after_an_active_release_reaches_its_end
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selection_runs_after_an_active_release_reaches_its_end", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selection_runs_after_an_active_release_reaches_its_end (0.035s)
FORGEL_TEST_EVENT {"duration": 0.034719, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selection_runs_after_an_active_release_reaches_its_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selects_a_single_planned_release_on_start", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selects_a_single_planned_release_on_start
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selects_a_single_planned_release_on_start (0.050s)
FORGEL_TEST_EVENT {"duration": 0.050251, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_selects_a_single_planned_release_on_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_start_selects_nothing_when_no_candidate_exists", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_start_selects_nothing_when_no_candidate_exists
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_start_selects_nothing_when_no_candidate_exists (0.022s)
running tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_starts_no_work_when_the_agent_names_no_offered_candidate
FORGEL_TEST_EVENT {"duration": 0.022187, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_start_selects_nothing_when_no_candidate_exists", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_starts_no_work_when_the_agent_names_no_offered_candidate", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_starts_no_work_when_the_agent_names_no_offered_candidate (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030042, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_daemon_starts_no_work_when_the_agent_names_no_offered_candidate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_no_candidates_selects_nothing_and_starts_no_work", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_no_candidates_selects_nothing_and_starts_no_work
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_no_candidates_selects_nothing_and_starts_no_work (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018394, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_no_candidates_selects_nothing_and_starts_no_work", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_only_pending_planned_releases_and_unplanned_roadmap_entries_are_candidates
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_only_pending_planned_releases_and_unplanned_roadmap_entries_are_candidates", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_only_pending_planned_releases_and_unplanned_roadmap_entries_are_candidates (0.035s)
FORGEL_TEST_EVENT {"duration": 0.034766, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_only_pending_planned_releases_and_unplanned_roadmap_entries_are_candidates", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_process_model_names_the_selection_stage_runner_and_owner", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_process_model_names_the_selection_stage_runner_and_owner
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_process_model_names_the_selection_stage_runner_and_owner (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018792, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_process_model_names_the_selection_stage_runner_and_owner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_recorded_selection_names_the_candidate_and_criterion", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_recorded_selection_names_the_candidate_and_criterion
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_recorded_selection_names_the_candidate_and_criterion (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069097, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_recorded_selection_names_the_candidate_and_criterion", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_several_candidates_use_the_selection_agent_in_priority_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_several_candidates_use_the_selection_agent_in_priority_order", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_several_candidates_use_the_selection_agent_in_priority_order (0.023s)
FORGEL_TEST_EVENT {"duration": 0.02253, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_several_candidates_use_the_selection_agent_in_priority_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_several_never_planned_roadmap_entries_use_the_selection_agent", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_several_never_planned_roadmap_entries_use_the_selection_agent
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_several_never_planned_roadmap_entries_use_the_selection_agent (0.072s)
FORGEL_TEST_EVENT {"duration": 0.071805, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_several_never_planned_roadmap_entries_use_the_selection_agent", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_single_planned_release_is_selected_without_a_model
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_single_planned_release_is_selected_without_a_model", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_single_planned_release_is_selected_without_a_model (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030961, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_single_planned_release_is_selected_without_a_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_single_roadmap_entry_is_activated_and_consumed", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_single_roadmap_entry_is_activated_and_consumed
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_single_roadmap_entry_is_activated_and_consumed (0.090s)
FORGEL_TEST_EVENT {"duration": 0.089517, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_single_roadmap_entry_is_activated_and_consumed", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_active
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_active", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_active (0.027s)
running tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_paused
FORGEL_TEST_EVENT {"duration": 0.026971, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_paused", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_paused (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033361, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_stage_does_not_run_while_a_release_is_paused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_alone_select_nothing", "type": "test_start"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_alone_select_nothing
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_alone_select_nothing (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023003, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_alone_select_nothing", "type": "test_finish"}
running tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_do_not_select_and_are_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_do_not_select_and_are_retried", "type": "test_start"}
passed tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_do_not_select_and_are_retried (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027002, "status": "passed", "test": "tests.test_next_release_selection.NextReleaseSelectionTest.test_unusable_model_answers_do_not_select_and_are_retried", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000687, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.001s)
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
FORGEL_TEST_EVENT {"duration": 0.001132, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00042, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000474, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.755s)
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
FORGEL_TEST_EVENT {"duration": 0.754704, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.247s)
FORGEL_TEST_EVENT {"duration": 0.246607, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005244, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
FORGEL_TEST_EVENT {"duration": 0.000168, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000459, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000939, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000459, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.385s)
FORGEL_TEST_EVENT {"duration": 0.384852, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.418s)
FORGEL_TEST_EVENT {"duration": 0.418082, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.743s)
FORGEL_TEST_EVENT {"duration": 0.743499, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.163s)
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
FORGEL_TEST_EVENT {"duration": 0.162839, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.419s)
FORGEL_TEST_EVENT {"duration": 0.419136, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.773s)
FORGEL_TEST_EVENT {"duration": 0.772856, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.643s)
FORGEL_TEST_EVENT {"duration": 0.642868, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked (0.467s)
FORGEL_TEST_EVENT {"duration": 0.467086, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (1.090s)
FORGEL_TEST_EVENT {"duration": 1.090127, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.745s)
FORGEL_TEST_EVENT {"duration": 0.744628, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.815s)
FORGEL_TEST_EVENT {"duration": 0.815218, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.678s)
FORGEL_TEST_EVENT {"duration": 0.677856, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.497s)
FORGEL_TEST_EVENT {"duration": 0.496679, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.180s)
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
FORGEL_TEST_EVENT {"duration": 1.18008, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.309s)
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
FORGEL_TEST_EVENT {"duration": 1.309427, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.280s)
FORGEL_TEST_EVENT {"duration": 0.280107, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.414s)
FORGEL_TEST_EVENT {"duration": 0.41374, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.748s)
FORGEL_TEST_EVENT {"duration": 0.748457, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.138s)
FORGEL_TEST_EVENT {"duration": 0.138354, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.414s)
FORGEL_TEST_EVENT {"duration": 0.414266, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.411s)
FORGEL_TEST_EVENT {"duration": 0.411357, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.409s)
FORGEL_TEST_EVENT {"duration": 0.409134, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.624s)
FORGEL_TEST_EVENT {"duration": 0.624195, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.411s)
FORGEL_TEST_EVENT {"duration": 0.411303, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.635s)
FORGEL_TEST_EVENT {"duration": 0.634805, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.429s)
FORGEL_TEST_EVENT {"duration": 0.428684, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.634s)
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
FORGEL_TEST_EVENT {"duration": 0.634368, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (1.005s)
FORGEL_TEST_EVENT {"duration": 1.004973, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.253s)
FORGEL_TEST_EVENT {"duration": 0.252993, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.193s)
FORGEL_TEST_EVENT {"duration": 0.193472, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt", "type": "test_start"}
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000205, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt", "type": "test_start"}
running tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000272, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description", "type": "test_start"}
running tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000612, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate", "type": "test_start"}
running tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000403, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate", "type": "test_finish"}
running tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one", "type": "test_start"}
passed tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000204, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00021, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next", "type": "test_start"}
running tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first
passed tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next
passed tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000146, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable", "type": "test_start"}
running tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next
passed tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie
passed tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie (0.000s)
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000908, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable", "type": "test_finish"}
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.006s)
FORGEL_TEST_EVENT {"duration": 0.00565, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours", "type": "test_start"}
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001689, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours", "type": "test_finish"}
running tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
running tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00029, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}

======================================================================
FAIL: test_repeated_text_answers_without_a_verdict_never_stop_a_command (tests.test_watchdog_selection_native.WatchdogJudgeNativeTest.test_repeated_text_answers_without_a_verdict_never_stop_a_command)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/tests/test_watchdog_selection_native.py", line 857, in test_repeated_text_answers_without_a_verdict_never_stop_a_command
    self.assertGreaterEqual(len(calls), 6)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^
AssertionError: 5 not greater than or equal to 6

----------------------------------------------------------------------
Ran 98 tests in 22.031s

FAILED (failures=1)
FORGEL_TEST_EVENT {"failed": 1, "passed": 97, "skipped": 0, "status": "failed", "terminated": 0, "type": "summary"}

```
