# Task QA: Send the engine's model request to the configured address and explain a broken key/endpoint pair in the real client session

- Task: `20270101180641_send-the-engine-s-model-request-to-the-c`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2027-01-02T01:02:15+00:00

## Checks

- environment e2e: fail (exit 1) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=broken_key_endpoint,configuration_lifecycle python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [ts/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-aa7ggoul/forgel-client-terminal-6dptexm8/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.3.0a1 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-aa7ggoul/forgel-client-terminal-6dptexm8/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-aa7ggoul/forgel-client-terminal-6dptexm8/client/bin/forgel-code, which reports forgel-code 0.18.0-alpha.6 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.18.0-alpha.6' and the engine running in this stack reports '0.27.0-alpha.10']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-755db6ec", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-755db6ec) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-755db6ec", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-755db6ec', expected 'terminal-e2e-755db6ec']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation ['text': 'Daemon is running (pid 76559, engine 0.27.0-alpha.10). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 76559, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.10', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 76559, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::broken_key_endpoint ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::broken_key_endpoint", "type": "test_start"}
PASS broken_key_endpoint: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-aa7ggoul/forgel-client-terminal-6dptexm8 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS broken key/endpoint: the scenario's engine runs the provider path with no pause holding model work, independent of the surrounding run and the calendar [expected the scenario's engine environment to pin the provider path and the always policy, and the project to store the always policy; engine mode is 'auto' from 'environment', engine policy is 'always' from 'environment' and project policy is 'always' from 'stored']
PASS broken key/endpoint: the client configures the model key and a model service address that really answers and refuses the credential [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS broken key/endpoint: the owner sees a clear explanation that the key and address pair does not work and that one of the two is specified incorrectly, naming the pair and the address, and no generic, deferred, queued or substitute answer appears in its place [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS broken key/endpoint: the configured address really received the engine's model request [expected the engine to send its real model request to http://127.0.0.1:55312/v1; 4 request(s) arrived with methods POST, POST, POST, POST and paths /v1/chat/completions, /v1/chat/completions, /v1/chat/completions, /v1/chat/completions]
PASS broken key/endpoint: the request carried the configured key [expected every request that reached http://127.0.0.1:55312/v1 to present the configured credential; 4 request(s) arrived and 4 presented the configured credential]
PASS broken key/endpoint: the address answered with the credential refusal and the refusal reached the engine [expected every request to http://127.0.0.1:55312/v1 to be answered with HTTP 401 and the engine's explanation to carry the refusal; 4 request(s) arrived and every one was answered with 401: True; the refusal with its status appears in the explanation: True]
PASS broken key/endpoint: no answer supplied by another part of the run stood in for the configured address's answer [expected the configured address to be the only source of the answer; the file bridge carried the message: False; its requests went from 0 to 0 and its prompts from 0 to 0]
PASS broken key/endpoint: after the explanation the client has not crashed and the session answers a following action normally [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS broken key/endpoint: the configured key appears on no terminal screen, in no answer, in no stored conversation transcript and in no input history [expected the configured secret to appear nowhere in the session's observations; the terminal screens observed: 23; the model prompts: 0; the client home files: 1; the project files: 89; the recorded observations: 8; the address's recorded requests hold the secret: False]
PASS broken_key_endpoint: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS broken_key_endpoint: the client reached the scenario's own running daemon with no local daemon left behind [tus {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}, lifecycle results ({'pid': 76601, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 76601, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS broken_key_endpoint: the client reached the scenario's daemon with nothing configured for access [expected no address or token supplied by the run; configured access variables: none]
PASS broken_key_endpoint: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :16716; still running: none]
FORGEL_TEST_EVENT {"duration": 26.646164, "status": "passed", "test": "run_client_terminal_e2e.py::broken_key_endpoint", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::configuration_lifecycle", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::broken_key_endpoint ... passed in 26.646s
SCENARIO run_client_terminal_e2e.py::configuration_lifecycle ... started
PASS configuration_lifecycle: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-aa7ggoul/forgel-client-terminal-6dptexm8 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS configuration lifecycle: the fresh engine holds no model key and reports itself unconfigured [expected the fresh engine home to hold no model key and to report 'model.api_key' as missing; the report says configured=False, missing=model.api_key]
PASS configuration lifecycle: the unconfigured state names the missing model key and the actions to use [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
FAIL configuration lifecycle: the unconfigured state the client shows agrees with the engine's own configuration report [s.base_url, models.default; the state notice is 'the engine is not configured: missing or unusable: model.api_key, models.base_url, models.default. Set model.api_key, models.base_url, models.default with /config (for example /config set model.api_key); the model endpo int and model name have defaults or stored values, and every other setting is optional. Available commands: /config, /help, /exit.']
PASS configuration lifecycle: the help action lists the actions the session offers with what each does [state: the agent is working, the answer arrives as it is written | ── answer ────────────────────────────────────────────────── | commands: | /config [list | get <key> | set <key> <value> | unset <key>] — show or change the engine's runtime settings | /help — list the commands this session offers | /exit — end the session | /pause — pause the engine's work | /plan — ask the engine to plan the work]
PASS configuration lifecycle: an action listed by help is exercised successfully in the same session [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: free text on the unconfigured engine is explained as not sent to the model [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: after the explanation the client has not crashed and the session stays usable [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: a forwarded action is unavailable on the unconfigured engine and sends nothing to it [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: the session-ending action ends an unconfigured session [expected the /exit action to end a session on the unconfigured engine; the installed client ended its terminal: True]
PASS configuration lifecycle: entering the model key draws none of its characters on the terminal [ next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ hidden value> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: after the key is accepted the client reports the engine as configured and the engine's own state holds the stored key [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: once configured, an ordinary message reaches the model and its answer appears [ued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: the change is in the engine's own configuration state while the client holds no stored copy [expected the model key to live in the engine's own secret store with the stored source, the client home to hold no configuration copy and no secret; the engine source is 'stored', the secret store exists: True, the client configuration files are none, the client home holds the secret: False]
PASS configuration lifecycle: a value set from the client is stored in the engine and shown with the stored source [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: an outside value in force is shown as the effective value and its source [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: while the outside value is in force it keeps precedence over the stored value [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: once the outside value is no longer in force the stored value and its source show again [ued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: resetting a stored setting returns its effective value and source to the default [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: the reset changes the engine's own configuration state and no longer stores the old value [expected the engine's own state to no longer carry the previously stored value; it reports stored False, stored value None and effective value 5]
PASS configuration lifecycle: the secret appears on no terminal screen, in no answer, in no stored conversation transcript and in no input history [expected the secret to appear nowhere; the terminal screens observed: 33; the model prompts: 1; the client home files: 1; the project files: 89]
PASS configuration lifecycle: the session-ending action listed by help ends the session [expected /exit to end the session; the installed client ended its terminal: True]
PASS configuration_lifecycle: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; version --json; daemon --ensure --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS configuration_lifecycle: the client reached the scenario's own running daemon with no local daemon left behind [ycle results ({'pid': 77053, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 77053, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 77053, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 77390, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 77525, 'started': True, 'running': True, 'parsed': True, 'exit': 0})]
PASS configuration_lifecycle: the client reached the scenario's daemon with nothing configured for access [expected no address or token supplied by the run; configured access variables: none]
PASS configuration_lifecycle: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :16717, :16718; still running: none]
SCENARIO run_client_terminal_e2e.py::configuration_lifecycle ... failed in 47.573s
FORGEL_TEST_EVENT {"duration": 47.573414, "status": "failed", "test": "run_client_terminal_e2e.py::configuration_lifecycle", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 2 of 2 scenario(s) and reported the finished outcome of 2; missing: none]
INFO state reset: the 2 scenario(s) ran in 74.2s and the state reset between them took 2.13s (observation only)
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
FAIL client terminal e2e is red: configuration lifecycle: the unconfigured state the client shows agrees with the engine's own configuration report
FORGEL_TEST_EVENT {"failed": 1, "passed": 1, "skipped": 0, "status": "failed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_agent tests.test_client_terminal_configuration tests.test_key_endpoint_failure
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run (0.169s)
FORGEL_TEST_EVENT {"duration": 0.168508, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_bare_action_is_corrected_not_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled
passed tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037538, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_batch_of_actions_and_an_answer_is_handled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned
passed tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned (0.039s)
FORGEL_TEST_EVENT {"duration": 0.039379, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_control_action_is_parsed_and_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_key_endpoint_failure_is_explained_on_the_native_path", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_key_endpoint_failure_is_explained_on_the_native_path
passed tests.test_agent.AgentTest.test_a_key_endpoint_failure_is_explained_on_the_native_path (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030299, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_key_endpoint_failure_is_explained_on_the_native_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer
passed tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer (0.031s)
running tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan
FORGEL_TEST_EVENT {"duration": 0.030984, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_key_endpoint_failure_reaches_the_message_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan (0.038s)
FORGEL_TEST_EVENT {"duration": 0.038187, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_legacy_change_request_is_corrected_to_a_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context
passed tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048847, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_long_answer_keeps_the_previous_message_in_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer
passed tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer (0.035s)
running tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer
FORGEL_TEST_EVENT {"duration": 0.034897, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034108, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_object_is_retried_as_an_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it
passed tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037515, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_with_a_request_reference_continues_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_start"}
running tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded
passed tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded (6.060s)
running tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action
FORGEL_TEST_EVENT {"duration": 6.059711, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_plan_without_a_goal_is_never_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071228, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_becomes_a_plan_action", "type": "test_finish"}
running tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions (0.037s)
running tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact
FORGEL_TEST_EVENT {"duration": 0.036612, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_can_ask_one_batch_of_clarifying_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact (0.039s)
running tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open
FORGEL_TEST_EVENT {"duration": 0.038555, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_product_request_is_recorded_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open (0.010s)
running tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer
FORGEL_TEST_EVENT {"duration": 0.009649, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_request_older_than_the_newest_plan_is_not_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer (0.038s)
running tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work
FORGEL_TEST_EVENT {"duration": 0.037899, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_user_visible_report_keeps_its_producer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_start"}
passed tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work (0.039s)
running tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer
FORGEL_TEST_EVENT {"duration": 0.038604, "status": "passed", "test": "tests.test_agent.AgentTest.test_a_work_request_is_not_returned_without_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer (0.007s)
running tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository
FORGEL_TEST_EVENT {"duration": 0.006998, "status": "passed", "test": "tests.test_agent.AgentTest.test_action_without_a_reply_is_not_a_failed_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_start"}
passed tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository (0.047s)
running tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering
FORGEL_TEST_EVENT {"duration": 0.047043, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_cannot_read_outside_the_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_start"}
passed tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering (0.044s)
running tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued
FORGEL_TEST_EVENT {"duration": 0.043537, "status": "passed", "test": "tests.test_agent.AgentTest.test_agent_reads_repository_files_before_answering", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_start"}
passed tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued (0.009s)
running tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer
FORGEL_TEST_EVENT {"duration": 0.008556, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_open_request_is_listed_and_continued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_start"}
passed tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer (0.037s)
FORGEL_TEST_EVENT {"duration": 0.036729, "status": "passed", "test": "tests.test_agent.AgentTest.test_an_unknown_action_is_corrected_before_an_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_start"}
running tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt
passed tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt (0.035s)
FORGEL_TEST_EVENT {"duration": 0.035373, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_builds_a_project_scoped_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_start"}
running tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop
passed tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop (0.097s)
FORGEL_TEST_EVENT {"duration": 0.097017, "status": "passed", "test": "tests.test_agent.AgentTest.test_answer_retries_do_not_exhaust_the_research_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_start"}
running tests.test_agent.AgentTest.test_broken_json_is_not_dumped
passed tests.test_agent.AgentTest.test_broken_json_is_not_dumped (6.062s)
running tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects
FORGEL_TEST_EVENT {"duration": 6.06191, "status": "passed", "test": "tests.test_agent.AgentTest.test_broken_json_is_not_dumped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019405, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_and_history_do_not_cross_projects", "type": "test_finish"}
running tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030104, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_includes_project_and_repository_instructions", "type": "test_finish"}
running tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009812, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_names_a_stopped_release_and_its_blocker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_start"}
running tests.test_agent.AgentTest.test_context_reads_only_tracked_documents
passed tests.test_agent.AgentTest.test_context_reads_only_tracked_documents (0.116s)
FORGEL_TEST_EVENT {"duration": 0.116224, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_reads_only_tracked_documents", "type": "test_finish"}
running tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_start"}
passed tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010387, "status": "passed", "test": "tests.test_agent.AgentTest.test_context_uses_documents_not_internal_bookkeeping", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_start"}
running tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden
passed tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden (0.007s)
running tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback
FORGEL_TEST_EVENT {"duration": 0.0072, "status": "passed", "test": "tests.test_agent.AgentTest.test_example_env_templates_are_visible_but_real_env_files_hidden", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_start"}
passed tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback (0.010s)
running tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation
FORGEL_TEST_EVENT {"duration": 0.009726, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_never_returns_the_unformatted_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_start"}
passed tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation (0.012s)
running tests.test_agent.AgentTest.test_failure_is_explained_to_the_user
FORGEL_TEST_EVENT {"duration": 0.011576, "status": "passed", "test": "tests.test_agent.AgentTest.test_explain_uses_a_structured_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_start"}
passed tests.test_agent.AgentTest.test_failure_is_explained_to_the_user (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011567, "status": "passed", "test": "tests.test_agent.AgentTest.test_failure_is_explained_to_the_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_start"}
running tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped
passed tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped (6.059s)
running tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash
FORGEL_TEST_EVENT {"duration": 6.059252, "status": "passed", "test": "tests.test_agent.AgentTest.test_json_without_a_reply_is_not_dumped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_start"}
passed tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash (6.051s)
FORGEL_TEST_EVENT {"duration": 6.051372, "status": "passed", "test": "tests.test_agent.AgentTest.test_model_failure_is_reported_without_a_crash", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_start"}
running tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order
passed tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order (0.007s)
running tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out
FORGEL_TEST_EVENT {"duration": 0.00674, "status": "passed", "test": "tests.test_agent.AgentTest.test_multiple_actions_are_parsed_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_start"}
passed tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out (0.009s)
running tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback
FORGEL_TEST_EVENT {"duration": 0.008961, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_answers_who_carried_the_action_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_start"}
passed tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback (0.009s)
running tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump
FORGEL_TEST_EVENT {"duration": 0.008664, "status": "passed", "test": "tests.test_agent.AgentTest.test_narrate_never_returns_the_unformatted_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_start"}
passed tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump (6.030s)
FORGEL_TEST_EVENT {"duration": 6.029782, "status": "passed", "test": "tests.test_agent.AgentTest.test_narration_failure_returns_language_not_the_dump", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_start"}
running tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text
passed tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text (0.032s)
FORGEL_TEST_EVENT {"duration": 0.031876, "status": "passed", "test": "tests.test_agent.AgentTest.test_non_json_answer_falls_back_to_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_start"}
running tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary
passed tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058471, "status": "passed", "test": "tests.test_agent.AgentTest.test_older_turns_are_compacted_into_a_session_summary", "type": "test_finish"}
running tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_start"}
passed tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007638, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_accepts_the_stop_release_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_start"}
running tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json
passed tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json (0.007s)
running tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed
FORGEL_TEST_EVENT {"duration": 0.007384, "status": "passed", "test": "tests.test_agent.AgentTest.test_parse_answer_handles_fenced_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_start"}
passed tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed (0.024s)
running tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts
FORGEL_TEST_EVENT {"duration": 0.024334, "status": "passed", "test": "tests.test_agent.AgentTest.test_process_tool_results_are_not_replayed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_start"}
passed tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006176, "status": "passed", "test": "tests.test_agent.AgentTest.test_research_cannot_read_process_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_start"}
running tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns
passed tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns (0.096s)
running tests.test_agent.AgentTest.test_structured_reply_aliases_are_read
FORGEL_TEST_EVENT {"duration": 0.095723, "status": "passed", "test": "tests.test_agent.AgentTest.test_session_history_keeps_more_than_eight_turns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_start"}
passed tests.test_agent.AgentTest.test_structured_reply_aliases_are_read (0.006s)
running tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions
FORGEL_TEST_EVENT {"duration": 0.006356, "status": "passed", "test": "tests.test_agent.AgentTest.test_structured_reply_aliases_are_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_start"}
passed tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions (0.082s)
running tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake
FORGEL_TEST_EVENT {"duration": 0.082187, "status": "passed", "test": "tests.test_agent.AgentTest.test_switching_projects_keeps_separate_sessions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake (0.007s)
running tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository
FORGEL_TEST_EVENT {"duration": 0.006591, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_asks_the_owner_only_once_at_intake", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068078, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_can_inspect_another_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_start"}
running tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan
passed tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055113, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_does_not_choose_a_repository_for_a_plan", "type": "test_finish"}
running tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule (0.007s)
running tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions
FORGEL_TEST_EVENT {"duration": 0.007245, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_release_change_routing_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions (0.007s)
running tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup
FORGEL_TEST_EVENT {"duration": 0.006832, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_knows_the_running_work_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup (0.035s)
running tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase
FORGEL_TEST_EVENT {"duration": 0.035138, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_agent_retries_after_tool_call_markup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_start"}
passed tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase (0.009s)
running tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user
FORGEL_TEST_EVENT {"duration": 0.008573, "status": "passed", "test": "tests.test_agent.AgentTest.test_the_recorded_request_is_a_semantic_paraphrase", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_start"}
passed tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user (0.121s)
FORGEL_TEST_EVENT {"duration": 0.120756, "status": "passed", "test": "tests.test_agent.AgentTest.test_tool_call_markup_is_never_shown_to_the_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_start"}
running tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status
passed tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059644, "status": "passed", "test": "tests.test_agent.ControlRequestTest.test_a_control_request_is_not_fulfilled_by_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_a_generic_or_substitute_answer_is_refused", "type": "test_start"}
running tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_a_generic_or_substitute_answer_is_refused
passed tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_a_generic_or_substitute_answer_is_refused (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000255, "status": "passed", "test": "tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_a_generic_or_substitute_answer_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_an_explanation_missing_the_pair_or_address_is_refused", "type": "test_start"}
running tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_an_explanation_missing_the_pair_or_address_is_refused
passed tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_an_explanation_missing_the_pair_or_address_is_refused (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_an_explanation_missing_the_pair_or_address_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_the_clear_explanation_is_recognised", "type": "test_start"}
running tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_the_clear_explanation_is_recognised
passed tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_the_clear_explanation_is_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_the_clear_explanation_is_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_the_scenario_pins_the_provider_path_and_no_pause", "type": "test_start"}
running tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_the_scenario_pins_the_provider_path_and_no_pause
passed tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_the_scenario_pins_the_provider_path_and_no_pause (0.000s)
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.BrokenKeyEndpointReadingTest.test_the_scenario_pins_the_provider_path_and_no_pause", "type": "test_finish"}
running tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000164, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationCommandOutcomeTest.test_a_success_needs_the_command_result_and_its_outcome", "type": "test_finish"}
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003734, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_both_scenarios_are_declared_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order", "type": "test_start"}
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order (0.000s)
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_each_scenario_is_selected_on_its_own_and_in_another_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenarios_manage_their_daemon_lifecycle", "type": "test_start"}
running tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenarios_manage_their_daemon_lifecycle
passed tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenarios_manage_their_daemon_lifecycle (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationScenarioDeclarationTest.test_the_configuration_scenarios_manage_their_daemon_lifecycle", "type": "test_finish"}
running tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate", "type": "test_start"}
passed tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001106, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_both_surfaces_are_declared_scenarios_of_the_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order", "type": "test_start"}
running tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order
passed tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00017, "status": "passed", "test": "tests.test_client_terminal_configuration.ConfigurationSurfacesScenarioTest.test_each_surface_is_selected_by_name_alone_and_in_another_order", "type": "test_finish"}
running tests.test_client_terminal_configuration.HelpListingTest.test_an_action_without_a_description_is_read_as_undescribed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.HelpListingTest.test_an_action_without_a_description_is_read_as_undescribed", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "tests.test_client_terminal_configuration.HelpListingTest.test_an_action_without_a_description_is_read_as_undescribed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.HelpListingTest.test_every_offered_action_is_read_with_its_description", "type": "test_start"}
passed tests.test_client_terminal_configuration.HelpListingTest.test_an_action_without_a_description_is_read_as_undescribed (0.000s)
running tests.test_client_terminal_configuration.HelpListingTest.test_every_offered_action_is_read_with_its_description
passed tests.test_client_terminal_configuration.HelpListingTest.test_every_offered_action_is_read_with_its_description (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000241, "status": "passed", "test": "tests.test_client_terminal_configuration.HelpListingTest.test_every_offered_action_is_read_with_its_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.HelpListingTest.test_the_wrapped_session_ending_row_keeps_its_description", "type": "test_start"}
running tests.test_client_terminal_configuration.HelpListingTest.test_the_wrapped_session_ending_row_keeps_its_description
passed tests.test_client_terminal_configuration.HelpListingTest.test_the_wrapped_session_ending_row_keeps_its_description (0.000s)
FORGEL_TEST_EVENT {"duration": 6.2e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.HelpListingTest.test_the_wrapped_session_ending_row_keeps_its_description", "type": "test_finish"}
running tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts", "type": "test_start"}
passed tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000639, "status": "passed", "test": "tests.test_client_terminal_configuration.OfferedValueTest.test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source", "type": "test_start"}
running tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only
passed tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_is_read_for_its_own_key_only (0.000s)
running tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source
passed tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source (0.000s)
running tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_a_panel_row_reads_its_key_its_value_and_its_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list", "type": "test_start"}
passed tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list (0.000s)
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_answer_rows_are_read_below_the_list", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by", "type": "test_start"}
running tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by
passed tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by (0.000s)
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_group_is_the_heading_the_engine_groups_by", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group", "type": "test_start"}
running tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group
passed tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group (0.000s)
FORGEL_TEST_EVENT {"duration": 6.7e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.PanelReadingTest.test_the_panel_is_open_at_its_first_setting_under_its_first_group", "type": "test_finish"}
running tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused", "type": "test_start"}
passed tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000144, "status": "passed", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_a_value_the_engine_does_not_report_is_refused", "type": "test_finish"}
running tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws", "type": "test_start"}
passed tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000219, "status": "passed", "test": "tests.test_client_terminal_configuration.PresentedValueTest.test_the_engine_value_is_recognised_in_the_form_the_panel_draws", "type": "test_finish"}
running tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_answers_only_as_the_external_service_does
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_answers_only_as_the_external_service_does", "type": "test_start"}
passed tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_answers_only_as_the_external_service_does (0.528s)
FORGEL_TEST_EVENT {"duration": 0.528371, "status": "passed", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_answers_only_as_the_external_service_does", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized", "type": "test_start"}
running tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized
passed tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized (0.502s)
running tests.test_client_terminal_configuration.RefusingEndpointTest.test_redacted_records_prove_the_credential_without_recording_it
FORGEL_TEST_EVENT {"duration": 0.502174, "status": "passed", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_it_refuses_a_model_request_with_unauthorized", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_redacted_records_prove_the_credential_without_recording_it", "type": "test_start"}
passed tests.test_client_terminal_configuration.RefusingEndpointTest.test_redacted_records_prove_the_credential_without_recording_it (0.503s)
running tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting
FORGEL_TEST_EVENT {"duration": 0.502552, "status": "passed", "test": "tests.test_client_terminal_configuration.RefusingEndpointTest.test_redacted_records_prove_the_credential_without_recording_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_a_notice_agrees_only_with_the_engine_s_reported_missing", "type": "test_start"}
passed tests.test_client_terminal_configuration.SettingWindowTest.test_the_value_row_is_kept_when_a_closing_notice_names_the_setting (0.000s)
running tests.test_client_terminal_configuration.StateNoticeTest.test_a_notice_agrees_only_with_the_engine_s_reported_missing
passed tests.test_client_terminal_configuration.StateNoticeTest.test_a_notice_agrees_only_with_the_engine_s_reported_missing (0.001s)
running tests.test_client_terminal_configuration.StateNoticeTest.test_a_state_notice_kept_after_the_key_is_accepted_is_found
FORGEL_TEST_EVENT {"duration": 0.000787, "status": "passed", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_a_notice_agrees_only_with_the_engine_s_reported_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_a_state_notice_kept_after_the_key_is_accepted_is_found", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_a_state_notice_kept_after_the_key_is_accepted_is_found", "type": "test_finish"}
passed tests.test_client_terminal_configuration.StateNoticeTest.test_a_state_notice_kept_after_the_key_is_accepted_is_found (0.000s)
running tests.test_client_terminal_configuration.StateNoticeTest.test_earlier_explanations_are_not_read_as_the_state_notice
passed tests.test_client_terminal_configuration.StateNoticeTest.test_earlier_explanations_are_not_read_as_the_state_notice (0.000s)
running tests.test_client_terminal_configuration.StateNoticeTest.test_the_missing_settings_are_read_as_the_notice_presents_them
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_earlier_explanations_are_not_read_as_the_state_notice", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_earlier_explanations_are_not_read_as_the_state_notice", "type": "test_finish"}
passed tests.test_client_terminal_configuration.StateNoticeTest.test_the_missing_settings_are_read_as_the_notice_presents_them (0.000s)
running tests.test_client_terminal_configuration.StateNoticeTest.test_the_opening_state_notice_names_the_key_and_the_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_the_missing_settings_are_read_as_the_notice_presents_them", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000117, "status": "passed", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_the_missing_settings_are_read_as_the_notice_presents_them", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_the_opening_state_notice_names_the_key_and_the_actions", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "tests.test_client_terminal_configuration.StateNoticeTest.test_the_opening_state_notice_names_the_key_and_the_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_address_serving_no_model_is_explained", "type": "test_start"}
passed tests.test_client_terminal_configuration.StateNoticeTest.test_the_opening_state_notice_names_the_key_and_the_actions (0.000s)
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_address_serving_no_model_is_explained
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_address_serving_no_model_is_explained (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015482, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_address_serving_no_model_is_explained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_credential_refusal_is_explained_and_attempted_once", "type": "test_start"}
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_credential_refusal_is_explained_and_attempted_once
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_credential_refusal_is_explained_and_attempted_once (0.015s)
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_corrected_pair_reaches_the_model_after_a_failure
FORGEL_TEST_EVENT {"duration": 0.015213, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_a_real_credential_refusal_is_explained_and_attempted_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_corrected_pair_reaches_the_model_after_a_failure", "type": "test_start"}
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_corrected_pair_reaches_the_model_after_a_failure (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013738, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_corrected_pair_reaches_the_model_after_a_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_key_never_appears_when_the_address_contains_it", "type": "test_start"}
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_key_never_appears_when_the_address_contains_it
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_key_never_appears_when_the_address_contains_it (0.013s)
running tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_streamed_request_explains_the_broken_pair_once
FORGEL_TEST_EVENT {"duration": 0.013403, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_key_never_appears_when_the_address_contains_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_streamed_request_explains_the_broken_pair_once", "type": "test_start"}
passed tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_streamed_request_explains_the_broken_pair_once (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014618, "status": "passed", "test": "tests.test_key_endpoint_failure.BrokenPairFromRealEndpointTest.test_the_streamed_request_explains_the_broken_pair_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_bad_request_keeps_its_single_attempt_and_wording", "type": "test_start"}
running tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_bad_request_keeps_its_single_attempt_and_wording
passed tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_bad_request_keeps_its_single_attempt_and_wording (0.000s)
running tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_temporary_service_failure_keeps_its_retries_and_wording
FORGEL_TEST_EVENT {"duration": 0.000351, "status": "passed", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_bad_request_keeps_its_single_attempt_and_wording", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_temporary_service_failure_keeps_its_retries_and_wording", "type": "test_start"}
passed tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_temporary_service_failure_keeps_its_retries_and_wording (0.001s)
running tests.test_key_endpoint_failure.OtherFailureWordingTest.test_existing_redaction_stays_in_force_for_other_failures
FORGEL_TEST_EVENT {"duration": 0.000585, "status": "passed", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_a_temporary_service_failure_keeps_its_retries_and_wording", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_existing_redaction_stays_in_force_for_other_failures", "type": "test_start"}
passed tests.test_key_endpoint_failure.OtherFailureWordingTest.test_existing_redaction_stays_in_force_for_other_failures (0.000s)
running tests.test_key_endpoint_failure.UnusableAddressTest.test_a_present_key_with_an_unusable_address_explains_the_pair
FORGEL_TEST_EVENT {"duration": 0.00042, "status": "passed", "test": "tests.test_key_endpoint_failure.OtherFailureWordingTest.test_existing_redaction_stays_in_force_for_other_failures", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_a_present_key_with_an_unusable_address_explains_the_pair", "type": "test_start"}
passed tests.test_key_endpoint_failure.UnusableAddressTest.test_a_present_key_with_an_unusable_address_explains_the_pair (0.001s)
running tests.test_key_endpoint_failure.UnusableAddressTest.test_a_stored_empty_address_is_not_reported_as_no_model
FORGEL_TEST_EVENT {"duration": 0.000696, "status": "passed", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_a_present_key_with_an_unusable_address_explains_the_pair", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_a_stored_empty_address_is_not_reported_as_no_model", "type": "test_start"}
passed tests.test_key_endpoint_failure.UnusableAddressTest.test_a_stored_empty_address_is_not_reported_as_no_model (0.001s)
running tests.test_key_endpoint_failure.UnusableAddressTest.test_an_absent_or_malformed_address_is_not_reported_as_no_model
FORGEL_TEST_EVENT {"duration": 0.001493, "status": "passed", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_a_stored_empty_address_is_not_reported_as_no_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_an_absent_or_malformed_address_is_not_reported_as_no_model", "type": "test_start"}
passed tests.test_key_endpoint_failure.UnusableAddressTest.test_an_absent_or_malformed_address_is_not_reported_as_no_model (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000715, "status": "passed", "test": "tests.test_key_endpoint_failure.UnusableAddressTest.test_an_absent_or_malformed_address_is_not_reported_as_no_model", "type": "test_finish"}

----------------------------------------------------------------------
Ran 99 tests in 33.834s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 99, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
