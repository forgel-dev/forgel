# Task QA: Respec a task named by a user request without disturbing the queue

- Task: `20261223135007_respec-a-task-named-by-a-user-request-wi`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-23T18:13:31+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=owner_message_task_respec python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... passed in 5.349s
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... started
FORGEL_TEST_EVENT {"duration": 5.349039, "status": "passed", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... passed in 5.319s
FORGEL_TEST_EVENT {"duration": 5.319228, "status": "passed", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_finish"}
=== RELEASE SESSION E2E ===
PASS requests to change the current and a queued task's requirements rewrite both requirements, keep the queued task queued and let the current task continue to completion [every checked fact holds; current done requirements ['the tool must also show a status line']; queued pending requirements ['the report must also name the release']; roles ['coding', 'classify', 'agent', 'spec', 'narrate', 'classify', 'agent', 'spec', 'narrate', 'coding', 'completion', 'review', 'verdict_gate']]
PASS owner_message_task_respec: repeated in another order gives the same outcome [first run: {'facts': {'both messages reached the running daemon': True, "the current task's requirements were rewritten": True, "the queued task's requirements were rewritten and it stays queued": True, 'the current task continued under the new requirements without being restarted': True, 'the change stayed confined to the named tasks': True, 'the messages were handled in order at the step boundary': True}, 'current_status': 'done', 'queued_status': 'pending', 'current_changed': True, 'queued_changed': True, 'coding_calls': 2, 'actions': ['write_file']}; repeated run: {'facts': {'both messages reached the running daemon': True, "the current task's requirements were rewritten": True, "the queued task's requirements were rewritten and it stays queued": True, 'the current task continued under the new requirements without being restarted': True, 'the change stayed confined to the named tasks': True, 'the messages were handled in order at the step boundary': True}, 'current_status': 'done', 'queued_status': 'pending', 'current_changed': True, 'queued_changed': True, 'coding_calls': 2, 'actions': ['write_file']}]
PASS state reset: every scenario starts from a fresh project state and the reset stays proportionate [the scenarios ran 1 time(s) in two orders taking 10.7s and their fresh-state reset took 0.76s (limit 8.00s)]
PASS release session e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 2, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite tests.test_owner_message_interruption tests.test_runtime_ops tests.test_tasks tests.test_work_state
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn (0.584s)
FORGEL_TEST_EVENT {"duration": 0.584309, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite
passed tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite (0.474s)
FORGEL_TEST_EVENT {"duration": 0.473562, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues (0.996s)
FORGEL_TEST_EVENT {"duration": 0.996268, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once (0.415s)
FORGEL_TEST_EVENT {"duration": 0.415222, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap (0.785s)
FORGEL_TEST_EVENT {"duration": 0.784706, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action (0.717s)
FORGEL_TEST_EVENT {"duration": 0.716777, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing (0.665s)
FORGEL_TEST_EVENT {"duration": 0.664663, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues (0.637s)
FORGEL_TEST_EVENT {"duration": 0.63679, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state (0.855s)
FORGEL_TEST_EVENT {"duration": 0.855334, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary (1.008s)
FORGEL_TEST_EVENT {"duration": 1.007537, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements (0.943s)
FORGEL_TEST_EVENT {"duration": 0.942612, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled (0.634s)
FORGEL_TEST_EVENT {"duration": 0.634377, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported (0.635s)
FORGEL_TEST_EVENT {"duration": 0.63451, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported (0.636s)
FORGEL_TEST_EVENT {"duration": 0.636385, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues (0.677s)
FORGEL_TEST_EVENT {"duration": 0.677014, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished (0.590s)
FORGEL_TEST_EVENT {"duration": 0.589785, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task (0.873s)
FORGEL_TEST_EVENT {"duration": 0.873436, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order (0.722s)
FORGEL_TEST_EVENT {"duration": 0.721586, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes (0.856s)
FORGEL_TEST_EVENT {"duration": 0.856302, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state (0.804s)
FORGEL_TEST_EVENT {"duration": 0.803638, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles (0.736s)
FORGEL_TEST_EVENT {"duration": 0.736399, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_a_blocked_replan_runs_the_planned_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_blocked_replan_runs_the_planned_tasks", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_blocked_replan_runs_the_planned_tasks (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016236, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_blocked_replan_runs_the_planned_tasks", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_is_not_accepted_for_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_is_not_accepted_for_work", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_is_not_accepted_for_work (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010369, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_is_not_accepted_for_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_stays_in_the_release_as_cancelled", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_stays_in_the_release_as_cancelled
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_stays_in_the_release_as_cancelled (0.011s)
running tests.test_runtime_ops.RuntimeOpsTest.test_a_marked_document_blocks_work_even_without_the_status
FORGEL_TEST_EVENT {"duration": 0.011306, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_stays_in_the_release_as_cancelled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_marked_document_blocks_work_even_without_the_status", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_marked_document_blocks_work_even_without_the_status (0.008s)
running tests.test_runtime_ops.RuntimeOpsTest.test_a_published_release_cannot_be_stopped
FORGEL_TEST_EVENT {"duration": 0.008382, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_marked_document_blocks_work_even_without_the_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_published_release_cannot_be_stopped", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_published_release_cannot_be_stopped (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008995, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_published_release_cannot_be_stopped", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_a_replan_that_cannot_run_changes_no_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_replan_that_cannot_run_changes_no_task", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_replan_that_cannot_run_changes_no_task (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011061, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_replan_that_cannot_run_changes_no_task", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_a_stopped_release_resumes_only_on_an_instruction
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_stopped_release_resumes_only_on_an_instruction", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_stopped_release_resumes_only_on_an_instruction (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011035, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_stopped_release_resumes_only_on_an_instruction", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_an_implicit_operation_targets_the_running_task", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_an_implicit_operation_targets_the_running_task
passed tests.test_runtime_ops.RuntimeOpsTest.test_an_implicit_operation_targets_the_running_task (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010369, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_an_implicit_operation_targets_the_running_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_an_unknown_operation_is_rejected", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_an_unknown_operation_is_rejected
passed tests.test_runtime_ops.RuntimeOpsTest.test_an_unknown_operation_is_rejected (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007107, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_an_unknown_operation_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_an_unmatched_task_reference_changes_nothing", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_an_unmatched_task_reference_changes_nothing
passed tests.test_runtime_ops.RuntimeOpsTest.test_an_unmatched_task_reference_changes_nothing (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009507, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_an_unmatched_task_reference_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_one_of_two_tasks_keeps_the_release", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_one_of_two_tasks_keeps_the_release
passed tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_one_of_two_tasks_keeps_the_release (0.012s)
running tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_the_last_task_cancels_its_release
FORGEL_TEST_EVENT {"duration": 0.012135, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_one_of_two_tasks_keeps_the_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_the_last_task_cancels_its_release", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_the_last_task_cancels_its_release (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010842, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_the_last_task_cancels_its_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_drive_advances_the_runtime", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_drive_advances_the_runtime
passed tests.test_runtime_ops.RuntimeOpsTest.test_drive_advances_the_runtime (0.007s)
FORGEL_TEST_EVENT {"duration": 0.0075, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_drive_advances_the_runtime", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_every_documented_operation_is_unique
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_every_documented_operation_is_unique", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_every_documented_operation_is_unique (0.007s)
FORGEL_TEST_EVENT {"duration": 0.00716, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_every_documented_operation_is_unique", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_finalize_commits_the_files_and_resumes_at_qa", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_finalize_commits_the_files_and_resumes_at_qa
passed tests.test_runtime_ops.RuntimeOpsTest.test_finalize_commits_the_files_and_resumes_at_qa (0.182s)
FORGEL_TEST_EVENT {"duration": 0.182016, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_finalize_commits_the_files_and_resumes_at_qa", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_handover_carries_uncommitted_files_to_the_new_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_carries_uncommitted_files_to_the_new_task", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_handover_carries_uncommitted_files_to_the_new_task (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063285, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_carries_uncommitted_files_to_the_new_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_clears_the_source_escalation", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_handover_clears_the_source_escalation
passed tests.test_runtime_ops.RuntimeOpsTest.test_handover_clears_the_source_escalation (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063767, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_clears_the_source_escalation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_creates_a_task_and_pauses_the_source", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_handover_creates_a_task_and_pauses_the_source
passed tests.test_runtime_ops.RuntimeOpsTest.test_handover_creates_a_task_and_pauses_the_source (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018189, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_creates_a_task_and_pauses_the_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_from_a_failed_source_pauses_it_without_asking", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_handover_from_a_failed_source_pauses_it_without_asking
passed tests.test_runtime_ops.RuntimeOpsTest.test_handover_from_a_failed_source_pauses_it_without_asking (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016649, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_from_a_failed_source_pauses_it_without_asking", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_release_audit_reports_the_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_audit_reports_the_verdict", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_release_audit_reports_the_verdict (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009278, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_audit_reports_the_verdict", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_release_finalize_publishes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_finalize_publishes", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_release_finalize_publishes (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008923, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_finalize_publishes", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_keeps_a_completed_task_completed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_keeps_a_completed_task_completed", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_keeps_a_completed_task_completed (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018139, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_keeps_a_completed_task_completed", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_supersedes_and_carries_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_supersedes_and_carries_over", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_supersedes_and_carries_over (0.017s)
running tests.test_runtime_ops.RuntimeOpsTest.test_release_stop_records_the_task_it_stopped_at
FORGEL_TEST_EVENT {"duration": 0.016864, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_supersedes_and_carries_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_stop_records_the_task_it_stopped_at", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_release_stop_records_the_task_it_stopped_at (0.012s)
FORGEL_TEST_EVENT {"duration": 0.01175, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_stop_records_the_task_it_stopped_at", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_cancel_stops_work_and_marks_the_document", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_cancel_stops_work_and_marks_the_document
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_cancel_stops_work_and_marks_the_document (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010573, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_cancel_stops_work_and_marks_the_document", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_pause_resumes_on_retry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_pause_resumes_on_retry", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_pause_resumes_on_retry (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009757, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_pause_resumes_on_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_process_runs_the_post_agent_pipeline", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_process_runs_the_post_agent_pipeline
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_process_runs_the_post_agent_pipeline (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009031, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_process_runs_the_post_agent_pipeline", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_qa_reports_the_verdict", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_qa_reports_the_verdict
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_qa_reports_the_verdict (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00872, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_qa_reports_the_verdict", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_reference_rejects_ambiguous_matches
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_reference_rejects_ambiguous_matches", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_reference_rejects_ambiguous_matches (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009601, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_reference_rejects_ambiguous_matches", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_queued_task_keeps_it_queued_in_order", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_queued_task_keeps_it_queued_in_order
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_queued_task_keeps_it_queued_in_order (0.019s)
running tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_running_task_continues_it_and_changes_only_it
FORGEL_TEST_EVENT {"duration": 0.019356, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_queued_task_keeps_it_queued_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_running_task_continues_it_and_changes_only_it", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_running_task_continues_it_and_changes_only_it (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020036, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_running_task_continues_it_and_changes_only_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_passes_a_long_issue_whole", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_passes_a_long_issue_whole
FORGEL_TEST_EVENT {"duration": 0.0183, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_passes_a_long_issue_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_resolves_a_task_by_title_or_description", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_passes_a_long_issue_whole (0.018s)
running tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_resolves_a_task_by_title_or_description
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_resolves_a_task_by_title_or_description (0.019s)
running tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_rewrites_requirements_without_starting
FORGEL_TEST_EVENT {"duration": 0.018738, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_resolves_a_task_by_title_or_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_rewrites_requirements_without_starting", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_rewrites_requirements_without_starting (0.018s)
running tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_passes_requested_changes_to_the_writer
FORGEL_TEST_EVENT {"duration": 0.018071, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_rewrites_requirements_without_starting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_passes_requested_changes_to_the_writer", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_passes_requested_changes_to_the_writer (0.018s)
running tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_rewrites_the_spec_and_starts_over
FORGEL_TEST_EVENT {"duration": 0.018217, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_passes_requested_changes_to_the_writer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_rewrites_the_spec_and_starts_over", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_rewrites_the_spec_and_starts_over (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017997, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_rewrites_the_spec_and_starts_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_uses_the_explicit_task", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_uses_the_explicit_task
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_uses_the_explicit_task (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019101, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_uses_the_explicit_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_retry_accepts_any_status", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_retry_accepts_any_status
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_retry_accepts_any_status (0.010s)
running tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_requires_a_finding
FORGEL_TEST_EVENT {"duration": 0.010083, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_retry_accepts_any_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_requires_a_finding", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_requires_a_finding (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009408, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_requires_a_finding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_returns_the_task_with_feedback_and_keeps_the_spec", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_returns_the_task_with_feedback_and_keeps_the_spec
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_returns_the_task_with_feedback_and_keeps_the_spec (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010412, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_returns_the_task_with_feedback_and_keeps_the_spec", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_the_refreshed_request_is_linked_to_the_new_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_the_refreshed_request_is_linked_to_the_new_plan", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_the_refreshed_request_is_linked_to_the_new_plan (0.023s)
FORGEL_TEST_EVENT {"duration": 0.02307, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_the_refreshed_request_is_linked_to_the_new_plan", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_the_template_pipeline_is_not_a_chat_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_the_template_pipeline_is_not_a_chat_operation", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_the_template_pipeline_is_not_a_chat_operation (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007351, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_the_template_pipeline_is_not_a_chat_operation", "type": "test_finish"}
running tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_start"}
passed tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001176, "status": "passed", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009753, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008269, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded (0.010s)
running tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review
FORGEL_TEST_EVENT {"duration": 0.009731, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009727, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks (0.009s)
running tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task
FORGEL_TEST_EVENT {"duration": 0.009479, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011332, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported
passed tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported (0.009s)
running tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage
FORGEL_TEST_EVENT {"duration": 0.00943, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage (0.016s)
running tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported
FORGEL_TEST_EVENT {"duration": 0.01612, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013792, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010174, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task
passed tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task (0.010s)
running tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance
FORGEL_TEST_EVENT {"duration": 0.010257, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009744, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009014, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result
passed tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009896, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008904, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009672, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010162, "status": "passed", "test": "tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008828, "status": "passed", "test": "tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007017, "status": "passed", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_cancel_a_pending_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_cancel_a_pending_task (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009051, "status": "passed", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts (0.115s)
FORGEL_TEST_EVENT {"duration": 0.114644, "status": "passed", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_start"}
running tests.test_tasks.TasksTest.test_create_list_and_update
passed tests.test_tasks.TasksTest.test_create_list_and_update (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010678, "status": "passed", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task
passed tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010137, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009988, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00932, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_start"}
running tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued
passed tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued (0.013s)
running tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff
FORGEL_TEST_EVENT {"duration": 0.013, "status": "passed", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff (0.010s)
running tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.010182, "status": "passed", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance (0.012s)
running tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order
FORGEL_TEST_EVENT {"duration": 0.012092, "status": "passed", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009658, "status": "passed", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_start"}
running tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked
passed tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009229, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_project_state_tracks_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_project_state_tracks_tasks (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011934, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description
passed tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description (0.009s)
running tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content
FORGEL_TEST_EVENT {"duration": 0.00936, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content (0.010s)
running tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task
FORGEL_TEST_EVENT {"duration": 0.00965, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008755, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference
passed tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008483, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008331, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008105, "status": "passed", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_start"}
running tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped
passed tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012786, "status": "passed", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_start"}
running tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause
passed tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011869, "status": "passed", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance
passed tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007163, "status": "passed", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_tasks_run_in_creation_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_tasks_run_in_creation_order (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00918, "status": "passed", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010255, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_start"}
running tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed
passed tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed (0.009s)
FORGEL_TEST_EVENT {"duration": 0.0088, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_start"}
running tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back
passed tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010112, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010774, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_finish"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record", "type": "test_start"}
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record (0.039s)
FORGEL_TEST_EVENT {"duration": 0.039476, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state", "type": "test_start"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038819, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly", "type": "test_start"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036848, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time", "type": "test_start"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036501, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time", "type": "test_finish"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state", "type": "test_start"}
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024977, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so (0.003s)
running tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable
FORGEL_TEST_EVENT {"duration": 0.002787, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable (0.000s)
running tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning
FORGEL_TEST_EVENT {"duration": 0.00043, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning (0.002s)
running tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress
FORGEL_TEST_EVENT {"duration": 0.001596, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress (0.003s)
running tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task
FORGEL_TEST_EVENT {"duration": 0.002803, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task (0.001s)
running tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work
FORGEL_TEST_EVENT {"duration": 0.001494, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work (0.003s)
running tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap
FORGEL_TEST_EVENT {"duration": 0.003003, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap (0.004s)
running tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at
FORGEL_TEST_EVENT {"duration": 0.004024, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003448, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work
passed tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003314, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap
passed tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003104, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners
passed tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003188, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003444, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000408, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work
passed tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000435, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_queued_tasks_are_listed_separately_in_queue_order", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_queued_tasks_are_listed_separately_in_queue_order
passed tests.test_work_state.WorkStateTest.test_queued_tasks_are_listed_separately_in_queue_order (0.004s)
FORGEL_TEST_EVENT {"duration": 0.00402, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_queued_tasks_are_listed_separately_in_queue_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing
passed tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006673, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004101, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap
passed tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap (0.003s)
running tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release
FORGEL_TEST_EVENT {"duration": 0.003468, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003182, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release", "type": "test_finish"}

----------------------------------------------------------------------
Ran 133 tests in 16.848s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 133, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
