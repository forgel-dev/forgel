# Task QA: Answer any question about the current work state accurately and in plain language

- Task: `20261227174240_answer-any-question-about-the-current-wo`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-30T14:07:44+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=release_lifecycle,owner_message_step_boundary python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_release_session_e2e.py::release_lifecycle ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::release_lifecycle", "type": "test_start"}
... judging: a status question with no work in progress says so plainly and changes nothing
... judging: the plan and the audit of the split release judge it by its own scope and the roadmap, not by the owner's whole request
... judging: a message written while a task is worked is taken up after the single step in progress, answered while the task is still running, and the task then resumes from the step it reached
... judging: the first planned task completes through its own checks and its independent review
... judging: a status question is answered with the release, the task and the roadmap the engine held at that moment
... judging: a question about the order in which control passes between agents is answered from the project's process description
... judging: the second planned task completes through its own checks and its independent review
... judging: the release keeps running after the second planned task and takes up the third instead of ending with the second
... judging: the third planned task, the help screen showing what every command does, completes through its own checks and its independent review after the second
... judging: the owner's request to move an item to a later release is carried out and stated, and the roadmap holds it there
... judging: a roadmap change requested in the session appears on the roadmap of a later status answer
... judging: the owner's request to replan the release with an added feature is carried out and stated, and the plan holds the feature
... judging: the owner's request to cancel a task is carried out and stated, and the task is no longer running
... judging: the owner's request to change a task's requirements is carried out and stated, and the task holds the change
... judging: the owner's request to stop the release is carried out and stated, and the release is no longer running
... judging: a compact request is accepted as one release and records no later release
... judging: a request combining several unrelated compact features is accepted as one release instead of split
SCENARIO run_release_session_e2e.py::release_lifecycle ... passed in 26.549s
FORGEL_TEST_EVENT {"duration": 26.549163, "status": "passed", "test": "run_release_session_e2e.py::release_lifecycle", "type": "test_finish"}
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... passed in 9.937s
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... started
FORGEL_TEST_EVENT {"duration": 9.936692, "status": "passed", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... passed in 9.835s
FORGEL_TEST_EVENT {"duration": 9.835071, "status": "passed", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_finish"}
=== RELEASE SESSION E2E ===
PASS the session runs as a real interactive session of the engine [the real session ran as another process's child with its input and output on a real terminal device (/dev/ttys054), with no provider credential]
PASS a status question with no work in progress says so plainly and changes nothing [with nothing in progress the session said so plainly ("Live work state (read from the project's records at the moment of this answer; reading it changes nothing):\nCurrent release: no release is in progress.\nCurrent ")]
PASS a large request is answered with a sizing statement that names every release and what it covers, before any plan exists [0 release(s) and 0 task(s) existed when the statement arrived, completed; it named 3 of 3 releases with their functionality (1514 characters): ['Add the command palette', 'Add the plugin marketplace', 'Add the sync service']]
PASS the roadmap lists the later releases in order with what each covers, and the plan covers only the first release with three tasks of which the third is the help screen [roadmap in order: ['Add the plugin marketplace', 'Add the sync service']; release Add the command palette scoped to Add the command palette (1 of 3); every checked fact holds; tasks: ['Add the command palette', 'Add the keybinding editor', 'Add the help screen'] asked as ['List and run every command from one palette.', 'Edit the keybinding of every command.', 'Show what every command does.']]
PASS the plan and the audit of the split release judge it by its own scope and the roadmap, not by the owner's whole request [the recorded plan of Add the command palette and the scope its release audit reads are that release together with the roadmap's later releases ['Add the plugin marketplace', 'Add the sync service']]
PASS the running release makes real progress while the session stays open [task 20261230140642_add-the-command-palette was started by the runtime in a process of its own and the session stayed open]
PASS a message written while a task is worked is taken up after the single step in progress, answered while the task is still running, and the task then resumes from the step it reached [the message was forwarded while the first coding step was held (True) and answered with "Live work state (read from the project's records at the moment of this answer; reading it changes nothing):\nCurrent rele"; the task ended done with code 0, actions ['write_file'], coding calls 2; the daemon log reported the step boundary at 382 and the resume at 485; pending waiting 0, taken 0]
PASS the first planned task completes through its own checks and its independent review [task 20261230140642_add-the-command-palette (Add the command palette) is done; its own checks are pass (['pass']); its independent review is pass]
PASS a status question is answered with the release, the task and the roadmap the engine held at that moment [the answer named release 20261230140640854505_i-want-three-large-capabilities-added-to-the-too at stage execution, task 20261230140642_add-the-keybinding-editor at execution — implementing the change and the whole roadmap; nothing it needed was missing; the record held that state when the question was answered, the runtime having been stopped while the task was at its developer stage]
PASS a question about the order in which control passes between agents is answered from the project's process description [the answer listed the 10 process stages with their owners in the order the project's process description records]
PASS the second planned task completes through its own checks and its independent review [task 20261230140642_add-the-keybinding-editor (Add the keybinding editor) is done; its own checks are pass (['pass']); its independent review is pass]
PASS the release keeps running after the second planned task and takes up the third instead of ending with the second [after the second task, the third was pending as the release's next work; the release was running rather than ended, and the runtime took the third task up (running at 2026-12-30T14:06:53+00:00, after the second finished at 2026-12-30T14:06:52+00:00), with the release then running]
PASS the third planned task, the help screen showing what every command does, completes through its own checks and its independent review after the second [task 20261230140642_add-the-help-screen (Add the help screen) is done; its own checks are pass (['pass']); its independent review is pass]
PASS the owner's request to move an item to a later release is carried out and stated, and the roadmap holds it there ['a review page for every plugin' is in Add the sync service and no longer in Add the plugin marketplace; the answer said the chat agent carried it out itself]
PASS a roadmap change requested in the session appears on the roadmap of a later status answer [a later status answer of the same session lists the whole roadmap with 'a review page for every plugin' under Add the sync service and out of Add the plugin marketplace, as the record holds it]
PASS the owner's request to replan the release with an added feature is carried out and stated, and the plan holds the feature [the plan of release 20261230140640854505_i-want-three-large-capabilities-added-to-the-too holds the added feature 'a recent-commands list at the top of the palette'; the answer said the chat agent carried it out itself]
PASS the owner's request to cancel a task is carried out and stated, and the task is no longer running [the answer said the chat agent carried it out itself; task 20261230140658_add-the-command-palette is cancelled and no task is running afterwards]
PASS the owner's request to change a task's requirements is carried out and stated, and the task holds the change [task 20261230140658_add-the-help-screen records the requested requirement; the answer said the chat agent carried it out itself]
PASS the owner's request to stop the release is carried out and stated, and the release is no longer running [release 20261230140640854505_i-want-three-large-capabilities-added-to-the-too is stopped; the answer said the chat agent carried it out itself]
PASS a compact request is accepted as one release and records no later release [the compact request was sized as one release and planned, and the roadmap kept exactly its earlier items]
PASS a request combining several unrelated compact features is accepted as one release instead of split [the owner stopped the compact release and the request bundling three unrelated compact features was sized as one release and planned, with no later release recorded]
PASS with the real daemon working on a task, two owner messages are taken up in order after the single step in progress, answered while the task still runs and the task then resumes from the step it reached [every checked fact holds; roles ['coding', 'classify', 'agent', 'classify', 'agent', 'coding', 'completion', 'review', 'verdict_gate']; actions ['write_file']; missing []; daemon exit 0]
PASS with a release chosen and its planning under way, the real interactive session answers with that release named and planning under way, never that no release is in progress [every checked fact holds; answer "Live work state (read from the project's records at the moment of this answer; reading it changes nothing):\nCurrent release: 20261230140711839280_show-the-ten-most-recent-commands-above-the-pale — Show the recent commands\nRelease stage: planning — planning the release (the plan and its tasks are not"]
PASS owner_message_step_boundary: repeated in another order gives the same outcome [first run: {'facts': {'both messages reached the running daemon': True, 'the daemon took them up in order after one step and before the next': True, 'both answers are distinct, in order and neither was merged': True, 'the question is answered from the roadmap, release, task and control flow': True, 'the daemon reported the step boundary and the resumption': True, 'the task resumed from the step it reached and completed': True, 'no message waited for a later iteration': True}, 'coding_calls': 2, 'agent_calls': 2, 'actions': ['write_file'], 'first_answer_has_state': True, 'second_answer': 'The next stage follows the recorded release order.', 'step_boundary_logged': True, 'resume_logged': True, 'task_status': 'done', 'release_count': 1, 'planning': {'facts': {'the question was answered in a real interactive session': True, 'the answer named the release being planned': True, 'the answer said planning is under way': True, 'the answer named the agent planning it': True, 'the answer never said no release is in progress': True, 'planning carried on to its recorded plan': True}, 'answer_named_release': True, 'answer_said_planning': True, 'answer_named_planner': True, 'task_count': 2, 'release_recorded': True}}; repeated run: {'facts': {'both messages reached the running daemon': True, 'the daemon took them up in order after one step and before the next': True, 'both answers are distinct, in order and neither was merged': True, 'the question is answered from the roadmap, release, task and control flow': True, 'the daemon reported the step boundary and the resumption': True, 'the task resumed from the step it reached and completed': True, 'no message waited for a later iteration': True}, 'coding_calls': 2, 'agent_calls': 2, 'actions': ['write_file'], 'first_answer_has_state': True, 'second_answer': 'The next stage follows the recorded release order.', 'step_boundary_logged': True, 'resume_logged': True, 'task_status': 'done', 'release_count': 1, 'planning': {'facts': {'the question was answered in a real interactive session': True, 'the answer named the release being planned': True, 'the answer said planning is under way': True, 'the answer named the agent planning it': True, 'the answer never said no release is in progress': True, 'planning carried on to its recorded plan': True}, 'answer_named_release': True, 'answer_said_planning': True, 'answer_named_planner': True, 'task_count': 2, 'release_recorded': True}}]
PASS state reset: every scenario starts from a fresh project state and the reset stays proportionate [the scenarios ran 1 time(s) in two orders taking 19.8s and their fresh-state reset took 1.78s (limit 14.83s)]
PASS release session e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 3, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_work_state tests.test_owner_message_interruption
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record", "type": "test_start"}
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053383, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_answering_a_question_changes_no_work_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_asks_for_plain_language_matching_the_state", "type": "test_start"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_asks_for_plain_language_matching_the_state
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_asks_for_plain_language_matching_the_state (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009656, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_asks_for_plain_language_matching_the_state", "type": "test_finish"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state", "type": "test_start"}
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054598, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_is_built_from_the_live_work_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly", "type": "test_start"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048968, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_chat_prompt_states_an_absent_work_state_plainly", "type": "test_finish"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time", "type": "test_start"}
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048868, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_context_reads_fresh_work_state_each_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state", "type": "test_start"}
running tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state
passed tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030313, "status": "passed", "test": "tests.test_work_state.WorkStateInTheChatPromptTest.test_the_narrated_status_answer_receives_the_live_work_state", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_a_failed_plan_is_not_reported_as_a_release_in_progress
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_failed_plan_is_not_reported_as_a_release_in_progress", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_failed_plan_is_not_reported_as_a_release_in_progress (0.004s)
running tests.test_work_state.WorkStateTest.test_a_killed_planning_process_hides_no_current_release
FORGEL_TEST_EVENT {"duration": 0.004295, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_failed_plan_is_not_reported_as_a_release_in_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_killed_planning_process_hides_no_current_release", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_killed_planning_process_hides_no_current_release (0.080s)
FORGEL_TEST_EVENT {"duration": 0.080248, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_killed_planning_process_hides_no_current_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_killed_process_between_planning_steps_hides_no_release", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_killed_process_between_planning_steps_hides_no_release
passed tests.test_work_state.WorkStateTest.test_a_killed_process_between_planning_steps_hides_no_release (0.085s)
FORGEL_TEST_EVENT {"duration": 0.084626, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_killed_process_between_planning_steps_hides_no_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so
passed tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so (0.005s)
running tests.test_work_state.WorkStateTest.test_a_live_process_keeps_working_after_its_project_tree_is_replaced
FORGEL_TEST_EVENT {"duration": 0.004638, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_line_of_work_without_later_releases_says_so", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_live_process_keeps_working_after_its_project_tree_is_replaced", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_live_process_keeps_working_after_its_project_tree_is_replaced (0.201s)
FORGEL_TEST_EVENT {"duration": 0.200918, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_live_process_keeps_working_after_its_project_tree_is_replaced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable
passed tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000703, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_missing_roadmap_is_reported_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning
passed tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002247, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_planned_release_is_at_planning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress
passed tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress (0.004s)
FORGEL_TEST_EVENT {"duration": 0.00392, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_queued_task_is_not_named_as_a_task_in_progress", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_a_release_chosen_for_planning_is_named_and_never_reported_absent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_release_chosen_for_planning_is_named_and_never_reported_absent", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_release_chosen_for_planning_is_named_and_never_reported_absent (0.007s)
running tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task
FORGEL_TEST_EVENT {"duration": 0.007361, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_release_chosen_for_planning_is_named_and_never_reported_absent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002409, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_release_without_a_running_task_names_no_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work
passed tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work (0.006s)
running tests.test_work_state.WorkStateTest.test_a_replan_planning_record_leaves_no_phantom_release
FORGEL_TEST_EVENT {"duration": 0.005851, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_released_release_is_not_reported_as_current_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_replan_planning_record_leaves_no_phantom_release", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_replan_planning_record_leaves_no_phantom_release (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010584, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_replan_planning_record_leaves_no_phantom_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap
passed tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap (0.007s)
FORGEL_TEST_EVENT {"duration": 0.00716, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_running_release_reports_its_release_task_and_roadmap", "type": "test_finish"}
running tests.test_work_state.WorkStateTest.test_a_running_task_without_an_active_step_claims_no_working_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_running_task_without_an_active_step_claims_no_working_agent", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_a_running_task_without_an_active_step_claims_no_working_agent (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005976, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_running_task_without_an_active_step_claims_no_working_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_stale_planning_record_does_not_hide_the_running_release", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_stale_planning_record_does_not_hide_the_running_release
passed tests.test_work_state.WorkStateTest.test_a_stale_planning_record_does_not_hide_the_running_release (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007601, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_stale_planning_record_does_not_hide_the_running_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at
passed tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006143, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_release_names_the_task_it_stopped_at", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work
passed tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005539, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_a_stopped_task_is_not_reported_as_current_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap
passed tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005376, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_absent_work_names_no_unrecorded_release_task_or_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_an_action_left_open_by_a_stopped_process_is_not_working", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_an_action_left_open_by_a_stopped_process_is_not_working
passed tests.test_work_state.WorkStateTest.test_an_action_left_open_by_a_stopped_process_is_not_working (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004792, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_an_action_left_open_by_a_stopped_process_is_not_working", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_an_open_planning_action_does_not_revive_a_stopped_plan", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_an_open_planning_action_does_not_revive_a_stopped_plan
passed tests.test_work_state.WorkStateTest.test_an_open_planning_action_does_not_revive_a_stopped_plan (0.089s)
FORGEL_TEST_EVENT {"duration": 0.08872, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_an_open_planning_action_does_not_revive_a_stopped_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_an_unlocked_copy_of_a_lease_does_not_end_a_live_process", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_an_unlocked_copy_of_a_lease_does_not_end_a_live_process
passed tests.test_work_state.WorkStateTest.test_an_unlocked_copy_of_a_lease_does_not_end_a_live_process (0.203s)
FORGEL_TEST_EVENT {"duration": 0.203464, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_an_unlocked_copy_of_a_lease_does_not_end_a_live_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners
passed tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners (0.006s)
running tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported
FORGEL_TEST_EVENT {"duration": 0.005567, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_control_flow_reports_the_current_and_next_stage_with_owners", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported (0.005s)
running tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product
FORGEL_TEST_EVENT {"duration": 0.005057, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_functionality_moved_between_later_releases_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product (0.001s)
running tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work
FORGEL_TEST_EVENT {"duration": 0.000533, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_idle_work_starts_at_intake_and_hands_next_to_product", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work (0.001s)
running tests.test_work_state.WorkStateTest.test_planning_continues_while_the_task_requirements_are_written
FORGEL_TEST_EVENT {"duration": 0.000618, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_no_release_and_no_task_report_no_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_planning_continues_while_the_task_requirements_are_written", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_planning_continues_while_the_task_requirements_are_written (0.004s)
running tests.test_work_state.WorkStateTest.test_planning_stays_visible_while_the_planned_tasks_are_recorded
FORGEL_TEST_EVENT {"duration": 0.004475, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_planning_continues_while_the_task_requirements_are_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_planning_stays_visible_while_the_planned_tasks_are_recorded", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_planning_stays_visible_while_the_planned_tasks_are_recorded (0.005s)
running tests.test_work_state.WorkStateTest.test_queued_tasks_are_listed_separately_in_queue_order
FORGEL_TEST_EVENT {"duration": 0.004775, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_planning_stays_visible_while_the_planned_tasks_are_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_queued_tasks_are_listed_separately_in_queue_order", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_queued_tasks_are_listed_separately_in_queue_order (0.007s)
FORGEL_TEST_EVENT {"duration": 0.00693, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_queued_tasks_are_listed_separately_in_queue_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing
passed tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing (0.010s)
running tests.test_work_state.WorkStateTest.test_reconciling_closes_actions_a_killed_process_left_running
FORGEL_TEST_EVENT {"duration": 0.010204, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_reading_the_state_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_reconciling_closes_actions_a_killed_process_left_running", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_reconciling_closes_actions_a_killed_process_left_running (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076135, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_reconciling_closes_actions_a_killed_process_left_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task
passed tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task (0.007s)
running tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap
FORGEL_TEST_EVENT {"duration": 0.00676, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_release_and_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap (0.005s)
running tests.test_work_state.WorkStateTest.test_the_release_stage_follows_the_whole_release_life
FORGEL_TEST_EVENT {"duration": 0.004824, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_the_next_answer_reflects_a_changed_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_the_release_stage_follows_the_whole_release_life", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_the_release_stage_follows_the_whole_release_life (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011431, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_the_release_stage_follows_the_whole_release_life", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_the_working_agent_and_its_activity_follow_the_actions", "type": "test_start"}
running tests.test_work_state.WorkStateTest.test_the_working_agent_and_its_activity_follow_the_actions
passed tests.test_work_state.WorkStateTest.test_the_working_agent_and_its_activity_follow_the_actions (0.006s)
running tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release
FORGEL_TEST_EVENT {"duration": 0.005895, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_the_working_agent_and_its_activity_follow_the_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release (0.005s)
running tests.test_work_state.WorkStateTest.test_work_of_a_killed_process_is_not_reported_as_running
FORGEL_TEST_EVENT {"duration": 0.004979, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_verification_hands_the_next_stage_to_the_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state.WorkStateTest.test_work_of_a_killed_process_is_not_reported_as_running", "type": "test_start"}
passed tests.test_work_state.WorkStateTest.test_work_of_a_killed_process_is_not_reported_as_running (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076144, "status": "passed", "test": "tests.test_work_state.WorkStateTest.test_work_of_a_killed_process_is_not_reported_as_running", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues (1.372s)
FORGEL_TEST_EVENT {"duration": 1.372256, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once (0.465s)
FORGEL_TEST_EVENT {"duration": 0.464721, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap (0.868s)
FORGEL_TEST_EVENT {"duration": 0.867581, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action (0.792s)
FORGEL_TEST_EVENT {"duration": 0.792469, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing (0.704s)
FORGEL_TEST_EVENT {"duration": 0.704391, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues (0.696s)
FORGEL_TEST_EVENT {"duration": 0.696475, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state (0.912s)
FORGEL_TEST_EVENT {"duration": 0.912275, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary (1.103s)
FORGEL_TEST_EVENT {"duration": 1.1025, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements (1.059s)
FORGEL_TEST_EVENT {"duration": 1.059079, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled (0.689s)
FORGEL_TEST_EVENT {"duration": 0.689037, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported (0.701s)
FORGEL_TEST_EVENT {"duration": 0.70087, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported (0.727s)
FORGEL_TEST_EVENT {"duration": 0.727357, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues (0.780s)
FORGEL_TEST_EVENT {"duration": 0.78002, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished (0.700s)
FORGEL_TEST_EVENT {"duration": 0.699656, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task (0.940s)
FORGEL_TEST_EVENT {"duration": 0.939745, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order (1.010s)
FORGEL_TEST_EVENT {"duration": 1.010078, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes (0.922s)
FORGEL_TEST_EVENT {"duration": 0.922346, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state (0.905s)
FORGEL_TEST_EVENT {"duration": 0.905421, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_reviewer_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_reviewer_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_reviewer_yields_after_its_step_and_continues (1.069s)
FORGEL_TEST_EVENT {"duration": 1.06946, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_reviewer_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles (0.832s)
FORGEL_TEST_EVENT {"duration": 0.831965, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_finish"}

----------------------------------------------------------------------
Ran 62 tests in 18.468s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 62, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
