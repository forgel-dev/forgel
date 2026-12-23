# Task QA: Respec a task named by a user request without disturbing the queue

- Task: `20261223135007_respec-a-task-named-by-a-user-request-wi`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-23T14:40:19+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=owner_message_task_respec python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... passed in 5.260s
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... started
FORGEL_TEST_EVENT {"duration": 5.260298, "status": "passed", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... passed in 5.385s
FORGEL_TEST_EVENT {"duration": 5.385311, "status": "passed", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_finish"}
=== RELEASE SESSION E2E ===
PASS requests to change the current and a queued task's requirements rewrite both requirements, keep the queued task queued and let the current task continue to completion [every checked fact holds; current done requirements ['the tool must also show a status line']; queued pending requirements ['the report must also name the release']; roles ['coding', 'classify', 'agent', 'spec', 'narrate', 'classify', 'agent', 'spec', 'narrate', 'coding', 'completion', 'review', 'verdict_gate']]
PASS owner_message_task_respec: repeated in another order gives the same outcome [first run: {'facts': {'both messages reached the running daemon': True, "the current task's requirements were rewritten": True, "the queued task's requirements were rewritten and it stays queued": True, 'the current task continued under the new requirements without being restarted': True, 'the change stayed confined to the named tasks': True, 'the messages were handled in order at the step boundary': True}, 'current_status': 'done', 'queued_status': 'pending', 'current_changed': True, 'queued_changed': True, 'coding_calls': 2, 'actions': ['write_file']}; repeated run: {'facts': {'both messages reached the running daemon': True, "the current task's requirements were rewritten": True, "the queued task's requirements were rewritten and it stays queued": True, 'the current task continued under the new requirements without being restarted': True, 'the change stayed confined to the named tasks': True, 'the messages were handled in order at the step boundary': True}, 'current_status': 'done', 'queued_status': 'pending', 'current_changed': True, 'queued_changed': True, 'coding_calls': 2, 'actions': ['write_file']}]
PASS state reset: every scenario starts from a fresh project state and the reset stays proportionate [the scenarios ran 1 time(s) in two orders taking 10.6s and their fresh-state reset took 0.78s (limit 7.98s)]
PASS release session e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 2, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_owner_message_interruption tests.test_runtime_ops tests.test_tasks tests.test_work_state
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues (1.101s)
FORGEL_TEST_EVENT {"duration": 1.10114, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once (0.410s)
FORGEL_TEST_EVENT {"duration": 0.409831, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap (0.872s)
FORGEL_TEST_EVENT {"duration": 0.871765, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action (0.770s)
FORGEL_TEST_EVENT {"duration": 0.769794, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing (0.642s)
FORGEL_TEST_EVENT {"duration": 0.642002, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues (0.620s)
FORGEL_TEST_EVENT {"duration": 0.619833, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state (0.793s)
FORGEL_TEST_EVENT {"duration": 0.793429, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements (0.939s)
FORGEL_TEST_EVENT {"duration": 0.939465, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled (0.624s)
FORGEL_TEST_EVENT {"duration": 0.623721, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported (0.683s)
FORGEL_TEST_EVENT {"duration": 0.682622, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported (0.653s)
FORGEL_TEST_EVENT {"duration": 0.653494, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues (0.730s)
FORGEL_TEST_EVENT {"duration": 0.72977, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished (0.655s)
FORGEL_TEST_EVENT {"duration": 0.655134, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task (0.875s)
FORGEL_TEST_EVENT {"duration": 0.874985, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order (0.785s)
FORGEL_TEST_EVENT {"duration": 0.784852, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes (0.907s)
FORGEL_TEST_EVENT {"duration": 0.906684, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state (0.821s)
FORGEL_TEST_EVENT {"duration": 0.821133, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles (0.782s)
FORGEL_TEST_EVENT {"duration": 0.781651, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_a_blocked_replan_runs_the_planned_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_blocked_replan_runs_the_planned_tasks", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_blocked_replan_runs_the_planned_tasks (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017996, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_blocked_replan_runs_the_planned_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_is_not_accepted_for_work", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_is_not_accepted_for_work
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_is_not_accepted_for_work (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011882, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_is_not_accepted_for_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_stays_in_the_release_as_cancelled", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_stays_in_the_release_as_cancelled
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_stays_in_the_release_as_cancelled (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012686, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_cancelled_task_stays_in_the_release_as_cancelled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_marked_document_blocks_work_even_without_the_status", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_a_marked_document_blocks_work_even_without_the_status
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_marked_document_blocks_work_even_without_the_status (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009583, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_marked_document_blocks_work_even_without_the_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_published_release_cannot_be_stopped", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_a_published_release_cannot_be_stopped
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_published_release_cannot_be_stopped (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009332, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_published_release_cannot_be_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_replan_that_cannot_run_changes_no_task", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_a_replan_that_cannot_run_changes_no_task
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_replan_that_cannot_run_changes_no_task (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015031, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_replan_that_cannot_run_changes_no_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_stopped_release_resumes_only_on_an_instruction", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_a_stopped_release_resumes_only_on_an_instruction
passed tests.test_runtime_ops.RuntimeOpsTest.test_a_stopped_release_resumes_only_on_an_instruction (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011341, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_a_stopped_release_resumes_only_on_an_instruction", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_an_implicit_operation_targets_the_running_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_an_implicit_operation_targets_the_running_task", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_an_implicit_operation_targets_the_running_task (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011037, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_an_implicit_operation_targets_the_running_task", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_an_unknown_operation_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_an_unknown_operation_is_rejected", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_an_unknown_operation_is_rejected (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007315, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_an_unknown_operation_is_rejected", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_an_unmatched_task_reference_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_an_unmatched_task_reference_changes_nothing", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_an_unmatched_task_reference_changes_nothing (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_an_unmatched_task_reference_changes_nothing", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_one_of_two_tasks_keeps_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_one_of_two_tasks_keeps_the_release", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_one_of_two_tasks_keeps_the_release (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012277, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_one_of_two_tasks_keeps_the_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_the_last_task_cancels_its_release", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_the_last_task_cancels_its_release
passed tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_the_last_task_cancels_its_release (0.012s)
running tests.test_runtime_ops.RuntimeOpsTest.test_drive_advances_the_runtime
FORGEL_TEST_EVENT {"duration": 0.011683, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_cancelling_the_last_task_cancels_its_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_drive_advances_the_runtime", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_drive_advances_the_runtime (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008105, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_drive_advances_the_runtime", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_every_documented_operation_is_unique", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_every_documented_operation_is_unique
passed tests.test_runtime_ops.RuntimeOpsTest.test_every_documented_operation_is_unique (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007958, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_every_documented_operation_is_unique", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_finalize_commits_the_files_and_resumes_at_qa
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_finalize_commits_the_files_and_resumes_at_qa", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_finalize_commits_the_files_and_resumes_at_qa (0.184s)
FORGEL_TEST_EVENT {"duration": 0.184055, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_finalize_commits_the_files_and_resumes_at_qa", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_handover_carries_uncommitted_files_to_the_new_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_carries_uncommitted_files_to_the_new_task", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_handover_carries_uncommitted_files_to_the_new_task (0.067s)
FORGEL_TEST_EVENT {"duration": 0.06698, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_carries_uncommitted_files_to_the_new_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_clears_the_source_escalation", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_handover_clears_the_source_escalation
passed tests.test_runtime_ops.RuntimeOpsTest.test_handover_clears_the_source_escalation (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066044, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_clears_the_source_escalation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_creates_a_task_and_pauses_the_source", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_handover_creates_a_task_and_pauses_the_source
passed tests.test_runtime_ops.RuntimeOpsTest.test_handover_creates_a_task_and_pauses_the_source (0.020s)
running tests.test_runtime_ops.RuntimeOpsTest.test_handover_from_a_failed_source_pauses_it_without_asking
FORGEL_TEST_EVENT {"duration": 0.019674, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_creates_a_task_and_pauses_the_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_from_a_failed_source_pauses_it_without_asking", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_handover_from_a_failed_source_pauses_it_without_asking (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019927, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_handover_from_a_failed_source_pauses_it_without_asking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_audit_reports_the_verdict", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_release_audit_reports_the_verdict
passed tests.test_runtime_ops.RuntimeOpsTest.test_release_audit_reports_the_verdict (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010563, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_audit_reports_the_verdict", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_release_finalize_publishes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_finalize_publishes", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_release_finalize_publishes (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010856, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_finalize_publishes", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_keeps_a_completed_task_completed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_keeps_a_completed_task_completed", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_keeps_a_completed_task_completed (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020794, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_keeps_a_completed_task_completed", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_supersedes_and_carries_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_supersedes_and_carries_over", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_supersedes_and_carries_over (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019625, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_replan_supersedes_and_carries_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_stop_records_the_task_it_stopped_at", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_release_stop_records_the_task_it_stopped_at
passed tests.test_runtime_ops.RuntimeOpsTest.test_release_stop_records_the_task_it_stopped_at (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018089, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_release_stop_records_the_task_it_stopped_at", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_cancel_stops_work_and_marks_the_document", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_cancel_stops_work_and_marks_the_document
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_cancel_stops_work_and_marks_the_document (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016515, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_cancel_stops_work_and_marks_the_document", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_pause_resumes_on_retry", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_pause_resumes_on_retry
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_pause_resumes_on_retry (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015323, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_pause_resumes_on_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_process_runs_the_post_agent_pipeline", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_process_runs_the_post_agent_pipeline
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_process_runs_the_post_agent_pipeline (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010852, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_process_runs_the_post_agent_pipeline", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_qa_reports_the_verdict", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_qa_reports_the_verdict
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_qa_reports_the_verdict (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009768, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_qa_reports_the_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_reference_rejects_ambiguous_matches", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_reference_rejects_ambiguous_matches
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_reference_rejects_ambiguous_matches (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010924, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_reference_rejects_ambiguous_matches", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_queued_task_keeps_it_queued_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_queued_task_keeps_it_queued_in_order", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_queued_task_keeps_it_queued_in_order (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027628, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_queued_task_keeps_it_queued_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_running_task_continues_it_and_changes_only_it", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_running_task_continues_it_and_changes_only_it
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_running_task_continues_it_and_changes_only_it (0.029s)
FORGEL_TEST_EVENT {"duration": 0.028753, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_of_a_running_task_continues_it_and_changes_only_it", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_passes_a_long_issue_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_passes_a_long_issue_whole", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_passes_a_long_issue_whole (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020114, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_passes_a_long_issue_whole", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_resolves_a_task_by_title_or_description
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_resolves_a_task_by_title_or_description", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_resolves_a_task_by_title_or_description (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018886, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_resolves_a_task_by_title_or_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_rewrites_requirements_without_starting", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_rewrites_requirements_without_starting
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_rewrites_requirements_without_starting (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018611, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_respec_rewrites_requirements_without_starting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_passes_requested_changes_to_the_writer", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_passes_requested_changes_to_the_writer
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_passes_requested_changes_to_the_writer (0.019s)
running tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_rewrites_the_spec_and_starts_over
FORGEL_TEST_EVENT {"duration": 0.018997, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_passes_requested_changes_to_the_writer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_rewrites_the_spec_and_starts_over", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_rewrites_the_spec_and_starts_over (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019432, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_rewrites_the_spec_and_starts_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_uses_the_explicit_task", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_uses_the_explicit_task
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_uses_the_explicit_task (0.019s)
running tests.test_runtime_ops.RuntimeOpsTest.test_task_retry_accepts_any_status
FORGEL_TEST_EVENT {"duration": 0.018808, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_restart_uses_the_explicit_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_retry_accepts_any_status", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_retry_accepts_any_status (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009774, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_retry_accepts_any_status", "type": "test_finish"}
running tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_requires_a_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_requires_a_finding", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_requires_a_finding (0.009s)
running tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_returns_the_task_with_feedback_and_keeps_the_spec
FORGEL_TEST_EVENT {"duration": 0.009349, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_requires_a_finding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_returns_the_task_with_feedback_and_keeps_the_spec", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_returns_the_task_with_feedback_and_keeps_the_spec (0.011s)
running tests.test_runtime_ops.RuntimeOpsTest.test_the_refreshed_request_is_linked_to_the_new_plan
FORGEL_TEST_EVENT {"duration": 0.011354, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_task_rework_returns_the_task_with_feedback_and_keeps_the_spec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_the_refreshed_request_is_linked_to_the_new_plan", "type": "test_start"}
passed tests.test_runtime_ops.RuntimeOpsTest.test_the_refreshed_request_is_linked_to_the_new_plan (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021471, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_the_refreshed_request_is_linked_to_the_new_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_the_template_pipeline_is_not_a_chat_operation", "type": "test_start"}
running tests.test_runtime_ops.RuntimeOpsTest.test_the_template_pipeline_is_not_a_chat_operation
passed tests.test_runtime_ops.RuntimeOpsTest.test_the_template_pipeline_is_not_a_chat_operation (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008371, "status": "passed", "test": "tests.test_runtime_ops.RuntimeOpsTest.test_the_template_pipeline_is_not_a_chat_operation", "type": "test_finish"}
running tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_start"}
passed tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001294, "status": "passed", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011277, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008662, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded
passed tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010895, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review
passed tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009476, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks
passed tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010427, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task (0.013s)
FORGEL_TEST_EVENT {"duration": 0.01306, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010426, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage (0.017s)
running tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported
FORGEL_TEST_EVENT {"duration": 0.017427, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported (0.014s)
running tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting
FORGEL_TEST_EVENT {"duration": 0.014278, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009941, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010771, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance
passed tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009523, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009908, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009482, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed
passed tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009788, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010392, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010527, "status": "passed", "test": "tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009468, "status": "passed", "test": "tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007349, "status": "passed", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_cancel_a_pending_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_cancel_a_pending_task (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009647, "status": "passed", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts (0.105s)
FORGEL_TEST_EVENT {"duration": 0.105038, "status": "passed", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_create_list_and_update
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_create_list_and_update (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010715, "status": "passed", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task
passed tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010882, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task
passed tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task (0.010s)
running tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name
FORGEL_TEST_EVENT {"duration": 0.010123, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009577, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_start"}
running tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued
passed tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013413, "status": "passed", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_start"}
running tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff
passed tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009674, "status": "passed", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance
passed tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012469, "status": "passed", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_start"}
running tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order
passed tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010199, "status": "passed", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009415, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_project_state_tracks_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_project_state_tracks_tasks (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012468, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description
passed tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description (0.009s)
running tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content
FORGEL_TEST_EVENT {"duration": 0.009437, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009934, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task
passed tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task (0.010s)
running tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference
FORGEL_TEST_EVENT {"duration": 0.009603, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008772, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches
passed tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008585, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_start"}
running tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time
passed tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009209, "status": "passed", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013228, "status": "passed", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_start"}
running tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause
passed tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012496, "status": "passed", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance
passed tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009091, "status": "passed", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_start"}
running tests.test_tasks.TasksTest.test_tasks_run_in_creation_order
passed tests.test_tasks.TasksTest.test_tasks_run_in_creation_order (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010232, "status": "passed", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_start"}
running tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause
passed tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010412, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010666, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_start"}
running tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back
passed tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back (0.012s)
running tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable
FORGEL_TEST_EVENT {"duration": 0.011997, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010837, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_finish"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record", "type": "test_start"}
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045254, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state", "type": "test_start"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state (0.044s)
FORGEL_TEST_EVENT {"duration": 0.043639, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly", "type": "test_start"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly (0.038s)
FORGEL_TEST_EVENT {"duration": 0.038481, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly", "type": "test_finish"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time", "type": "test_start"}
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041516, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time", "type": "test_finish"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state", "type": "test_start"}
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state (0.029s)
FORGEL_TEST_EVENT {"duration": 0.028748, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005072, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable
passed tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001219, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning
passed tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003268, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress
passed tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003471, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001918, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work
passed tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003346, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap
passed tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004936, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004232, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003917, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004086, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004851, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004321, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product
passed tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000585, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work
passed tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000476, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_queued_tasks_are_listed_separately_in_queue_order", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_queued_tasks_are_listed_separately_in_queue_order
passed tests.test_work_state.WorkStateTest.test_queued_tasks_are_listed_separately_in_queue_order (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005951, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_queued_tasks_are_listed_separately_in_queue_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing
passed tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing (0.011s)
running tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task
FORGEL_TEST_EVENT {"duration": 0.011283, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task (0.005s)
running tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap
FORGEL_TEST_EVENT {"duration": 0.004904, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004736, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release
passed tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003564, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release", "type": "test_finish"}

----------------------------------------------------------------------
Ran 130 tests in 15.408s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 130, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
