# Task QA: Prove daemon-owned user-message handling and routing in a real end-to-end run

- Task: `20261223135007_prove-daemon-owned-user-message-handling`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-23T15:20:41+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=owner_message_step_boundary,owner_message_other_agent,owner_message_task_respec,owner_message_confined_replan,owner_message_roadmap_request,owner_message_new_request,owner_message_planned_release_request,owner_message_paused_release_request,owner_message_between_tasks_request,owner_message_after_finished_release,owner_message_after_stopped_release python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... passed in 4.631s
SCENARIO run_release_session_e2e.py::owner_message_other_agent ... started
FORGEL_TEST_EVENT {"duration": 4.631333, "status": "passed", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_other_agent", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_other_agent ... passed in 3.737s
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... started
FORGEL_TEST_EVENT {"duration": 3.736729, "status": "passed", "test": "run_release_session_e2e.py::owner_message_other_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... passed in 5.377s
FORGEL_TEST_EVENT {"duration": 5.376711, "status": "passed", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_confined_replan", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_confined_replan ... started
FORGEL_TEST_EVENT {"duration": 3.403383, "status": "passed", "test": "run_release_session_e2e.py::owner_message_confined_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_roadmap_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_confined_replan ... passed in 3.403s
SCENARIO run_release_session_e2e.py::owner_message_roadmap_request ... started
SCENARIO run_release_session_e2e.py::owner_message_roadmap_request ... passed in 3.775s
SCENARIO run_release_session_e2e.py::owner_message_new_request ... started
FORGEL_TEST_EVENT {"duration": 3.775085, "status": "passed", "test": "run_release_session_e2e.py::owner_message_roadmap_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_new_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_new_request ... passed in 2.184s
FORGEL_TEST_EVENT {"duration": 2.183948, "status": "passed", "test": "run_release_session_e2e.py::owner_message_new_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_planned_release_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_planned_release_request ... started
SCENARIO run_release_session_e2e.py::owner_message_planned_release_request ... passed in 1.447s
SCENARIO run_release_session_e2e.py::owner_message_paused_release_request ... started
FORGEL_TEST_EVENT {"duration": 1.446842, "status": "passed", "test": "run_release_session_e2e.py::owner_message_planned_release_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_paused_release_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_paused_release_request ... passed in 1.385s
FORGEL_TEST_EVENT {"duration": 1.385214, "status": "passed", "test": "run_release_session_e2e.py::owner_message_paused_release_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_between_tasks_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_between_tasks_request ... started
SCENARIO run_release_session_e2e.py::owner_message_between_tasks_request ... passed in 1.388s
SCENARIO run_release_session_e2e.py::owner_message_after_finished_release ... started
FORGEL_TEST_EVENT {"duration": 1.387948, "status": "passed", "test": "run_release_session_e2e.py::owner_message_between_tasks_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_after_finished_release", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_after_finished_release ... passed in 2.186s
SCENARIO run_release_session_e2e.py::owner_message_after_stopped_release ... started
FORGEL_TEST_EVENT {"duration": 2.185636, "status": "passed", "test": "run_release_session_e2e.py::owner_message_after_finished_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_after_stopped_release", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_after_stopped_release ... passed in 2.259s
SCENARIO run_release_session_e2e.py::owner_message_after_stopped_release ... started
FORGEL_TEST_EVENT {"duration": 2.259111, "status": "passed", "test": "run_release_session_e2e.py::owner_message_after_stopped_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_after_stopped_release", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_after_stopped_release ... passed in 2.246s
SCENARIO run_release_session_e2e.py::owner_message_after_finished_release ... started
FORGEL_TEST_EVENT {"duration": 2.246437, "status": "passed", "test": "run_release_session_e2e.py::owner_message_after_stopped_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_after_finished_release", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_after_finished_release ... passed in 2.174s
FORGEL_TEST_EVENT {"duration": 2.174169, "status": "passed", "test": "run_release_session_e2e.py::owner_message_after_finished_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_between_tasks_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_between_tasks_request ... started
SCENARIO run_release_session_e2e.py::owner_message_between_tasks_request ... passed in 1.378s
SCENARIO run_release_session_e2e.py::owner_message_paused_release_request ... started
FORGEL_TEST_EVENT {"duration": 1.377678, "status": "passed", "test": "run_release_session_e2e.py::owner_message_between_tasks_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_paused_release_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_paused_release_request ... passed in 1.385s
SCENARIO run_release_session_e2e.py::owner_message_planned_release_request ... started
FORGEL_TEST_EVENT {"duration": 1.385097, "status": "passed", "test": "run_release_session_e2e.py::owner_message_paused_release_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_planned_release_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_planned_release_request ... passed in 1.403s
SCENARIO run_release_session_e2e.py::owner_message_new_request ... started
FORGEL_TEST_EVENT {"duration": 1.403015, "status": "passed", "test": "run_release_session_e2e.py::owner_message_planned_release_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_new_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_new_request ... passed in 2.076s
SCENARIO run_release_session_e2e.py::owner_message_roadmap_request ... started
FORGEL_TEST_EVENT {"duration": 2.075591, "status": "passed", "test": "run_release_session_e2e.py::owner_message_new_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_roadmap_request", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_roadmap_request ... passed in 3.829s
SCENARIO run_release_session_e2e.py::owner_message_confined_replan ... started
FORGEL_TEST_EVENT {"duration": 3.829471, "status": "passed", "test": "run_release_session_e2e.py::owner_message_roadmap_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_confined_replan", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_confined_replan ... passed in 3.432s
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... started
FORGEL_TEST_EVENT {"duration": 3.431922, "status": "passed", "test": "run_release_session_e2e.py::owner_message_confined_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_task_respec ... passed in 5.476s
FORGEL_TEST_EVENT {"duration": 5.476084, "status": "passed", "test": "run_release_session_e2e.py::owner_message_task_respec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_other_agent", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_other_agent ... started
SCENARIO run_release_session_e2e.py::owner_message_other_agent ... passed in 3.836s
FORGEL_TEST_EVENT {"duration": 3.835971, "status": "passed", "test": "run_release_session_e2e.py::owner_message_other_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... started
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... passed in 4.766s
FORGEL_TEST_EVENT {"duration": 4.766445, "status": "passed", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_finish"}
=== RELEASE SESSION E2E ===
PASS with the real daemon working on a task, two owner messages are taken up in order after the single step in progress, answered while the task still runs and the task then resumes from the step it reached [every checked fact holds; roles ['coding', 'classify', 'agent', 'classify', 'agent', 'coding', 'completion', 'review', 'verdict_gate']; actions ['write_file']; missing []; daemon exit 0]
PASS the step-level interruption holds for an agent other than the coding agent: the requirements writer yields after its single step, the message is answered and its work continues [every checked fact holds; roles ['spec', 'classify', 'agent', 'coding', 'coding', 'completion', 'review', 'verdict_gate']; actions ['write_file']; daemon exit 0]
PASS requests to change the current and a queued task's requirements rewrite both requirements, keep the queued task queued and let the current task continue to completion [every checked fact holds; current done requirements ['the tool must also show a status line']; queued pending requirements ['the report must also name the release']; roles ['coding', 'classify', 'agent', 'spec', 'narrate', 'classify', 'agent', 'spec', 'narrate', 'coding', 'completion', 'review', 'verdict_gate']]
PASS a request to change the running release during active work replans that release confined to it while work is suspended and the roadmap, product description, other releases and sizing stay untouched [every checked fact holds; daemon exit 0; unhandled []]
PASS a new request unrelated to the active release is recorded on the roadmap while the task resumes and completes, without sizing, planning or starting it [every checked fact holds; roadmap [{'title': 'Existing later release', 'status': 'recorded later release', 'release': '', 'functionality': 'Existing later functionality.', 'request_digest': ''}, {'title': 'Add billing exports', 'status': 'recorded later release', 'release': '', 'functionality': 'Add billing exports to a later release.', 'request_digest': ''}]; roles ['coding', 'classify', 'agent', 'narrate', 'coding', 'completion', 'review', 'verdict_gate']]
PASS with no release active, a new owner request is handed immediately to sizing and planning instead of being recorded on the roadmap [every checked fact holds; roles ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate']; releases 1; tasks 1; roadmap []]
PASS with a current release that is planned and its tasks ['pending'], a new request unrelated to it is recorded on the roadmap as one entry while the release, its tasks and the existing roadmap entry stay as they were [every checked fact holds; roles ['classify', 'agent', 'narrate']; release planned]
PASS with a current release that is running and its tasks ['paused'], a new request unrelated to it is recorded on the roadmap as one entry while the release, its tasks and the existing roadmap entry stay as they were [every checked fact holds; roles ['classify', 'agent', 'narrate']; release running]
PASS with a current release that is running and its tasks ['done', 'pending'], a new request unrelated to it is recorded on the roadmap as one entry while the release, its tasks and the existing roadmap entry stay as they were [every checked fact holds; roles ['classify', 'agent', 'narrate']; release running]
PASS with no current release left after a released release, a new owner request is handed straight to sizing and planning, producing a new release with its task and leaving the roadmap and the earlier release unchanged [every checked fact holds; roles ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate']; releases 2; tasks 2; roadmap [{'title': 'Existing later release', 'status': 'recorded later release', 'release': '', 'functionality': 'Existing later functionality.', 'request_digest': ''}]]
PASS with no current release left after a stopped release, a new owner request is handed straight to sizing and planning, producing a new release with its task and leaving the roadmap and the earlier release unchanged [every checked fact holds; roles ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate']; releases 2; tasks 2; roadmap [{'title': 'Existing later release', 'status': 'recorded later release', 'release': '', 'functionality': 'Existing later functionality.', 'request_digest': ''}]]
PASS owner_message_step_boundary: repeated in another order gives the same outcome [first run: {'facts': {'both messages reached the running daemon': True, 'the daemon took them up in order after one step and before the next': True, 'both answers are distinct, in order and neither was merged': True, 'the question is answered from the roadmap, release, task and control flow': True, 'the daemon reported the step boundary and the resumption': True, 'the task resumed from the step it reached and completed': True, 'no message waited for a later iteration': True}, 'coding_calls': 2, 'agent_calls': 2, 'actions': ['write_file'], 'first_answer_has_state': True, 'second_answer': 'The next stage follows the recorded release order.', 'step_boundary_logged': True, 'resume_logged': True, 'task_status': 'done', 'release_count': 1}; repeated run: {'facts': {'both messages reached the running daemon': True, 'the daemon took them up in order after one step and before the next': True, 'both answers are distinct, in order and neither was merged': True, 'the question is answered from the roadmap, release, task and control flow': True, 'the daemon reported the step boundary and the resumption': True, 'the task resumed from the step it reached and completed': True, 'no message waited for a later iteration': True}, 'coding_calls': 2, 'agent_calls': 2, 'actions': ['write_file'], 'first_answer_has_state': True, 'second_answer': 'The next stage follows the recorded release order.', 'step_boundary_logged': True, 'resume_logged': True, 'task_status': 'done', 'release_count': 1}]
PASS owner_message_other_agent: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, "the non-coding agent's step was the one in progress": True, 'the answer was given while the task was still running': True, 'the daemon reported the step boundary and the resumption': True, "the interrupted agent's work was kept and the task completed": True}, 'roles': ['spec', 'classify', 'agent', 'coding', 'coding', 'completion', 'review', 'verdict_gate'], 'spec_written': True, 'actions': ['write_file'], 'task_status': 'done'}; repeated run: {'facts': {'the owner message reached the running daemon': True, "the non-coding agent's step was the one in progress": True, 'the answer was given while the task was still running': True, 'the daemon reported the step boundary and the resumption': True, "the interrupted agent's work was kept and the task completed": True}, 'roles': ['spec', 'classify', 'agent', 'coding', 'coding', 'completion', 'review', 'verdict_gate'], 'spec_written': True, 'actions': ['write_file'], 'task_status': 'done'}]
PASS owner_message_task_respec: repeated in another order gives the same outcome [first run: {'facts': {'both messages reached the running daemon': True, "the current task's requirements were rewritten": True, "the queued task's requirements were rewritten and it stays queued": True, 'the current task continued under the new requirements without being restarted': True, 'the change stayed confined to the named tasks': True, 'the messages were handled in order at the step boundary': True}, 'current_status': 'done', 'queued_status': 'pending', 'current_changed': True, 'queued_changed': True, 'coding_calls': 2, 'actions': ['write_file']}; repeated run: {'facts': {'both messages reached the running daemon': True, "the current task's requirements were rewritten": True, "the queued task's requirements were rewritten and it stays queued": True, 'the current task continued under the new requirements without being restarted': True, 'the change stayed confined to the named tasks': True, 'the messages were handled in order at the step boundary': True}, 'current_status': 'done', 'queued_status': 'pending', 'current_changed': True, 'queued_changed': True, 'coding_calls': 2, 'actions': ['write_file']}]
PASS owner_message_confined_replan: repeated in another order gives the same outcome [first run: {'facts': {"the owner's replan was carried out and stated": True, 'the added requirement is in the new plan': True, 'no volume sizing step ran': True, 'the product description is unchanged': True, 'the roadmap is unchanged': True, 'the sizing of other requests is unchanged': True, 'every other release and its tasks are unchanged': True, 'the daemon took the message at its step boundary': True, 'the unfinished running task is recorded as replaced': True, "the release continues with the new plan's tasks": True}, 'plan_recorded': True, 'sizing_prompts': 0, 'release_status': 'planned', 'answer_replanned': True}; repeated run: {'facts': {"the owner's replan was carried out and stated": True, 'the added requirement is in the new plan': True, 'no volume sizing step ran': True, 'the product description is unchanged': True, 'the roadmap is unchanged': True, 'the sizing of other requests is unchanged': True, 'every other release and its tasks are unchanged': True, 'the daemon took the message at its step boundary': True, 'the unfinished running task is recorded as replaced': True, "the release continues with the new plan's tasks": True}, 'plan_recorded': True, 'sizing_prompts': 0, 'release_status': 'planned', 'answer_replanned': True}]
PASS owner_message_roadmap_request: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the active release is unchanged apart from the resumed task': True, 'the task resumed and completed': True}, 'roadmap_titles': ['Existing later release', 'Add billing exports'], 'roadmap_added': 1, 'sizing_prompts': 0, 'planner_prompts': 0, 'task_status': 'done'}; repeated run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the active release is unchanged apart from the resumed task': True, 'the task resumed and completed': True}, 'roadmap_titles': ['Existing later release', 'Add billing exports'], 'roadmap_added': 1, 'sizing_prompts': 0, 'planner_prompts': 0, 'task_status': 'done'}]
PASS owner_message_new_request: repeated in another order gives the same outcome [first run: {'facts': {'the new request reached the daemon with no release active': True, 'sizing ran immediately from the request': True, 'planning ran immediately and produced a release with a task': True, 'the request was not recorded on the roadmap instead': True, 'no coding work ran before the observation': True}, 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_kind': 'one_release', 'release_count': 1, 'task_count': 1, 'roadmap_count': 0, 'answer_present': True}; repeated run: {'facts': {'the new request reached the daemon with no release active': True, 'sizing ran immediately from the request': True, 'planning ran immediately and produced a release with a task': True, 'the request was not recorded on the roadmap instead': True, 'no coding work ran before the observation': True}, 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_kind': 'one_release', 'release_count': 1, 'task_count': 1, 'roadmap_count': 0, 'answer_present': True}]
PASS owner_message_planned_release_request: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the current release keeps its plan, tasks and state': True}, 'release_status': 'planned', 'task_statuses': ['pending'], 'roles': ['classify', 'agent', 'narrate'], 'sizing_prompts': 0, 'planner_prompts': 0, 'roadmap_count': 2}; repeated run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the current release keeps its plan, tasks and state': True}, 'release_status': 'planned', 'task_statuses': ['pending'], 'roles': ['classify', 'agent', 'narrate'], 'sizing_prompts': 0, 'planner_prompts': 0, 'roadmap_count': 2}]
PASS owner_message_paused_release_request: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the current release keeps its plan, tasks and state': True}, 'release_status': 'running', 'task_statuses': ['paused'], 'roles': ['classify', 'agent', 'narrate'], 'sizing_prompts': 0, 'planner_prompts': 0, 'roadmap_count': 2}; repeated run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the current release keeps its plan, tasks and state': True}, 'release_status': 'running', 'task_statuses': ['paused'], 'roles': ['classify', 'agent', 'narrate'], 'sizing_prompts': 0, 'planner_prompts': 0, 'roadmap_count': 2}]
PASS owner_message_between_tasks_request: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the current release keeps its plan, tasks and state': True}, 'release_status': 'running', 'task_statuses': ['done', 'pending'], 'roles': ['classify', 'agent', 'narrate'], 'sizing_prompts': 0, 'planner_prompts': 0, 'roadmap_count': 2}; repeated run: {'facts': {'the owner message reached the running daemon': True, 'the unrelated request is recorded on the roadmap': True, 'the existing roadmap entry stays whole': True, 'no sizing or planning ran and no new release or task started': True, 'the current release keeps its plan, tasks and state': True}, 'release_status': 'running', 'task_statuses': ['done', 'pending'], 'roles': ['classify', 'agent', 'narrate'], 'sizing_prompts': 0, 'planner_prompts': 0, 'roadmap_count': 2}]
PASS owner_message_after_finished_release: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, 'the request was sized and planned immediately': True, 'nothing was recorded on the roadmap in its place': True, 'the earlier release keeps its own state': True, 'no coding work ran before the observation': True}, 'release_status': 'released', 'task_statuses': ['done'], 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_prompts': 1, 'planner_prompts': 1, 'release_count': 2, 'task_count': 2, 'roadmap_count': 1}; repeated run: {'facts': {'the owner message reached the running daemon': True, 'the request was sized and planned immediately': True, 'nothing was recorded on the roadmap in its place': True, 'the earlier release keeps its own state': True, 'no coding work ran before the observation': True}, 'release_status': 'released', 'task_statuses': ['done'], 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_prompts': 1, 'planner_prompts': 1, 'release_count': 2, 'task_count': 2, 'roadmap_count': 1}]
PASS owner_message_after_stopped_release: repeated in another order gives the same outcome [first run: {'facts': {'the owner message reached the running daemon': True, 'the request was sized and planned immediately': True, 'nothing was recorded on the roadmap in its place': True, 'the earlier release keeps its own state': True, 'no coding work ran before the observation': True}, 'release_status': 'stopped', 'task_statuses': ['pending'], 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_prompts': 1, 'planner_prompts': 1, 'release_count': 2, 'task_count': 2, 'roadmap_count': 1}; repeated run: {'facts': {'the owner message reached the running daemon': True, 'the request was sized and planned immediately': True, 'nothing was recorded on the roadmap in its place': True, 'the earlier release keeps its own state': True, 'no coding work ran before the observation': True}, 'release_status': 'stopped', 'task_statuses': ['pending'], 'roles': ['classify', 'agent', 'product', 'sizing', 'planner', 'spec', 'gate', 'narrate'], 'sizing_prompts': 1, 'planner_prompts': 1, 'release_count': 2, 'task_count': 2, 'roadmap_count': 1}]
PASS state reset: every scenario starts from a fresh project state and the reset stays proportionate [the scenarios ran 11 time(s) in two orders taking 63.8s and their fresh-state reset took 8.24s (limit 47.83s)]
PASS release session e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 22, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_release_selection_gate tests.test_confined_replan
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt", "type": "test_finish"}
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt (0.000s)
running tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt (0.000s)
running tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000128, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one", "type": "test_start"}
running tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one
passed tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000135, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one", "type": "test_finish"}
running tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.1e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable", "type": "test_start"}
passed tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next
passed tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next
passed tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie
passed tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie (0.000s)
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable (0.000s)
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
FORGEL_TEST_EVENT {"duration": 0.000235, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.001s)
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_owner_message_behaviours
FORGEL_TEST_EVENT {"duration": 0.001463, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_owner_message_behaviours", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_owner_message_behaviours (0.001s)
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours
FORGEL_TEST_EVENT {"duration": 0.000947, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_owner_message_behaviours", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000968, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours", "type": "test_finish"}
running tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000109, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
running tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.000s)
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_finished_or_stopped_release_is_not_the_current_release", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_a_finished_or_stopped_release_is_not_the_current_release
passed tests.test_confined_replan.ConfinedReplanTest.test_a_finished_or_stopped_release_is_not_the_current_release (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021641, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_finished_or_stopped_release_is_not_the_current_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_new_request_still_refreshes_sizes_and_splits", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_a_new_request_still_refreshes_sizes_and_splits
passed tests.test_confined_replan.ConfinedReplanTest.test_a_new_request_still_refreshes_sizes_and_splits (0.051s)
FORGEL_TEST_EVENT {"duration": 0.050933, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_new_request_still_refreshes_sizes_and_splits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_queued_release_is_not_replanned_over_the_running_one", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_a_queued_release_is_not_replanned_over_the_running_one
passed tests.test_confined_replan.ConfinedReplanTest.test_a_queued_release_is_not_replanned_over_the_running_one (0.065s)
FORGEL_TEST_EVENT {"duration": 0.06492, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_queued_release_is_not_replanned_over_the_running_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_replan_leaves_sizing_product_and_roadmap_untouched", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_a_replan_leaves_sizing_product_and_roadmap_untouched
passed tests.test_confined_replan.ConfinedReplanTest.test_a_replan_leaves_sizing_product_and_roadmap_untouched (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063465, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_replan_leaves_sizing_product_and_roadmap_untouched", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_replan_updates_the_release_in_place", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_a_replan_updates_the_release_in_place
passed tests.test_confined_replan.ConfinedReplanTest.test_a_replan_updates_the_release_in_place (0.073s)
FORGEL_TEST_EVENT {"duration": 0.073261, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_replan_updates_the_release_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_routed_message_replans_the_current_open_release_when_idle", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_a_routed_message_replans_the_current_open_release_when_idle
passed tests.test_confined_replan.ConfinedReplanTest.test_a_routed_message_replans_the_current_open_release_when_idle (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099214, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_routed_message_replans_the_current_open_release_when_idle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_an_unnamed_replan_targets_the_current_open_release", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_an_unnamed_replan_targets_the_current_open_release
passed tests.test_confined_replan.ConfinedReplanTest.test_an_unnamed_replan_targets_the_current_open_release (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067677, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_an_unnamed_replan_targets_the_current_open_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_changes_nothing_and_reports_no_plan", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_changes_nothing_and_reports_no_plan
passed tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_changes_nothing_and_reports_no_plan (0.040s)
FORGEL_TEST_EVENT {"duration": 0.039814, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_changes_nothing_and_reports_no_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_does_not_write_a_request_document", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_does_not_write_a_request_document
passed tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_does_not_write_a_request_document (0.036s)
FORGEL_TEST_EVENT {"duration": 0.035523, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_does_not_write_a_request_document", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_the_surrounding_state_comparison_detects_changes", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_the_surrounding_state_comparison_detects_changes
passed tests.test_confined_replan.ConfinedReplanTest.test_the_surrounding_state_comparison_detects_changes (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020719, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_the_surrounding_state_comparison_detects_changes", "type": "test_finish"}

----------------------------------------------------------------------
Ran 26 tests in 0.544s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 26, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
