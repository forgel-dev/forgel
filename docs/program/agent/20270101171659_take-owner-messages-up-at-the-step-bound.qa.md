# Task QA: Take owner messages up at the step boundary of every agent, deterministically

- Task: `20270101171659_take-owner-messages-up-at-the-step-bound`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2027-01-01T19:23:27+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=owner_message_step_boundary,owner_message_other_agent,owner_message_planning,owner_message_quality_verification,owner_message_review,owner_message_release_audit,owner_message_release_finalization,owner_message_task_respec,owner_message_confined_replan,owner_message_roadmap_request,owner_message_new_request,owner_message_planned_release_request,owner_message_paused_release_request,owner_message_between_tasks_request,owner_message_after_finished_release,owner_message_after_stopped_release,owner_message_work_actions python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... passed in 11.349s
SCENARIO run_release_session_e2e.py::owner_message_other_agent ... started
FORGEL_TEST_EVENT {"duration": 11.349034, "status": "passed", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_other_agent", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_other_agent ... passed in 5.062s
SCENARIO run_release_session_e2e.py::owner_message_planning ... started
FORGEL_TEST_EVENT {"duration": 5.062434, "status": "passed", "test": "run_release_session_e2e.py::owner_message_other_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_planning", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_planning ... passed in 5.950s
SCENARIO run_release_session_e2e.py::owner_message_quality_verification ... started
FORGEL_TEST_EVENT {"duration": 5.949645, "status": "passed", "test": "run_release_session_e2e.py::owner_message_planning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_quality_verification", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_quality_verification ... passed in 4.774s
FORGEL_TEST_EVENT {"duration": 4.773594, "status": "passed", "test": "run_release_session_e2e.py::owner_message_quality_verification", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_review", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_review ... started
SCENARIO run_release_session_e2e.py::owner_message_review ... passed in 4.975s
SCENARIO run_release_session_e2e.py::owner_message_release_audit ... started
FORGEL_TEST_EVENT {"duration": 4.975037, "status": "passed", "test": "run_release_session_e2e.py::owner_message_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_release_audit", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_release_audit ... passed in 4.501s
SCENARIO run_release_session_e2e.py::owner_message_release_finalization ... started
FORGEL_TEST_EVENT {"duration": 4.501192, "status": "passed", "test": "run_release_session_e2e.py::owner_message_release_audit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_release_finalization", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_release_finalization ... passed in 3.633s
FORGEL_TEST_EVENT {"duration": 3.632677, "status": "passed", "test": "run_release_session_e2e.py::owner_message_release_finalization", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... started
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... passed in 6.535s
SCENARIO run_release_session_e2e.py::owner_message_confined_replan ... started
FORGEL_TEST_EVENT {"duration": 6.534674, "status": "passed", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_confined_replan", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_confined_replan ... passed in 4.202s
SCENARIO run_release_session_e2e.py::owner_message_roadmap_request ... started
FORGEL_TEST_EVENT {"duration": 4.20219, "status": "passed", "test": "run_release_session_e2e.py::owner_message_confined_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_roadmap_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_roadmap_request ... passed in 4.932s
SCENARIO run_release_session_e2e.py::owner_message_new_request ... started
FORGEL_TEST_EVENT {"duration": 4.931664, "status": "passed", "test": "run_release_session_e2e.py::owner_message_roadmap_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_new_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_new_request ... passed in 2.858s
SCENARIO run_release_session_e2e.py::owner_message_planned_release_request ... started
FORGEL_TEST_EVENT {"duration": 2.858251, "status": "passed", "test": "run_release_session_e2e.py::owner_message_new_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_planned_release_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_planned_release_request ... passed in 2.151s
SCENARIO run_release_session_e2e.py::owner_message_paused_release_request ... started
FORGEL_TEST_EVENT {"duration": 2.150749, "status": "passed", "test": "run_release_session_e2e.py::owner_message_planned_release_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_paused_release_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_paused_release_request ... passed in 2.153s
FORGEL_TEST_EVENT {"duration": 2.152646, "status": "passed", "test": "run_release_session_e2e.py::owner_message_paused_release_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_between_tasks_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_between_tasks_request ... started
SCENARIO run_release_session_e2e.py::owner_message_between_tasks_request ... passed in 2.205s
SCENARIO run_release_session_e2e.py::owner_message_after_finished_release ... started
FORGEL_TEST_EVENT {"duration": 2.204887, "status": "passed", "test": "run_release_session_e2e.py::owner_message_between_tasks_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_after_finished_release", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_after_finished_release ... passed in 3.031s
FORGEL_TEST_EVENT {"duration": 3.030809, "status": "passed", "test": "run_release_session_e2e.py::owner_message_after_finished_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_after_stopped_release", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_after_stopped_release ... started
SCENARIO run_release_session_e2e.py::owner_message_after_stopped_release ... passed in 3.029s
SCENARIO run_release_session_e2e.py::owner_message_work_actions ... started
FORGEL_TEST_EVENT {"duration": 3.029457, "status": "passed", "test": "run_release_session_e2e.py::owner_message_after_stopped_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_work_actions", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_work_actions ... passed in 4.262s
SCENARIO run_release_session_e2e.py::owner_message_work_actions ... started
FORGEL_TEST_EVENT {"duration": 4.261771, "status": "passed", "test": "run_release_session_e2e.py::owner_message_work_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_work_actions", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_work_actions ... passed in 4.256s
SCENARIO run_release_session_e2e.py::owner_message_after_stopped_release ... started
FORGEL_TEST_EVENT {"duration": 4.255949, "status": "passed", "test": "run_release_session_e2e.py::owner_message_work_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_after_stopped_release", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_after_stopped_release ... passed in 2.988s
SCENARIO run_release_session_e2e.py::owner_message_after_finished_release ... started
FORGEL_TEST_EVENT {"duration": 2.988406, "status": "passed", "test": "run_release_session_e2e.py::owner_message_after_stopped_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_after_finished_release", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_after_finished_release ... passed in 3.035s
SCENARIO run_release_session_e2e.py::owner_message_between_tasks_request ... started
FORGEL_TEST_EVENT {"duration": 3.034868, "status": "passed", "test": "run_release_session_e2e.py::owner_message_after_finished_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_between_tasks_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_between_tasks_request ... passed in 2.232s
SCENARIO run_release_session_e2e.py::owner_message_paused_release_request ... started
FORGEL_TEST_EVENT {"duration": 2.232318, "status": "passed", "test": "run_release_session_e2e.py::owner_message_between_tasks_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_paused_release_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_paused_release_request ... passed in 2.157s
SCENARIO run_release_session_e2e.py::owner_message_planned_release_request ... started
FORGEL_TEST_EVENT {"duration": 2.157157, "status": "passed", "test": "run_release_session_e2e.py::owner_message_paused_release_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_planned_release_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_planned_release_request ... passed in 2.154s
FORGEL_TEST_EVENT {"duration": 2.154408, "status": "passed", "test": "run_release_session_e2e.py::owner_message_planned_release_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_new_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_new_request ... started
SCENARIO run_release_session_e2e.py::owner_message_new_request ... passed in 3.051s
SCENARIO run_release_session_e2e.py::owner_message_roadmap_request ... started
FORGEL_TEST_EVENT {"duration": 3.050608, "status": "passed", "test": "run_release_session_e2e.py::owner_message_new_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_roadmap_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_roadmap_request ... passed in 5.068s
SCENARIO run_release_session_e2e.py::owner_message_confined_replan ... started
FORGEL_TEST_EVENT {"duration": 5.068301, "status": "passed", "test": "run_release_session_e2e.py::owner_message_roadmap_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_confined_replan", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.223519, "status": "passed", "test": "run_release_session_e2e.py::owner_message_confined_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_confined_replan ... passed in 4.224s
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... started
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... passed in 6.587s
SCENARIO run_release_session_e2e.py::owner_message_release_finalization ... started
FORGEL_TEST_EVENT {"duration": 6.586631, "status": "passed", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_release_finalization", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_release_finalization ... passed in 3.665s
SCENARIO run_release_session_e2e.py::owner_message_release_audit ... started
FORGEL_TEST_EVENT {"duration": 3.66451, "status": "passed", "test": "run_release_session_e2e.py::owner_message_release_finalization", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_release_audit", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_release_audit ... passed in 4.358s
SCENARIO run_release_session_e2e.py::owner_message_review ... started
FORGEL_TEST_EVENT {"duration": 4.358138, "status": "passed", "test": "run_release_session_e2e.py::owner_message_release_audit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_review", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_review ... passed in 4.710s
FORGEL_TEST_EVENT {"duration": 4.709574, "status": "passed", "test": "run_release_session_e2e.py::owner_message_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_quality_verification", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_quality_verification ... started
SCENARIO run_release_session_e2e.py::owner_message_quality_verification ... passed in 4.696s
SCENARIO run_release_session_e2e.py::owner_message_planning ... started
FORGEL_TEST_EVENT {"duration": 4.69561, "status": "passed", "test": "run_release_session_e2e.py::owner_message_quality_verification", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_planning", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_planning ... passed in 5.764s
FORGEL_TEST_EVENT {"duration": 5.764072, "status": "passed", "test": "run_release_session_e2e.py::owner_message_planning", "type": "test_finish"}
SCENARIO run_release_session_e2e.py::owner_message_other_agent ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_other_agent", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_other_agent ... passed in 4.886s
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... started
FORGEL_TEST_EVENT {"duration": 4.88605, "status": "passed", "test": "run_release_session_e2e.py::owner_message_other_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... passed in 11.076s
FORGEL_TEST_EVENT {"duration": 11.075756, "status": "passed", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_finish"}
INFO state reset: the scenarios ran in two orders taking 150.5s and their fresh-state reset took 16.81s (observation only)
=== RELEASE SESSION E2E ===
PASS with the real daemon working on a task, two owner messages are taken up in order after the single step in progress, answered while the task still runs and the task then resumes from the step it reached [every checked fact holds; roles ['coding', 'classify', 'agent', 'classify', 'agent', 'coding', 'completion', 'review', 'verdict_gate']; actions ['write_file']; missing []; daemon exit 0]
PASS with a release chosen and its planning under way, the real interactive session answers with that release named and planning under way, never that no release is in progress [every checked fact holds; answer "Live work state (read from the project's records at the moment of this answer; reading it changes nothing):\nCurrent release: 20270101192028604689_show-the-ten-most-recent-commands-above-the-pale — Show the recent commands\nRelease stage: planning — planning the release (the plan and its tasks are not"]
PASS the step-level interruption holds for an agent other than the coding agent: the requirements writer yields after its single step, the message is answered and its work continues [every checked fact holds; roles ['spec', 'classify', 'agent', 'coding', 'coding', 'completion', 'review', 'verdict_gate']; actions ['write_file']; daemon exit 0]
PASS planning: a message sent while the stage works is taken up after the single step in progress and the stage carries on [every checked fact holds; roles ['planner', 'classify', 'agent', 'spec', 'spec', 'gate', 'coding', 'coding', 'completion', 'review', 'verdict_gate']]
PASS quality verification: a message sent while the stage works is taken up after the single step in progress and the stage carries on [every checked fact holds; roles ['coding', 'coding', 'completion', 'classify', 'agent', 'review', 'verdict_gate']]
PASS review: a message sent while the stage works is taken up after the single step in progress and the stage carries on [every checked fact holds; roles ['coding', 'coding', 'completion', 'review', 'classify', 'agent', 'verdict_gate']]
PASS release audit: a message sent while the stage works is taken up after the single step in progress and the stage carries on [every checked fact holds; roles ['audit', 'classify', 'agent', 'audit_gate', 'completion']]
PASS release finalization: a message sent while the stage works is taken up after the single step in progress and the stage carries on [every checked fact holds; roles ['completion', 'classify', 'agent']]
PASS requests to change the current and a queued task's requirements rewrite both requirements, keep the queued task queued and let the current task continue to completion [every checked fact holds; current done requirements ['the tool must also show a status line']; queued pending requirements ['the report must also name the release']; roles ['coding', 'classify', 'agent', 'classify', 'agent', 'spec', 'narrate', 'spec', 'narrate', 'coding', 'completion', 'review', 'verdict_gate']]
PASS a request to change the running release during active work replans that release confined to it while work is suspended and the roadmap, product description, other releases and sizing stay untouched [every checked fact holds; daemon exit 0; unhandled []]
PASS a new request unrelated to the active release is recorded on the roadmap while the task resumes and completes, without sizing, planning or starting it [every checked fact holds; roadmap [{'title': 'Existing later release', 'status': 'recorded later release', 'release': '', 'functionality': 'Existing later functionality.', 'request_digest': ''}, {'title': 'Add billing exports', 'status': 'recorded later release', 'release': '', 'functionality': 'Add billing exports to a later release.', 'request_digest': ''}]; roles ['coding', 'classify', 'agent', 'narrate', 'coding', 'completion', 'review', 'verdict_gate']]
PASS with no release active, a new owner request is handed immediately to sizing and planning instead of being recorded on the roadmap [every checked fact holds; roles ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate']; releases 1; tasks 1; roadmap []]
PASS with a current release that is planned and its tasks ['pending'], a new request unrelated to it is recorded on the roadmap as one entry while the release, its tasks and the existing roadmap entry stay as they were [every checked fact holds; roles ['classify', 'agent', 'narrate']; release planned]
PASS with a current release that is running and its tasks ['paused'], a new request unrelated to it is recorded on the roadmap as one entry while the release, its tasks and the existing roadmap entry stay as they were [every checked fact holds; roles ['classify', 'agent', 'narrate']; release running]
PASS with a current release that is running and its tasks ['done', 'pending'], a new request unrelated to it is recorded on the roadmap as one entry while the release, its tasks and the existing roadmap entry stay as they were [every checked fact holds; roles ['classify', 'agent', 'narrate']; release running]
PASS with no current release left after a released release, a new owner request is handed straight to sizing and planning, producing a new release with its task and leaving the roadmap and the earlier release unchanged [every checked fact holds; roles ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate']; releases 2; tasks 2; roadmap [{'title': 'Existing later release', 'status': 'recorded later release', 'release': '', 'functionality': 'Existing later functionality.', 'request_digest': ''}]]
PASS with no current release left after a stopped release, a new owner request is handed straight to sizing and planning, producing a new release with its task and leaving the roadmap and the earlier release unchanged [every checked fact holds; roles ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate']; releases 2; tasks 2; roadmap [{'title': 'Existing later release', 'status': 'recorded later release', 'release': '', 'functionality': 'Existing later functionality.', 'request_digest': ''}]]
PASS while a task runs, the owner's requests to cancel the task and stop the release are each carried out through the chat agent at the step boundary and neither is dropped [every checked fact holds; task cancelled; release stopped; queued pending]
PASS owner_message_step_boundary: repeated in another order gives the same outcome [first run: {'facts': {'both messages reached the running daemon': True, 'the daemon took them up in order after one step and before the next': True, 'both answers are distinct, in order and neither was merged': True, 'the question is answered from the roadmap, release, task and control flow': True, 'the daemon reported the step boundary and the resumption': True, 'the task resumed from the step it reached and completed': True, 'no message waited for a later iteration': True}, 'coding_calls': 2, 'agent_calls': 2, 'actions': ['write_file'], 'first_answer_has_state': True, 'second_answer': 'The next stage follows the recorded release order.', 'step_boundary_logged': True, 'resume_logged': True, 'task_status': 'done', 'release_count': 1, 'planning': {'facts': {'the question was answered in a real interactive session': True, 'the answer named the release being planned': True, 'the answer said planning is under way': True, 'the answer named the agent planning it': True, 'the answer never said no release is in progress': True, 'planning carried on to its recorded plan': True}, 'answer_named_release': True, 'answer_said_planning': True, 'answer_named_planner': True, 'task_count': 2, 'release_recorded': True}}; repeated run: {'facts': {'both messages reached the running daemon': True, 'the daemon took them up in order after one step and before the next': True, 'both answers are distinct, in order and neither was merged': True, 'the question is answered from the roadmap, release, task and control flow': True, 'the daemon reported the step boundary and the resumption': True, 'the task resumed from the step it reached and completed': True, 'no message waited for a later iteration': True}, 'coding_calls': 2, 'agent_calls': 2, 'actions': ['write_file'], 'first_answer_has_state': True, 'second_answer': 'The next stage follows the recorded release order.', 'step_boundary_logged': True, 'resume_logged': True, 'task_status': 'done', 'release_count': 1, 'planning': {'facts': {'the question was answered in a real interactive session': True, 'the answer named the release being planned': True, 'the answer said planning is under way': True, 'the answer named the agent planning it': True, 'the answer never said no release is in progress': True, 'planning carried on to its recorded plan': True}, 'answer_named_release': True, 'answer_said_planning': True, 'answer_named_planner': True, 'task_count': 2, 'release_recorded': True}}]
PASS owner_message_other_agent: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, "the non-coding agent's step was the one in progress": True, 'the answer was given while the task was still running': True, 'the daemon reported the step boundary and the resumption': True, "the interrupted agent's work was kept and the task completed": True}, 'roles': ['spec', 'classify', 'agent', 'coding', 'coding', 'completion', 'review', 'verdict_gate'], 'spec_written': True, 'actions': ['write_file'], 'task_status': 'done'}; repeated run: {'facts': {'the owner message reached the running daemon': True, "the non-coding agent's step was the one in progress": True, 'the answer was given while the task was still running': True, 'the daemon reported the step boundary and the resumption': True, "the interrupted agent's work was kept and the task completed": True}, 'roles': ['spec', 'classify', 'agent', 'coding', 'coding', 'completion', 'review', 'verdict_gate'], 'spec_written': True, 'actions': ['write_file'], 'task_status': 'done'}]
PASS owner_message_planning: repeated in another order gives the same outcome [first run: {'facts': {'the message reached the running daemon': True, 'planner: the message was taken up after one step and before the next step of the stage': True, 'the message was answered while the stage ran': True, 'the daemon recorded the step boundary and the resumption': True, 'no message waited for a later iteration': True, 'planning carried on to its own outcome': True, 'the answer named the release being planned as in planning': True}, 'roles': ['planner', 'classify', 'agent', 'spec', 'spec', 'gate', 'coding', 'coding', 'completion', 'review', 'verdict_gate'], 'task_count': 2, 'release_count': 1}; repeated run: {'facts': {'the message reached the running daemon': True, 'planner: the message was taken up after one step and before the next step of the stage': True, 'the message was answered while the stage ran': True, 'the daemon recorded the step boundary and the resumption': True, 'no message waited for a later iteration': True, 'planning carried on to its own outcome': True, 'the answer named the release being planned as in planning': True}, 'roles': ['planner', 'classify', 'agent', 'spec', 'spec', 'gate', 'coding', 'coding', 'completion', 'review', 'verdict_gate'], 'task_count': 2, 'release_count': 1}]
PASS owner_message_quality_verification: repeated in another order gives the same outcome [first run: {'facts': {'the message reached the running daemon': True, 'quality verification: the message was taken up after one step and before the next step of the stage': True, 'the message was answered while the stage ran': True, 'the daemon recorded the step boundary and the resumption': True, 'no message waited for a later iteration': True, 'the running check finished before the message was taken up': True, 'quality verification carried on to its own outcome': True}, 'roles': ['coding', 'coding', 'completion', 'classify', 'agent', 'review', 'verdict_gate'], 'task_status': 'done'}; repeated run: {'facts': {'the message reached the running daemon': True, 'quality verification: the message was taken up after one step and before the next step of the stage': True, 'the message was answered while the stage ran': True, 'the daemon recorded the step boundary and the resumption': True, 'no message waited for a later iteration': True, 'the running check finished before the message was taken up': True, 'quality verification carried on to its own outcome': True}, 'roles': ['coding', 'coding', 'completion', 'classify', 'agent', 'review', 'verdict_gate'], 'task_status': 'done'}]
PASS owner_message_review: repeated in another order gives the same outcome [first run: {'facts': {'the message reached the running daemon': True, 'review: the message was taken up after one step and before the next step of the stage': True, 'the message was answered while the stage ran': True, 'the daemon recorded the step boundary and the resumption': True, 'no message waited for a later iteration': True, 'review carried on to its own outcome': True}, 'roles': ['coding', 'coding', 'completion', 'review', 'classify', 'agent', 'verdict_gate'], 'task_status': 'done'}; repeated run: {'facts': {'the message reached the running daemon': True, 'review: the message was taken up after one step and before the next step of the stage': True, 'the message was answered while the stage ran': True, 'the daemon recorded the step boundary and the resumption': True, 'no message waited for a later iteration': True, 'review carried on to its own outcome': True}, 'roles': ['coding', 'coding', 'completion', 'review', 'classify', 'agent', 'verdict_gate'], 'task_status': 'done'}]
PASS owner_message_release_audit: repeated in another order gives the same outcome [first run: {'facts': {'the message reached the running daemon': True, 'audit: the message was taken up after one step and before the next step of the stage': True, 'the message was answered while the stage ran': True, 'the daemon recorded the step boundary and the resumption': True, 'no message waited for a later iteration': True, 'release audit carried on to its own outcome': True}, 'roles': ['audit', 'classify', 'agent', 'audit_gate', 'completion'], 'release_status': 'tagged', 'audit_verdict': 'pass'}; repeated run: {'facts': {'the message reached the running daemon': True, 'audit: the message was taken up after one step and before the next step of the stage': True, 'the message was answered while the stage ran': True, 'the daemon recorded the step boundary and the resumption': True, 'no message waited for a later iteration': True, 'release audit carried on to its own outcome': True}, 'roles': ['audit', 'classify', 'agent', 'audit_gate', 'completion'], 'release_status': 'tagged', 'audit_verdict': 'pass'}]
PASS owner_message_release_finalization: repeated in another order gives the same outcome [first run: {'facts': {'the message reached the running daemon': True, 'completion: the message was taken up after one step of release finalization and before the release was published': True, 'the message was answered while release finalization ran': True, 'the daemon recorded the step boundary and the resumption': True, 'no message waited for a later iteration': True, 'release finalization carried on to its own outcome': True}, 'roles': ['completion', 'classify', 'agent'], 'release_status': 'tagged', 'version': '0.1.0'}; repeated run: {'facts': {'the message reached the running daemon': True, 'completion: the message was taken up after one step of release finalization and before the release was published': True, 'the message was answered while release finalization ran': True, 'the daemon recorded the step boundary and the resumption': True, 'no message waited for a later iteration': True, 'release finalization carried on to its own outcome': True}, 'roles': ['completion', 'classify', 'agent'], 'release_status': 'tagged', 'version': '0.1.0'}]
PASS owner_message_task_respec: repeated in another order gives the same outcome [first run: {'facts': {'both messages reached the running daemon': True, "the current task's requirements were rewritten": True, "the queued task's requirements were rewritten and it stays queued": True, 'the current task continued under the new requirements without being restarted': True, 'the change stayed confined to the named tasks': True, 'the messages were handled in order at the step boundary': True}, 'current_status': 'done', 'queued_status': 'pending', 'current_changed': True, 'queued_changed': True, 'coding_calls': 2, 'actions': ['write_file']}; repeated run: {'facts': {'both messages reached the running daemon': True, "the current task's requirements were rewritten": True, "the queued task's requirements were rewritten and it stays queued": True, 'the current task continued under the new requirements without being restarted': True, 'the change stayed confined to the named tasks': True, 'the messages were handled in order at the step boundary': True}, 'current_status': 'done', 'queued_status': 'pending', 'current_changed': True, 'queued_changed': True, 'coding_calls': 2, 'actions': ['write_file']}]
PASS owner_message_confined_replan: repeated in another order gives the same outcome [first run: {'facts': {"the owner's replan was carried out and stated": True, 'the added requirement is in the new plan': True, 'no volume sizing step ran': True, 'the product description is unchanged': True, 'the roadmap is unchanged': True, 'the sizing of other requests is unchanged': True, 'every other release and its tasks are unchanged': True, 'the daemon took the message at its step boundary': True, 'the unfinished running task is recorded as replaced': True, "the release continues with the new plan's tasks": True}, 'plan_recorded': True, 'sizing_prompts': 0, 'release_status': 'planned', 'answer_replanned': True}; repeated run: {'facts': {"the owner's replan was carried out and stated": True, 'the added requirement is in the new plan': True, 'no volume sizing step ran': True, 'the product description is unchanged': True, 'the roadmap is unchanged': True, 'the sizing of other requests is unchanged': True, 'every other release and its tasks are unchanged': True, 'the daemon took the message at its step boundary': True, 'the unfinished running task is recorded as replaced': True, "the release continues with the new plan's tasks": True}, 'plan_recorded': True, 'sizing_prompts': 0, 'release_status': 'planned', 'answer_replanned': True}]
PASS owner_message_roadmap_request: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the active release is unchanged apart from the resumed task': True, 'the task resumed and completed': True}, 'roadmap_titles': ['Existing later release', 'Add billing exports'], 'roadmap_added': 1, 'sizing_prompts': 0, 'planner_prompts': 0, 'task_status': 'done'}; repeated run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the active release is unchanged apart from the resumed task': True, 'the task resumed and completed': True}, 'roadmap_titles': ['Existing later release', 'Add billing exports'], 'roadmap_added': 1, 'sizing_prompts': 0, 'planner_prompts': 0, 'task_status': 'done'}]
PASS owner_message_new_request: repeated in another order gives the same outcome [first run: {'facts': {'the new request reached the daemon with no release active': True, 'sizing ran immediately from the request': True, 'planning ran immediately and produced a release with a task': True, 'the request was not recorded on the roadmap instead': True, 'no coding work ran before the observation': True}, 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_kind': 'one_release', 'release_count': 1, 'task_count': 1, 'roadmap_count': 0, 'answer_present': True}; repeated run: {'facts': {'the new request reached the daemon with no release active': True, 'sizing ran immediately from the request': True, 'planning ran immediately and produced a release with a task': True, 'the request was not recorded on the roadmap instead': True, 'no coding work ran before the observation': True}, 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_kind': 'one_release', 'release_count': 1, 'task_count': 1, 'roadmap_count': 0, 'answer_present': True}]
PASS owner_message_planned_release_request: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the current release keeps its plan, tasks and state': True}, 'release_status': 'planned', 'task_statuses': ['pending'], 'roles': ['classify', 'agent', 'narrate'], 'sizing_prompts': 0, 'planner_prompts': 0, 'roadmap_count': 2}; repeated run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the current release keeps its plan, tasks and state': True}, 'release_status': 'planned', 'task_statuses': ['pending'], 'roles': ['classify', 'agent', 'narrate'], 'sizing_prompts': 0, 'planner_prompts': 0, 'roadmap_count': 2}]
PASS owner_message_paused_release_request: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the current release keeps its plan, tasks and state': True}, 'release_status': 'running', 'task_statuses': ['paused'], 'roles': ['classify', 'agent', 'narrate'], 'sizing_prompts': 0, 'planner_prompts': 0, 'roadmap_count': 2}; repeated run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the current release keeps its plan, tasks and state': True}, 'release_status': 'running', 'task_statuses': ['paused'], 'roles': ['classify', 'agent', 'narrate'], 'sizing_prompts': 0, 'planner_prompts': 0, 'roadmap_count': 2}]
PASS owner_message_between_tasks_request: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the current release keeps its plan, tasks and state': True}, 'release_status': 'running', 'task_statuses': ['done', 'pending'], 'roles': ['classify', 'agent', 'narrate'], 'sizing_prompts': 0, 'planner_prompts': 0, 'roadmap_count': 2}; repeated run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the current release keeps its plan, tasks and state': True}, 'release_status': 'running', 'task_statuses': ['done', 'pending'], 'roles': ['classify', 'agent', 'narrate'], 'sizing_prompts': 0, 'planner_prompts': 0, 'roadmap_count': 2}]
PASS owner_message_after_finished_release: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, 'the request was sized and planned immediately': True, 'nothing was recorded on the roadmap in its place': True, 'the earlier release keeps its own state': True, 'no coding work ran before the observation': True}, 'release_status': 'released', 'task_statuses': ['done'], 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_prompts': 1, 'planner_prompts': 1, 'release_count': 2, 'task_count': 2, 'roadmap_count': 1}; repeated run: {'facts': {'the owner message reached the running daemon': True, 'the request was sized and planned immediately': True, 'nothing was recorded on the roadmap in its place': True, 'the earlier release keeps its own state': True, 'no coding work ran before the observation': True}, 'release_status': 'released', 'task_statuses': ['done'], 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_prompts': 1, 'planner_prompts': 1, 'release_count': 2, 'task_count': 2, 'roadmap_count': 1}]
PASS owner_message_after_stopped_release: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, 'the request was sized and planned immediately': True, 'nothing was recorded on the roadmap in its place': True, 'the earlier release keeps its own state': True, 'no coding work ran before the observation': True}, 'release_status': 'stopped', 'task_statuses': ['pending'], 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_prompts': 1, 'planner_prompts': 1, 'release_count': 2, 'task_count': 2, 'roadmap_count': 1}; repeated run: {'facts': {'the owner message reached the running daemon': True, 'the request was sized and planned immediately': True, 'nothing was recorded on the roadmap in its place': True, 'the earlier release keeps its own state': True, 'no coding work ran before the observation': True}, 'release_status': 'stopped', 'task_statuses': ['pending'], 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_prompts': 1, 'planner_prompts': 1, 'release_count': 2, 'task_count': 2, 'roadmap_count': 1}]
PASS owner_message_work_actions: repeated in another order gives the same outcome [first run: {'facts': {'both messages reached the running daemon': True, 'the running task is cancelled and not worked further': True, 'the release is stopped and no further task starts': True, 'the daemon took both actions at the step boundary and resumed': True}, 'task_status': 'cancelled', 'queued_status': 'pending', 'release_status': 'stopped', 'coding_calls': 1, 'step_boundaries': 2}; repeated run: {'facts': {'both messages reached the running daemon': True, 'the running task is cancelled and not worked further': True, 'the release is stopped and no further task starts': True, 'the daemon took both actions at the step boundary and resumed': True}, 'task_status': 'cancelled', 'queued_status': 'pending', 'release_status': 'stopped', 'coding_calls': 1, 'step_boundaries': 2}]
PASS release session e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 34, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_every_stage_owner_message_uptake tests.test_owner_message_interruption tests.test_release_selection_gate
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_a_batch_of_tool_calls_takes_a_message_between_the_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_a_batch_of_tool_calls_takes_a_message_between_the_calls", "type": "test_start"}
passed tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_a_batch_of_tool_calls_takes_a_message_between_the_calls (0.380s)
FORGEL_TEST_EVENT {"duration": 0.379967, "status": "passed", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_a_batch_of_tool_calls_takes_a_message_between_the_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_next_release_selection_takes_a_message_between_its_steps", "type": "test_start"}
running tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_next_release_selection_takes_a_message_between_its_steps
passed tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_next_release_selection_takes_a_message_between_its_steps (0.386s)
FORGEL_TEST_EVENT {"duration": 0.385721, "status": "passed", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_next_release_selection_takes_a_message_between_its_steps", "type": "test_finish"}
running tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_product_description_upkeep_takes_a_message_between_its_steps
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_product_description_upkeep_takes_a_message_between_its_steps", "type": "test_start"}
passed tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_product_description_upkeep_takes_a_message_between_its_steps (0.390s)
FORGEL_TEST_EVENT {"duration": 0.390446, "status": "passed", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_product_description_upkeep_takes_a_message_between_its_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_quality_verification_takes_a_message_between_its_commands", "type": "test_start"}
running tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_quality_verification_takes_a_message_between_its_commands
passed tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_quality_verification_takes_a_message_between_its_commands (1.247s)
FORGEL_TEST_EVENT {"duration": 1.247062, "status": "passed", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_quality_verification_takes_a_message_between_its_commands", "type": "test_finish"}
running tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_release_audit_takes_a_message_between_its_steps
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_release_audit_takes_a_message_between_its_steps", "type": "test_start"}
passed tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_release_audit_takes_a_message_between_its_steps (0.472s)
FORGEL_TEST_EVENT {"duration": 0.471876, "status": "passed", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_release_audit_takes_a_message_between_its_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_release_finalization_takes_a_message_between_its_steps", "type": "test_start"}
running tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_release_finalization_takes_a_message_between_its_steps
passed tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_release_finalization_takes_a_message_between_its_steps (0.920s)
FORGEL_TEST_EVENT {"duration": 0.919789, "status": "passed", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_release_finalization_takes_a_message_between_its_steps", "type": "test_finish"}
running tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_sizing_and_planning_take_a_message_between_their_steps
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_sizing_and_planning_take_a_message_between_their_steps", "type": "test_start"}
passed tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_sizing_and_planning_take_a_message_between_their_steps (0.365s)
FORGEL_TEST_EVENT {"duration": 0.365411, "status": "passed", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_sizing_and_planning_take_a_message_between_their_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_the_release_audit_takes_a_message_between_its_review_parts", "type": "test_start"}
running tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_the_release_audit_takes_a_message_between_its_review_parts
passed tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_the_release_audit_takes_a_message_between_its_review_parts (0.381s)
FORGEL_TEST_EVENT {"duration": 0.380994, "status": "passed", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_the_release_audit_takes_a_message_between_its_review_parts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_the_release_finalizer_takes_a_message_between_its_steps", "type": "test_start"}
running tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_the_release_finalizer_takes_a_message_between_its_steps
passed tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_the_release_finalizer_takes_a_message_between_its_steps (0.384s)
FORGEL_TEST_EVENT {"duration": 0.384358, "status": "passed", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_the_release_finalizer_takes_a_message_between_its_steps", "type": "test_finish"}
running tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_the_review_verdict_gate_takes_a_message_between_its_steps
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_the_review_verdict_gate_takes_a_message_between_its_steps", "type": "test_start"}
passed tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_the_review_verdict_gate_takes_a_message_between_its_steps (0.383s)
FORGEL_TEST_EVENT {"duration": 0.38285, "status": "passed", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_the_review_verdict_gate_takes_a_message_between_its_steps", "type": "test_finish"}
running tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_work_a_message_starts_yields_to_a_waiting_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_work_a_message_starts_yields_to_a_waiting_message", "type": "test_start"}
passed tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_work_a_message_starts_yields_to_a_waiting_message (0.225s)
FORGEL_TEST_EVENT {"duration": 0.225386, "status": "passed", "test": "tests.test_every_stage_owner_message_uptake.EveryStageUptakeTest.test_work_a_message_starts_yields_to_a_waiting_message", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues (1.620s)
FORGEL_TEST_EVENT {"duration": 1.62001, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once (0.911s)
FORGEL_TEST_EVENT {"duration": 0.910528, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap (1.395s)
FORGEL_TEST_EVENT {"duration": 1.394726, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action (1.321s)
FORGEL_TEST_EVENT {"duration": 1.320981, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing (1.169s)
FORGEL_TEST_EVENT {"duration": 1.168965, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues (1.186s)
FORGEL_TEST_EVENT {"duration": 1.186172, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state (1.393s)
FORGEL_TEST_EVENT {"duration": 1.393492, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary (1.662s)
FORGEL_TEST_EVENT {"duration": 1.662104, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements (1.952s)
FORGEL_TEST_EVENT {"duration": 1.952392, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled (1.161s)
FORGEL_TEST_EVENT {"duration": 1.161376, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported (1.242s)
FORGEL_TEST_EVENT {"duration": 1.241531, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported (1.402s)
FORGEL_TEST_EVENT {"duration": 1.402131, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues (1.328s)
FORGEL_TEST_EVENT {"duration": 1.327606, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished (1.200s)
FORGEL_TEST_EVENT {"duration": 1.199808, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task (1.457s)
FORGEL_TEST_EVENT {"duration": 1.457184, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order (1.478s)
FORGEL_TEST_EVENT {"duration": 1.478224, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes (1.430s)
FORGEL_TEST_EVENT {"duration": 1.430071, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state (1.398s)
FORGEL_TEST_EVENT {"duration": 1.39822, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_reviewer_yields_after_its_step_and_continues", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_reviewer_yields_after_its_step_and_continues
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_reviewer_yields_after_its_step_and_continues (1.565s)
FORGEL_TEST_EVENT {"duration": 1.565472, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_reviewer_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles (1.308s)
FORGEL_TEST_EVENT {"duration": 1.308393, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_finish"}
running tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt", "type": "test_start"}
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000105, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt", "type": "test_finish"}
running tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt", "type": "test_start"}
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000109, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description", "type": "test_start"}
running tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description (0.000s)
FORGEL_TEST_EVENT {"duration": 8.5e-05, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate", "type": "test_start"}
running tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000116, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one", "type": "test_start"}
running tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one
passed tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one (0.000s)
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one", "type": "test_finish"}
running tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first
passed tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next
passed tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next
passed tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first", "type": "test_start"}
passed tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie (0.000s)
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.3e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable (0.000s)
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
FORGEL_TEST_EVENT {"duration": 0.000348, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001939, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_owner_message_behaviours", "type": "test_start"}
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_owner_message_behaviours
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_owner_message_behaviours (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001333, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_owner_message_behaviours", "type": "test_finish"}
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001399, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
running tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
running tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.000s)
FORGEL_TEST_EVENT {"duration": 9.3e-05, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}

----------------------------------------------------------------------
Ran 47 tests in 33.126s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 47, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
