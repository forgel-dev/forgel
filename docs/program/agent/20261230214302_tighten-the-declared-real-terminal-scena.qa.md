# Task QA: Tighten the declared real-terminal scenario to prove the client refuses a task-accept request itself

- Task: `20261230214302_tighten-the-declared-real-terminal-scena`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-31T10:08:42+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=task_accept python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [Users/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-0jky6sbh/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.2.0 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-0jky6sbh/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-0jky6sbh/client/bin/forgel-code, which reports forgel-code 0.17.0-alpha.1 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.17.0-alpha.1' and the engine running in this stack reports '0.25.0-alpha.3']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-ad8642d2", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-ad8642d2) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-ad8642d2", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-ad8642d2', expected 'terminal-e2e-ad8642d2']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [, 'text': 'Daemon is running (pid 96737, engine 0.25.0-alpha.3). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 96737, 'host': 'Mac-mini.local', 'version': '0.25.0-alpha.3', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 96737, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::task_accept ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::task_accept", "type": "test_start"}
PASS task_accept: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-0jky6sbh before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS task accept: the client refuses the accept command itself, ends with a failure status, names the commands it offers and reports no acceptance outcome [as shown: False; the terminal shows: argument command: invalid choice: 'accept' (choose from say, status, tasks, task, rework, resume, pause, plan, history, projects, session, use) {"command": null, "project": null, "ok": false, "error": "argument command: invalid choice: 'accept' (choose from say, status, tasks, task, rework, resume, pause, plan, history, projects, session, use)"} decision exit 2]
PASS task accept: the command-line refusal leaves the finished task unchanged and records no acceptance [recorded: False; the terminal shows: argument command: invalid choice: 'accept' (choose from say, status, tasks, task, rework, resume, pause, plan, history, projects, session, use) {"command": null, "project": null, "ok": false, "error": "argument command: invalid choice: 'accept' (choose from say, status, tasks, task, rework, resume, pause, plan, history, projects, session, use)"} decision exit 2]
PASS session: the installed client draws its prompt on the terminal [1000104_tern-task tern completed 4, last: 202601010101_sundial-decision the sundial decision · queued 3, next: 20260101000… ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: the accept command typed after a slash offers no suggestion entry [ 202601010101_sundial-decision the sundial decision · queued 3, next: 20260101000… no command begins with this text ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /accept │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: the prompt states that none of the commands it offers matches the typed text [ 202601010101_sundial-decision the sundial decision · queued 3, next: 20260101000… no command begins with this text ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /accept │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: the accept request typed after a slash offers no suggestion entry and the prompt states no offered command matches it [ the sundial decision · queued 3, next: 20260101000… no command begins with this text ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /accept 202601010101_sundial-decision │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: pressing Enter on the slash request sends nothing to the engine and leaves the typed text in the input window [ the sundial decision · queued 3, next: 20260101000… no command begins with this text ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /accept 202601010101_sundial-decision │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: after both attempts the finished task keeps its status, finish moment and history and holds no acceptance record [ the sundial decision · queued 3, next: 20260101000… no command begins with this text ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /accept 202601010101_sundial-decision │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: the engine's reported view of the task shows no acceptance action and no acceptance stage [tage': '', 'repo_id': 'main', 'plan_id': '', 'release_id': '', 'summary': '', 'requirements': ['The fixture states the sundial requirement.'], 'acceptance': ['The fixture states the sundial acceptance.'], 'constraints': [], 'spec': '', 'created_at': '2026-12-31T10:08:25+00:00'} and its task actions ['reject', 'retry', 'cancel', 'add', 'review'] to offer no acceptance action and no acceptance stage]
PASS task accept: sending the same finished task back for rework from the same prompt reaches the engine [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 4, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task accept: the task waits for implementation again with the stated reason readable as the reason for the return [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 4, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS task_accept: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS task_accept: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 96795, 'host': 'Mac-mini.local', 'version': '0.25.0-alpha.3', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 96795, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 96795, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS task_accept: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS task_accept: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :2145, :2146; still running: none]
SCENARIO run_client_terminal_e2e.py::task_accept ... passed in 15.335s
FORGEL_TEST_EVENT {"duration": 15.334876, "status": "passed", "test": "run_client_terminal_e2e.py::task_accept", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 1 of 1 scenario(s) and reported the finished outcome of 1; missing: none]
PASS state reset: the run stays within its duration budget and the reset between scenarios is not its dominant cost [the 1 scenario(s) ran in 15.3s of the 1800s budget and the state reset between them took 1.19s (limit 3.83s)]
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
PASS client terminal e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 1, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_client_terminal_decisions
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_carried_out_acceptance_is_never_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_carried_out_acceptance_is_never_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_carried_out_acceptance_is_never_a_refusal (0.000s)
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_client_refusal_carries_one_structured_failure
FORGEL_TEST_EVENT {"duration": 0.000223, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_carried_out_acceptance_is_never_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_client_refusal_carries_one_structured_failure", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000176, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_client_refusal_carries_one_structured_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_client_refusal_of_the_accept_command_is_not_carried_out", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_client_refusal_of_the_accept_command_is_not_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_command_choice_refusal_is_recognised", "type": "test_start"}
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_client_refusal_carries_one_structured_failure (0.000s)
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_client_refusal_of_the_accept_command_is_not_carried_out
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_client_refusal_of_the_accept_command_is_not_carried_out (0.000s)
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_command_choice_refusal_is_recognised
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_command_choice_refusal_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_naming_what_is_offered_is_recognised", "type": "test_start"}
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_command_choice_refusal_is_recognised (0.000s)
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_naming_what_is_offered_is_recognised
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_naming_what_is_offered_is_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_naming_what_is_offered_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_without_the_offered_commands_is_not_read_as_one", "type": "test_start"}
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_without_the_offered_commands_is_not_read_as_one
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_without_the_offered_commands_is_not_read_as_one (0.000s)
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_refusal_without_the_offered_commands_is_not_read_as_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_screen_without_an_exit_status_states_none", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.6e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_screen_without_an_exit_status_states_none", "type": "test_finish"}
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_screen_without_an_exit_status_states_none
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_screen_without_an_exit_status_states_none (0.000s)
running tests.test_client_terminal_decisions.ClientRefusalTest.test_a_successful_task_report_is_not_a_client_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_successful_task_report_is_not_a_client_refusal", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_a_successful_task_report_is_not_a_client_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_an_engine_refusal_of_the_accept_action_is_not_a_client_refusal", "type": "test_start"}
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_a_successful_task_report_is_not_a_client_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.ClientRefusalTest.test_an_engine_refusal_of_the_accept_action_is_not_a_client_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome", "type": "test_start"}
running tests.test_client_terminal_decisions.ClientRefusalTest.test_an_engine_refusal_of_the_accept_action_is_not_a_client_refusal
passed tests.test_client_terminal_decisions.ClientRefusalTest.test_an_engine_refusal_of_the_accept_action_is_not_a_client_refusal (0.000s)
running tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome
passed tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031232, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_an_engine_usage_error_is_never_a_reported_outcome", "type": "test_finish"}
running tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing (0.019s)
running tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads
FORGEL_TEST_EVENT {"duration": 0.018536, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_refuses_accepting_a_task_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads (0.022s)
running tests.test_client_terminal_decisions.DecisionContractTest.test_the_rework_from_the_same_prompt_returns_the_finished_task
FORGEL_TEST_EVENT {"duration": 0.021878, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_engine_reports_the_send_back_the_gate_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_rework_from_the_same_prompt_returns_the_finished_task", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionContractTest.test_the_rework_from_the_same_prompt_returns_the_finished_task (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012704, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionContractTest.test_the_rework_from_the_same_prompt_returns_the_finished_task", "type": "test_finish"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000105, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_failed_answer_is_never_a_reported_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_report_in_another_state_is_not_this_decision_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason", "type": "test_start"}
running tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionReportTest.test_a_wrapped_send_back_report_carries_the_stated_reason (0.000s)
running tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome
passed tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000168, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionReportTest.test_an_unknown_request_is_never_a_reported_outcome", "type": "test_finish"}
running tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action (0.006s)
running tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions
FORGEL_TEST_EVENT {"duration": 0.006197, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_engine_task_surface_offers_no_accept_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions", "type": "test_start"}
passed tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001923, "status": "passed", "test": "tests.test_client_terminal_decisions.DecisionScenarioTest.test_the_terminal_gate_names_both_decisions", "type": "test_finish"}
running tests.test_client_terminal_decisions.PromptRefusalTest.test_a_client_prompt_refusal_is_not_carried_out
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_client_prompt_refusal_is_not_carried_out", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_client_prompt_refusal_is_not_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_prompt_saying_no_offered_command_matches_is_recognised", "type": "test_start"}
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_a_client_prompt_refusal_is_not_carried_out (0.000s)
running tests.test_client_terminal_decisions.PromptRefusalTest.test_a_prompt_saying_no_offered_command_matches_is_recognised
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_a_prompt_saying_no_offered_command_matches_is_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000134, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_prompt_saying_no_offered_command_matches_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_suggestion_entry_for_accept_is_recognised", "type": "test_start"}
running tests.test_client_terminal_decisions.PromptRefusalTest.test_a_suggestion_entry_for_accept_is_recognised
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_a_suggestion_entry_for_accept_is_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000192, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_a_suggestion_entry_for_accept_is_recognised", "type": "test_finish"}
running tests.test_client_terminal_decisions.PromptRefusalTest.test_an_acceptance_outcome_at_the_prompt_is_carried_out
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_an_acceptance_outcome_at_the_prompt_is_carried_out", "type": "test_start"}
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_an_acceptance_outcome_at_the_prompt_is_carried_out (0.000s)
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_an_acceptance_outcome_at_the_prompt_is_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_an_engine_prompt_refusal_is_not_a_client_refusal", "type": "test_start"}
running tests.test_client_terminal_decisions.PromptRefusalTest.test_an_engine_prompt_refusal_is_not_a_client_refusal
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_an_engine_prompt_refusal_is_not_a_client_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_an_engine_prompt_refusal_is_not_a_client_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_an_ordinary_screen_states_no_command_matching", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_an_ordinary_screen_states_no_command_matching", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_no_offered_command_statement_is_not_a_suggestion_entry", "type": "test_start"}
running tests.test_client_terminal_decisions.PromptRefusalTest.test_an_ordinary_screen_states_no_command_matching
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_an_ordinary_screen_states_no_command_matching (0.000s)
running tests.test_client_terminal_decisions.PromptRefusalTest.test_no_offered_command_statement_is_not_a_suggestion_entry
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_no_offered_command_statement_is_not_a_suggestion_entry (0.000s)
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_no_offered_command_statement_is_not_a_suggestion_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_prompt_refusal_is_never_a_carried_acceptance_outcome", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.7e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_prompt_refusal_is_never_a_carried_acceptance_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_is_read_back_from_the_input_window", "type": "test_start"}
running tests.test_client_terminal_decisions.PromptRefusalTest.test_the_prompt_refusal_is_never_a_carried_acceptance_outcome
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_the_prompt_refusal_is_never_a_carried_acceptance_outcome (0.000s)
running tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_is_read_back_from_the_input_window
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_is_read_back_from_the_input_window (0.000s)
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_is_read_back_from_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_merely_staying_in_the_input_is_not_a_refusal", "type": "test_start"}
running tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_merely_staying_in_the_input_is_not_a_refusal
passed tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_merely_staying_in_the_input_is_not_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "tests.test_client_terminal_decisions.PromptRefusalTest.test_the_typed_text_merely_staying_in_the_input_is_not_a_refusal", "type": "test_finish"}

----------------------------------------------------------------------
Ran 30 tests in 0.096s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 30, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
