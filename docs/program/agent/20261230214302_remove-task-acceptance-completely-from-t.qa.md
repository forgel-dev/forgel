# Task QA: Remove task acceptance completely from the engine and re-point the declared real-terminal acceptance scenario

- Task: `20261230214302_remove-task-acceptance-completely-from-t`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-30T22:25:47+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=task_accept,task_send_back python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [Users/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-ksn7f9m7/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.2.0 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-ksn7f9m7/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-ksn7f9m7/client/bin/forgel-code, which reports forgel-code 0.16.0 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.16.0' and the engine running in this stack reports '0.24.0']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-60480c76", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-60480c76) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-60480c76", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-60480c76', expected 'terminal-e2e-60480c76']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [e, 'kind': 'daemon', 'text': 'Daemon is running (pid 8691, engine 0.24.0). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 8691, 'host': 'Mac-mini.local', 'version': '0.24.0', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 8691, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::task_accept ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::task_accept", "type": "test_start"}
PASS task_accept: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-ksn7f9m7 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS task accept: asking the client to accept a finished task is not carried out and no acceptance outcome appears on the terminal [: engine reported code=operation_failed, message=invalid arguments {"command": "accept", "project": "terminal-e2e-60480c76", "ok": false, "error": "daemon: engine reported code=operation_failed, message=invalid arguments", "engine_error": {"code": "operation_failed", "message": "invalid arguments", "result": {"ok": false, "kind": "usage", "text": "", "error": "invalid arguments"}}} decision exit 1]
PASS task accept: the finished task keeps its status, finish moment and history and no acceptance is recorded [{'status': 'pending', 'at': '2026-12-30T22:24:22+00:00'}, {'status': 'done', 'at': '2026-12-30T22:24:22+00:00'}] and its result {}, with no acceptance recorded; it shows the status 'done', the finish '2026-01-01T01:00:00+00:00', the history [{'status': 'pending', 'at': '2026-12-30T22:24:22+00:00'}, {'status': 'done', 'at': '2026-12-30T22:24:22+00:00'}], the result {} and acceptance recorded: False]
PASS task accept: the engine's reported view of the task shows no acceptance action and no acceptance stage [tage': '', 'repo_id': 'main', 'plan_id': '', 'release_id': '', 'summary': '', 'requirements': ['The fixture states the sundial requirement.'], 'acceptance': ['The fixture states the sundial acceptance.'], 'constraints': [], 'spec': '', 'created_at': '2026-12-30T22:24:22+00:00'} and its task actions ['reject', 'retry', 'cancel', 'add', 'review'] to offer no acceptance action and no acceptance stage]
PASS task_accept: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS task_accept: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [e, 'kind': 'daemon', 'text': 'Daemon is running (pid 8733, engine 0.24.0). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 8733, 'host': 'Mac-mini.local', 'version': '0.24.0', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 8733, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS task_accept: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS task_accept: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :9638; still running: none]
SCENARIO run_client_terminal_e2e.py::task_accept ... passed in 6.598s
FORGEL_TEST_EVENT {"duration": 6.59798, "status": "passed", "test": "run_client_terminal_e2e.py::task_accept", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::task_send_back", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::task_send_back ... started
PASS task_send_back: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-ksn7f9m7 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS task send back: the client carries the owner's decision and its reason to the engine and reports the engine's outcome ["}, "task": {"id": "202601010102_harbor-decision", "title": "the harbor decision", "status": "pending", "stage": "", "repo_id": "main", "plan_id": "", "release_id": "", "summary": "", "requirements": ["The fixture states the harbor requirement."], "acceptance": ["The fixture states the harbor acceptance."], "constraints": [], "spec": "", "created_at": "2026-12-30T22:24:28+00:00"}}} decision exit 0]
PASS task send back: the task waits for implementation again and the stated reason is readable as the reason for the return [expected the task to wait for implementation with the stated reason readable afterwards; it shows the status 'pending', the finish '' and the recorded reason 'The greeting still answers with the plain hello.']
PASS task_send_back: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS task_send_back: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [e, 'kind': 'daemon', 'text': 'Daemon is running (pid 8792, engine 0.24.0). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 8792, 'host': 'Mac-mini.local', 'version': '0.24.0', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 8792, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS task_send_back: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS task_send_back: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :9639; still running: none]
SCENARIO run_client_terminal_e2e.py::task_send_back ... passed in 6.476s
FORGEL_TEST_EVENT {"duration": 6.475582, "status": "passed", "test": "run_client_terminal_e2e.py::task_send_back", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 2 of 2 scenario(s) and reported the finished outcome of 2; missing: none]
PASS state reset: the run stays within its duration budget and the reset between scenarios is not its dominant cost [the 2 scenario(s) ran in 13.1s of the 1800s budget and the state reset between them took 2.17s (limit 3.27s)]
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
PASS client terminal e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 2, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_agent_native tests.test_chat_router tests.test_client tests.test_client_terminal_decisions tests.test_console tests.test_controller tests.test_controller_native tests.test_costs tests.test_daemon tests.test_daemon_api tests.test_doctor tests.test_escalation_routing tests.test_runtime_model tests.test_storage_sessions tests.test_task_review tests.test_tasks
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049528, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available
passed tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available (0.038s)
FORGEL_TEST_EVENT {"duration": 0.038311, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported
passed tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045372, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them
passed tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them (0.040s)
FORGEL_TEST_EVENT {"duration": 0.039586, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework
passed tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008195, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively
passed tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively (0.035s)
running tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.035279, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again (0.036s)
FORGEL_TEST_EVENT {"duration": 0.035568, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again
passed tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again (0.030s)
running tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order
FORGEL_TEST_EVENT {"duration": 0.029574, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order (0.035s)
FORGEL_TEST_EVENT {"duration": 0.035417, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome
passed tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067715, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape
passed tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape (0.035s)
FORGEL_TEST_EVENT {"duration": 0.034576, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat
passed tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067418, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped
passed tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped (0.283s)
FORGEL_TEST_EVENT {"duration": 0.283157, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model
passed tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model (0.048s)
running tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields
FORGEL_TEST_EVENT {"duration": 0.048123, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields (0.041s)
running tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.040862, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues (0.035s)
FORGEL_TEST_EVENT {"duration": 0.03546, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories (1.064s)
FORGEL_TEST_EVENT {"duration": 1.064073, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created
passed tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created (0.347s)
FORGEL_TEST_EVENT {"duration": 0.347082, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories (0.378s)
FORGEL_TEST_EVENT {"duration": 0.377613, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project (0.085s)
FORGEL_TEST_EVENT {"duration": 0.084596, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015418, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled (0.451s)
FORGEL_TEST_EVENT {"duration": 0.451308, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect (0.009s)
running tests.test_chat_router.RouterTest.test_help
FORGEL_TEST_EVENT {"duration": 0.009197, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_help (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008601, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_list_and_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_list_and_status (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012218, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_creates_a_project
passed tests.test_chat_router.RouterTest.test_new_creates_a_project (0.011s)
FORGEL_TEST_EVENT {"duration": 0.01144, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_without_name_derives_one
passed tests.test_chat_router.RouterTest.test_new_without_name_derives_one (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011661, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_pause_and_resume
passed tests.test_chat_router.RouterTest.test_pause_and_resume (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007402, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes
passed tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes (0.014s)
running tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement
FORGEL_TEST_EVENT {"duration": 0.01399, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018507, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate
passed tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015736, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011598, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_staging_approval_through_chat
passed tests.test_chat_router.RouterTest.test_staging_approval_through_chat (0.016s)
running tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace
FORGEL_TEST_EVENT {"duration": 0.016332, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace (0.012s)
running tests.test_chat_router.RouterTest.test_unknown_project_is_reported
FORGEL_TEST_EVENT {"duration": 0.012204, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_unknown_project_is_reported (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008214, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release
passed tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069723, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan
passed tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan (0.066s)
FORGEL_TEST_EVENT {"duration": 0.06625, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work
passed tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063753, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects
passed tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104875, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064491, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out (0.058s)
running tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure
FORGEL_TEST_EVENT {"duration": 0.058393, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure (0.075s)
FORGEL_TEST_EVENT {"duration": 0.075006, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints (0.008s)
running tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set
FORGEL_TEST_EVENT {"duration": 0.007514, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030972, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language
passed tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013459, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause
passed tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062532, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008428, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message
passed tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message (0.075s)
FORGEL_TEST_EVENT {"duration": 0.074847, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013725, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action
passed tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action (0.078s)
FORGEL_TEST_EVENT {"duration": 0.078006, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy (0.017s)
running tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text
FORGEL_TEST_EVENT {"duration": 0.017374, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text (0.014s)
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action
FORGEL_TEST_EVENT {"duration": 0.013648, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068619, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076403, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action (0.070s)
FORGEL_TEST_EVENT {"duration": 0.07013, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071346, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action (0.076s)
FORGEL_TEST_EVENT {"duration": 0.075528, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review (0.075s)
FORGEL_TEST_EVENT {"duration": 0.075448, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070313, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057984, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.013635, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_finish"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog (0.014s)
running tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029884, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent (0.012s)
running tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value
FORGEL_TEST_EVENT {"duration": 0.01245, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00799, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language
passed tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language (0.083s)
FORGEL_TEST_EVENT {"duration": 0.083242, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work
passed tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work (0.017s)
FORGEL_TEST_EVENT {"duration": 0.01725, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues
passed tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues (12.237s)
FORGEL_TEST_EVENT {"duration": 12.236687, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework (0.097s)
FORGEL_TEST_EVENT {"duration": 0.097257, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060676, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan (0.011s)
running tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project
FORGEL_TEST_EVENT {"duration": 0.011429, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017683, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project", "type": "test_start"}
error: The session could not be continued: unknown project 'missing-project'
FORGEL_TEST_EVENT {"duration": 0.036968, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project", "type": "test_finish"}
passed tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project (0.037s)
running tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero", "type": "test_start"}
error: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero (0.019s)
running tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over
FORGEL_TEST_EVENT {"duration": 0.018522, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011162, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object
error: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017689, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation (0.031s)
running tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument
FORGEL_TEST_EVENT {"duration": 0.030609, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018612, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpbfqg_btr/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpbfqg_btr/model-script.json does not exist
passed tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json (0.043s)
FORGEL_TEST_EVENT {"duration": 0.043165, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone
passed tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone (0.020s)
running tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project
FORGEL_TEST_EVENT {"duration": 0.020167, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018516, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session
passed tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session (0.044s)
running tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request
FORGEL_TEST_EVENT {"duration": 0.044138, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.025755, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_answers_a_question", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request (0.026s)
running tests.test_client.ClientCommandsTest.test_say_answers_a_question
passed tests.test_client.ClientCommandsTest.test_say_answers_a_question (0.329s)
FORGEL_TEST_EVENT {"duration": 0.328559, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_answers_a_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds
passed tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds (0.345s)
FORGEL_TEST_EVENT {"duration": 0.345179, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020025, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request
passed tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request (0.498s)
FORGEL_TEST_EVENT {"duration": 0.49774, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner
[spec] task 1/1: writing
[plan] client-e31bd0dc: 1 task(s) recorded and queued
passed tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner (1.020s)
FORGEL_TEST_EVENT {"duration": 1.020428, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope", "type": "test_start"}
error: say needs text: --text "..." or a trailing argument
passed tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032205, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session
passed tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042303, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others (0.039s)
FORGEL_TEST_EVENT {"duration": 0.039072, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look
passed tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053926, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question
passed tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024337, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker
passed tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029836, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project
passed tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project (0.029s)
running tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions
FORGEL_TEST_EVENT {"duration": 0.028952, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions (0.044s)
FORGEL_TEST_EVENT {"duration": 0.043788, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions
passed tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033367, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on (0.034s)
FORGEL_TEST_EVENT {"duration": 0.03406, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart
passed tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024929, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027934, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running (0.026s)
running tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds
FORGEL_TEST_EVENT {"duration": 0.026357, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds (0.026s)
FORGEL_TEST_EVENT {"duration": 0.0258, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload
passed tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020231, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release
passed tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020459, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_task_accept_json_is_refused_and_changes_nothing
usage: forgel task [-h] [--json] [--home HOME] [--session SESSION]
                   [--project PROJECT_FLAG] [--task TASK_ID] [--actor ACTOR]
                   [--notes NOTES] [--title TITLE] [--require REQUIRE]
                   [--accept ACCEPT] [--constraint CONSTRAINT] [--repo REPO]
                   [--test-command TEST_COMMAND]
                   [project_id] {reject,retry,cancel,add,review}
forgel task: error: argument action: invalid choice: 'accept' (choose from reject, retry, cancel, add, review)
FORGEL_TEST_EVENT {"duration": 0.021009, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_leaves_unfinished_work_unchanged", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_task_accept_json_is_refused_and_changes_nothing (0.021s)
running tests.test_client.ClientCommandsTest.test_task_accept_json_leaves_unfinished_work_unchanged
usage: forgel task [-h] [--json] [--home HOME] [--session SESSION]
                   [--project PROJECT_FLAG] [--task TASK_ID] [--actor ACTOR]
                   [--notes NOTES] [--title TITLE] [--require REQUIRE]
                   [--accept ACCEPT] [--constraint CONSTRAINT] [--repo REPO]
                   [--test-command TEST_COMMAND]
                   [project_id] {reject,retry,cancel,add,review}
forgel task: error: argument action: invalid choice: 'accept' (choose from reject, retry, cancel, add, review)
passed tests.test_client.ClientCommandsTest.test_task_accept_json_leaves_unfinished_work_unchanged (0.020s)
running tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason
FORGEL_TEST_EVENT {"duration": 0.020049, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_leaves_unfinished_work_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason", "type": "test_start"}
error: task 20261230222457_add-a-health-endpoint needs --notes with the reason it is sent back
passed tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023458, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task (0.023s)
running tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.023412, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023284, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022896, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on
passed tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on (0.146s)
FORGEL_TEST_EVENT {"duration": 0.14619, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply
passed tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020261, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed
passed tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed (0.410s)
FORGEL_TEST_EVENT {"duration": 0.409584, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed", "type": "test_finish"}
running tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018777, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing
passed tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021787, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads
passed tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024231, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads", "type": "test_finish"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome", "type": "test_finish"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000107, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason", "type": "test_finish"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_successful_acceptance_report_is_read_as_carried_out
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_successful_acceptance_report_is_read_as_carried_out", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_successful_acceptance_report_is_read_as_carried_out (0.000s)
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_successful_acceptance_report_is_read_as_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome
passed tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000263, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action
passed tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005748, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions
passed tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001653, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character (0.008s)
running tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported
FORGEL_TEST_EVENT {"duration": 0.00777, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported (0.008s)
running tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported
FORGEL_TEST_EVENT {"duration": 0.007834, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported (0.023s)
running tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome
FORGEL_TEST_EVENT {"duration": 0.022717, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022797, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015622, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked
passed tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked (0.009s)
running tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command
FORGEL_TEST_EVENT {"duration": 0.009265, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007134, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text
passed tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059445, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole
passed tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066107, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009347, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks
passed tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks (0.023s)
running tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported
FORGEL_TEST_EVENT {"duration": 0.023041, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016141, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line
passed tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016869, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner (0.069s)
FORGEL_TEST_EVENT {"duration": 0.0693, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open
passed tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058786, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036711, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged (0.016s)
running tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output
FORGEL_TEST_EVENT {"duration": 0.015945, "status": "passed", "test": "tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output (0.008s)
running tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance
FORGEL_TEST_EVENT {"duration": 0.008436, "status": "passed", "test": "tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008183, "status": "passed", "test": "tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do", "type": "test_start"}
running tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do
passed tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do (0.009s)
running tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open
FORGEL_TEST_EVENT {"duration": 0.009041, "status": "passed", "test": "tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open (0.281s)
FORGEL_TEST_EVENT {"duration": 0.28142, "status": "passed", "test": "tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner", "type": "test_start"}
running tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner
passed tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070138, "status": "passed", "test": "tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_help_puts_plain_language_first
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_help_puts_plain_language_first", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_help_puts_plain_language_first (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007981, "status": "passed", "test": "tests.test_console.ConsoleTest.test_help_puts_plain_language_first", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012993, "status": "passed", "test": "tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025209, "status": "passed", "test": "tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning", "type": "test_start"}
running tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning
passed tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning (0.013s)
running tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work
FORGEL_TEST_EVENT {"duration": 0.012618, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015072, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work", "type": "test_start"}
running tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work
passed tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work (0.013s)
running tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work
FORGEL_TEST_EVENT {"duration": 0.013289, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work (0.018s)
running tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console
FORGEL_TEST_EVENT {"duration": 0.018355, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007559, "status": "passed", "test": "tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_starts_with_a_selected_project", "type": "test_start"}
running tests.test_console.ConsoleTest.test_starts_with_a_selected_project
passed tests.test_console.ConsoleTest.test_starts_with_a_selected_project (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015003, "status": "passed", "test": "tests.test_console.ConsoleTest.test_starts_with_a_selected_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause", "type": "test_start"}
running tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause
passed tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015939, "status": "passed", "test": "tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request
passed tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017234, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag
passed tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017079, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered
passed tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061039, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012595, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens
passed tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009188, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared (0.016s)
FORGEL_TEST_EVENT {"duration": 0.01622, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_decision_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_decision_is_parsed (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022767, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output (0.283s)
FORGEL_TEST_EVENT {"duration": 0.282713, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole (0.026s)
FORGEL_TEST_EVENT {"duration": 0.026188, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision
passed tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021818, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again
passed tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021645, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix
passed tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011662, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking
passed tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking (0.011s)
running tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec
FORGEL_TEST_EVENT {"duration": 0.011474, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec (0.030s)
running tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.029529, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output (0.264s)
FORGEL_TEST_EVENT {"duration": 0.264211, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_transport_error_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_transport_error_is_retried (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022961, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework
passed tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021249, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted
passed tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023589, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022101, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again
passed tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020342, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021013, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again
passed tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022012, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022229, "status": "passed", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011609, "status": "passed", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_start"}
running tests.test_controller.ControllerTest.test_finish_is_a_progress_operation
passed tests.test_controller.ControllerTest.test_finish_is_a_progress_operation (0.012s)
FORGEL_TEST_EVENT {"duration": 0.01167, "status": "passed", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request (0.021s)
running tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work
FORGEL_TEST_EVENT {"duration": 0.02074, "status": "passed", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011844, "status": "passed", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file (0.024s)
running tests.test_controller.ControllerTest.test_the_controller_can_page_the_context
FORGEL_TEST_EVENT {"duration": 0.023644, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_page_the_context (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024286, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads
passed tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads (0.024s)
running tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only
FORGEL_TEST_EVENT {"duration": 0.023688, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011189, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions
FORGEL_TEST_EVENT {"duration": 0.027657, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions (0.028s)
running tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable
passed tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023316, "status": "passed", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_tool_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.022192, "status": "passed", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_finish"}
passed tests.test_controller.ControllerTest.test_tool_markup_is_asked_again (0.022s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_xml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_xml_markup_is_asked_again (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023259, "status": "passed", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_finish"}
passed tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation (0.000s)
running tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022608, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision
passed tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision (0.022s)
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions
FORGEL_TEST_EVENT {"duration": 0.02151, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.012065, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions (0.012s)
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012308, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision
passed tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041412, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support
passed tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021533, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need
passed tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011035, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022172, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again (0.021s)
FORGEL_TEST_EVENT {"duration": 0.02096, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json
passed tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027686, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry
passed tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027585, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered (0.011s)
FORGEL_TEST_EVENT {"duration": 0.01127, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped
passed tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041613, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome
passed tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067101, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues
passed tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues (0.024s)
FORGEL_TEST_EVENT {"duration": 0.02362, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order
passed tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order (0.026s)
FORGEL_TEST_EVENT {"duration": 0.026223, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages
passed tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025663, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_finish"}
running tests.test_costs.CostEntryPointTest.test_the_entry_point_routes_cost_to_the_ledger_report
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostEntryPointTest.test_the_entry_point_routes_cost_to_the_ledger_report", "type": "test_start"}
passed tests.test_costs.CostEntryPointTest.test_the_entry_point_routes_cost_to_the_ledger_report (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015049, "status": "passed", "test": "tests.test_costs.CostEntryPointTest.test_the_entry_point_routes_cost_to_the_ledger_report", "type": "test_finish"}
running tests.test_costs.CostReportTest.test_an_old_acceptance_record_is_not_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_an_old_acceptance_record_is_not_reported", "type": "test_start"}
passed tests.test_costs.CostReportTest.test_an_old_acceptance_record_is_not_reported (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014093, "status": "passed", "test": "tests.test_costs.CostReportTest.test_an_old_acceptance_record_is_not_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_cli_prints_the_ledger_totals", "type": "test_start"}
running tests.test_costs.CostReportTest.test_cli_prints_the_ledger_totals
passed tests.test_costs.CostReportTest.test_cli_prints_the_ledger_totals (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016249, "status": "passed", "test": "tests.test_costs.CostReportTest.test_cli_prints_the_ledger_totals", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_cost_summary_aggregates_recorded_events", "type": "test_start"}
running tests.test_costs.CostReportTest.test_cost_summary_aggregates_recorded_events
passed tests.test_costs.CostReportTest.test_cost_summary_aggregates_recorded_events (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013544, "status": "passed", "test": "tests.test_costs.CostReportTest.test_cost_summary_aggregates_recorded_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_cost_summary_of_an_empty_project_is_zero", "type": "test_start"}
running tests.test_costs.CostReportTest.test_cost_summary_of_an_empty_project_is_zero
passed tests.test_costs.CostReportTest.test_cost_summary_of_an_empty_project_is_zero (0.013s)
FORGEL_TEST_EVENT {"duration": 0.01275, "status": "passed", "test": "tests.test_costs.CostReportTest.test_cost_summary_of_an_empty_project_is_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_report_total_equals_the_sum_of_event_costs", "type": "test_start"}
running tests.test_costs.CostReportTest.test_report_total_equals_the_sum_of_event_costs
passed tests.test_costs.CostReportTest.test_report_total_equals_the_sum_of_event_costs (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013844, "status": "passed", "test": "tests.test_costs.CostReportTest.test_report_total_equals_the_sum_of_event_costs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_the_console_reports_cost_on_a_scripted_home", "type": "test_start"}
running tests.test_costs.CostReportTest.test_the_console_reports_cost_on_a_scripted_home
passed tests.test_costs.CostReportTest.test_the_console_reports_cost_on_a_scripted_home (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016916, "status": "passed", "test": "tests.test_costs.CostReportTest.test_the_console_reports_cost_on_a_scripted_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_the_removed_acceptance_reporting_is_gone", "type": "test_start"}
running tests.test_costs.CostReportTest.test_the_removed_acceptance_reporting_is_gone
passed tests.test_costs.CostReportTest.test_the_removed_acceptance_reporting_is_gone (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012233, "status": "passed", "test": "tests.test_costs.CostReportTest.test_the_removed_acceptance_reporting_is_gone", "type": "test_finish"}
running tests.test_costs.LegacyLedgerTest.test_cost_command_reads_a_legacy_ledger
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.LegacyLedgerTest.test_cost_command_reads_a_legacy_ledger", "type": "test_start"}
passed tests.test_costs.LegacyLedgerTest.test_cost_command_reads_a_legacy_ledger (0.007s)
running tests.test_costs.LegacyLedgerTest.test_cost_report_reads_a_legacy_ledger_without_migrating
FORGEL_TEST_EVENT {"duration": 0.006719, "status": "passed", "test": "tests.test_costs.LegacyLedgerTest.test_cost_command_reads_a_legacy_ledger", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.LegacyLedgerTest.test_cost_report_reads_a_legacy_ledger_without_migrating", "type": "test_start"}
passed tests.test_costs.LegacyLedgerTest.test_cost_report_reads_a_legacy_ledger_without_migrating (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006237, "status": "passed", "test": "tests.test_costs.LegacyLedgerTest.test_cost_report_reads_a_legacy_ledger_without_migrating", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.LegacyLedgerTest.test_normal_ledger_migrates_a_legacy_file", "type": "test_start"}
running tests.test_costs.LegacyLedgerTest.test_normal_ledger_migrates_a_legacy_file
passed tests.test_costs.LegacyLedgerTest.test_normal_ledger_migrates_a_legacy_file (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011038, "status": "passed", "test": "tests.test_costs.LegacyLedgerTest.test_normal_ledger_migrates_a_legacy_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits
passed tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits (0.021s)
running tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source
FORGEL_TEST_EVENT {"duration": 0.021019, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source (0.034s)
running tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started
FORGEL_TEST_EVENT {"duration": 0.033541, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started (0.019s)
running tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable
FORGEL_TEST_EVENT {"duration": 0.018633, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable (0.026s)
running tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task
FORGEL_TEST_EVENT {"duration": 0.026166, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022421, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work
passed tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work (0.025s)
running tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable
FORGEL_TEST_EVENT {"duration": 0.024665, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020509, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it
passed tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it (0.020s)
running tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped
FORGEL_TEST_EVENT {"duration": 0.019575, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027143, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review
passed tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027771, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework
passed tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework (0.041s)
running tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started
FORGEL_TEST_EVENT {"duration": 0.041213, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started (0.028s)
running tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure
FORGEL_TEST_EVENT {"duration": 0.028068, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000107, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104777, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller
passed tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller (0.019s)
running tests.test_daemon.DaemonTest.test_done_project_is_not_rerun
FORGEL_TEST_EVENT {"duration": 0.018607, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_done_project_is_not_rerun", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_done_project_is_not_rerun (1.420s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.420325, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_done_project_is_not_rerun", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped
passed tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031063, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state
passed tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state (0.422s)
FORGEL_TEST_EVENT {"duration": 0.421928, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025899, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry
passed tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012107, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_once_processes_a_pending_project", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_once_processes_a_pending_project
passed tests.test_daemon.DaemonTest.test_once_processes_a_pending_project (1.396s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.396449, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_once_processes_a_pending_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work
passed tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018135, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output
passed tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output (0.000s)
running tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed
FORGEL_TEST_EVENT {"duration": 0.000116, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed (0.044s)
FORGEL_TEST_EVENT {"duration": 0.043971, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort
passed tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort (0.028s)
FORGEL_TEST_EVENT {"duration": 0.027799, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task
passed tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task (0.027s)
running tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite
FORGEL_TEST_EVENT {"duration": 0.026892, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite (0.025s)
running tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable
FORGEL_TEST_EVENT {"duration": 0.025401, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable (0.026s)
running tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty
FORGEL_TEST_EVENT {"duration": 0.025857, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030425, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.515s)
FORGEL_TEST_EVENT {"duration": 0.514808, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.440s)
FORGEL_TEST_EVENT {"duration": 0.439727, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.423s)
FORGEL_TEST_EVENT {"duration": 0.422952, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome (0.480s)
FORGEL_TEST_EVENT {"duration": 0.480295, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.135s)
FORGEL_TEST_EVENT {"duration": 0.135061, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.175s)
FORGEL_TEST_EVENT {"duration": 0.175249, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.106s)
running tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result
FORGEL_TEST_EVENT {"duration": 0.105674, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result (0.116s)
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.115973, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.569s)
FORGEL_TEST_EVENT {"duration": 0.569441, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.133s)
FORGEL_TEST_EVENT {"duration": 0.133352, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076016, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.224s)
FORGEL_TEST_EVENT {"duration": 0.223878, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used
passed tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used (0.223s)
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
FORGEL_TEST_EVENT {"duration": 0.222909, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.129s)
FORGEL_TEST_EVENT {"duration": 0.129194, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
running tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving (0.120s)
FORGEL_TEST_EVENT {"duration": 0.120467, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.125s)
FORGEL_TEST_EVENT {"duration": 0.125108, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059691, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013776, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (3.127s)
FORGEL_TEST_EVENT {"duration": 3.127374, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025225, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object (0.379s)
FORGEL_TEST_EVENT {"duration": 0.379197, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer (0.264s)
FORGEL_TEST_EVENT {"duration": 0.263968, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text (0.373s)
FORGEL_TEST_EVENT {"duration": 0.373018, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout (0.144s)
FORGEL_TEST_EVENT {"duration": 0.143983, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint (2.781s)
FORGEL_TEST_EVENT {"duration": 2.780997, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204138, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener
passed tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener (0.212s)
FORGEL_TEST_EVENT {"duration": 0.212183, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start
passed tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start (0.206s)
running tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short
FORGEL_TEST_EVENT {"duration": 0.205964, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short (1.055s)
FORGEL_TEST_EVENT {"duration": 1.055168, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed (0.003s)
running tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon
FORGEL_TEST_EVENT {"duration": 0.002905, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon (0.785s)
FORGEL_TEST_EVENT {"duration": 0.785212, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time (0.513s)
FORGEL_TEST_EVENT {"duration": 0.513001, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing (0.205s)
FORGEL_TEST_EVENT {"duration": 0.204597, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused
FORGEL_TEST_EVENT {"duration": 0.20419, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused (0.204s)
running tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private
passed tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private (0.132s)
FORGEL_TEST_EVENT {"duration": 0.132294, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait (0.506s)
FORGEL_TEST_EVENT {"duration": 0.506405, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon (0.310s)
FORGEL_TEST_EVENT {"duration": 0.310227, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one (0.218s)
running tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input
FORGEL_TEST_EVENT {"duration": 0.218441, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input (0.222s)
FORGEL_TEST_EVENT {"duration": 0.221819, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014428, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing (0.080s)
FORGEL_TEST_EVENT {"duration": 0.080492, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface (0.015s)
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library
FORGEL_TEST_EVENT {"duration": 0.014879, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library (0.363s)
FORGEL_TEST_EVENT {"duration": 0.362527, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_finish"}
running tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.087923, "status": "passed", "test": "tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing", "type": "test_finish"}
passed tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing (0.088s)
running tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation (0.180s)
FORGEL_TEST_EVENT {"duration": 0.180356, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings
passed tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024851, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_finish"}
running tests.test_escalation_routing.DeveloperResumeTest.test_the_runtime_runs_implementation_for_a_developer_resume
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.DeveloperResumeTest.test_the_runtime_runs_implementation_for_a_developer_resume", "type": "test_start"}
passed tests.test_escalation_routing.DeveloperResumeTest.test_the_runtime_runs_implementation_for_a_developer_resume (0.028s)
FORGEL_TEST_EVENT {"duration": 0.028198, "status": "passed", "test": "tests.test_escalation_routing.DeveloperResumeTest.test_the_runtime_runs_implementation_for_a_developer_resume", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_controller_hold_keeps_its_recorded_reason", "type": "test_start"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_controller_hold_keeps_its_recorded_reason
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_controller_hold_keeps_its_recorded_reason (0.109s)
FORGEL_TEST_EVENT {"duration": 0.108909, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_controller_hold_keeps_its_recorded_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_directory_in_the_change_set_owns_the_path_beneath_it", "type": "test_start"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_directory_in_the_change_set_owns_the_path_beneath_it
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_directory_in_the_change_set_owns_the_path_beneath_it (0.106s)
FORGEL_TEST_EVENT {"duration": 0.105848, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_directory_in_the_change_set_owns_the_path_beneath_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_is_resumed_at_implementation", "type": "test_start"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_is_resumed_at_implementation
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_is_resumed_at_implementation (0.106s)
FORGEL_TEST_EVENT {"duration": 0.106013, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_is_resumed_at_implementation", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_keeps_its_failure_as_history
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_keeps_its_failure_as_history", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_keeps_its_failure_as_history (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102963, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_keeps_its_failure_as_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_or_foreign_task_never_owns_the_path", "type": "test_start"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_or_foreign_task_never_owns_the_path
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_or_foreign_task_never_owns_the_path (0.108s)
FORGEL_TEST_EVENT {"duration": 0.107707, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_or_foreign_task_never_owns_the_path", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_source_stays_finished_while_its_file_is_routed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_source_stays_finished_while_its_file_is_routed", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_source_stays_finished_while_its_file_is_routed (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067487, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_source_stays_finished_while_its_file_is_routed", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_held_owner_keeps_the_hold_reason_as_history
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_held_owner_keeps_the_hold_reason_as_history", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_held_owner_keeps_the_hold_reason_as_history (0.101s)
FORGEL_TEST_EVENT {"duration": 0.101421, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_held_owner_keeps_the_hold_reason_as_history", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_plan_note_does_not_park_a_task_that_took_routed_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_plan_note_does_not_park_a_task_that_took_routed_files", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_plan_note_does_not_park_a_task_that_took_routed_files (0.107s)
FORGEL_TEST_EVENT {"duration": 0.106808, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_plan_note_does_not_park_a_task_that_took_routed_files", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_recorded_exact_path_beats_a_containing_directory", "type": "test_start"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_recorded_exact_path_beats_a_containing_directory
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_recorded_exact_path_beats_a_containing_directory (0.134s)
FORGEL_TEST_EVENT {"duration": 0.133573, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_recorded_exact_path_beats_a_containing_directory", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_review_owner_loses_its_pending_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_review_owner_loses_its_pending_acceptance", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_review_owner_loses_its_pending_acceptance (0.103s)
FORGEL_TEST_EVENT {"duration": 0.103082, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_review_owner_loses_its_pending_acceptance", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_routed_path_is_not_handed_on_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_routed_path_is_not_handed_on_again", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_routed_path_is_not_handed_on_again (0.107s)
FORGEL_TEST_EVENT {"duration": 0.107466, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_routed_path_is_not_handed_on_again", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_running_owner_takes_the_path_without_restarting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_running_owner_takes_the_path_without_restarting", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_running_owner_takes_the_path_without_restarting (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102748, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_running_owner_takes_the_path_without_restarting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_already_decided_path_is_cleared_and_released", "type": "test_start"}
running tests.test_escalation_routing.EscalationRoutingTest.test_an_already_decided_path_is_cleared_and_released
passed tests.test_escalation_routing.EscalationRoutingTest.test_an_already_decided_path_is_cleared_and_released (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099199, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_already_decided_path_is_cleared_and_released", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_an_owner_is_resumed_even_with_a_legacy_block_marker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_owner_is_resumed_even_with_a_legacy_block_marker", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_an_owner_is_resumed_even_with_a_legacy_block_marker (0.113s)
FORGEL_TEST_EVENT {"duration": 0.113421, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_owner_is_resumed_even_with_a_legacy_block_marker", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_an_unowned_path_waits_for_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_unowned_path_waits_for_the_controller", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_an_unowned_path_waits_for_the_controller (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102544, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_unowned_path_waits_for_the_controller", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_the_most_recently_created_owner_wins_an_equal_claim
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_the_most_recently_created_owner_wins_an_equal_claim", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_the_most_recently_created_owner_wins_an_equal_claim (0.105s)
FORGEL_TEST_EVENT {"duration": 0.105165, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_the_most_recently_created_owner_wins_an_equal_claim", "type": "test_finish"}
running tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan", "type": "test_start"}
passed tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000116, "status": "passed", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work", "type": "test_start"}
running tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work
passed tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work (0.000s)
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue
passed tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000612, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff
passed tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001136, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff", "type": "test_finish"}
running tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00071, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor
passed tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000441, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points
passed tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000424, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points", "type": "test_finish"}
running tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules (0.006s)
FORGEL_TEST_EVENT {"duration": 0.00624, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule
passed tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005676, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule
passed tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule (0.003s)
running tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact
FORGEL_TEST_EVENT {"duration": 0.0028, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact (0.003s)
running tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies
FORGEL_TEST_EVENT {"duration": 0.002569, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000449, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost
passed tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review
FORGEL_TEST_EVENT {"duration": 0.000429, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000731, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set
passed tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions
FORGEL_TEST_EVENT {"duration": 0.000709, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000672, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions", "type": "test_finish"}
running tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001354, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map", "type": "test_finish"}
running tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000668, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision", "type": "test_finish"}
running tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000809, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate", "type": "test_finish"}
running tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases (0.003s)
running tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live
FORGEL_TEST_EVENT {"duration": 0.002831, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000677, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch
passed tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage
FORGEL_TEST_EVENT {"duration": 0.00041, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage (0.011s)
FORGEL_TEST_EVENT {"duration": 0.01095, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request
passed tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.000769, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000672, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement", "type": "test_finish"}
running tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000432, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation
passed tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000691, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim", "type": "test_start"}
running tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim
passed tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038765, "status": "passed", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim", "type": "test_start"}
running tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim
passed tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036496, "status": "passed", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim", "type": "test_finish"}
running tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction", "type": "test_start"}
passed tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008656, "status": "passed", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions", "type": "test_start"}
running tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions
passed tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions (0.048s)
FORGEL_TEST_EVENT {"duration": 0.048405, "status": "passed", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions", "type": "test_finish"}
running tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact", "type": "test_start"}
passed tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact (0.051s)
running tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete
FORGEL_TEST_EVENT {"duration": 0.051386, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete", "type": "test_start"}
passed tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060234, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session
passed tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049513, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session", "type": "test_finish"}
running tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged", "type": "test_start"}
passed tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014955, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent
passed tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041489, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_start"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade
passed tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036748, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_start"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade
passed tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade (0.027s)
running tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist
FORGEL_TEST_EVENT {"duration": 0.026826, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist", "type": "test_start"}
passed tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01378, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist", "type": "test_finish"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist", "type": "test_start"}
passed tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016381, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist", "type": "test_finish"}
running tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends (0.178s)
FORGEL_TEST_EVENT {"duration": 0.177873, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends", "type": "test_finish"}
running tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error (0.323s)
running tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error
FORGEL_TEST_EVENT {"duration": 0.323273, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error (0.321s)
running tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step
FORGEL_TEST_EVENT {"duration": 0.320879, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step (0.014s)
running tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step
FORGEL_TEST_EVENT {"duration": 0.013716, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014531, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log", "type": "test_start"}
running tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log (0.048s)
FORGEL_TEST_EVENT {"duration": 0.04847, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time", "type": "test_start"}
running tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time (0.049s)
running tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact
FORGEL_TEST_EVENT {"duration": 0.049462, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact", "type": "test_start"}
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact (0.178s)
FORGEL_TEST_EVENT {"duration": 0.177738, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact", "type": "test_finish"}
running tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_start"}
passed tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e (0.000s)
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned (0.259s)
FORGEL_TEST_EVENT {"duration": 0.258929, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported (0.478s)
FORGEL_TEST_EVENT {"duration": 0.477698, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review (0.546s)
FORGEL_TEST_EVENT {"duration": 0.546291, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task (0.455s)
FORGEL_TEST_EVENT {"duration": 0.454543, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun (0.772s)
FORGEL_TEST_EVENT {"duration": 0.772147, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance (0.493s)
FORGEL_TEST_EVENT {"duration": 0.493216, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record (0.465s)
FORGEL_TEST_EVENT {"duration": 0.464541, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished (0.483s)
FORGEL_TEST_EVENT {"duration": 0.483284, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly (0.635s)
FORGEL_TEST_EVENT {"duration": 0.634552, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait (0.513s)
FORGEL_TEST_EVENT {"duration": 0.512513, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy (0.509s)
FORGEL_TEST_EVENT {"duration": 0.509419, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task (0.503s)
FORGEL_TEST_EVENT {"duration": 0.503298, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer (0.487s)
FORGEL_TEST_EVENT {"duration": 0.487403, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_stage_is_not_resumed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_stage_is_not_resumed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_stage_is_not_resumed (0.129s)
FORGEL_TEST_EVENT {"duration": 0.12881, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_stage_is_not_resumed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path (0.154s)
FORGEL_TEST_EVENT {"duration": 0.154375, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict (0.284s)
FORGEL_TEST_EVENT {"duration": 0.283995, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings (0.268s)
FORGEL_TEST_EVENT {"duration": 0.268426, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict (0.298s)
FORGEL_TEST_EVENT {"duration": 0.297949, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed (0.578s)
FORGEL_TEST_EVENT {"duration": 0.578101, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected (0.266s)
FORGEL_TEST_EVENT {"duration": 0.266271, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted (0.264s)
FORGEL_TEST_EVENT {"duration": 0.264292, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again (0.271s)
FORGEL_TEST_EVENT {"duration": 0.27107, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review
passed tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review (0.306s)
FORGEL_TEST_EVENT {"duration": 0.305517, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected (0.267s)
FORGEL_TEST_EVENT {"duration": 0.266913, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected (0.268s)
FORGEL_TEST_EVENT {"duration": 0.268445, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected (0.259s)
FORGEL_TEST_EVENT {"duration": 0.259047, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again (0.270s)
FORGEL_TEST_EVENT {"duration": 0.270219, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting (0.176s)
FORGEL_TEST_EVENT {"duration": 0.17614, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks (1.390s)
FORGEL_TEST_EVENT {"duration": 1.38952, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_task_parked_for_an_acceptance_is_left_untouched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_an_acceptance_is_left_untouched", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_task_parked_for_an_acceptance_is_left_untouched (0.544s)
FORGEL_TEST_EVENT {"duration": 0.544018, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_an_acceptance_is_left_untouched", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict (0.267s)
FORGEL_TEST_EVENT {"duration": 0.266665, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion
passed tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion (0.262s)
FORGEL_TEST_EVENT {"duration": 0.261833, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it (0.253s)
FORGEL_TEST_EVENT {"duration": 0.252821, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun
passed tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun (0.290s)
FORGEL_TEST_EVENT {"duration": 0.290357, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_escalated_task_still_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_still_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_escalated_task_still_finishes_on_its_green_review (0.516s)
FORGEL_TEST_EVENT {"duration": 0.516259, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_still_finishes_on_its_green_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_old_acceptance_record_is_left_exactly_as_it_is", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_an_old_acceptance_record_is_left_exactly_as_it_is
passed tests.test_task_review.TaskReviewTest.test_an_old_acceptance_record_is_left_exactly_as_it_is (0.154s)
FORGEL_TEST_EVENT {"duration": 0.153836, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_old_acceptance_record_is_left_exactly_as_it_is", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task (1.650s)
FORGEL_TEST_EVENT {"duration": 1.649999, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits (0.646s)
FORGEL_TEST_EVENT {"duration": 0.646361, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event (0.401s)
FORGEL_TEST_EVENT {"duration": 0.401376, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record (0.416s)
FORGEL_TEST_EVENT {"duration": 0.416237, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance (0.583s)
FORGEL_TEST_EVENT {"duration": 0.583321, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093292, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task
passed tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task (0.255s)
FORGEL_TEST_EVENT {"duration": 0.25484, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded
passed tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded (0.255s)
FORGEL_TEST_EVENT {"duration": 0.254568, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail
passed tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail (0.189s)
FORGEL_TEST_EVENT {"duration": 0.189037, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole (0.190s)
FORGEL_TEST_EVENT {"duration": 0.190059, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state (0.200s)
FORGEL_TEST_EVENT {"duration": 0.200089, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files (0.258s)
FORGEL_TEST_EVENT {"duration": 0.258208, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict (0.254s)
FORGEL_TEST_EVENT {"duration": 0.254283, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup
passed tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup (0.269s)
FORGEL_TEST_EVENT {"duration": 0.269266, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role (0.185s)
FORGEL_TEST_EVENT {"duration": 0.184537, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_legacy_acceptance_handlers_are_gone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_legacy_acceptance_handlers_are_gone", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_legacy_acceptance_handlers_are_gone (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095474, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_legacy_acceptance_handlers_are_gone", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work (0.349s)
FORGEL_TEST_EVENT {"duration": 0.349485, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts (0.441s)
FORGEL_TEST_EVENT {"duration": 0.44102, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role (0.207s)
FORGEL_TEST_EVENT {"duration": 0.207266, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs (0.180s)
FORGEL_TEST_EVENT {"duration": 0.180462, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass (0.264s)
FORGEL_TEST_EVENT {"duration": 0.26418, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_finish"}
running tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_start"}
passed tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00189, "status": "passed", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016595, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time
passed tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time (0.015s)
running tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded
FORGEL_TEST_EVENT {"duration": 0.014846, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded (0.018s)
running tests.test_tasks.TasksTest.test_a_finished_handover_does_not_lift_the_paused_source
FORGEL_TEST_EVENT {"duration": 0.018058, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_finished_handover_does_not_lift_the_paused_source", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_finished_handover_does_not_lift_the_paused_source (0.018s)
running tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review
FORGEL_TEST_EVENT {"duration": 0.017504, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_finished_handover_does_not_lift_the_paused_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review (0.016s)
running tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks
FORGEL_TEST_EVENT {"duration": 0.016377, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016364, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task
passed tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019869, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported
passed tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016601, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033187, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported
passed tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported (0.025s)
running tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting
FORGEL_TEST_EVENT {"duration": 0.025043, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019159, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task
passed tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024421, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance
passed tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance (0.020s)
running tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation
FORGEL_TEST_EVENT {"duration": 0.01956, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014508, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result
passed tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015909, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed
passed tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013849, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold
passed tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016318, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_an_old_acceptance_record_left_in_review_is_not_settled", "type": "test_start"}
running tests.test_tasks.TasksTest.test_an_old_acceptance_record_left_in_review_is_not_settled
passed tests.test_tasks.TasksTest.test_an_old_acceptance_record_left_in_review_is_not_settled (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013806, "status": "passed", "test": "tests.test_tasks.TasksTest.test_an_old_acceptance_record_left_in_review_is_not_settled", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010567, "status": "passed", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_cancel_a_pending_task
passed tests.test_tasks.TasksTest.test_cancel_a_pending_task (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014925, "status": "passed", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_start"}
running tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts
passed tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts (0.150s)
FORGEL_TEST_EVENT {"duration": 0.150134, "status": "passed", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_create_list_and_update
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_create_list_and_update (0.017s)
FORGEL_TEST_EVENT {"duration": 0.0169, "status": "passed", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task
passed tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task (0.016s)
running tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task
FORGEL_TEST_EVENT {"duration": 0.016256, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016109, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_start"}
running tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name
passed tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016129, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_start"}
running tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued
passed tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025213, "status": "passed", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_start"}
running tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff
passed tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016518, "status": "passed", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance
passed tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021411, "status": "passed", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_start"}
running tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order
passed tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order (0.017s)
running tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked
FORGEL_TEST_EVENT {"duration": 0.016923, "status": "passed", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked (0.015s)
running tests.test_tasks.TasksTest.test_project_state_tracks_tasks
FORGEL_TEST_EVENT {"duration": 0.015398, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_project_state_tracks_tasks (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020411, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description
passed tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015746, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content
passed tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015284, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task
passed tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014752, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference
passed tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference (0.012s)
FORGEL_TEST_EVENT {"duration": 0.0122, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches
passed tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches (0.013s)
running tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time
FORGEL_TEST_EVENT {"duration": 0.013336, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016526, "status": "passed", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023158, "status": "passed", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_start"}
running tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause
passed tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause (0.021s)
running tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance
FORGEL_TEST_EVENT {"duration": 0.021118, "status": "passed", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.011393, "status": "passed", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance (0.011s)
running tests.test_tasks.TasksTest.test_tasks_run_in_creation_order
passed tests.test_tasks.TasksTest.test_tasks_run_in_creation_order (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014863, "status": "passed", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_start"}
running tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause
passed tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016977, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016327, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_start"}
running tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back
passed tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017465, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.019471, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_finish"}
passed tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable (0.019s)

----------------------------------------------------------------------
Ran 464 tests in 70.598s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 464, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
