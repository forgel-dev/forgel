# Task QA: Show only the settings the engine reports as missing in the unconfigured state

- Task: `20270101221527_show-only-the-settings-the-engine-report`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2027-01-02T01:15:52+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=configuration_lifecycle python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [ts/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-5hfze93p/forgel-client-terminal-gp4626g3/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.3.0a1 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-5hfze93p/forgel-client-terminal-gp4626g3/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-5hfze93p/forgel-client-terminal-gp4626g3/client/bin/forgel-code, which reports forgel-code 0.18.0-alpha.6 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.18.0-alpha.6' and the engine running in this stack reports '0.27.0-alpha.10']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-2a481369", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-2a481369) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-2a481369", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-2a481369', expected 'terminal-e2e-2a481369']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation ['text': 'Daemon is running (pid 88287, engine 0.27.0-alpha.10). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 88287, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.10', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 88287, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::configuration_lifecycle ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::configuration_lifecycle", "type": "test_start"}
PASS configuration_lifecycle: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-5hfze93p/forgel-client-terminal-gp4626g3 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS configuration lifecycle: the fresh engine holds no model key and reports itself unconfigured [expected the fresh engine home to hold no model key and to report 'model.api_key' as missing; the report says configured=False, missing=model.api_key]
PASS configuration lifecycle: the unconfigured state names the missing model key and the actions to use [last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS configuration lifecycle: the unconfigured state the client shows agrees with the engine's own configuration report [atisfied models.base_url, models.default; the notice presents nothing beyond the engine report; the state notice is 'the engine is not configured: no model key is set. Set a model key (model.api_key) with /config (for example /config set model.api_key); the model endpoint and model name have defaults or stored values, and every other setting is optional. Available commands: /config, /help, /exit.']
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
PASS configuration_lifecycle: the client reached the scenario's own running daemon with no local daemon left behind [ycle results ({'pid': 88330, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 88330, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 88330, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 88769, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 88902, 'started': True, 'running': True, 'parsed': True, 'exit': 0})]
PASS configuration_lifecycle: the client reached the scenario's daemon with nothing configured for access [expected no address or token supplied by the run; configured access variables: none]
PASS configuration_lifecycle: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :21045, :21046; still running: none]
SCENARIO run_client_terminal_e2e.py::configuration_lifecycle ... passed in 48.478s
FORGEL_TEST_EVENT {"duration": 48.478376, "status": "passed", "test": "run_client_terminal_e2e.py::configuration_lifecycle", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 1 of 1 scenario(s) and reported the finished outcome of 1; missing: none]
INFO state reset: the 1 scenario(s) ran in 48.5s and the state reset between them took 1.43s (observation only)
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
PASS client terminal e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 1, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_unconfigured tests.test_config
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said", "type": "test_start"}
passed tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said (0.125s)
FORGEL_TEST_EVENT {"duration": 0.125166, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_any_other_model_failure_keeps_the_engine_wording", "type": "test_start"}
running tests.test_unconfigured.BrokenPairTest.test_any_other_model_failure_keeps_the_engine_wording
passed tests.test_unconfigured.BrokenPairTest.test_any_other_model_failure_keeps_the_engine_wording (3.143s)
FORGEL_TEST_EVENT {"duration": 3.143389, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_any_other_model_failure_keeps_the_engine_wording", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_no_part_of_the_key_appears_after_the_explanation", "type": "test_start"}
running tests.test_unconfigured.BrokenPairTest.test_no_part_of_the_key_appears_after_the_explanation
passed tests.test_unconfigured.BrokenPairTest.test_no_part_of_the_key_appears_after_the_explanation (0.121s)
running tests.test_unconfigured.BrokenPairTest.test_setting_names_and_address_stay_visible_in_any_wording
FORGEL_TEST_EVENT {"duration": 0.120916, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_no_part_of_the_key_appears_after_the_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_setting_names_and_address_stay_visible_in_any_wording", "type": "test_start"}
passed tests.test_unconfigured.BrokenPairTest.test_setting_names_and_address_stay_visible_in_any_wording (0.080s)
running tests.test_unconfigured.BrokenPairTest.test_the_explanation_with_the_address_in_use_survives_display
FORGEL_TEST_EVENT {"duration": 0.080238, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_setting_names_and_address_stay_visible_in_any_wording", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_the_explanation_with_the_address_in_use_survives_display", "type": "test_start"}
passed tests.test_unconfigured.BrokenPairTest.test_the_explanation_with_the_address_in_use_survives_display (0.068s)
running tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation
FORGEL_TEST_EVENT {"duration": 0.068198, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_the_explanation_with_the_address_in_use_survives_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation", "type": "test_start"}
passed tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation (0.335s)
FORGEL_TEST_EVENT {"duration": 0.33546, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation", "type": "test_finish"}
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation", "type": "test_start"}
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation (0.088s)
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour
FORGEL_TEST_EVENT {"duration": 0.088347, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour", "type": "test_start"}
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour (0.106s)
FORGEL_TEST_EVENT {"duration": 0.105509, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation", "type": "test_start"}
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061185, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_a_mixed_report_names_only_the_unsatisfied_settings", "type": "test_start"}
running tests.test_unconfigured.ReportedMissingSettingTest.test_a_mixed_report_names_only_the_unsatisfied_settings
passed tests.test_unconfigured.ReportedMissingSettingTest.test_a_mixed_report_names_only_the_unsatisfied_settings (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076269, "status": "passed", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_a_mixed_report_names_only_the_unsatisfied_settings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_a_report_with_no_missing_setting_names_no_setting", "type": "test_start"}
running tests.test_unconfigured.ReportedMissingSettingTest.test_a_report_with_no_missing_setting_names_no_setting
passed tests.test_unconfigured.ReportedMissingSettingTest.test_a_report_with_no_missing_setting_names_no_setting (0.075s)
FORGEL_TEST_EVENT {"duration": 0.075063, "status": "passed", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_a_report_with_no_missing_setting_names_no_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_endpoint_is_shown_as_the_engine_reported_it", "type": "test_start"}
running tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_endpoint_is_shown_as_the_engine_reported_it
passed tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_endpoint_is_shown_as_the_engine_reported_it (0.117s)
running tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_model_name_keeps_its_report
FORGEL_TEST_EVENT {"duration": 0.116613, "status": "passed", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_endpoint_is_shown_as_the_engine_reported_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_model_name_keeps_its_report", "type": "test_start"}
passed tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_model_name_keeps_its_report (0.064s)
FORGEL_TEST_EVENT {"duration": 0.06352, "status": "passed", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_an_unusable_model_name_keeps_its_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_fresh_report_names_only_the_model_key_in_every_message", "type": "test_start"}
running tests.test_unconfigured.ReportedMissingSettingTest.test_fresh_report_names_only_the_model_key_in_every_message
passed tests.test_unconfigured.ReportedMissingSettingTest.test_fresh_report_names_only_the_model_key_in_every_message (0.079s)
running tests.test_unconfigured.ReportedMissingSettingTest.test_the_engine_report_decides_which_settings_are_named
FORGEL_TEST_EVENT {"duration": 0.079424, "status": "passed", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_fresh_report_names_only_the_model_key_in_every_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_the_engine_report_decides_which_settings_are_named", "type": "test_start"}
passed tests.test_unconfigured.ReportedMissingSettingTest.test_the_engine_report_decides_which_settings_are_named (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055232, "status": "passed", "test": "tests.test_unconfigured.ReportedMissingSettingTest.test_the_engine_report_decides_which_settings_are_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart (0.079s)
FORGEL_TEST_EVENT {"duration": 0.079221, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input (0.081s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine
FORGEL_TEST_EVENT {"duration": 0.080992, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063548, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable (0.112s)
FORGEL_TEST_EVENT {"duration": 0.111511, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded (0.094s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine
FORGEL_TEST_EVENT {"duration": 0.094475, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine (0.092s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back
FORGEL_TEST_EVENT {"duration": 0.091539, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back (0.095s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking
FORGEL_TEST_EVENT {"duration": 0.094736, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking (0.342s)
FORGEL_TEST_EVENT {"duration": 0.342235, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session (0.139s)
FORGEL_TEST_EVENT {"duration": 0.139377, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine (0.057s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language
FORGEL_TEST_EVENT {"duration": 0.05709, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065169, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_refresh_after_configured_keeps_messages_flowing", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_refresh_after_configured_keeps_messages_flowing
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_refresh_after_configured_keeps_messages_flowing (0.069s)
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_state_report_without_a_listing_shows_the_failure
FORGEL_TEST_EVENT {"duration": 0.069046, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_refresh_after_configured_keeps_messages_flowing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_state_report_without_a_listing_shows_the_failure", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_state_report_without_a_listing_shows_the_failure (0.058s)
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured
FORGEL_TEST_EVENT {"duration": 0.057762, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failed_state_report_without_a_listing_shows_the_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured (0.334s)
FORGEL_TEST_EVENT {"duration": 0.33383, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_key_entry_without_presence_is_not_read_as_missing", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_key_entry_without_presence_is_not_read_as_missing
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_key_entry_without_presence_is_not_read_as_missing (0.057s)
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report
FORGEL_TEST_EVENT {"duration": 0.057333, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_key_entry_without_presence_is_not_read_as_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report (0.059s)
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_without_a_key_report_is_not_unconfigured
FORGEL_TEST_EVENT {"duration": 0.059433, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_without_a_key_report_is_not_unconfigured", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_without_a_key_report_is_not_unconfigured (0.070s)
running tests.test_unconfigured.UnconfiguredStartupTest.test_an_answer_without_configuration_state_is_never_unconfigured
FORGEL_TEST_EVENT {"duration": 0.070046, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_without_a_key_report_is_not_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_answer_without_configuration_state_is_never_unconfigured", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_an_answer_without_configuration_state_is_never_unconfigured (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069126, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_answer_without_configuration_state_is_never_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured
passed tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053983, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state
passed tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063077, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state", "type": "test_finish"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly (0.331s)
FORGEL_TEST_EVENT {"duration": 0.330844, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state
passed tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056939, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_a_satisfied_requirement_is_never_read_as_missing", "type": "test_start"}
running tests.test_unconfigured.WordingTest.test_a_satisfied_requirement_is_never_read_as_missing
passed tests.test_unconfigured.WordingTest.test_a_satisfied_requirement_is_never_read_as_missing (0.000s)
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_a_satisfied_requirement_is_never_read_as_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report", "type": "test_start"}
running tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report
passed tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report (0.000s)
running tests.test_unconfigured.WordingTest.test_the_report_keeps_the_missing_settings_and_engine_explanation
FORGEL_TEST_EVENT {"duration": 0.000173, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_report_keeps_the_missing_settings_and_engine_explanation", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000108, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_report_keeps_the_missing_settings_and_engine_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_stand_in_reports_every_required_setting_with_its_state", "type": "test_start"}
passed tests.test_unconfigured.WordingTest.test_the_report_keeps_the_missing_settings_and_engine_explanation (0.000s)
running tests.test_unconfigured.WordingTest.test_the_stand_in_reports_every_required_setting_with_its_state
passed tests.test_unconfigured.WordingTest.test_the_stand_in_reports_every_required_setting_with_its_state (0.000s)
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_stand_in_reports_every_required_setting_with_its_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages", "type": "test_start"}
running tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages
passed tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages (0.000s)
running tests.test_unconfigured.WordingTest.test_the_wording_names_any_setting_the_engine_reports_missing
FORGEL_TEST_EVENT {"duration": 0.000141, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_wording_names_any_setting_the_engine_reports_missing", "type": "test_start"}
passed tests.test_unconfigured.WordingTest.test_the_wording_names_any_setting_the_engine_reports_missing (0.000s)
running tests.test_unconfigured.WordingTest.test_the_wording_never_claims_defaults_for_a_reported_missing_setting
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_wording_names_any_setting_the_engine_reports_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_wording_never_claims_defaults_for_a_reported_missing_setting", "type": "test_start"}
passed tests.test_unconfigured.WordingTest.test_the_wording_never_claims_defaults_for_a_reported_missing_setting (0.000s)
running tests.test_unconfigured.WordingTest.test_wording_without_a_reported_missing_setting_names_none
FORGEL_TEST_EVENT {"duration": 0.000233, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_wording_never_claims_defaults_for_a_reported_missing_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_wording_without_a_reported_missing_setting_names_none", "type": "test_start"}
passed tests.test_unconfigured.WordingTest.test_wording_without_a_reported_missing_setting_names_none (0.000s)
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_wording_without_a_reported_missing_setting_names_none", "type": "test_finish"}
running tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.287065, "status": "passed", "test": "tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added", "type": "test_finish"}
passed tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added (0.287s)
running tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report", "type": "test_start"}
passed tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report (0.729s)
FORGEL_TEST_EVENT {"duration": 0.728914, "status": "passed", "test": "tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer", "type": "test_start"}
running tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer
passed tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer (0.745s)
FORGEL_TEST_EVENT {"duration": 0.745225, "status": "passed", "test": "tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change", "type": "test_start"}
running tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change
passed tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change (0.540s)
FORGEL_TEST_EVENT {"duration": 0.540166, "status": "passed", "test": "tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text", "type": "test_start"}
running tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text
passed tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text (0.390s)
running tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed
FORGEL_TEST_EVENT {"duration": 0.390242, "status": "passed", "test": "tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed", "type": "test_start"}
passed tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed (0.553s)
FORGEL_TEST_EVENT {"duration": 0.552645, "status": "passed", "test": "tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed", "type": "test_finish"}
running tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read", "type": "test_start"}
passed tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read (0.130s)
running tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable
FORGEL_TEST_EVENT {"duration": 0.129641, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable", "type": "test_start"}
passed tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable (0.086s)
running tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change
FORGEL_TEST_EVENT {"duration": 0.085557, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change", "type": "test_start"}
passed tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change (0.130s)
running tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting
FORGEL_TEST_EVENT {"duration": 0.12974, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting (0.064s)
running tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model
FORGEL_TEST_EVENT {"duration": 0.06424, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model (0.142s)
running tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting
FORGEL_TEST_EVENT {"duration": 0.141984, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063598, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine
passed tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine (0.067s)
running tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session
FORGEL_TEST_EVENT {"duration": 0.067334, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session (0.098s)
running tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it
FORGEL_TEST_EVENT {"duration": 0.09846, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066174, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured
passed tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured (0.101s)
FORGEL_TEST_EVENT {"duration": 0.101319, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored
passed tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored (0.066s)
running tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information
FORGEL_TEST_EVENT {"duration": 0.065502, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information", "type": "test_start"}
passed tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information (0.062s)
running tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect
FORGEL_TEST_EVENT {"duration": 0.061766, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect", "type": "test_start"}
passed tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065751, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer
passed tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer (0.068s)
running tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine
FORGEL_TEST_EVENT {"duration": 0.067889, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine", "type": "test_start"}
passed tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086828, "status": "passed", "test": "tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input", "type": "test_start"}
running tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input
passed tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input (0.115s)
running tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind
FORGEL_TEST_EVENT {"duration": 0.114575, "status": "passed", "test": "tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind", "type": "test_start"}
passed tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind (0.064s)
running tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset
FORGEL_TEST_EVENT {"duration": 0.063642, "status": "passed", "test": "tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset", "type": "test_start"}
passed tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103604, "status": "passed", "test": "tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset", "type": "test_finish"}
running tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine", "type": "test_start"}
passed tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076377, "status": "passed", "test": "tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine", "type": "test_start"}
running tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine
passed tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine (0.074s)
FORGEL_TEST_EVENT {"duration": 0.073985, "status": "passed", "test": "tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal", "type": "test_start"}
running tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal
passed tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal (0.131s)
running tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.131213, "status": "passed", "test": "tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing", "type": "test_start"}
passed tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089074, "status": "passed", "test": "tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn", "type": "test_start"}
running tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn
passed tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093279, "status": "passed", "test": "tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked", "type": "test_start"}
running tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked
passed tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked (0.086s)
running tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value
FORGEL_TEST_EVENT {"duration": 0.086308, "status": "passed", "test": "tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value", "type": "test_start"}
passed tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value (0.092s)
running tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy
FORGEL_TEST_EVENT {"duration": 0.092203, "status": "passed", "test": "tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy", "type": "test_start"}
passed tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy (0.128s)
FORGEL_TEST_EVENT {"duration": 0.12802, "status": "passed", "test": "tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy", "type": "test_finish"}

----------------------------------------------------------------------
Ran 77 tests in 12.754s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 77, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
