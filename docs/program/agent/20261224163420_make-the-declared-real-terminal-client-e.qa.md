# Task QA: Make the declared real-terminal client e2e complete and pass for every declared scenario

- Task: `20261224163420_make-the-declared-real-terminal-client-e`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-24T17:42:16+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_client_terminal_gate tests.test_questions
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers (0.001s)
running tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically
FORGEL_TEST_EVENT {"duration": 0.000974, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000225, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_finish"}
running tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_start"}
passed tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000149, "status": "passed", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_start"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty (0.000s)
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read
FORGEL_TEST_EVENT {"duration": 0.000199, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read (0.000s)
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read
FORGEL_TEST_EVENT {"duration": 0.000193, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read (0.000s)
running tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository
passed tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository (0.279s)
FORGEL_TEST_EVENT {"duration": 0.278676, "status": "passed", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_finish"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00011, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_start"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_finish"}
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_start"}
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000883, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_finish"}
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_start"}
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000203, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_finish"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_start"}
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared (0.202s)
FORGEL_TEST_EVENT {"duration": 0.202026, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_finish"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_start"}
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children (0.236s)
FORGEL_TEST_EVENT {"duration": 0.236422, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_finish"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough (0.000s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining
FORGEL_TEST_EVENT {"duration": 0.000342, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_finish"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining (0.000s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000329, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_finish"}
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001385, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001132, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_finish"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000137, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
FORGEL_TEST_EVENT {"duration": 3.9e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
running tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_start"}
passed tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005333, "status": "passed", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_finish"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_start"}
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears (0.000s)
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_finish"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_start"}
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly (0.203s)
FORGEL_TEST_EVENT {"duration": 0.202918, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_finish"}
running tests.test_questions.ClientQuestionCommandTest.test_an_empty_multi_select_answer_is_refused_and_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.ClientQuestionCommandTest.test_an_empty_multi_select_answer_is_refused_and_asked_again", "type": "test_start"}
passed tests.test_questions.ClientQuestionCommandTest.test_an_empty_multi_select_answer_is_refused_and_asked_again (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019609, "status": "passed", "test": "tests.test_questions.ClientQuestionCommandTest.test_an_empty_multi_select_answer_is_refused_and_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_declines_a_question", "type": "test_start"}
running tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_declines_a_question
passed tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_declines_a_question (0.017s)
FORGEL_TEST_EVENT {"duration": 0.01686, "status": "passed", "test": "tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_declines_a_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_records_one_choice_and_returns_the_decision", "type": "test_start"}
running tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_records_one_choice_and_returns_the_decision
passed tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_records_one_choice_and_returns_the_decision (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016617, "status": "passed", "test": "tests.test_questions.ClientQuestionCommandTest.test_the_answer_command_records_one_choice_and_returns_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.ClientQuestionCommandTest.test_the_questions_command_lists_the_pending_decisions_in_order", "type": "test_start"}
running tests.test_questions.ClientQuestionCommandTest.test_the_questions_command_lists_the_pending_decisions_in_order
passed tests.test_questions.ClientQuestionCommandTest.test_the_questions_command_lists_the_pending_decisions_in_order (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016923, "status": "passed", "test": "tests.test_questions.ClientQuestionCommandTest.test_the_questions_command_lists_the_pending_decisions_in_order", "type": "test_finish"}
running tests.test_questions.GateQuestionTest.test_an_approval_gate_is_never_a_question_and_gets_no_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.GateQuestionTest.test_an_approval_gate_is_never_a_question_and_gets_no_answer", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.618388, "status": "passed", "test": "tests.test_questions.GateQuestionTest.test_an_approval_gate_is_never_a_question_and_gets_no_answer", "type": "test_finish"}
passed tests.test_questions.GateQuestionTest.test_an_approval_gate_is_never_a_question_and_gets_no_answer (0.618s)
running tests.test_questions.PlannerQuestionTest.test_a_declined_planner_question_resumes_when_answered_later
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.PlannerQuestionTest.test_a_declined_planner_question_resumes_when_answered_later", "type": "test_start"}
passed tests.test_questions.PlannerQuestionTest.test_a_declined_planner_question_resumes_when_answered_later (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070432, "status": "passed", "test": "tests.test_questions.PlannerQuestionTest.test_a_declined_planner_question_resumes_when_answered_later", "type": "test_finish"}
running tests.test_questions.PlannerQuestionTest.test_a_direct_planner_question_is_recorded_and_pauses_no_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.PlannerQuestionTest.test_a_direct_planner_question_is_recorded_and_pauses_no_plan", "type": "test_start"}
passed tests.test_questions.PlannerQuestionTest.test_a_direct_planner_question_is_recorded_and_pauses_no_plan (0.033s)
FORGEL_TEST_EVENT {"duration": 0.032661, "status": "passed", "test": "tests.test_questions.PlannerQuestionTest.test_a_direct_planner_question_is_recorded_and_pauses_no_plan", "type": "test_finish"}
running tests.test_questions.PlannerQuestionTest.test_planning_resumes_from_the_recorded_owner_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.PlannerQuestionTest.test_planning_resumes_from_the_recorded_owner_answer", "type": "test_start"}
passed tests.test_questions.PlannerQuestionTest.test_planning_resumes_from_the_recorded_owner_answer (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071128, "status": "passed", "test": "tests.test_questions.PlannerQuestionTest.test_planning_resumes_from_the_recorded_owner_answer", "type": "test_finish"}
running tests.test_questions.PlannerQuestionTest.test_the_planner_does_not_proceed_while_the_question_is_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.PlannerQuestionTest.test_the_planner_does_not_proceed_while_the_question_is_open", "type": "test_start"}
passed tests.test_questions.PlannerQuestionTest.test_the_planner_does_not_proceed_while_the_question_is_open (0.044s)
FORGEL_TEST_EVENT {"duration": 0.044016, "status": "passed", "test": "tests.test_questions.PlannerQuestionTest.test_the_planner_does_not_proceed_while_the_question_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.PlannerQuestionTest.test_the_planner_records_its_question_and_resumes_with_the_answer", "type": "test_start"}
running tests.test_questions.PlannerQuestionTest.test_the_planner_records_its_question_and_resumes_with_the_answer
passed tests.test_questions.PlannerQuestionTest.test_the_planner_records_its_question_and_resumes_with_the_answer (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089304, "status": "passed", "test": "tests.test_questions.PlannerQuestionTest.test_the_planner_records_its_question_and_resumes_with_the_answer", "type": "test_finish"}
running tests.test_questions.ProductQuestionTest.test_the_product_agent_reports_a_declined_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.ProductQuestionTest.test_the_product_agent_reports_a_declined_decision", "type": "test_start"}
passed tests.test_questions.ProductQuestionTest.test_the_product_agent_reports_a_declined_decision (0.024s)
running tests.test_questions.ProductQuestionTest.test_the_product_agent_suspends_and_resumes_with_the_answer
FORGEL_TEST_EVENT {"duration": 0.024129, "status": "passed", "test": "tests.test_questions.ProductQuestionTest.test_the_product_agent_reports_a_declined_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.ProductQuestionTest.test_the_product_agent_suspends_and_resumes_with_the_answer", "type": "test_start"}
passed tests.test_questions.ProductQuestionTest.test_the_product_agent_suspends_and_resumes_with_the_answer (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023626, "status": "passed", "test": "tests.test_questions.ProductQuestionTest.test_the_product_agent_suspends_and_resumes_with_the_answer", "type": "test_finish"}
running tests.test_questions.QuestionReportingTest.test_a_question_and_its_answer_survive_following_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_a_question_and_its_answer_survive_following_again", "type": "test_start"}
passed tests.test_questions.QuestionReportingTest.test_a_question_and_its_answer_survive_following_again (0.620s)
FORGEL_TEST_EVENT {"duration": 0.619634, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_a_question_and_its_answer_survive_following_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_a_question_raised_while_the_session_is_open_appears", "type": "test_start"}
running tests.test_questions.QuestionReportingTest.test_a_question_raised_while_the_session_is_open_appears
passed tests.test_questions.QuestionReportingTest.test_a_question_raised_while_the_session_is_open_appears (1.224s)
FORGEL_TEST_EVENT {"duration": 1.224065, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_a_question_raised_while_the_session_is_open_appears", "type": "test_finish"}
running tests.test_questions.QuestionReportingTest.test_a_session_following_every_project_reports_each_with_its_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_a_session_following_every_project_reports_each_with_its_project", "type": "test_start"}
passed tests.test_questions.QuestionReportingTest.test_a_session_following_every_project_reports_each_with_its_project (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014827, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_a_session_following_every_project_reports_each_with_its_project", "type": "test_finish"}
running tests.test_questions.QuestionReportingTest.test_a_session_following_one_project_reports_only_its_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_a_session_following_one_project_reports_only_its_questions", "type": "test_start"}
passed tests.test_questions.QuestionReportingTest.test_a_session_following_one_project_reports_only_its_questions (0.620s)
FORGEL_TEST_EVENT {"duration": 0.619795, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_a_session_following_one_project_reports_only_its_questions", "type": "test_finish"}
running tests.test_questions.QuestionReportingTest.test_a_waiting_question_never_displaces_the_reported_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_a_waiting_question_never_displaces_the_reported_work", "type": "test_start"}
passed tests.test_questions.QuestionReportingTest.test_a_waiting_question_never_displaces_the_reported_work (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012751, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_a_waiting_question_never_displaces_the_reported_work", "type": "test_finish"}
running tests.test_questions.QuestionReportingTest.test_an_answered_question_stops_waiting_and_is_no_longer_pending
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_an_answered_question_stops_waiting_and_is_no_longer_pending", "type": "test_start"}
passed tests.test_questions.QuestionReportingTest.test_an_answered_question_stops_waiting_and_is_no_longer_pending (0.215s)
FORGEL_TEST_EVENT {"duration": 0.215125, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_an_answered_question_stops_waiting_and_is_no_longer_pending", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_an_idle_session_reports_the_question_with_its_options", "type": "test_start"}
running tests.test_questions.QuestionReportingTest.test_an_idle_session_reports_the_question_with_its_options
passed tests.test_questions.QuestionReportingTest.test_an_idle_session_reports_the_question_with_its_options (0.011s)
FORGEL_TEST_EVENT {"duration": 0.01083, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_an_idle_session_reports_the_question_with_its_options", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionReportingTest.test_several_pending_questions_are_reported_and_delivered_as_a_group", "type": "test_start"}
running tests.test_questions.QuestionReportingTest.test_several_pending_questions_are_reported_and_delivered_as_a_group
passed tests.test_questions.QuestionReportingTest.test_several_pending_questions_are_reported_and_delivered_as_a_group (0.220s)
FORGEL_TEST_EVENT {"duration": 0.219589, "status": "passed", "test": "tests.test_questions.QuestionReportingTest.test_several_pending_questions_are_reported_and_delivered_as_a_group", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_a_chosen_option_is_delivered_with_its_label_and_description
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_a_chosen_option_is_delivered_with_its_label_and_description", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_a_chosen_option_is_delivered_with_its_label_and_description (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010492, "status": "passed", "test": "tests.test_questions.QuestionTest.test_a_chosen_option_is_delivered_with_its_label_and_description", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_a_declined_question_holds_and_then_settles_its_delivery
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_a_declined_question_holds_and_then_settles_its_delivery", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_a_declined_question_holds_and_then_settles_its_delivery (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012087, "status": "passed", "test": "tests.test_questions.QuestionTest.test_a_declined_question_holds_and_then_settles_its_delivery", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_a_declined_question_tells_the_agent_no_decision_was_given", "type": "test_start"}
running tests.test_questions.QuestionTest.test_a_declined_question_tells_the_agent_no_decision_was_given
passed tests.test_questions.QuestionTest.test_a_declined_question_tells_the_agent_no_decision_was_given (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009941, "status": "passed", "test": "tests.test_questions.QuestionTest.test_a_declined_question_tells_the_agent_no_decision_was_given", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_a_granted_agent_puts_a_question_with_options_and_own_words
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_a_granted_agent_puts_a_question_with_options_and_own_words", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_a_granted_agent_puts_a_question_with_options_and_own_words (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009217, "status": "passed", "test": "tests.test_questions.QuestionTest.test_a_granted_agent_puts_a_question_with_options_and_own_words", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_a_multi_select_answer_carries_the_chosen_options_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_a_multi_select_answer_carries_the_chosen_options_in_order", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_a_multi_select_answer_carries_the_chosen_options_in_order (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010302, "status": "passed", "test": "tests.test_questions.QuestionTest.test_a_multi_select_answer_carries_the_chosen_options_in_order", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_a_single_select_answer_is_one_thing_and_text_is_carried_exactly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_a_single_select_answer_is_one_thing_and_text_is_carried_exactly", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_a_single_select_answer_is_one_thing_and_text_is_carried_exactly (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011697, "status": "passed", "test": "tests.test_questions.QuestionTest.test_a_single_select_answer_is_one_thing_and_text_is_carried_exactly", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_an_agent_granted_later_can_ask_without_changing_the_mechanism
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_an_agent_granted_later_can_ask_without_changing_the_mechanism", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_an_agent_granted_later_can_ask_without_changing_the_mechanism (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008964, "status": "passed", "test": "tests.test_questions.QuestionTest.test_an_agent_granted_later_can_ask_without_changing_the_mechanism", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_an_agent_without_the_capability_cannot_put_a_question
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_an_agent_without_the_capability_cannot_put_a_question", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_an_agent_without_the_capability_cannot_put_a_question (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008489, "status": "passed", "test": "tests.test_questions.QuestionTest.test_an_agent_without_the_capability_cannot_put_a_question", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_an_answer_is_handed_over_once_its_whole_delivery_is_settled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_an_answer_is_handed_over_once_its_whole_delivery_is_settled", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_an_answer_is_handed_over_once_its_whole_delivery_is_settled (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013105, "status": "passed", "test": "tests.test_questions.QuestionTest.test_an_answer_is_handed_over_once_its_whole_delivery_is_settled", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_an_answer_is_recorded_against_its_own_question_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_an_answer_is_recorded_against_its_own_question_only", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_an_answer_is_recorded_against_its_own_question_only (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011872, "status": "passed", "test": "tests.test_questions.QuestionTest.test_an_answer_is_recorded_against_its_own_question_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_an_empty_multi_select_answer_is_refused_and_the_question_stays", "type": "test_start"}
running tests.test_questions.QuestionTest.test_an_empty_multi_select_answer_is_refused_and_the_question_stays
passed tests.test_questions.QuestionTest.test_an_empty_multi_select_answer_is_refused_and_the_question_stays (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011523, "status": "passed", "test": "tests.test_questions.QuestionTest.test_an_empty_multi_select_answer_is_refused_and_the_question_stays", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_only_a_granted_agent_receives_an_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_only_a_granted_agent_receives_an_answer", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_only_a_granted_agent_receives_an_answer (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010042, "status": "passed", "test": "tests.test_questions.QuestionTest.test_only_a_granted_agent_receives_an_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_several_pending_questions_are_one_ordered_list_and_route", "type": "test_start"}
running tests.test_questions.QuestionTest.test_several_pending_questions_are_one_ordered_list_and_route
passed tests.test_questions.QuestionTest.test_several_pending_questions_are_one_ordered_list_and_route (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015291, "status": "passed", "test": "tests.test_questions.QuestionTest.test_several_pending_questions_are_one_ordered_list_and_route", "type": "test_finish"}
running tests.test_questions.QuestionTest.test_the_owner_typed_words_are_recorded_exactly_as_typed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_the_owner_typed_words_are_recorded_exactly_as_typed", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_the_owner_typed_words_are_recorded_exactly_as_typed (0.010s)
running tests.test_questions.QuestionTest.test_the_question_and_its_answer_stay_in_the_history_with_the_asker
FORGEL_TEST_EVENT {"duration": 0.010145, "status": "passed", "test": "tests.test_questions.QuestionTest.test_the_owner_typed_words_are_recorded_exactly_as_typed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_questions.QuestionTest.test_the_question_and_its_answer_stay_in_the_history_with_the_asker", "type": "test_start"}
passed tests.test_questions.QuestionTest.test_the_question_and_its_answer_stay_in_the_history_with_the_asker (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016603, "status": "passed", "test": "tests.test_questions.QuestionTest.test_the_question_and_its_answer_stay_in_the_history_with_the_asker", "type": "test_finish"}

----------------------------------------------------------------------
Ran 60 tests in 5.088s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 60, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
