# Task QA: Explain a broken model key and endpoint pair from a real client session

- Task: `20270101171659_explain-a-broken-model-key-and-endpoint-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2027-01-01T19:58:28+00:00

## Checks

- environment e2e: fail (exit 1) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=configuration_lifecycle,broken_key_endpoint python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [ts/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-mxis8s8v/forgel-client-terminal-hy_xtx4h/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.3.0a1 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-mxis8s8v/forgel-client-terminal-hy_xtx4h/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-mxis8s8v/forgel-client-terminal-hy_xtx4h/client/bin/forgel-code, which reports forgel-code 0.18.0-alpha.4 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.18.0-alpha.4' and the engine running in this stack reports '0.27.0-alpha.9']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-c98df2b5", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-c98df2b5) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-c98df2b5", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-c98df2b5', expected 'terminal-e2e-c98df2b5']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [on', 'text': 'Daemon is running (pid 1785, engine 0.27.0-alpha.9). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 1785, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 1785, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::configuration_lifecycle", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::configuration_lifecycle ... started
PASS configuration_lifecycle: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-mxis8s8v/forgel-client-terminal-hy_xtx4h before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS configuration lifecycle: the fresh engine holds no model key and reports itself unconfigured [expected the fresh engine home to hold no model key and to report 'model.api_key' as missing; the report says configured=False, missing=model.api_key]
PASS configuration lifecycle: the unconfigured state names the missing model key and the actions to use [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: the help action lists the actions the session offers with what each does [─────────────────────────── | you /help | state: the agent is working, the answer arrives as it is written | ── answer ────────────────────────────────────────────────── | commands: | /config [list | get <key> | set <key> <value> | unset <key>] — show or change the engine's runtime settings | /help — list the commands this session offers | /exit — end the session | /pause — pause the engine's work]
PASS configuration lifecycle: an action listed by help is exercised successfully in the same session [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: free text on the unconfigured engine is explained as not sent to the model [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: after the explanation the client has not crashed and the session stays usable [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: a forwarded action is unavailable on the unconfigured engine and sends nothing to it [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: the session-ending action ends an unconfigured session [expected the /exit action to end a session on the unconfigured engine; the installed client ended its terminal: True]
PASS configuration lifecycle: entering the model key draws none of its characters on the terminal [ next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ hidden value> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: after the key is accepted the client reports the engine as configured and the engine's own state holds the stored key [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: once configured, an ordinary message reaches the model and its answer appears [next: 20260101000105_kite-task kite … current action: answer the owner terminal e2e ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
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
PASS configuration_lifecycle: the client reached the scenario's own running daemon with no local daemon left behind [lifecycle results ({'pid': 1933, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 1933, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 1933, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 2386, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 2430, 'started': True, 'running': True, 'parsed': True, 'exit': 0})]
PASS configuration_lifecycle: the client reached the scenario's daemon with nothing configured for access [expected no address or token supplied by the run; configured access variables: none]
PASS configuration_lifecycle: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :21686, :21687; still running: none]
SCENARIO run_client_terminal_e2e.py::configuration_lifecycle ... passed in 49.320s
FORGEL_TEST_EVENT {"duration": 49.320183, "status": "passed", "test": "run_client_terminal_e2e.py::configuration_lifecycle", "type": "test_finish"}
SCENARIO run_client_terminal_e2e.py::broken_key_endpoint ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::broken_key_endpoint", "type": "test_start"}
PASS broken_key_endpoint: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-mxis8s8v/forgel-client-terminal-hy_xtx4h before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS broken key/endpoint: the client configures the model key and a model service address that really answers and refuses the credential [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
FAIL broken key/endpoint: the owner sees a clear explanation that the key and address pair does not work and that one of the two is specified incorrectly [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
FAIL broken key/endpoint: the configured address really received the engine's model request and really answered it with the credential refusal [expected the engine to send its real request to http://127.0.0.1:60662/v1 and receive the credential refusal; 0 request(s) arrived, 0 carried the configured credential, and every one was answered with HTTP 401: True]
PASS broken key/endpoint: after the explanation the client has not crashed and the session stays usable [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS broken_key_endpoint: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS broken_key_endpoint: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ccess is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 2605, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 2605, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 2605, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS broken_key_endpoint: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS broken_key_endpoint: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :21688; still running: none]
SCENARIO run_client_terminal_e2e.py::broken_key_endpoint ... failed in 136.160s
FORGEL_TEST_EVENT {"duration": 136.160084, "status": "failed", "test": "run_client_terminal_e2e.py::broken_key_endpoint", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 2 of 2 scenario(s) and reported the finished outcome of 2; missing: none]
INFO state reset: the 2 scenario(s) ran in 185.5s and the state reset between them took 2.56s (observation only)
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
FAIL client terminal e2e is red: broken key/endpoint: the owner sees a clear explanation that the key and address pair does not work and that one of the two is specified incorrectly, broken key/endpoint: the configured address really received the engine's model request and really answered it with the credential refusal
FORGEL_TEST_EVENT {"failed": 1, "passed": 1, "skipped": 0, "status": "failed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_unconfigured
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said", "type": "test_start"}
passed tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said (0.134s)
FORGEL_TEST_EVENT {"duration": 0.133726, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_any_other_model_failure_keeps_the_engine_wording", "type": "test_start"}
running tests.test_unconfigured.BrokenPairTest.test_any_other_model_failure_keeps_the_engine_wording
passed tests.test_unconfigured.BrokenPairTest.test_any_other_model_failure_keeps_the_engine_wording (0.471s)
FORGEL_TEST_EVENT {"duration": 0.47064, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_any_other_model_failure_keeps_the_engine_wording", "type": "test_finish"}
running tests.test_unconfigured.BrokenPairTest.test_no_part_of_the_key_appears_after_the_explanation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_no_part_of_the_key_appears_after_the_explanation", "type": "test_start"}
passed tests.test_unconfigured.BrokenPairTest.test_no_part_of_the_key_appears_after_the_explanation (0.126s)
running tests.test_unconfigured.BrokenPairTest.test_setting_names_and_address_stay_visible_in_any_wording
FORGEL_TEST_EVENT {"duration": 0.126044, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_no_part_of_the_key_appears_after_the_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_setting_names_and_address_stay_visible_in_any_wording", "type": "test_start"}
passed tests.test_unconfigured.BrokenPairTest.test_setting_names_and_address_stay_visible_in_any_wording (0.100s)
FORGEL_TEST_EVENT {"duration": 0.100099, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_setting_names_and_address_stay_visible_in_any_wording", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_the_explanation_with_the_address_in_use_survives_display", "type": "test_start"}
running tests.test_unconfigured.BrokenPairTest.test_the_explanation_with_the_address_in_use_survives_display
passed tests.test_unconfigured.BrokenPairTest.test_the_explanation_with_the_address_in_use_survives_display (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068759, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_the_explanation_with_the_address_in_use_survives_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation", "type": "test_start"}
running tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation
passed tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation (0.430s)
FORGEL_TEST_EVENT {"duration": 0.430482, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation", "type": "test_finish"}
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation", "type": "test_start"}
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation (0.098s)
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour
FORGEL_TEST_EVENT {"duration": 0.097544, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour", "type": "test_start"}
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour (0.126s)
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation
FORGEL_TEST_EVENT {"duration": 0.125542, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation", "type": "test_start"}
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060627, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_endpoint_is_shown_as_the_engine_reported_it", "type": "test_start"}
running tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_endpoint_is_shown_as_the_engine_reported_it
passed tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_endpoint_is_shown_as_the_engine_reported_it (0.131s)
running tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_model_name_keeps_its_report
FORGEL_TEST_EVENT {"duration": 0.130851, "status": "passed", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_endpoint_is_shown_as_the_engine_reported_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_model_name_keeps_its_report", "type": "test_start"}
passed tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_model_name_keeps_its_report (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066591, "status": "passed", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_model_name_keeps_its_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_the_engine_report_decides_which_settings_are_named", "type": "test_start"}
running tests.test_unconfigured.ReportedMissingSettingTest.test_the_engine_report_decides_which_settings_are_named
passed tests.test_unconfigured.ReportedMissingSettingTest.test_the_engine_report_decides_which_settings_are_named (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056057, "status": "passed", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_the_engine_report_decides_which_settings_are_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090618, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input (0.088s)
FORGEL_TEST_EVENT {"duration": 0.087925, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068066, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable (0.128s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded
FORGEL_TEST_EVENT {"duration": 0.12815, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104276, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine (0.102s)
FORGEL_TEST_EVENT {"duration": 0.101586, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back (0.099s)
FORGEL_TEST_EVENT {"duration": 0.098689, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking (0.440s)
FORGEL_TEST_EVENT {"duration": 0.439537, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session (0.153s)
FORGEL_TEST_EVENT {"duration": 0.153331, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057437, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language (0.072s)
FORGEL_TEST_EVENT {"duration": 0.07217, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_refresh_after_configured_keeps_messages_flowing", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_refresh_after_configured_keeps_messages_flowing
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_refresh_after_configured_keeps_messages_flowing (0.082s)
FORGEL_TEST_EVENT {"duration": 0.082376, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_refresh_after_configured_keeps_messages_flowing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_state_report_without_a_listing_shows_the_failure", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_state_report_without_a_listing_shows_the_failure
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_state_report_without_a_listing_shows_the_failure (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060115, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_state_report_without_a_listing_shows_the_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured (0.436s)
FORGEL_TEST_EVENT {"duration": 0.435603, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_key_entry_without_presence_is_not_read_as_missing", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_key_entry_without_presence_is_not_read_as_missing
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_key_entry_without_presence_is_not_read_as_missing (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057117, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_key_entry_without_presence_is_not_read_as_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059399, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_without_a_key_report_is_not_unconfigured", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_without_a_key_report_is_not_unconfigured
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_without_a_key_report_is_not_unconfigured (0.080s)
FORGEL_TEST_EVENT {"duration": 0.079511, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_without_a_key_report_is_not_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_answer_without_configuration_state_is_never_unconfigured", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_an_answer_without_configuration_state_is_never_unconfigured
passed tests.test_unconfigured.UnconfiguredStartupTest.test_an_answer_without_configuration_state_is_never_unconfigured (0.074s)
FORGEL_TEST_EVENT {"duration": 0.074478, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_answer_without_configuration_state_is_never_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured
passed tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured (0.055s)
FORGEL_TEST_EVENT {"duration": 0.05452, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state
passed tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067691, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly
passed tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly (0.444s)
FORGEL_TEST_EVENT {"duration": 0.443749, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly", "type": "test_finish"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059786, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report", "type": "test_start"}
running tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report
passed tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report (0.000s)
running tests.test_unconfigured.WordingTest.test_the_report_keeps_the_missing_settings_and_engine_explanation
FORGEL_TEST_EVENT {"duration": 0.000164, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_report_keeps_the_missing_settings_and_engine_explanation", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_report_keeps_the_missing_settings_and_engine_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages", "type": "test_start"}
passed tests.test_unconfigured.WordingTest.test_the_report_keeps_the_missing_settings_and_engine_explanation (0.000s)
running tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages
passed tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages (0.000s)
running tests.test_unconfigured.WordingTest.test_the_wording_names_any_setting_the_engine_reports_missing
FORGEL_TEST_EVENT {"duration": 0.00017, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_wording_names_any_setting_the_engine_reports_missing", "type": "test_start"}
passed tests.test_unconfigured.WordingTest.test_the_wording_names_any_setting_the_engine_reports_missing (0.000s)
running tests.test_unconfigured.WordingTest.test_wording_without_a_reported_missing_setting_names_none
FORGEL_TEST_EVENT {"duration": 0.000153, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_wording_names_any_setting_the_engine_reports_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_wording_without_a_reported_missing_setting_names_none", "type": "test_start"}
passed tests.test_unconfigured.WordingTest.test_wording_without_a_reported_missing_setting_names_none (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000101, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_wording_without_a_reported_missing_setting_names_none", "type": "test_finish"}

----------------------------------------------------------------------
Ran 39 tests in 4.926s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 39, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
