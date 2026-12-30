# Task QA: Remove the accept command from Forgel Code and keep rework

- Task: `20261230214302_remove-the-accept-command-from-forgel-co`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2026-12-30T23:14:21+00:00

## Checks

- environment e2e: fail (exit 1) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=task_accept,task_send_back python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [Users/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-l7lhtwh0/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.2.0 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-l7lhtwh0/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-l7lhtwh0/client/bin/forgel-code, which reports forgel-code 0.16.0 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.16.0' and the engine running in this stack reports '0.25.0-alpha.1']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-ca1c26b0", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-ca1c26b0) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-ca1c26b0", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-ca1c26b0', expected 'terminal-e2e-ca1c26b0']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [, 'text': 'Daemon is running (pid 66438, engine 0.25.0-alpha.1). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 66438, 'host': 'Mac-mini.local', 'version': '0.25.0-alpha.1', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 66438, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::task_accept ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::task_accept", "type": "test_start"}
PASS task_accept: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-l7lhtwh0 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS task accept: asking the client to accept a finished task is not carried out and no acceptance outcome appears on the terminal [ndial-decision'; the terminal shows: argument command: invalid choice: 'accept' (choose from say, status, tasks, task, rework, resume, pause, plan, history, projects, session, use) {"command": null, "project": null, "ok": false, "error": "argument command: invalid choice: 'accept' (choose from say, status, tasks, task, rework, resume, pause, plan, history, projects, session, use)"} decision exit 2]
PASS task accept: the finished task keeps its status, finish moment and history and no acceptance is recorded [{'status': 'pending', 'at': '2026-12-30T23:13:39+00:00'}, {'status': 'done', 'at': '2026-12-30T23:13:39+00:00'}] and its result {}, with no acceptance recorded; it shows the status 'done', the finish '2026-01-01T01:00:00+00:00', the history [{'status': 'pending', 'at': '2026-12-30T23:13:39+00:00'}, {'status': 'done', 'at': '2026-12-30T23:13:39+00:00'}], the result {} and acceptance recorded: False]
PASS task accept: the engine's reported view of the task shows no acceptance action and no acceptance stage [tage': '', 'repo_id': 'main', 'plan_id': '', 'release_id': '', 'summary': '', 'requirements': ['The fixture states the sundial requirement.'], 'acceptance': ['The fixture states the sundial acceptance.'], 'constraints': [], 'spec': '', 'created_at': '2026-12-30T23:13:39+00:00'} and its task actions ['reject', 'retry', 'cancel', 'add', 'review'] to offer no acceptance action and no acceptance stage]
FAIL task_accept: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: none; forbidden: none]
FAIL task_accept: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [first operation and exactly one local daemon afterwards, started by the client itself; before pids none, after pids none, started pids none, engine status {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}, lifecycle results none]
FAIL task_accept: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: False; daemon token present: False]
PASS task_accept: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :15272; still running: none]
SCENARIO run_client_terminal_e2e.py::task_accept ... failed in 4.306s
FORGEL_TEST_EVENT {"duration": 4.30554, "status": "failed", "test": "run_client_terminal_e2e.py::task_accept", "type": "test_finish"}
SCENARIO run_client_terminal_e2e.py::task_send_back ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::task_send_back", "type": "test_start"}
PASS task_send_back: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-l7lhtwh0 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS task send back: the client carries the owner's decision and its reason to the engine and reports the engine's outcome ["}, "task": {"id": "202601010102_harbor-decision", "title": "the harbor decision", "status": "pending", "stage": "", "repo_id": "main", "plan_id": "", "release_id": "", "summary": "", "requirements": ["The fixture states the harbor requirement."], "acceptance": ["The fixture states the harbor acceptance."], "constraints": [], "spec": "", "created_at": "2026-12-30T23:13:43+00:00"}}} decision exit 0]
PASS task send back: the task waits for implementation again and the stated reason is readable as the reason for the return [expected the task to wait for implementation with the stated reason readable afterwards; it shows the status 'pending', the finish '' and the recorded reason 'The greeting still answers with the plain hello.']
PASS task_send_back: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS task_send_back: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [, 'text': 'Daemon is running (pid 66608, engine 0.25.0-alpha.1). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 66608, 'host': 'Mac-mini.local', 'version': '0.25.0-alpha.1', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 66608, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS task_send_back: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS task_send_back: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :15273; still running: none]
SCENARIO run_client_terminal_e2e.py::task_send_back ... passed in 5.314s
FORGEL_TEST_EVENT {"duration": 5.313975, "status": "passed", "test": "run_client_terminal_e2e.py::task_send_back", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 2 of 2 scenario(s) and reported the finished outcome of 2; missing: none]
PASS state reset: the run stays within its duration budget and the reset between scenarios is not its dominant cost [the 2 scenario(s) ran in 9.6s of the 1800s budget and the state reset between them took 2.08s (limit 2.40s)]
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
FAIL client terminal e2e is red: task_accept: the client used the engine executable only for the local daemon's life cycle and the engine's own version report, task_accept: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario, task_accept: the same-machine client reached the daemon with nothing configured for access
FORGEL_TEST_EVENT {"failed": 1, "passed": 1, "skipped": 0, "status": "failed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_cli tests.test_stub_contract tests.test_slash
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_cli.AcceptRefusalTest.test_accept_is_refused_and_reaches_no_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.AcceptRefusalTest.test_accept_is_refused_and_reaches_no_engine", "type": "test_start"}
passed tests.test_cli.AcceptRefusalTest.test_accept_is_refused_and_reaches_no_engine (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053573, "status": "passed", "test": "tests.test_cli.AcceptRefusalTest.test_accept_is_refused_and_reaches_no_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.AcceptRefusalTest.test_accept_with_json_emits_one_structured_failure", "type": "test_start"}
running tests.test_cli.AcceptRefusalTest.test_accept_with_json_emits_one_structured_failure
passed tests.test_cli.AcceptRefusalTest.test_accept_with_json_emits_one_structured_failure (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052883, "status": "passed", "test": "tests.test_cli.AcceptRefusalTest.test_accept_with_json_emits_one_structured_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.AcceptRefusalTest.test_the_refusal_is_the_same_for_a_remote_engine", "type": "test_start"}
running tests.test_cli.AcceptRefusalTest.test_the_refusal_is_the_same_for_a_remote_engine
passed tests.test_cli.AcceptRefusalTest.test_the_refusal_is_the_same_for_a_remote_engine (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054007, "status": "passed", "test": "tests.test_cli.AcceptRefusalTest.test_the_refusal_is_the_same_for_a_remote_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object", "type": "test_start"}
running tests.test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object
passed tests.test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053025, "status": "passed", "test": "tests.test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object", "type": "test_finish"}
running tests.test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field", "type": "test_start"}
passed tests.test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field (0.053s)
FORGEL_TEST_EVENT {"duration": 0.0526, "status": "passed", "test": "tests.test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout", "type": "test_start"}
running tests.test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout
passed tests.test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout (0.052s)
FORGEL_TEST_EVENT {"duration": 0.05196, "status": "passed", "test": "tests.test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout", "type": "test_finish"}
running tests.test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field", "type": "test_start"}
passed tests.test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052653, "status": "passed", "test": "tests.test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CliSmokeTests.test_command_help_exits_zero", "type": "test_start"}
running tests.test_cli.CliSmokeTests.test_command_help_exits_zero
passed tests.test_cli.CliSmokeTests.test_command_help_exits_zero (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004473, "status": "passed", "test": "tests.test_cli.CliSmokeTests.test_command_help_exits_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes", "type": "test_start"}
running tests.test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes
passed tests.test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes (0.245s)
FORGEL_TEST_EVENT {"duration": 0.245481, "status": "passed", "test": "tests.test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_start"}
running tests.test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands
passed tests.test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands (0.004s)
running tests.test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version
FORGEL_TEST_EVENT {"duration": 0.004378, "status": "passed", "test": "tests.test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8e-05, "status": "passed", "test": "tests.test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_engine_is_always_called_with_json_flag", "type": "test_start"}
passed tests.test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version (0.000s)
running tests.test_cli.CommandTest.test_engine_is_always_called_with_json_flag
passed tests.test_cli.CommandTest.test_engine_is_always_called_with_json_flag (1.190s)
FORGEL_TEST_EVENT {"duration": 1.189598, "status": "passed", "test": "tests.test_cli.CommandTest.test_engine_is_always_called_with_json_flag", "type": "test_finish"}
running tests.test_cli.CommandTest.test_engine_option_is_parsed_not_scanned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_engine_option_is_parsed_not_scanned", "type": "test_start"}
passed tests.test_cli.CommandTest.test_engine_option_is_parsed_not_scanned (0.467s)
FORGEL_TEST_EVENT {"duration": 0.466529, "status": "passed", "test": "tests.test_cli.CommandTest.test_engine_option_is_parsed_not_scanned", "type": "test_finish"}
running tests.test_cli.CommandTest.test_json_flag_before_the_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_json_flag_before_the_command", "type": "test_start"}
passed tests.test_cli.CommandTest.test_json_flag_before_the_command (0.408s)
FORGEL_TEST_EVENT {"duration": 0.40845, "status": "passed", "test": "tests.test_cli.CommandTest.test_json_flag_before_the_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_json_output_with_flag", "type": "test_start"}
running tests.test_cli.CommandTest.test_json_output_with_flag
passed tests.test_cli.CommandTest.test_json_output_with_flag (1.287s)
FORGEL_TEST_EVENT {"duration": 1.286983, "status": "passed", "test": "tests.test_cli.CommandTest.test_json_output_with_flag", "type": "test_finish"}
running tests.test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json", "type": "test_start"}
passed tests.test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json (0.389s)
FORGEL_TEST_EVENT {"duration": 0.389121, "status": "passed", "test": "tests.test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json", "type": "test_finish"}
running tests.test_cli.CommandTest.test_text_output_without_flag
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_text_output_without_flag", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 1.35277, "status": "passed", "test": "tests.test_cli.CommandTest.test_text_output_without_flag", "type": "test_finish"}
passed tests.test_cli.CommandTest.test_text_output_without_flag (1.353s)
running tests.test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin", "type": "test_start"}
passed tests.test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin (0.392s)
FORGEL_TEST_EVENT {"duration": 0.3917, "status": "passed", "test": "tests.test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale", "type": "test_start"}
running tests.test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale
passed tests.test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale (0.511s)
FORGEL_TEST_EVENT {"duration": 0.510527, "status": "passed", "test": "tests.test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale", "type": "test_finish"}
running tests.test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero", "type": "test_start"}
passed tests.test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero (0.396s)
FORGEL_TEST_EVENT {"duration": 0.395718, "status": "passed", "test": "tests.test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero", "type": "test_finish"}
running tests.test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object", "type": "test_start"}
passed tests.test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object (0.428s)
FORGEL_TEST_EVENT {"duration": 0.428426, "status": "passed", "test": "tests.test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object", "type": "test_finish"}
running tests.test_cli.FailureTest.test_missing_engine_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.FailureTest.test_missing_engine_is_reported", "type": "test_start"}
passed tests.test_cli.FailureTest.test_missing_engine_is_reported (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053647, "status": "passed", "test": "tests.test_cli.FailureTest.test_missing_engine_is_reported", "type": "test_finish"}
running tests.test_cli.HelpTest.test_global_options_are_declared_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.HelpTest.test_global_options_are_declared_once", "type": "test_start"}
passed tests.test_cli.HelpTest.test_global_options_are_declared_once (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000414, "status": "passed", "test": "tests.test_cli.HelpTest.test_global_options_are_declared_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else", "type": "test_start"}
running tests.test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else
passed tests.test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004522, "status": "passed", "test": "tests.test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set", "type": "test_finish"}
running tests.test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set
passed tests.test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set (0.000s)
running tests.test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer", "type": "test_start"}
passed tests.test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer (0.387s)
FORGEL_TEST_EVENT {"duration": 0.386807, "status": "passed", "test": "tests.test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer", "type": "test_finish"}
running tests.test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt", "type": "test_start"}
passed tests.test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt (0.391s)
FORGEL_TEST_EVENT {"duration": 0.391317, "status": "passed", "test": "tests.test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command (0.387s)
FORGEL_TEST_EVENT {"duration": 0.387256, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language", "type": "test_start"}
running tests.test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language
passed tests.test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language (0.388s)
FORGEL_TEST_EVENT {"duration": 0.388467, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object", "type": "test_start"}
running tests.test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object
passed tests.test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object (0.429s)
FORGEL_TEST_EVENT {"duration": 0.42888, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged (0.396s)
FORGEL_TEST_EVENT {"duration": 0.395928, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command", "type": "test_start"}
running tests.test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command
passed tests.test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command (0.394s)
FORGEL_TEST_EVENT {"duration": 0.394453, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers", "type": "test_start"}
running tests.test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers
passed tests.test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052169, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers", "type": "test_finish"}
running tests.test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib", "type": "test_start"}
passed tests.test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib (0.255s)
running tests.test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package
FORGEL_TEST_EVENT {"duration": 0.254709, "status": "passed", "test": "tests.test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.003825, "status": "passed", "test": "tests.test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone", "type": "test_start"}
passed tests.test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package (0.004s)
running tests.test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone
passed tests.test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone (0.392s)
FORGEL_TEST_EVENT {"duration": 0.3915, "status": "passed", "test": "tests.test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone", "type": "test_finish"}
running tests.test_cli.PlanShapeTest.test_free_text_is_the_goal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.PlanShapeTest.test_free_text_is_the_goal", "type": "test_start"}
passed tests.test_cli.PlanShapeTest.test_free_text_is_the_goal (0.388s)
FORGEL_TEST_EVENT {"duration": 0.387539, "status": "passed", "test": "tests.test_cli.PlanShapeTest.test_free_text_is_the_goal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.PlanShapeTest.test_milestone_is_an_explicit_option", "type": "test_start"}
running tests.test_cli.PlanShapeTest.test_milestone_is_an_explicit_option
passed tests.test_cli.PlanShapeTest.test_milestone_is_an_explicit_option (0.395s)
FORGEL_TEST_EVENT {"duration": 0.394846, "status": "passed", "test": "tests.test_cli.PlanShapeTest.test_milestone_is_an_explicit_option", "type": "test_finish"}
running tests.test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project", "type": "test_start"}
passed tests.test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project (0.651s)
FORGEL_TEST_EVENT {"duration": 0.650786, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project", "type": "test_finish"}
running tests.test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed", "type": "test_start"}
passed tests.test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed (0.525s)
FORGEL_TEST_EVENT {"duration": 0.524785, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed", "type": "test_finish"}
running tests.test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command", "type": "test_start"}
passed tests.test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command (1.012s)
FORGEL_TEST_EVENT {"duration": 1.012015, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command", "type": "test_finish"}
running tests.test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project", "type": "test_start"}
passed tests.test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052415, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed", "type": "test_start"}
running tests.test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed
passed tests.test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed (1.211s)
FORGEL_TEST_EVENT {"duration": 1.210828, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed", "type": "test_finish"}
running tests.test_cli.ReworkTest.test_rejected_use_does_not_change_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ReworkTest.test_rejected_use_does_not_change_the_session", "type": "test_start"}
passed tests.test_cli.ReworkTest.test_rejected_use_does_not_change_the_session (0.393s)
FORGEL_TEST_EVENT {"duration": 0.392621, "status": "passed", "test": "tests.test_cli.ReworkTest.test_rejected_use_does_not_change_the_session", "type": "test_finish"}
running tests.test_cli.ReworkTest.test_rework_reaches_the_engine_and_carries_remarks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ReworkTest.test_rework_reaches_the_engine_and_carries_remarks", "type": "test_start"}
passed tests.test_cli.ReworkTest.test_rework_reaches_the_engine_and_carries_remarks (0.393s)
FORGEL_TEST_EVENT {"duration": 0.392638, "status": "passed", "test": "tests.test_cli.ReworkTest.test_rework_reaches_the_engine_and_carries_remarks", "type": "test_finish"}
running tests.test_cli.ReworkTest.test_rework_reports_the_engine_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ReworkTest.test_rework_reports_the_engine_error", "type": "test_start"}
passed tests.test_cli.ReworkTest.test_rework_reports_the_engine_error (0.391s)
FORGEL_TEST_EVENT {"duration": 0.390862, "status": "passed", "test": "tests.test_cli.ReworkTest.test_rework_reports_the_engine_error", "type": "test_finish"}
running tests.test_cli.ReworkTest.test_rework_requires_remarks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ReworkTest.test_rework_requires_remarks", "type": "test_start"}
passed tests.test_cli.ReworkTest.test_rework_requires_remarks (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053654, "status": "passed", "test": "tests.test_cli.ReworkTest.test_rework_requires_remarks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ReworkTest.test_selected_project_is_passed_to_the_engine", "type": "test_start"}
running tests.test_cli.ReworkTest.test_selected_project_is_passed_to_the_engine
passed tests.test_cli.ReworkTest.test_selected_project_is_passed_to_the_engine (0.456s)
FORGEL_TEST_EVENT {"duration": 0.455557, "status": "passed", "test": "tests.test_cli.ReworkTest.test_selected_project_is_passed_to_the_engine", "type": "test_finish"}
running tests.test_cli.SessionTest.test_default_project_is_not_selected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.SessionTest.test_default_project_is_not_selected", "type": "test_start"}
passed tests.test_cli.SessionTest.test_default_project_is_not_selected (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054797, "status": "passed", "test": "tests.test_cli.SessionTest.test_default_project_is_not_selected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.SessionTest.test_projects_command_goes_to_the_engine", "type": "test_start"}
running tests.test_cli.SessionTest.test_projects_command_goes_to_the_engine
passed tests.test_cli.SessionTest.test_projects_command_goes_to_the_engine (0.383s)
FORGEL_TEST_EVENT {"duration": 0.383123, "status": "passed", "test": "tests.test_cli.SessionTest.test_projects_command_goes_to_the_engine", "type": "test_finish"}
running tests.test_cli.SessionTest.test_use_persists_the_active_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.SessionTest.test_use_persists_the_active_project", "type": "test_start"}
passed tests.test_cli.SessionTest.test_use_persists_the_active_project (0.395s)
FORGEL_TEST_EVENT {"duration": 0.394981, "status": "passed", "test": "tests.test_cli.SessionTest.test_use_persists_the_active_project", "type": "test_finish"}
running tests.test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_start"}
passed tests.test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure (0.387s)
FORGEL_TEST_EVENT {"duration": 0.38678, "status": "passed", "test": "tests.test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_finish"}
running tests.test_cli.StructuredErrorTest.test_string_error_is_carried_through
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StructuredErrorTest.test_string_error_is_carried_through", "type": "test_start"}
passed tests.test_cli.StructuredErrorTest.test_string_error_is_carried_through (0.389s)
FORGEL_TEST_EVENT {"duration": 0.389025, "status": "passed", "test": "tests.test_cli.StructuredErrorTest.test_string_error_is_carried_through", "type": "test_finish"}
running tests.test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object", "type": "test_start"}
passed tests.test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object (0.395s)
FORGEL_TEST_EVENT {"duration": 0.395317, "status": "passed", "test": "tests.test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object", "type": "test_finish"}
running tests.test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes", "type": "test_start"}
passed tests.test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes (0.411s)
FORGEL_TEST_EVENT {"duration": 0.411029, "status": "passed", "test": "tests.test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes", "type": "test_finish"}
running tests.test_cli.StubContractTest.test_stub_rejects_a_missing_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StubContractTest.test_stub_rejects_a_missing_action", "type": "test_start"}
passed tests.test_cli.StubContractTest.test_stub_rejects_a_missing_action (0.407s)
FORGEL_TEST_EVENT {"duration": 0.406765, "status": "passed", "test": "tests.test_cli.StubContractTest.test_stub_rejects_a_missing_action", "type": "test_finish"}
running tests.test_cli.StubContractTest.test_stub_rejects_an_unknown_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StubContractTest.test_stub_rejects_an_unknown_action", "type": "test_start"}
passed tests.test_cli.StubContractTest.test_stub_rejects_an_unknown_action (0.357s)
FORGEL_TEST_EVENT {"duration": 0.356915, "status": "passed", "test": "tests.test_cli.StubContractTest.test_stub_rejects_an_unknown_action", "type": "test_finish"}
running tests.test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send", "type": "test_start"}
passed tests.test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send (0.408s)
FORGEL_TEST_EVENT {"duration": 0.407659, "status": "passed", "test": "tests.test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send", "type": "test_finish"}
running tests.test_cli.TaskLookupTest.test_ambiguous_task_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_ambiguous_task_is_an_error", "type": "test_start"}
passed tests.test_cli.TaskLookupTest.test_ambiguous_task_is_an_error (0.625s)
FORGEL_TEST_EVENT {"duration": 0.625077, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_ambiguous_task_is_an_error", "type": "test_finish"}
running tests.test_cli.TaskLookupTest.test_only_top_level_entries_are_matched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_only_top_level_entries_are_matched", "type": "test_start"}
passed tests.test_cli.TaskLookupTest.test_only_top_level_entries_are_matched (0.394s)
FORGEL_TEST_EVENT {"duration": 0.394465, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_only_top_level_entries_are_matched", "type": "test_finish"}
running tests.test_cli.TaskLookupTest.test_task_id_field_is_understood
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_task_id_field_is_understood", "type": "test_start"}
passed tests.test_cli.TaskLookupTest.test_task_id_field_is_understood (0.394s)
FORGEL_TEST_EVENT {"duration": 0.393892, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_task_id_field_is_understood", "type": "test_finish"}
running tests.test_cli.TaskLookupTest.test_task_shows_only_the_requested_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_task_shows_only_the_requested_task", "type": "test_start"}
passed tests.test_cli.TaskLookupTest.test_task_shows_only_the_requested_task (0.454s)
FORGEL_TEST_EVENT {"duration": 0.453803, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_task_shows_only_the_requested_task", "type": "test_finish"}
running tests.test_cli.TaskLookupTest.test_unknown_task_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_unknown_task_is_reported", "type": "test_start"}
passed tests.test_cli.TaskLookupTest.test_unknown_task_is_reported (0.465s)
FORGEL_TEST_EVENT {"duration": 0.464882, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_unknown_task_is_reported", "type": "test_finish"}
running tests.test_stub_contract.StubContractTest.test_an_installation_command_reaches_the_engine_without_a_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_stub_contract.StubContractTest.test_an_installation_command_reaches_the_engine_without_a_project", "type": "test_start"}
passed tests.test_stub_contract.StubContractTest.test_an_installation_command_reaches_the_engine_without_a_project (1.140s)
FORGEL_TEST_EVENT {"duration": 1.14042, "status": "passed", "test": "tests.test_stub_contract.StubContractTest.test_an_installation_command_reaches_the_engine_without_a_project", "type": "test_finish"}
running tests.test_stub_contract.StubContractTest.test_no_default_project_key_is_sent_without_use
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_stub_contract.StubContractTest.test_no_default_project_key_is_sent_without_use", "type": "test_start"}
passed tests.test_stub_contract.StubContractTest.test_no_default_project_key_is_sent_without_use (2.564s)
FORGEL_TEST_EVENT {"duration": 2.563946, "status": "passed", "test": "tests.test_stub_contract.StubContractTest.test_no_default_project_key_is_sent_without_use", "type": "test_finish"}
running tests.test_stub_contract.StubContractTest.test_ok_false_with_exit_zero_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_stub_contract.StubContractTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_start"}
passed tests.test_stub_contract.StubContractTest.test_ok_false_with_exit_zero_is_a_failure (0.512s)
FORGEL_TEST_EVENT {"duration": 0.512015, "status": "passed", "test": "tests.test_stub_contract.StubContractTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_finish"}
running tests.test_stub_contract.StubContractTest.test_the_selected_key_reaches_every_scoped_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_stub_contract.StubContractTest.test_the_selected_key_reaches_every_scoped_command", "type": "test_start"}
passed tests.test_stub_contract.StubContractTest.test_the_selected_key_reaches_every_scoped_command (1.735s)
FORGEL_TEST_EVENT {"duration": 1.735031, "status": "passed", "test": "tests.test_stub_contract.StubContractTest.test_the_selected_key_reaches_every_scoped_command", "type": "test_finish"}
running tests.test_stub_contract.StubContractTest.test_the_stand_in_refuses_a_project_key_a_command_does_not_declare
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_stub_contract.StubContractTest.test_the_stand_in_refuses_a_project_key_a_command_does_not_declare", "type": "test_start"}
passed tests.test_stub_contract.StubContractTest.test_the_stand_in_refuses_a_project_key_a_command_does_not_declare (0.055s)
running tests.test_stub_contract.StubContractTest.test_the_version_report_is_the_recorded_permitted_form
FORGEL_TEST_EVENT {"duration": 0.054653, "status": "passed", "test": "tests.test_stub_contract.StubContractTest.test_the_stand_in_refuses_a_project_key_a_command_does_not_declare", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_stub_contract.StubContractTest.test_the_version_report_is_the_recorded_permitted_form", "type": "test_start"}
passed tests.test_stub_contract.StubContractTest.test_the_version_report_is_the_recorded_permitted_form (0.356s)
FORGEL_TEST_EVENT {"duration": 0.355719, "status": "passed", "test": "tests.test_stub_contract.StubContractTest.test_the_version_report_is_the_recorded_permitted_form", "type": "test_finish"}
running tests.test_stub_contract.StubContractTest.test_unsupported_command_is_a_structured_signal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_stub_contract.StubContractTest.test_unsupported_command_is_a_structured_signal", "type": "test_start"}
passed tests.test_stub_contract.StubContractTest.test_unsupported_command_is_a_structured_signal (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053453, "status": "passed", "test": "tests.test_stub_contract.StubContractTest.test_unsupported_command_is_a_structured_signal", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052003, "status": "passed", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_start"}
running tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree
passed tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree (0.096s)
FORGEL_TEST_EVENT {"duration": 0.09646, "status": "passed", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_start"}
running tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing
passed tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052915, "status": "passed", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_start"}
running tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine
passed tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063785, "status": "passed", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command (0.218s)
FORGEL_TEST_EVENT {"duration": 0.218015, "status": "passed", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing", "type": "test_start"}
running tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing
passed tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing (0.052s)
running tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window
FORGEL_TEST_EVENT {"duration": 0.052314, "status": "passed", "test": "tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064523, "status": "passed", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_finish"}
running tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_start"}
passed tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000112, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again
passed tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again (0.000s)
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why
passed tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why (0.000s)
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked
passed tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language
FORGEL_TEST_EVENT {"duration": 8.9e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_start"}
passed tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language (0.000s)
running tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may
passed tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000106, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_start"}
running tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else
passed tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053423, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_start"}
running tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open
passed tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052003, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_start"}
running tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last
passed tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052411, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_finish"}
running tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again (0.000s)
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name
passed tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name (0.000s)
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing
passed tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing (0.000s)
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_finish"}
running tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries
passed tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards
passed tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000117, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000135, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered
passed tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered
passed tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000153, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_finish"}
running tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry
passed tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical
passed tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart
passed tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart (0.000s)
running tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_start"}
passed tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053707, "status": "passed", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_start"}
running tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads
passed tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052513, "status": "passed", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_start"}
running tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind
passed tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052693, "status": "passed", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing
passed tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069516, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text
passed tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text (0.089s)
running tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message
FORGEL_TEST_EVENT {"duration": 0.089109, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052012, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message (0.052s)
FORGEL_TEST_EVENT {"duration": 0.05192, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_finish"}

----------------------------------------------------------------------
Ran 103 tests in 30.425s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 103, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
