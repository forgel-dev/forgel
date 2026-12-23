# Task QA: Route a taken-up message through the chat agent with the live work state

- Task: `20261223135007_route-a-taken-up-message-through-the-cha`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-23T14:25:57+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=owner_message_step_boundary python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... passed in 4.694s
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... started
FORGEL_TEST_EVENT {"duration": 4.694139, "status": "passed", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... passed in 4.572s
FORGEL_TEST_EVENT {"duration": 4.571973, "status": "passed", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_finish"}
=== RELEASE SESSION E2E ===
PASS with the real daemon working on a task, two owner messages are taken up in order after the single step in progress, answered while the task still runs and the task then resumes from the step it reached [every checked fact holds; roles ['coding', 'classify', 'agent', 'classify', 'agent', 'coding', 'completion', 'review', 'verdict_gate']; actions ['write_file']; missing []; daemon exit 0]
PASS owner_message_step_boundary: repeated in another order gives the same outcome [first run: {'facts': {'both messages reached the running daemon': True, 'the daemon took them up in order after one step and before the next': True, 'both answers are distinct, in order and neither was merged': True, 'the question is answered from the roadmap, release, task and control flow': True, 'the daemon reported the step boundary and the resumption': True, 'the task resumed from the step it reached and completed': True, 'no message waited for a later iteration': True}, 'coding_calls': 2, 'agent_calls': 2, 'actions': ['write_file'], 'first_answer_has_state': True, 'second_answer': 'The next stage follows the recorded release order.', 'step_boundary_logged': True, 'resume_logged': True, 'task_status': 'done', 'release_count': 1}; repeated run: {'facts': {'both messages reached the running daemon': True, 'the daemon took them up in order after one step and before the next': True, 'both answers are distinct, in order and neither was merged': True, 'the question is answered from the roadmap, release, task and control flow': True, 'the daemon reported the step boundary and the resumption': True, 'the task resumed from the step it reached and completed': True, 'no message waited for a later iteration': True}, 'coding_calls': 2, 'agent_calls': 2, 'actions': ['write_file'], 'first_answer_has_state': True, 'second_answer': 'The next stage follows the recorded release order.', 'step_boundary_logged': True, 'resume_logged': True, 'task_status': 'done', 'release_count': 1}]
PASS state reset: every scenario starts from a fresh project state and the reset stays proportionate [the scenarios ran 1 time(s) in two orders taking 9.3s and their fresh-state reset took 0.74s (limit 6.95s)]
PASS release session e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 2, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_owner_message_interruption tests.test_work_state
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues (1.100s)
FORGEL_TEST_EVENT {"duration": 1.099993, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once (0.405s)
FORGEL_TEST_EVENT {"duration": 0.405489, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap (0.862s)
FORGEL_TEST_EVENT {"duration": 0.861934, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action (0.725s)
FORGEL_TEST_EVENT {"duration": 0.724847, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing (0.645s)
FORGEL_TEST_EVENT {"duration": 0.645229, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues (0.665s)
FORGEL_TEST_EVENT {"duration": 0.664874, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state (0.811s)
FORGEL_TEST_EVENT {"duration": 0.810835, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled (0.637s)
FORGEL_TEST_EVENT {"duration": 0.63746, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues (0.754s)
FORGEL_TEST_EVENT {"duration": 0.753659, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished (0.603s)
FORGEL_TEST_EVENT {"duration": 0.60262, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task (0.792s)
FORGEL_TEST_EVENT {"duration": 0.792112, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order (0.724s)
FORGEL_TEST_EVENT {"duration": 0.723504, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes (0.729s)
FORGEL_TEST_EVENT {"duration": 0.728602, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state (0.777s)
FORGEL_TEST_EVENT {"duration": 0.777296, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles (0.736s)
FORGEL_TEST_EVENT {"duration": 0.736431, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_finish"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record", "type": "test_start"}
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040219, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record", "type": "test_finish"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state", "type": "test_start"}
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038511, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly", "type": "test_start"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly (0.035s)
FORGEL_TEST_EVENT {"duration": 0.03494, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly", "type": "test_finish"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time", "type": "test_start"}
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time (0.037s)
FORGEL_TEST_EVENT {"duration": 0.03729, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time", "type": "test_finish"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state", "type": "test_start"}
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025446, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002801, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable
passed tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable (0.000s)
running tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning
FORGEL_TEST_EVENT {"duration": 0.000438, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001619, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress
passed tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress (0.003s)
running tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task
FORGEL_TEST_EVENT {"duration": 0.002865, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task (0.002s)
running tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work
FORGEL_TEST_EVENT {"duration": 0.001627, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work (0.003s)
running tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap
FORGEL_TEST_EVENT {"duration": 0.003085, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap (0.004s)
running tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at
FORGEL_TEST_EVENT {"duration": 0.004417, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at (0.003s)
running tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work
FORGEL_TEST_EVENT {"duration": 0.003431, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00336, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00321, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003278, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003495, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000435, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000418, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006776, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004269, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003408, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003209, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release", "type": "test_finish"}

----------------------------------------------------------------------
Ran 38 tests in 11.198s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 38, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
