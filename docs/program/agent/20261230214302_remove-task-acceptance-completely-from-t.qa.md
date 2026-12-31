# Task QA: Remove task acceptance completely from the engine and re-point the declared real-terminal acceptance scenario

- Task: `20261230214302_remove-task-acceptance-completely-from-t`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-31T04:59:26+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=task_accept,task_send_back python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [Users/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-_zkbidew/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.2.0 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-_zkbidew/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-_zkbidew/client/bin/forgel-code, which reports forgel-code 0.17.0-alpha.1 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.17.0-alpha.1' and the engine running in this stack reports '0.25.0-alpha.2']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-b605fe16", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-b605fe16) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-b605fe16", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-b605fe16', expected 'terminal-e2e-b605fe16']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [, 'text': 'Daemon is running (pid 69365, engine 0.25.0-alpha.2). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 69365, 'host': 'Mac-mini.local', 'version': '0.25.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 69365, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::task_accept", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::task_accept ... started
PASS task_accept: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-_zkbidew before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS task accept: the client refuses the accept command itself, ends with a failure status, names the commands it offers and reports no acceptance outcome [as shown: False; the terminal shows: argument command: invalid choice: 'accept' (choose from say, status, tasks, task, rework, resume, pause, plan, history, projects, session, use) {"command": null, "project": null, "ok": false, "error": "argument command: invalid choice: 'accept' (choose from say, status, tasks, task, rework, resume, pause, plan, history, projects, session, use)"} decision exit 2]
PASS task accept: the command-line refusal leaves the finished task unchanged and records no acceptance [recorded: False; the terminal shows: argument command: invalid choice: 'accept' (choose from say, status, tasks, task, rework, resume, pause, plan, history, projects, session, use) {"command": null, "project": null, "ok": false, "error": "argument command: invalid choice: 'accept' (choose from say, status, tasks, task, rework, resume, pause, plan, history, projects, session, use)"} decision exit 2]
PASS session: the installed client draws its prompt on the terminal [1000104_tern-task tern completed 4, last: 202601010101_sundial-decision the sundial decision · queued 3, next: 20260101000… ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: the accept command typed after a slash offers no suggestion entry [ 202601010101_sundial-decision the sundial decision · queued 3, next: 20260101000… no command begins with this text ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /accept │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: the prompt states that none of the commands it offers matches the typed text [ 202601010101_sundial-decision the sundial decision · queued 3, next: 20260101000… no command begins with this text ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /accept │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: the accept request typed after a slash offers no suggestion entry and the prompt states no offered command matches it [ the sundial decision · queued 3, next: 20260101000… no command begins with this text ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /accept 202601010101_sundial-decision │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: pressing Enter on the slash request sends nothing to the engine and leaves the typed text in the input window [ the sundial decision · queued 3, next: 20260101000… no command begins with this text ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /accept 202601010101_sundial-decision │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: after both attempts the finished task keeps its status, finish moment and history and holds no acceptance record [ the sundial decision · queued 3, next: 20260101000… no command begins with this text ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /accept 202601010101_sundial-decision │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: the engine's reported view of the task shows no acceptance action and no acceptance stage [tage': '', 'repo_id': 'main', 'plan_id': '', 'release_id': '', 'summary': '', 'requirements': ['The fixture states the sundial requirement.'], 'acceptance': ['The fixture states the sundial acceptance.'], 'constraints': [], 'spec': '', 'created_at': '2026-12-31T04:57:02+00:00'} and its task actions ['reject', 'retry', 'cancel', 'add', 'review'] to offer no acceptance action and no acceptance stage]
PASS task accept: sending the same finished task back for rework from the same prompt reaches the engine [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 4, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: the task waits for implementation again with the stated reason readable as the reason for the return [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 4, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task_accept: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS task_accept: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 69515, 'host': 'Mac-mini.local', 'version': '0.25.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 69515, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 69515, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS task_accept: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS task_accept: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :8873, :8874; still running: none]
SCENARIO run_client_terminal_e2e.py::task_accept ... passed in 14.726s
SCENARIO run_client_terminal_e2e.py::task_send_back ... started
FORGEL_TEST_EVENT {"duration": 14.726115, "status": "passed", "test": "run_client_terminal_e2e.py::task_accept", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::task_send_back", "type": "test_start"}
PASS task_send_back: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-_zkbidew before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS task send back: the client carries the owner's decision and its reason to the engine and reports the engine's outcome ["}, "task": {"id": "202601010102_harbor-decision", "title": "the harbor decision", "status": "pending", "stage": "", "repo_id": "main", "plan_id": "", "release_id": "", "summary": "", "requirements": ["The fixture states the harbor requirement."], "acceptance": ["The fixture states the harbor acceptance."], "constraints": [], "spec": "", "created_at": "2026-12-31T04:57:17+00:00"}}} decision exit 0]
PASS task send back: the task waits for implementation again and the stated reason is readable as the reason for the return [expected the task to wait for implementation with the stated reason readable afterwards; it shows the status 'pending', the finish '' and the recorded reason 'The greeting still answers with the plain hello.']
PASS task_send_back: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS task_send_back: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [, 'text': 'Daemon is running (pid 69704, engine 0.25.0-alpha.2). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 69704, 'host': 'Mac-mini.local', 'version': '0.25.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 69704, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS task_send_back: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS task_send_back: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :8875; still running: none]
SCENARIO run_client_terminal_e2e.py::task_send_back ... passed in 5.215s
FORGEL_TEST_EVENT {"duration": 5.215094, "status": "passed", "test": "run_client_terminal_e2e.py::task_send_back", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 2 of 2 scenario(s) and reported the finished outcome of 2; missing: none]
PASS state reset: the run stays within its duration budget and the reset between scenarios is not its dominant cost [the 2 scenario(s) ran in 19.9s of the 1800s budget and the state reset between them took 2.10s (limit 4.99s)]
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
PASS client terminal e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 2, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_agent_native tests.test_chat_router tests.test_client tests.test_client_terminal_decisions tests.test_command_forwarding tests.test_console tests.test_controller tests.test_controller_native tests.test_costs tests.test_daemon tests.test_daemon_api tests.test_doctor tests.test_escalation_routing tests.test_runtime_model tests.test_storage_sessions tests.test_task_review tests.test_tasks
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038719, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_client_without_tool_support_keeps_the_text_path", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available (0.043s)
FORGEL_TEST_EVENT {"duration": 0.043477, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_free_text_answer_shape_is_not_read_when_native_is_available", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported
passed tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048973, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_a_plan_without_a_goal_is_not_recorded_and_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them
passed tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041606, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_change_proposals_are_declared_when_the_session_allows_them", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework
passed tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework (0.008s)
running tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively
FORGEL_TEST_EVENT {"duration": 0.008417, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_chat_actions_offer_no_accept_and_keep_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.049772, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_declared_actions_are_offered_exactly_natively (0.050s)
running tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again
passed tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again (0.040s)
running tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.040318, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_with_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again (0.031s)
running tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order
FORGEL_TEST_EVENT {"duration": 0.031391, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_markup_without_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order (0.040s)
running tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome
FORGEL_TEST_EVENT {"duration": 0.040294, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_multiple_structured_actions_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067664, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_and_text_plan_calls_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape
passed tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032335, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_prompt_asks_for_tool_calls_not_a_json_shape", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat
passed tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat (0.066s)
FORGEL_TEST_EVENT {"duration": 0.06598, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_native_roadmap_and_runtime_actions_take_effect_through_chat", "type": "test_finish"}
running tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped (0.264s)
FORGEL_TEST_EVENT {"duration": 0.26422, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_repeated_tool_calls_are_not_capped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model
passed tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model (0.044s)
running tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields
FORGEL_TEST_EVENT {"duration": 0.043926, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_research_calls_run_in_order_and_results_return_to_the_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_start"}
passed tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields (0.039s)
FORGEL_TEST_EVENT {"duration": 0.039255, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_structured_plan_call_records_the_request_with_all_fields", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_start"}
running tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues
passed tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues (0.045s)
FORGEL_TEST_EVENT {"duration": 0.044785, "status": "passed", "test": "tests.test_agent_native.AgentNativeTest.test_undeclared_and_malformed_calls_are_reported_and_work_continues", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories (1.017s)
FORGEL_TEST_EVENT {"duration": 1.016812, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created
passed tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created (0.352s)
FORGEL_TEST_EVENT {"duration": 0.352378, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories
passed tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories (0.369s)
FORGEL_TEST_EVENT {"duration": 0.369308, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project (0.081s)
FORGEL_TEST_EVENT {"duration": 0.080503, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014276, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled
passed tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled (0.571s)
FORGEL_TEST_EVENT {"duration": 0.571036, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012088, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_help
FORGEL_TEST_EVENT {"duration": 0.010941, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_help (0.011s)
running tests.test_chat_router.RouterTest.test_list_and_status
passed tests.test_chat_router.RouterTest.test_list_and_status (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014497, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_creates_a_project
passed tests.test_chat_router.RouterTest.test_new_creates_a_project (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011491, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_without_name_derives_one
passed tests.test_chat_router.RouterTest.test_new_without_name_derives_one (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011698, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_pause_and_resume
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_pause_and_resume (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006949, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes
passed tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013652, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement
passed tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019272, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013101, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010615, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_staging_approval_through_chat
passed tests.test_chat_router.RouterTest.test_staging_approval_through_chat (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013747, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace
passed tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace (0.011s)
running tests.test_chat_router.RouterTest.test_unknown_project_is_reported
FORGEL_TEST_EVENT {"duration": 0.011053, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_unknown_project_is_reported (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007294, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release
passed tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064233, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan
passed tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan (0.062s)
FORGEL_TEST_EVENT {"duration": 0.06243, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work
passed tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061255, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102512, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059995, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055419, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure
passed tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071248, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints
passed tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints (0.008s)
running tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set
FORGEL_TEST_EVENT {"duration": 0.007804, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set (0.033s)
FORGEL_TEST_EVENT {"duration": 0.032515, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language
passed tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013781, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055668, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported (0.008s)
running tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message
FORGEL_TEST_EVENT {"duration": 0.007949, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063669, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project
passed tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project (0.012s)
FORGEL_TEST_EVENT {"duration": 0.01222, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067018, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy (0.016s)
running tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text
FORGEL_TEST_EVENT {"duration": 0.016289, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text (0.013s)
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action
FORGEL_TEST_EVENT {"duration": 0.013324, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065343, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061639, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069451, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action (0.063s)
FORGEL_TEST_EVENT {"duration": 0.06304, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062807, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064038, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069259, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053281, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011472, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating (0.012s)
running tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent
FORGEL_TEST_EVENT {"duration": 0.011971, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent (0.010s)
FORGEL_TEST_EVENT {"duration": 0.01033, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006655, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language
passed tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language (0.075s)
FORGEL_TEST_EVENT {"duration": 0.074636, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015566, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues
passed tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues (12.173s)
FORGEL_TEST_EVENT {"duration": 12.173304, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework
passed tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework (0.096s)
FORGEL_TEST_EVENT {"duration": 0.096381, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat
passed tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059888, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan (0.012s)
running tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project
FORGEL_TEST_EVENT {"duration": 0.011915, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017226, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project", "type": "test_start"}
error: The session could not be continued: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037574, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_a_failed_resume_names_the_reason_and_keeps_the_picked_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero
error: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018348, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_a_failing_call_returns_one_error_object_and_non_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over
passed tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011812, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_existing_commands_are_not_taken_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object
error: unknown project 'missing-project'
passed tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object (0.018s)
running tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation
FORGEL_TEST_EVENT {"duration": 0.018469, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_failing_call_without_json_prints_no_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031259, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_history_json_returns_the_recent_conversation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument
FORGEL_TEST_EVENT {"duration": 0.020159, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_human_text_follows_a_russian_argument (0.020s)
running tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp5ox598s6/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp5ox598s6/model-script.json does not exist
passed tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041715, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_pause_resume_and_daemon_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone
passed tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020385, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_plan_status_json_returns_the_milestone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project
passed tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project (0.017s)
running tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session
FORGEL_TEST_EVENT {"duration": 0.017337, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_projects_json_lists_every_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041122, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_continues_its_session", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025502, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_resume_after_picking_a_project_is_not_an_invalid_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_answers_a_question", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_say_answers_a_question
passed tests.test_client.ClientCommandsTest.test_say_answers_a_question (0.330s)
FORGEL_TEST_EVENT {"duration": 0.330245, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_answers_a_question", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds (0.331s)
FORGEL_TEST_EVENT {"duration": 0.330835, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020058, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request
passed tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request (0.470s)
FORGEL_TEST_EVENT {"duration": 0.469642, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_reports_the_actions_of_a_streamed_request", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner", "type": "test_start"}
[spec] task 1/1: writing
[plan] client-bcefd52c: 1 task(s) recorded and queued
passed tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner (0.965s)
FORGEL_TEST_EVENT {"duration": 0.964567, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_routes_a_product_request_to_the_planner", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope", "type": "test_start"}
error: say needs text: --text "..." or a trailing argument
passed tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017825, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_say_without_text_is_an_error_envelope", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session (0.033s)
running tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others
FORGEL_TEST_EVENT {"duration": 0.033393, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_commands_set_and_read_the_default_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others (0.041s)
running tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look
FORGEL_TEST_EVENT {"duration": 0.041052, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_drops_an_answered_question_and_keeps_the_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look (0.048s)
running tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question
FORGEL_TEST_EVENT {"duration": 0.048008, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_keeps_reporting_a_waiting_question_on_every_look", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020991, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_never_reports_an_approval_as_a_question", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker
passed tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker (0.030s)
running tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project
FORGEL_TEST_EVENT {"duration": 0.030111, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_each_question_with_its_identifier_and_asker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project (0.026s)
running tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions
FORGEL_TEST_EVENT {"duration": 0.026102, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_no_question_without_a_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions (0.040s)
running tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions
FORGEL_TEST_EVENT {"duration": 0.040046, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_only_the_selected_projects_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030325, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_options_in_order_with_their_descriptions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on
passed tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on (0.028s)
running tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart
FORGEL_TEST_EVENT {"duration": 0.027638, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_reports_the_questions_its_project_waits_on", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart (0.023s)
running tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release
FORGEL_TEST_EVENT {"duration": 0.023086, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_session_json_tells_the_answer_forms_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release (0.029s)
running tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running
FORGEL_TEST_EVENT {"duration": 0.029436, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_planned_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running (0.032s)
running tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds
FORGEL_TEST_EVENT {"duration": 0.031721, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_release_the_engine_is_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds (0.023s)
running tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload
FORGEL_TEST_EVENT {"duration": 0.023088, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_names_the_stage_the_release_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload (0.019s)
running tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release
FORGEL_TEST_EVENT {"duration": 0.018678, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_returns_a_project_payload", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019246, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_status_json_still_answers_a_project_without_a_release", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_task_accept_json_is_refused_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_is_refused_and_changes_nothing", "type": "test_start"}
usage: forgel task [-h] [--json] [--home HOME] [--session SESSION]
                   [--project PROJECT_FLAG] [--task TASK_ID] [--actor ACTOR]
                   [--notes NOTES] [--title TITLE] [--require REQUIRE]
                   [--accept ACCEPT] [--constraint CONSTRAINT] [--repo REPO]
                   [--test-command TEST_COMMAND]
                   [project_id] {reject,retry,cancel,add,review}
forgel task: error: argument action: invalid choice: 'accept' (choose from reject, retry, cancel, add, review)
passed tests.test_client.ClientCommandsTest.test_task_accept_json_is_refused_and_changes_nothing (0.020s)
running tests.test_client.ClientCommandsTest.test_task_accept_json_leaves_unfinished_work_unchanged
FORGEL_TEST_EVENT {"duration": 0.019526, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_leaves_unfinished_work_unchanged", "type": "test_start"}
usage: forgel task [-h] [--json] [--home HOME] [--session SESSION]
                   [--project PROJECT_FLAG] [--task TASK_ID] [--actor ACTOR]
                   [--notes NOTES] [--title TITLE] [--require REQUIRE]
                   [--accept ACCEPT] [--constraint CONSTRAINT] [--repo REPO]
                   [--test-command TEST_COMMAND]
                   [project_id] {reject,retry,cancel,add,review}
forgel task: error: argument action: invalid choice: 'accept' (choose from reject, retry, cancel, add, review)
passed tests.test_client.ClientCommandsTest.test_task_accept_json_leaves_unfinished_work_unchanged (0.020s)
FORGEL_TEST_EVENT {"duration": 0.01955, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_accept_json_leaves_unfinished_work_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason
error: task 20261231045743_add-a-health-endpoint needs --notes with the reason it is sent back
passed tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason (0.022s)
running tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task
FORGEL_TEST_EVENT {"duration": 0.021916, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022953, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022522, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_task_retry_json_requeues_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue
passed tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue (0.022s)
running tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on
FORGEL_TEST_EVENT {"duration": 0.022093, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_tasks_json_lists_the_queue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on (0.151s)
FORGEL_TEST_EVENT {"duration": 0.151119, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_the_e2e_command_turns_the_project_flag_off_and_on", "type": "test_finish"}
running tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply", "type": "test_start"}
passed tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022649, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_the_sizing_statement_precedes_the_plan_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed", "type": "test_start"}
running tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed
passed tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed (0.395s)
FORGEL_TEST_EVENT {"duration": 0.395393, "status": "passed", "test": "tests.test_client.ClientCommandsTest.test_without_json_the_human_readable_text_is_printed", "type": "test_finish"}
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_command_choice_refusal_is_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_command_choice_refusal_is_recognised", "type": "test_start"}
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_command_choice_refusal_is_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000366, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_command_choice_refusal_is_recognised", "type": "test_finish"}
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_naming_what_is_offered_is_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_naming_what_is_offered_is_recognised", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.3e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_naming_what_is_offered_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_without_the_offered_commands_is_not_read_as_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.5e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_without_the_offered_commands_is_not_read_as_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_screen_without_an_exit_status_states_none", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_screen_without_an_exit_status_states_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_successful_task_report_is_not_a_client_refusal", "type": "test_start"}
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_naming_what_is_offered_is_recognised (0.000s)
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_without_the_offered_commands_is_not_read_as_one
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_without_the_offered_commands_is_not_read_as_one (0.000s)
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_screen_without_an_exit_status_states_none
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_screen_without_an_exit_status_states_none (0.000s)
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_successful_task_report_is_not_a_client_refusal
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_successful_task_report_is_not_a_client_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 9.2e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_successful_task_report_is_not_a_client_refusal", "type": "test_finish"}
running tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019586, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing
passed tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing (0.021s)
FORGEL_TEST_EVENT {"duration": 0.02088, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads
passed tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024243, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_rework_from_the_same_prompt_returns_the_finished_task", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionContractTest.test_the_rework_from_the_same_prompt_returns_the_finished_task
passed tests.test_client_terminal_decisions.DecisionContractTest.test_the_rework_from_the_same_prompt_returns_the_finished_task (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020858, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_rework_from_the_same_prompt_returns_the_finished_task", "type": "test_finish"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000267, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00012, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome (0.000s)
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason
FORGEL_TEST_EVENT {"duration": 0.000106, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000204, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason", "type": "test_finish"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000461, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome", "type": "test_finish"}
running tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action (0.010s)
running tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions
FORGEL_TEST_EVENT {"duration": 0.010372, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001587, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_prompt_saying_no_offered_command_matches_is_recognised", "type": "test_start"}
running tests.test_client_terminal_decisions.PromptRefusalTest.test_a_prompt_saying_no_offered_command_matches_is_recognised
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_a_prompt_saying_no_offered_command_matches_is_recognised (0.000s)
running tests.test_client_terminal_decisions.PromptRefusalTest.test_a_suggestion_entry_for_accept_is_recognised
FORGEL_TEST_EVENT {"duration": 0.000157, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_prompt_saying_no_offered_command_matches_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_suggestion_entry_for_accept_is_recognised", "type": "test_start"}
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_a_suggestion_entry_for_accept_is_recognised (0.000s)
running tests.test_client_terminal_decisions.PromptRefusalTest.test_an_ordinary_screen_states_no_command_matching
FORGEL_TEST_EVENT {"duration": 0.00023, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_suggestion_entry_for_accept_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_an_ordinary_screen_states_no_command_matching", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_an_ordinary_screen_states_no_command_matching", "type": "test_finish"}
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_an_ordinary_screen_states_no_command_matching (0.000s)
running tests.test_client_terminal_decisions.PromptRefusalTest.test_no_offered_command_statement_is_not_a_suggestion_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_no_offered_command_statement_is_not_a_suggestion_entry", "type": "test_start"}
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_no_offered_command_statement_is_not_a_suggestion_entry (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000174, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_no_offered_command_statement_is_not_a_suggestion_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_prompt_refusal_is_never_a_carried_acceptance_outcome", "type": "test_start"}
running tests.test_client_terminal_decisions.PromptRefusalTest.test_the_prompt_refusal_is_never_a_carried_acceptance_outcome
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_the_prompt_refusal_is_never_a_carried_acceptance_outcome (0.000s)
running tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_is_read_back_from_the_input_window
FORGEL_TEST_EVENT {"duration": 0.000111, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_prompt_refusal_is_never_a_carried_acceptance_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_is_read_back_from_the_input_window", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_is_read_back_from_the_input_window", "type": "test_finish"}
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_is_read_back_from_the_input_window (0.000s)
running tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon (1.257s)
FORGEL_TEST_EVENT {"duration": 1.256948, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine (1.566s)
FORGEL_TEST_EVENT {"duration": 1.566002, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged (1.250s)
FORGEL_TEST_EVENT {"duration": 1.250082, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input (3.574s)
FORGEL_TEST_EVENT {"duration": 3.57443, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it (1.962s)
FORGEL_TEST_EVENT {"duration": 1.962112, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it (3.488s)
FORGEL_TEST_EVENT {"duration": 3.488149, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (29.217s)
FORGEL_TEST_EVENT {"duration": 29.217151, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen (2.260s)
FORGEL_TEST_EVENT {"duration": 2.259967, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged (0.001s)
running tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing
FORGEL_TEST_EVENT {"duration": 0.000998, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing (0.632s)
FORGEL_TEST_EVENT {"duration": 0.632122, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged (0.570s)
FORGEL_TEST_EVENT {"duration": 0.570157, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon (0.309s)
FORGEL_TEST_EVENT {"duration": 0.308895, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure
passed tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure (2.686s)
FORGEL_TEST_EVENT {"duration": 2.686148, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order (0.053s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message
FORGEL_TEST_EVENT {"duration": 0.05345, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011304, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request (0.019s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state
FORGEL_TEST_EVENT {"duration": 0.019347, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state (1.775s)
FORGEL_TEST_EVENT {"duration": 1.774953, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once (0.121s)
FORGEL_TEST_EVENT {"duration": 0.121484, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop
passed tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop (2.300s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order
FORGEL_TEST_EVENT {"duration": 2.300154, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order (0.224s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps
FORGEL_TEST_EVENT {"duration": 0.223649, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps (0.087s)
FORGEL_TEST_EVENT {"duration": 0.087457, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon
passed tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025438, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs
passed tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013434, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one
passed tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one (0.457s)
FORGEL_TEST_EVENT {"duration": 0.457121, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007425, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported
passed tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008021, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported (0.021s)
running tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome
FORGEL_TEST_EVENT {"duration": 0.021255, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome (0.021s)
FORGEL_TEST_EVENT {"duration": 0.02137, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole
passed tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014318, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked
passed tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00934, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command
passed tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006844, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text
passed tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052931, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole
passed tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058911, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled
passed tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007736, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks
passed tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021551, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported
passed tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported (0.014s)
running tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line
FORGEL_TEST_EVENT {"duration": 0.013504, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014859, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner
passed tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065262, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open
passed tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060792, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037679, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019497, "status": "passed", "test": "tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output", "type": "test_start"}
running tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output
passed tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008456, "status": "passed", "test": "tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance (0.009s)
running tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do
FORGEL_TEST_EVENT {"duration": 0.008637, "status": "passed", "test": "tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008412, "status": "passed", "test": "tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open", "type": "test_start"}
running tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open
passed tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open (0.284s)
FORGEL_TEST_EVENT {"duration": 0.283702, "status": "passed", "test": "tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner (0.092s)
FORGEL_TEST_EVENT {"duration": 0.091911, "status": "passed", "test": "tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_help_puts_plain_language_first", "type": "test_start"}
running tests.test_console.ConsoleTest.test_help_puts_plain_language_first
passed tests.test_console.ConsoleTest.test_help_puts_plain_language_first (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007906, "status": "passed", "test": "tests.test_console.ConsoleTest.test_help_puts_plain_language_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console", "type": "test_start"}
running tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console
passed tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console (0.012s)
running tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request
FORGEL_TEST_EVENT {"duration": 0.012145, "status": "passed", "test": "tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023949, "status": "passed", "test": "tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning", "type": "test_start"}
running tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning
passed tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning (0.009s)
running tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work
FORGEL_TEST_EVENT {"duration": 0.009143, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012296, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012253, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work", "type": "test_start"}
running tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work
passed tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work (0.010s)
FORGEL_TEST_EVENT {"duration": 0.00965, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console", "type": "test_start"}
running tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console
FORGEL_TEST_EVENT {"duration": 0.007862, "status": "passed", "test": "tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console", "type": "test_finish"}
passed tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console (0.008s)
running tests.test_console.ConsoleTest.test_starts_with_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_starts_with_a_selected_project", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_starts_with_a_selected_project (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012151, "status": "passed", "test": "tests.test_console.ConsoleTest.test_starts_with_a_selected_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause", "type": "test_start"}
running tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause
passed tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013087, "status": "passed", "test": "tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request
passed tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014134, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag
passed tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag (0.013s)
running tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered
FORGEL_TEST_EVENT {"duration": 0.012631, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051298, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013633, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens
passed tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens (0.009s)
running tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared
FORGEL_TEST_EVENT {"duration": 0.008507, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017393, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_decision_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_decision_is_parsed (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022095, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output (0.278s)
FORGEL_TEST_EVENT {"duration": 0.277918, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031792, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision
passed tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021767, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again
passed tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019278, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix
passed tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010663, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking
passed tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011066, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec
passed tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027187, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output (0.277s)
FORGEL_TEST_EVENT {"duration": 0.276625, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_transport_error_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_transport_error_is_retried (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024712, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework
passed tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework (0.021s)
FORGEL_TEST_EVENT {"duration": 0.0205, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_accept_operation_is_refused_not_turned_into_rework", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted (0.020s)
FORGEL_TEST_EVENT {"duration": 0.02033, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019264, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again
passed tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019682, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019279, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018906, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021059, "status": "passed", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010945, "status": "passed", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_finish_is_a_progress_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_finish_is_a_progress_operation (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011082, "status": "passed", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_start"}
running tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request
passed tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019803, "status": "passed", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_start"}
running tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work
passed tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011141, "status": "passed", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file
passed tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file (0.022s)
running tests.test_controller.ControllerTest.test_the_controller_can_page_the_context
FORGEL_TEST_EVENT {"duration": 0.02208, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_page_the_context (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020274, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads
passed tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads (0.022s)
running tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only
FORGEL_TEST_EVENT {"duration": 0.022268, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only (0.011s)
running tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions
FORGEL_TEST_EVENT {"duration": 0.011182, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions (0.031s)
running tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable
FORGEL_TEST_EVENT {"duration": 0.030828, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.021681, "status": "passed", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable (0.022s)
running tests.test_controller.ControllerTest.test_tool_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_tool_markup_is_asked_again (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020203, "status": "passed", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_xml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_xml_markup_is_asked_again (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022955, "status": "passed", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_start"}
passed tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation (0.000s)
FORGEL_TEST_EVENT {"duration": 8.5e-05, "status": "passed", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021931, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_failed_structured_call_is_reported_and_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision
passed tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision (0.021s)
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions
FORGEL_TEST_EVENT {"duration": 0.020747, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_a_structured_decision_ignores_free_text_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011479, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_hold_only_controller_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action
passed tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011373, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_declared_sets_never_offer_another_stage_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision
passed tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038876, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_each_decision_action_at_a_stop_produces_that_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support
passed tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support (0.021s)
FORGEL_TEST_EVENT {"duration": 0.02082, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_fallback_still_reasks_markup_without_tool_support", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need (0.011s)
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.011414, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_inspection_actions_declare_the_information_they_need", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again (0.022s)
running tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.021684, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_with_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again (0.019s)
running tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json
FORGEL_TEST_EVENT {"duration": 0.019336, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_markup_answer_without_native_call_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json (0.027s)
FORGEL_TEST_EVENT {"duration": 0.026661, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_prompt_asks_for_declared_actions_not_json", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry (0.030s)
running tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered
FORGEL_TEST_EVENT {"duration": 0.029521, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_native_transport_errors_keep_the_existing_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011632, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_no_stage_offers_accept_and_rework_stays_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped
passed tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped (0.042s)
running tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome
FORGEL_TEST_EVENT {"duration": 0.041574, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_repeated_inspection_and_context_calls_are_not_capped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064113, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_and_text_decisions_reach_the_same_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues
passed tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023687, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_context_page_returns_the_page_and_continues", "type": "test_finish"}
running tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_start"}
passed tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025493, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_structured_inspection_calls_return_real_evidence_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_start"}
running tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages
passed tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023033, "status": "passed", "test": "tests.test_controller_native.ControllerNativeTest.test_text_path_keeps_inspection_and_context_pages", "type": "test_finish"}
running tests.test_costs.CostEntryPointTest.test_the_entry_point_routes_cost_to_the_ledger_report
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostEntryPointTest.test_the_entry_point_routes_cost_to_the_ledger_report", "type": "test_start"}
passed tests.test_costs.CostEntryPointTest.test_the_entry_point_routes_cost_to_the_ledger_report (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014336, "status": "passed", "test": "tests.test_costs.CostEntryPointTest.test_the_entry_point_routes_cost_to_the_ledger_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_an_old_acceptance_record_is_not_reported", "type": "test_start"}
running tests.test_costs.CostReportTest.test_an_old_acceptance_record_is_not_reported
passed tests.test_costs.CostReportTest.test_an_old_acceptance_record_is_not_reported (0.016s)
running tests.test_costs.CostReportTest.test_cli_prints_the_ledger_totals
FORGEL_TEST_EVENT {"duration": 0.015567, "status": "passed", "test": "tests.test_costs.CostReportTest.test_an_old_acceptance_record_is_not_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_cli_prints_the_ledger_totals", "type": "test_start"}
passed tests.test_costs.CostReportTest.test_cli_prints_the_ledger_totals (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014057, "status": "passed", "test": "tests.test_costs.CostReportTest.test_cli_prints_the_ledger_totals", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_cost_summary_aggregates_recorded_events", "type": "test_start"}
running tests.test_costs.CostReportTest.test_cost_summary_aggregates_recorded_events
passed tests.test_costs.CostReportTest.test_cost_summary_aggregates_recorded_events (0.014s)
running tests.test_costs.CostReportTest.test_cost_summary_of_an_empty_project_is_zero
FORGEL_TEST_EVENT {"duration": 0.013939, "status": "passed", "test": "tests.test_costs.CostReportTest.test_cost_summary_aggregates_recorded_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_cost_summary_of_an_empty_project_is_zero", "type": "test_start"}
passed tests.test_costs.CostReportTest.test_cost_summary_of_an_empty_project_is_zero (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011789, "status": "passed", "test": "tests.test_costs.CostReportTest.test_cost_summary_of_an_empty_project_is_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_report_total_equals_the_sum_of_event_costs", "type": "test_start"}
running tests.test_costs.CostReportTest.test_report_total_equals_the_sum_of_event_costs
passed tests.test_costs.CostReportTest.test_report_total_equals_the_sum_of_event_costs (0.015s)
running tests.test_costs.CostReportTest.test_the_console_reports_cost_on_a_scripted_home
FORGEL_TEST_EVENT {"duration": 0.015354, "status": "passed", "test": "tests.test_costs.CostReportTest.test_report_total_equals_the_sum_of_event_costs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_the_console_reports_cost_on_a_scripted_home", "type": "test_start"}
passed tests.test_costs.CostReportTest.test_the_console_reports_cost_on_a_scripted_home (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016448, "status": "passed", "test": "tests.test_costs.CostReportTest.test_the_console_reports_cost_on_a_scripted_home", "type": "test_finish"}
running tests.test_costs.CostReportTest.test_the_removed_acceptance_reporting_is_gone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.CostReportTest.test_the_removed_acceptance_reporting_is_gone", "type": "test_start"}
passed tests.test_costs.CostReportTest.test_the_removed_acceptance_reporting_is_gone (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010853, "status": "passed", "test": "tests.test_costs.CostReportTest.test_the_removed_acceptance_reporting_is_gone", "type": "test_finish"}
running tests.test_costs.LegacyLedgerTest.test_cost_command_reads_a_legacy_ledger
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.LegacyLedgerTest.test_cost_command_reads_a_legacy_ledger", "type": "test_start"}
passed tests.test_costs.LegacyLedgerTest.test_cost_command_reads_a_legacy_ledger (0.006s)
FORGEL_TEST_EVENT {"duration": 0.00615, "status": "passed", "test": "tests.test_costs.LegacyLedgerTest.test_cost_command_reads_a_legacy_ledger", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.LegacyLedgerTest.test_cost_report_reads_a_legacy_ledger_without_migrating", "type": "test_start"}
running tests.test_costs.LegacyLedgerTest.test_cost_report_reads_a_legacy_ledger_without_migrating
passed tests.test_costs.LegacyLedgerTest.test_cost_report_reads_a_legacy_ledger_without_migrating (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006188, "status": "passed", "test": "tests.test_costs.LegacyLedgerTest.test_cost_report_reads_a_legacy_ledger_without_migrating", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_costs.LegacyLedgerTest.test_normal_ledger_migrates_a_legacy_file", "type": "test_start"}
running tests.test_costs.LegacyLedgerTest.test_normal_ledger_migrates_a_legacy_file
passed tests.test_costs.LegacyLedgerTest.test_normal_ledger_migrates_a_legacy_file (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009741, "status": "passed", "test": "tests.test_costs.LegacyLedgerTest.test_normal_ledger_migrates_a_legacy_file", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits (0.021s)
running tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source
FORGEL_TEST_EVENT {"duration": 0.02068, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_failed_task_is_retried_with_increasing_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031683, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_finished_handover_does_not_start_its_paused_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started
passed tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017534, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_marked_document_is_never_started", "type": "test_finish"}
running tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023702, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_model_that_never_answers_is_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task
passed tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020294, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_pause_holds_only_its_own_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work
passed tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025379, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_paused_engine_starts_no_new_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable
passed tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable (0.019s)
running tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it
FORGEL_TEST_EVENT {"duration": 0.019094, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_paused_task_is_reported_when_nothing_else_is_runnable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018151, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_progress_decision_changes_the_task_without_failing_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped
passed tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025195, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_retried_task_resumes_at_the_stage_that_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review
passed tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review (0.026s)
running tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework
FORGEL_TEST_EVENT {"duration": 0.025974, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_review_stopped_task_resumes_at_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036624, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_spec_failure_rewrites_the_spec_without_a_coder_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started
passed tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020653, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_a_task_of_a_stopped_release_is_not_started", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure
passed tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000148, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_incomplete_read_is_an_infrastructure_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller
passed tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller (0.034s)
FORGEL_TEST_EVENT {"duration": 0.033646, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_ineffective_step_returns_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller
passed tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018186, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_an_infrastructure_failure_goes_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_done_project_is_not_rerun", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_done_project_is_not_rerun
passed tests.test_daemon.DaemonTest.test_done_project_is_not_rerun (1.410s)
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
running tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.40968, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_done_project_is_not_rerun", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.030714, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_duplicate_workspaces_are_skipped (0.031s)
running tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state
passed tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state (0.454s)
FORGEL_TEST_EVENT {"duration": 0.45367, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_every_operation_leaves_a_valid_task_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds
passed tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030576, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry
passed tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013318, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_next_retry_wait_includes_a_release_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_once_processes_a_pending_project", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_once_processes_a_pending_project
passed tests.test_daemon.DaemonTest.test_once_processes_a_pending_project (1.400s)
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
running tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work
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
FORGEL_TEST_EVENT {"duration": 1.400499, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_once_processes_a_pending_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work (0.018s)
running tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output
FORGEL_TEST_EVENT {"duration": 0.018002, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_qa_feedback_carries_the_command_workdir_and_output (0.000s)
running tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed
passed tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed (0.044s)
running tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort
FORGEL_TEST_EVENT {"duration": 0.044433, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_release_work_keeps_the_project_processed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort", "type": "test_start"}
passed tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort (0.081s)
FORGEL_TEST_EVENT {"duration": 0.081288, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_asks_the_owner_as_the_last_resort", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task
passed tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task (0.028s)
FORGEL_TEST_EVENT {"duration": 0.028422, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_reworks_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite
passed tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite (0.029s)
FORGEL_TEST_EVENT {"duration": 0.028844, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_runs_the_task_after_a_spec_rewrite", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable
passed tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable (0.027s)
FORGEL_TEST_EVENT {"duration": 0.026966, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_controller_stops_when_the_answer_is_unreadable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty", "type": "test_start"}
running tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty
passed tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030386, "status": "passed", "test": "tests.test_daemon.DaemonTest.test_the_engine_takes_the_next_queued_task_until_the_queue_is_empty", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.475s)
FORGEL_TEST_EVENT {"duration": 0.474642, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.481s)
FORGEL_TEST_EVENT {"duration": 0.481352, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.438s)
FORGEL_TEST_EVENT {"duration": 0.438183, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome (0.432s)
FORGEL_TEST_EVENT {"duration": 0.431708, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.137s)
FORGEL_TEST_EVENT {"duration": 0.136676, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065804, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.108s)
FORGEL_TEST_EVENT {"duration": 0.107669, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result
passed tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result (0.115s)
FORGEL_TEST_EVENT {"duration": 0.115037, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.540s)
FORGEL_TEST_EVENT {"duration": 0.539863, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066359, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.133s)
FORGEL_TEST_EVENT {"duration": 0.132989, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.222s)
FORGEL_TEST_EVENT {"duration": 0.222473, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used
passed tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used (0.221s)
FORGEL_TEST_EVENT {"duration": 0.22111, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.122s)
FORGEL_TEST_EVENT {"duration": 0.121655, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving
passed tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving (0.115s)
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
FORGEL_TEST_EVENT {"duration": 0.115155, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.130s)
FORGEL_TEST_EVENT {"duration": 0.130118, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054304, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.013s)
FORGEL_TEST_EVENT {"duration": 0.01289, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (2.937s)
FORGEL_TEST_EVENT {"duration": 2.937165, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021953, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object (0.378s)
FORGEL_TEST_EVENT {"duration": 0.377784, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer (0.258s)
FORGEL_TEST_EVENT {"duration": 0.258011, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text (0.369s)
FORGEL_TEST_EVENT {"duration": 0.368973, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout (0.140s)
FORGEL_TEST_EVENT {"duration": 0.140419, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint (2.888s)
FORGEL_TEST_EVENT {"duration": 2.888396, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused (0.208s)
FORGEL_TEST_EVENT {"duration": 0.207979, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener
passed tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener (0.212s)
running tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start
FORGEL_TEST_EVENT {"duration": 0.212474, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start (0.208s)
FORGEL_TEST_EVENT {"duration": 0.207949, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short
passed tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short (1.055s)
FORGEL_TEST_EVENT {"duration": 1.054686, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed
passed tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed (0.003s)
running tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon
FORGEL_TEST_EVENT {"duration": 0.003368, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon (0.758s)
FORGEL_TEST_EVENT {"duration": 0.757846, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time (0.515s)
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing
FORGEL_TEST_EVENT {"duration": 0.514621, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing (0.204s)
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused
FORGEL_TEST_EVENT {"duration": 0.204138, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused (0.205s)
running tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private
FORGEL_TEST_EVENT {"duration": 0.205045, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private (0.078s)
FORGEL_TEST_EVENT {"duration": 0.077791, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait
passed tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait (0.504s)
FORGEL_TEST_EVENT {"duration": 0.504422, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon (0.288s)
FORGEL_TEST_EVENT {"duration": 0.28796, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one (0.216s)
FORGEL_TEST_EVENT {"duration": 0.215952, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input (0.430s)
FORGEL_TEST_EVENT {"duration": 0.430444, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014853, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing (0.078s)
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface
FORGEL_TEST_EVENT {"duration": 0.077641, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013953, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library (0.348s)
FORGEL_TEST_EVENT {"duration": 0.347517, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_finish"}
running tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing", "type": "test_start"}
passed tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing (0.087s)
FORGEL_TEST_EVENT {"duration": 0.087177, "status": "passed", "test": "tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation (0.175s)
FORGEL_TEST_EVENT {"duration": 0.175329, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022071, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_finish"}
running tests.test_escalation_routing.DeveloperResumeTest.test_the_runtime_runs_implementation_for_a_developer_resume
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.DeveloperResumeTest.test_the_runtime_runs_implementation_for_a_developer_resume", "type": "test_start"}
passed tests.test_escalation_routing.DeveloperResumeTest.test_the_runtime_runs_implementation_for_a_developer_resume (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027319, "status": "passed", "test": "tests.test_escalation_routing.DeveloperResumeTest.test_the_runtime_runs_implementation_for_a_developer_resume", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_controller_hold_keeps_its_recorded_reason", "type": "test_start"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_controller_hold_keeps_its_recorded_reason
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_controller_hold_keeps_its_recorded_reason (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095104, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_controller_hold_keeps_its_recorded_reason", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_directory_in_the_change_set_owns_the_path_beneath_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_directory_in_the_change_set_owns_the_path_beneath_it", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_directory_in_the_change_set_owns_the_path_beneath_it (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095069, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_directory_in_the_change_set_owns_the_path_beneath_it", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_is_resumed_at_implementation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_is_resumed_at_implementation", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_is_resumed_at_implementation (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093477, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_is_resumed_at_implementation", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_keeps_its_failure_as_history
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_keeps_its_failure_as_history", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_keeps_its_failure_as_history (0.090s)
FORGEL_TEST_EVENT {"duration": 0.089747, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_failed_owner_keeps_its_failure_as_history", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_or_foreign_task_never_owns_the_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_or_foreign_task_never_owns_the_path", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_or_foreign_task_never_owns_the_path (0.090s)
FORGEL_TEST_EVENT {"duration": 0.089533, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_or_foreign_task_never_owns_the_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_source_stays_finished_while_its_file_is_routed", "type": "test_start"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_source_stays_finished_while_its_file_is_routed
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_source_stays_finished_while_its_file_is_routed (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059426, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_finished_source_stays_finished_while_its_file_is_routed", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_held_owner_keeps_the_hold_reason_as_history
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_held_owner_keeps_the_hold_reason_as_history", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_held_owner_keeps_the_hold_reason_as_history (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095011, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_held_owner_keeps_the_hold_reason_as_history", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_plan_note_does_not_park_a_task_that_took_routed_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_plan_note_does_not_park_a_task_that_took_routed_files", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_plan_note_does_not_park_a_task_that_took_routed_files (0.092s)
FORGEL_TEST_EVENT {"duration": 0.092142, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_plan_note_does_not_park_a_task_that_took_routed_files", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_recorded_exact_path_beats_a_containing_directory
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_recorded_exact_path_beats_a_containing_directory", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_recorded_exact_path_beats_a_containing_directory (0.094s)
FORGEL_TEST_EVENT {"duration": 0.093832, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_recorded_exact_path_beats_a_containing_directory", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_review_owner_loses_its_pending_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_review_owner_loses_its_pending_acceptance", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_review_owner_loses_its_pending_acceptance (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093482, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_review_owner_loses_its_pending_acceptance", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_routed_path_is_not_handed_on_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_routed_path_is_not_handed_on_again", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_routed_path_is_not_handed_on_again (0.099s)
FORGEL_TEST_EVENT {"duration": 0.098792, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_routed_path_is_not_handed_on_again", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_a_running_owner_takes_the_path_without_restarting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_running_owner_takes_the_path_without_restarting", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_a_running_owner_takes_the_path_without_restarting (0.096s)
FORGEL_TEST_EVENT {"duration": 0.095943, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_a_running_owner_takes_the_path_without_restarting", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_an_already_decided_path_is_cleared_and_released
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_already_decided_path_is_cleared_and_released", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_an_already_decided_path_is_cleared_and_released (0.094s)
FORGEL_TEST_EVENT {"duration": 0.094315, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_already_decided_path_is_cleared_and_released", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_owner_is_resumed_even_with_a_legacy_block_marker", "type": "test_start"}
running tests.test_escalation_routing.EscalationRoutingTest.test_an_owner_is_resumed_even_with_a_legacy_block_marker
passed tests.test_escalation_routing.EscalationRoutingTest.test_an_owner_is_resumed_even_with_a_legacy_block_marker (0.100s)
FORGEL_TEST_EVENT {"duration": 0.099698, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_owner_is_resumed_even_with_a_legacy_block_marker", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_an_unowned_path_waits_for_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_unowned_path_waits_for_the_controller", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_an_unowned_path_waits_for_the_controller (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095088, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_an_unowned_path_waits_for_the_controller", "type": "test_finish"}
running tests.test_escalation_routing.EscalationRoutingTest.test_the_most_recently_created_owner_wins_an_equal_claim
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_the_most_recently_created_owner_wins_an_equal_claim", "type": "test_start"}
passed tests.test_escalation_routing.EscalationRoutingTest.test_the_most_recently_created_owner_wins_an_equal_claim (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102663, "status": "passed", "test": "tests.test_escalation_routing.EscalationRoutingTest.test_the_most_recently_created_owner_wins_an_equal_claim", "type": "test_finish"}
running tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan", "type": "test_start"}
passed tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000159, "status": "passed", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work", "type": "test_start"}
running tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work
passed tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00061, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff
passed tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called
FORGEL_TEST_EVENT {"duration": 0.001415, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000754, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor
passed tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000474, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points
passed tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000552, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules
passed tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006652, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule
passed tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005691, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule
passed tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002353, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule", "type": "test_finish"}
running tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002849, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies
passed tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000473, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost
passed tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000409, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost", "type": "test_finish"}
running tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000676, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set
passed tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000636, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions
passed tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000626, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions", "type": "test_finish"}
running tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision
FORGEL_TEST_EVENT {"duration": 0.001281, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000829, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate
passed tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000729, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases
passed tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002854, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live
passed tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00067, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch
passed tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000386, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage
passed tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010057, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request
passed tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000915, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement
passed tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000941, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work
passed tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation
FORGEL_TEST_EVENT {"duration": 0.000455, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000721, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim", "type": "test_start"}
running tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim
passed tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim (0.048s)
FORGEL_TEST_EVENT {"duration": 0.048111, "status": "passed", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim", "type": "test_start"}
running tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim
passed tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031393, "status": "passed", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction", "type": "test_start"}
running tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction
passed tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008627, "status": "passed", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction", "type": "test_finish"}
running tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions", "type": "test_start"}
passed tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034289, "status": "passed", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact
passed tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact (0.081s)
FORGEL_TEST_EVENT {"duration": 0.081159, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete
passed tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063881, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session
FORGEL_TEST_EVENT {"duration": 0.032053, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session", "type": "test_finish"}
passed tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session (0.032s)
running tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged", "type": "test_start"}
passed tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged (0.015s)
running tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent
FORGEL_TEST_EVENT {"duration": 0.014941, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent", "type": "test_start"}
passed tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040573, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent", "type": "test_finish"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_start"}
passed tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade (0.020s)
running tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade
FORGEL_TEST_EVENT {"duration": 0.020059, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_start"}
passed tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade (0.036s)
running tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist
FORGEL_TEST_EVENT {"duration": 0.035827, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist", "type": "test_start"}
passed tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist (0.010s)
running tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist
FORGEL_TEST_EVENT {"duration": 0.010209, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist", "type": "test_start"}
passed tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014967, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist", "type": "test_finish"}
running tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends (0.173s)
FORGEL_TEST_EVENT {"duration": 0.173333, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends", "type": "test_finish"}
running tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error (0.331s)
running tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error
FORGEL_TEST_EVENT {"duration": 0.331298, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error (0.313s)
running tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step
FORGEL_TEST_EVENT {"duration": 0.313467, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step (0.012s)
running tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step
FORGEL_TEST_EVENT {"duration": 0.012417, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step (0.012s)
FORGEL_TEST_EVENT {"duration": 0.01155, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log", "type": "test_start"}
running tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log (0.047s)
FORGEL_TEST_EVENT {"duration": 0.047484, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time", "type": "test_start"}
running tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time (0.067s)
running tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact
FORGEL_TEST_EVENT {"duration": 0.066688, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact", "type": "test_start"}
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact (0.177s)
FORGEL_TEST_EVENT {"duration": 0.177363, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact", "type": "test_finish"}
running tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_start"}
passed tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e (0.000s)
FORGEL_TEST_EVENT {"duration": 9.7e-05, "status": "passed", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned (0.262s)
FORGEL_TEST_EVENT {"duration": 0.262337, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported (0.405s)
FORGEL_TEST_EVENT {"duration": 0.405341, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review (0.353s)
FORGEL_TEST_EVENT {"duration": 0.352935, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task (0.371s)
FORGEL_TEST_EVENT {"duration": 0.371233, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun
passed tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun (0.707s)
FORGEL_TEST_EVENT {"duration": 0.707128, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_check_pages_reach_the_reviewer_without_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance (0.469s)
FORGEL_TEST_EVENT {"duration": 0.469137, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record (0.446s)
FORGEL_TEST_EVENT {"duration": 0.445933, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished (0.456s)
FORGEL_TEST_EVENT {"duration": 0.456329, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly (0.605s)
FORGEL_TEST_EVENT {"duration": 0.604604, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait (0.499s)
FORGEL_TEST_EVENT {"duration": 0.498757, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy (0.656s)
FORGEL_TEST_EVENT {"duration": 0.655569, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task (0.453s)
FORGEL_TEST_EVENT {"duration": 0.452517, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer (0.457s)
FORGEL_TEST_EVENT {"duration": 0.45677, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_stage_is_not_resumed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_stage_is_not_resumed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_stage_is_not_resumed (0.100s)
FORGEL_TEST_EVENT {"duration": 0.10047, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_stage_is_not_resumed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path (0.108s)
FORGEL_TEST_EVENT {"duration": 0.107726, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict (0.230s)
FORGEL_TEST_EVENT {"duration": 0.230283, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings (0.231s)
FORGEL_TEST_EVENT {"duration": 0.230978, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict (0.234s)
FORGEL_TEST_EVENT {"duration": 0.233631, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed (0.510s)
FORGEL_TEST_EVENT {"duration": 0.510037, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected (0.236s)
FORGEL_TEST_EVENT {"duration": 0.235886, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted (0.231s)
FORGEL_TEST_EVENT {"duration": 0.230603, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again (0.233s)
FORGEL_TEST_EVENT {"duration": 0.233065, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review (0.278s)
FORGEL_TEST_EVENT {"duration": 0.278062, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected (0.234s)
FORGEL_TEST_EVENT {"duration": 0.233798, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected (0.247s)
FORGEL_TEST_EVENT {"duration": 0.246833, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected (0.247s)
FORGEL_TEST_EVENT {"duration": 0.246941, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again
passed tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again (0.321s)
FORGEL_TEST_EVENT {"duration": 0.321109, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting (0.186s)
FORGEL_TEST_EVENT {"duration": 0.186325, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks (1.364s)
FORGEL_TEST_EVENT {"duration": 1.364305, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_task_parked_for_an_acceptance_is_left_untouched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_an_acceptance_is_left_untouched", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_task_parked_for_an_acceptance_is_left_untouched (0.518s)
FORGEL_TEST_EVENT {"duration": 0.517816, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_an_acceptance_is_left_untouched", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict
passed tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict (0.265s)
FORGEL_TEST_EVENT {"duration": 0.264642, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion (0.256s)
FORGEL_TEST_EVENT {"duration": 0.256079, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it (0.244s)
FORGEL_TEST_EVENT {"duration": 0.244058, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_withheld_failed_check_tail_fails_the_review_naming_it", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun (0.279s)
FORGEL_TEST_EVENT {"duration": 0.278787, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_escalated_task_still_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_still_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_escalated_task_still_finishes_on_its_green_review (0.507s)
FORGEL_TEST_EVENT {"duration": 0.50703, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_still_finishes_on_its_green_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_old_acceptance_record_is_left_exactly_as_it_is", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_an_old_acceptance_record_is_left_exactly_as_it_is
passed tests.test_task_review.TaskReviewTest.test_an_old_acceptance_record_is_left_exactly_as_it_is (0.143s)
FORGEL_TEST_EVENT {"duration": 0.143468, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_old_acceptance_record_is_left_exactly_as_it_is", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task (1.469s)
FORGEL_TEST_EVENT {"duration": 1.468617, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits (0.589s)
FORGEL_TEST_EVENT {"duration": 0.589047, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event (0.354s)
FORGEL_TEST_EVENT {"duration": 0.354054, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record (0.386s)
FORGEL_TEST_EVENT {"duration": 0.38564, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance (0.482s)
FORGEL_TEST_EVENT {"duration": 0.481784, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed (0.090s)
FORGEL_TEST_EVENT {"duration": 0.089772, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task (0.232s)
FORGEL_TEST_EVENT {"duration": 0.231835, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded (0.230s)
FORGEL_TEST_EVENT {"duration": 0.230092, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail
passed tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail (0.170s)
FORGEL_TEST_EVENT {"duration": 0.169965, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_long_failed_check_first_and_tail", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole (0.171s)
FORGEL_TEST_EVENT {"duration": 0.170852, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_carries_short_failed_check_output_whole", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state (0.187s)
FORGEL_TEST_EVENT {"duration": 0.187091, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files (0.239s)
FORGEL_TEST_EVENT {"duration": 0.239388, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict
passed tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict (0.232s)
FORGEL_TEST_EVENT {"duration": 0.231543, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup (0.245s)
FORGEL_TEST_EVENT {"duration": 0.244895, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role (0.172s)
FORGEL_TEST_EVENT {"duration": 0.172163, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_legacy_acceptance_handlers_are_gone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_legacy_acceptance_handlers_are_gone", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_legacy_acceptance_handlers_are_gone (0.087s)
FORGEL_TEST_EVENT {"duration": 0.08706, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_legacy_acceptance_handlers_are_gone", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work (0.322s)
FORGEL_TEST_EVENT {"duration": 0.321696, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts (0.423s)
FORGEL_TEST_EVENT {"duration": 0.423067, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role (0.207s)
FORGEL_TEST_EVENT {"duration": 0.207146, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs (0.197s)
FORGEL_TEST_EVENT {"duration": 0.19691, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass (0.260s)
FORGEL_TEST_EVENT {"duration": 0.260357, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_finish"}
running tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_start"}
passed tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002163, "status": "passed", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task
passed tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017345, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time
passed tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013816, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded
FORGEL_TEST_EVENT {"duration": 0.017526, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_finished_handover_does_not_lift_the_paused_source", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded (0.018s)
running tests.test_tasks.TasksTest.test_a_finished_handover_does_not_lift_the_paused_source
passed tests.test_tasks.TasksTest.test_a_finished_handover_does_not_lift_the_paused_source (0.018s)
running tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review
FORGEL_TEST_EVENT {"duration": 0.018319, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_finished_handover_does_not_lift_the_paused_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review (0.016s)
running tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks
FORGEL_TEST_EVENT {"duration": 0.016259, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016368, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task
passed tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020326, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported
passed tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported (0.017s)
running tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage
FORGEL_TEST_EVENT {"duration": 0.017019, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage (0.033s)
running tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported
FORGEL_TEST_EVENT {"duration": 0.032532, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024748, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting
passed tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015947, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task
passed tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019236, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance
passed tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance (0.016s)
running tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation
FORGEL_TEST_EVENT {"duration": 0.016019, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation (0.016s)
running tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result
FORGEL_TEST_EVENT {"duration": 0.015874, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result (0.018s)
FORGEL_TEST_EVENT {"duration": 0.01799, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015909, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold
passed tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold (0.018s)
running tests.test_tasks.TasksTest.test_an_old_acceptance_record_left_in_review_is_not_settled
FORGEL_TEST_EVENT {"duration": 0.017778, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_an_old_acceptance_record_left_in_review_is_not_settled", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_an_old_acceptance_record_left_in_review_is_not_settled (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015271, "status": "passed", "test": "tests.test_tasks.TasksTest.test_an_old_acceptance_record_left_in_review_is_not_settled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_start"}
running tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count
passed tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011741, "status": "passed", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_cancel_a_pending_task
passed tests.test_tasks.TasksTest.test_cancel_a_pending_task (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015236, "status": "passed", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_start"}
running tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts
passed tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts (0.146s)
FORGEL_TEST_EVENT {"duration": 0.146425, "status": "passed", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_create_list_and_update
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_create_list_and_update (0.017s)
running tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task
FORGEL_TEST_EVENT {"duration": 0.016935, "status": "passed", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task (0.015s)
running tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task
FORGEL_TEST_EVENT {"duration": 0.015331, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017467, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_start"}
running tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name
passed tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name (0.016s)
running tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued
FORGEL_TEST_EVENT {"duration": 0.015884, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025342, "status": "passed", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_start"}
running tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff
passed tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016067, "status": "passed", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance
passed tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023042, "status": "passed", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016963, "status": "passed", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015487, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_start"}
running tests.test_tasks.TasksTest.test_project_state_tracks_tasks
passed tests.test_tasks.TasksTest.test_project_state_tracks_tasks (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018831, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description
passed tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014447, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content
passed tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013749, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_requirement_or_specification_content", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013675, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference
passed tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference (0.013s)
running tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches
FORGEL_TEST_EVENT {"duration": 0.013216, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches (0.067s)
running tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time
FORGEL_TEST_EVENT {"duration": 0.06651, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_reports_ambiguous_content_matches", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013552, "status": "passed", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_start"}
running tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped
passed tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped (0.022s)
running tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause
FORGEL_TEST_EVENT {"duration": 0.021581, "status": "passed", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause (0.021s)
FORGEL_TEST_EVENT {"duration": 0.0214, "status": "passed", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance
passed tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011793, "status": "passed", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_start"}
running tests.test_tasks.TasksTest.test_tasks_run_in_creation_order
passed tests.test_tasks.TasksTest.test_tasks_run_in_creation_order (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015772, "status": "passed", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause (0.018s)
running tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed
FORGEL_TEST_EVENT {"duration": 0.017847, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed (0.015s)
running tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back
FORGEL_TEST_EVENT {"duration": 0.014595, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back (0.017s)
running tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable
FORGEL_TEST_EVENT {"duration": 0.01737, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018757, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_finish"}

----------------------------------------------------------------------
Ran 500 tests in 122.113s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 500, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
