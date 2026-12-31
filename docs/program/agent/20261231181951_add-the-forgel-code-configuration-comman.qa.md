# Task QA: Add the Forgel Code configuration command: panel, text subcommands and CLI command

- Task: `20261231181951_add-the-forgel-code-configuration-comman`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-31T20:53:16+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=slash,command python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [ers/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-eogzrbaw/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.3.0a1 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-eogzrbaw/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-eogzrbaw/client/bin/forgel-code, which reports forgel-code 0.17.0 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.17.0' and the engine running in this stack reports '0.27.0-alpha.3']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-4dfcc7bf", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-4dfcc7bf) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-4dfcc7bf", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-4dfcc7bf', expected 'terminal-e2e-4dfcc7bf']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [, 'text': 'Daemon is running (pid 10440, engine 0.27.0-alpha.3). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 10440, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.3', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 10440, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::slash ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::slash", "type": "test_start"}
PASS slash: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-eogzrbaw before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS session: the installed client draws its prompt on the terminal [rom the startup folder) state: ready for the next message release: unknown completed 4, last: 20260101000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS slash: a slash opens a visible list of the engine's commands and never offers the free-text entry point [expected the entries pause, plan, resume, status, task, tasks, use and no free-text entry; the list shows: ❯ pause | plan | resume | status | task | tasks | use]
PASS slash: typing a prefix narrows the list to the command it begins [expected only 'resume' after typing 'res'; the list shows: ❯ resume]
PASS slash: accepting the highlighted suggestion runs that engine command and the owner sees its answer [t message • run the command resume done runtime · stage intake and control completed 4, last: 20260101000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS slash: the arrows move the highlight through the list and Enter runs the highlighted entry [e answer arrives as it is written completed 4, last: 20260101000104_tern-task tern … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS slash: a prefix that matches no command shows no entry and Enter sends nothing, leaving the text in the window [e runtime · stage intake and control completed 4, last: 20260101000104_tern-task tern no command begins with this text ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /zzz │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS slash: dismissing the list keeps what the owner typed and leaves no list row behind [sage • run the command resume done runtime · stage intake and control completed 4, last: 20260101000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /zzz │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS slash: a failing forwarded command is reported as a failure with the daemon's stated reason rather than as an unreadable answer [send the reques t again. state: ready for the next message the work failed completed 4, last: 20260101000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS slash: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS slash: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 10482, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.3', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 10482, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 10482, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS slash: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS slash: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :23976; still running: none]
SCENARIO run_client_terminal_e2e.py::slash ... passed in 51.026s
SCENARIO run_client_terminal_e2e.py::command ... started
FORGEL_TEST_EVENT {"duration": 51.025903, "status": "passed", "test": "run_client_terminal_e2e.py::slash", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::command", "type": "test_start"}
PASS command: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-eogzrbaw before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS command: a command typed at the prompt is carried out [t message • run the command resume done runtime · stage intake and control completed 4, last: 20260101000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS command: resume after picking a project through the client continues that project's session [t message • run the command resume done runtime · stage intake and control completed 4, last: 20260101000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS command: the picked project stays the engine's session after resuming [expected the engine's session to continue 'terminal-e2e-4dfcc7bf'; it holds 'terminal-e2e-4dfcc7bf']
PASS command: the session is usable again after a command [the prompt is back: 01000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS command: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS command: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 11184, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.3', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 11184, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 11184, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS command: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS command: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :23977; still running: none]
SCENARIO run_client_terminal_e2e.py::command ... passed in 6.425s
FORGEL_TEST_EVENT {"duration": 6.424502, "status": "passed", "test": "run_client_terminal_e2e.py::command", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 2 of 2 scenario(s) and reported the finished outcome of 2; missing: none]
PASS state reset: the run stays within its duration budget and the reset between scenarios is not its dominant cost [the 2 scenario(s) ran in 57.5s of the 1800s budget and the state reset between them took 2.31s (limit 14.36s)]
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
PASS client terminal e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 2, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_config tests.test_cli tests.test_extras tests.test_packaging
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added", "type": "test_start"}
passed tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added (0.420s)
FORGEL_TEST_EVENT {"duration": 0.419786, "status": "passed", "test": "tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report", "type": "test_start"}
running tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report
passed tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report (0.604s)
running tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer
FORGEL_TEST_EVENT {"duration": 0.603517, "status": "passed", "test": "tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer", "type": "test_start"}
passed tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer (0.875s)
FORGEL_TEST_EVENT {"duration": 0.874845, "status": "passed", "test": "tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change", "type": "test_start"}
running tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change
passed tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change (0.614s)
FORGEL_TEST_EVENT {"duration": 0.613766, "status": "passed", "test": "tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text", "type": "test_start"}
running tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text
passed tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text (0.498s)
FORGEL_TEST_EVENT {"duration": 0.497587, "status": "passed", "test": "tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed", "type": "test_start"}
running tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed
passed tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed (0.707s)
FORGEL_TEST_EVENT {"duration": 0.707285, "status": "passed", "test": "tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed", "type": "test_finish"}
running tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read", "type": "test_start"}
passed tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read (0.135s)
FORGEL_TEST_EVENT {"duration": 0.134631, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable", "type": "test_start"}
running tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable
passed tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable (0.092s)
FORGEL_TEST_EVENT {"duration": 0.091931, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change", "type": "test_start"}
running tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change
passed tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change (0.131s)
FORGEL_TEST_EVENT {"duration": 0.130575, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change", "type": "test_finish"}
running tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068107, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model
passed tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model (0.150s)
FORGEL_TEST_EVENT {"duration": 0.150081, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model", "type": "test_finish"}
running tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting (0.065s)
running tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine
FORGEL_TEST_EVENT {"duration": 0.065091, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine (0.074s)
FORGEL_TEST_EVENT {"duration": 0.07406, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session
passed tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session (0.109s)
FORGEL_TEST_EVENT {"duration": 0.109151, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it
passed tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070385, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured
passed tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured (0.110s)
FORGEL_TEST_EVENT {"duration": 0.109501, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored
passed tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068571, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information
passed tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067269, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect
passed tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071231, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer
passed tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer (0.072s)
FORGEL_TEST_EVENT {"duration": 0.071684, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine", "type": "test_start"}
running tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine
passed tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine (0.092s)
running tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input
FORGEL_TEST_EVENT {"duration": 0.092191, "status": "passed", "test": "tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input", "type": "test_start"}
passed tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input (0.124s)
FORGEL_TEST_EVENT {"duration": 0.123636, "status": "passed", "test": "tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind", "type": "test_start"}
running tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind
passed tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind (0.065s)
running tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset
FORGEL_TEST_EVENT {"duration": 0.065276, "status": "passed", "test": "tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset", "type": "test_start"}
passed tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset (0.107s)
FORGEL_TEST_EVENT {"duration": 0.106822, "status": "passed", "test": "tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset", "type": "test_finish"}
running tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine", "type": "test_start"}
passed tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine (0.088s)
FORGEL_TEST_EVENT {"duration": 0.088421, "status": "passed", "test": "tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine", "type": "test_start"}
running tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine
passed tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine (0.081s)
FORGEL_TEST_EVENT {"duration": 0.080979, "status": "passed", "test": "tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine", "type": "test_finish"}
running tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal", "type": "test_start"}
passed tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal (0.130s)
FORGEL_TEST_EVENT {"duration": 0.129823, "status": "passed", "test": "tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing", "type": "test_start"}
running tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing
passed tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing (0.092s)
FORGEL_TEST_EVENT {"duration": 0.091684, "status": "passed", "test": "tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn", "type": "test_start"}
running tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn
passed tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn (0.098s)
FORGEL_TEST_EVENT {"duration": 0.098165, "status": "passed", "test": "tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked", "type": "test_start"}
running tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked
passed tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked (0.091s)
FORGEL_TEST_EVENT {"duration": 0.091043, "status": "passed", "test": "tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value", "type": "test_start"}
running tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value
passed tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value (0.092s)
running tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy
FORGEL_TEST_EVENT {"duration": 0.091563, "status": "passed", "test": "tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy", "type": "test_start"}
passed tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy (0.126s)
FORGEL_TEST_EVENT {"duration": 0.125876, "status": "passed", "test": "tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy", "type": "test_finish"}
running tests.test_cli.AcceptRefusalTest.test_accept_is_refused_and_reaches_no_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.AcceptRefusalTest.test_accept_is_refused_and_reaches_no_engine", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.052717, "status": "passed", "test": "tests.test_cli.AcceptRefusalTest.test_accept_is_refused_and_reaches_no_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.AcceptRefusalTest.test_accept_with_json_emits_one_structured_failure", "type": "test_start"}
passed tests.test_cli.AcceptRefusalTest.test_accept_is_refused_and_reaches_no_engine (0.053s)
running tests.test_cli.AcceptRefusalTest.test_accept_with_json_emits_one_structured_failure
passed tests.test_cli.AcceptRefusalTest.test_accept_with_json_emits_one_structured_failure (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053344, "status": "passed", "test": "tests.test_cli.AcceptRefusalTest.test_accept_with_json_emits_one_structured_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.AcceptRefusalTest.test_the_refusal_is_the_same_for_a_remote_engine", "type": "test_start"}
running tests.test_cli.AcceptRefusalTest.test_the_refusal_is_the_same_for_a_remote_engine
passed tests.test_cli.AcceptRefusalTest.test_the_refusal_is_the_same_for_a_remote_engine (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053228, "status": "passed", "test": "tests.test_cli.AcceptRefusalTest.test_the_refusal_is_the_same_for_a_remote_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object", "type": "test_start"}
running tests.test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object
passed tests.test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052208, "status": "passed", "test": "tests.test_cli.ArgumentParseErrorTest.test_every_parse_error_emits_one_json_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field", "type": "test_start"}
running tests.test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field
passed tests.test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field (0.053s)
running tests.test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout
FORGEL_TEST_EVENT {"duration": 0.052567, "status": "passed", "test": "tests.test_cli.ArgumentParseErrorTest.test_extra_positional_with_json_has_an_error_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout", "type": "test_start"}
passed tests.test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout (0.053s)
running tests.test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field
FORGEL_TEST_EVENT {"duration": 0.052854, "status": "passed", "test": "tests.test_cli.ArgumentParseErrorTest.test_parse_error_without_json_writes_nothing_to_stdout", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field", "type": "test_start"}
passed tests.test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052995, "status": "passed", "test": "tests.test_cli.ArgumentParseErrorTest.test_unknown_command_with_json_has_an_error_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CliSmokeTests.test_command_help_exits_zero", "type": "test_start"}
running tests.test_cli.CliSmokeTests.test_command_help_exits_zero
passed tests.test_cli.CliSmokeTests.test_command_help_exits_zero (0.006s)
running tests.test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes
FORGEL_TEST_EVENT {"duration": 0.005939, "status": "passed", "test": "tests.test_cli.CliSmokeTests.test_command_help_exits_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes", "type": "test_start"}
passed tests.test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes (0.293s)
FORGEL_TEST_EVENT {"duration": 0.292834, "status": "passed", "test": "tests.test_cli.CliSmokeTests.test_help_and_version_exit_zero_as_processes", "type": "test_finish"}
running tests.test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_start"}
passed tests.test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands (0.006s)
running tests.test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version
FORGEL_TEST_EVENT {"duration": 0.006204, "status": "passed", "test": "tests.test_cli.CliSmokeTests.test_help_exits_zero_and_lists_the_commands", "type": "test_finish"}
passed tests.test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000105, "status": "passed", "test": "tests.test_cli.CliSmokeTests.test_version_exits_zero_and_prints_the_client_version", "type": "test_finish"}
running tests.test_cli.CommandTest.test_engine_is_always_called_with_json_flag
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_engine_is_always_called_with_json_flag", "type": "test_start"}
passed tests.test_cli.CommandTest.test_engine_is_always_called_with_json_flag (1.437s)
FORGEL_TEST_EVENT {"duration": 1.437241, "status": "passed", "test": "tests.test_cli.CommandTest.test_engine_is_always_called_with_json_flag", "type": "test_finish"}
running tests.test_cli.CommandTest.test_engine_option_is_parsed_not_scanned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_engine_option_is_parsed_not_scanned", "type": "test_start"}
passed tests.test_cli.CommandTest.test_engine_option_is_parsed_not_scanned (0.486s)
FORGEL_TEST_EVENT {"duration": 0.486441, "status": "passed", "test": "tests.test_cli.CommandTest.test_engine_option_is_parsed_not_scanned", "type": "test_finish"}
running tests.test_cli.CommandTest.test_json_flag_before_the_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_json_flag_before_the_command", "type": "test_start"}
passed tests.test_cli.CommandTest.test_json_flag_before_the_command (0.413s)
FORGEL_TEST_EVENT {"duration": 0.41293, "status": "passed", "test": "tests.test_cli.CommandTest.test_json_flag_before_the_command", "type": "test_finish"}
running tests.test_cli.CommandTest.test_json_output_with_flag
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_json_output_with_flag", "type": "test_start"}
passed tests.test_cli.CommandTest.test_json_output_with_flag (1.364s)
FORGEL_TEST_EVENT {"duration": 1.36433, "status": "passed", "test": "tests.test_cli.CommandTest.test_json_output_with_flag", "type": "test_finish"}
running tests.test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json", "type": "test_start"}
passed tests.test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json (0.454s)
FORGEL_TEST_EVENT {"duration": 0.453879, "status": "passed", "test": "tests.test_cli.CommandTest.test_say_keeps_a_phrase_mentioning_json", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.CommandTest.test_text_output_without_flag", "type": "test_start"}
running tests.test_cli.CommandTest.test_text_output_without_flag
passed tests.test_cli.CommandTest.test_text_output_without_flag (1.392s)
FORGEL_TEST_EVENT {"duration": 1.391828, "status": "passed", "test": "tests.test_cli.CommandTest.test_text_output_without_flag", "type": "test_finish"}
running tests.test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin", "type": "test_start"}
passed tests.test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin (0.429s)
FORGEL_TEST_EVENT {"duration": 0.428709, "status": "passed", "test": "tests.test_cli.EngineCallTest.test_engine_does_not_receive_the_client_stdin", "type": "test_finish"}
running tests.test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale", "type": "test_start"}
passed tests.test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale (0.558s)
FORGEL_TEST_EVENT {"duration": 0.557855, "status": "passed", "test": "tests.test_cli.EngineCallTest.test_utf8_output_is_decoded_regardless_of_the_locale", "type": "test_finish"}
running tests.test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero", "type": "test_start"}
passed tests.test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero (0.426s)
FORGEL_TEST_EVENT {"duration": 0.426011, "status": "passed", "test": "tests.test_cli.FailureTest.test_engine_error_is_reported_and_exit_code_is_non_zero", "type": "test_finish"}
running tests.test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object", "type": "test_start"}
passed tests.test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object (0.422s)
FORGEL_TEST_EVENT {"duration": 0.421663, "status": "passed", "test": "tests.test_cli.FailureTest.test_engine_error_with_json_flag_emits_one_object", "type": "test_finish"}
running tests.test_cli.FailureTest.test_missing_engine_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.FailureTest.test_missing_engine_is_reported", "type": "test_start"}
passed tests.test_cli.FailureTest.test_missing_engine_is_reported (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052788, "status": "passed", "test": "tests.test_cli.FailureTest.test_missing_engine_is_reported", "type": "test_finish"}
running tests.test_cli.HelpTest.test_global_options_are_declared_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.HelpTest.test_global_options_are_declared_once", "type": "test_start"}
passed tests.test_cli.HelpTest.test_global_options_are_declared_once (0.001s)
running tests.test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else
FORGEL_TEST_EVENT {"duration": 0.000538, "status": "passed", "test": "tests.test_cli.HelpTest.test_global_options_are_declared_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.006877, "status": "passed", "test": "tests.test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set", "type": "test_start"}
passed tests.test_cli.HelpTest.test_help_lists_the_commands_and_nothing_else (0.007s)
running tests.test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set
passed tests.test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set (0.000s)
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_cli.HelpTest.test_scope_commands_are_exactly_the_pareto_set", "type": "test_finish"}
running tests.test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer", "type": "test_start"}
passed tests.test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer (0.422s)
FORGEL_TEST_EVENT {"duration": 0.422391, "status": "passed", "test": "tests.test_cli.JsonExtractionTest.test_a_brace_in_a_log_line_does_not_hide_the_answer", "type": "test_finish"}
running tests.test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt", "type": "test_start"}
passed tests.test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt (0.459s)
FORGEL_TEST_EVENT {"duration": 0.459426, "status": "passed", "test": "tests.test_cli.JsonExtractionTest.test_undecodable_output_is_reported_with_an_excerpt", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command (0.427s)
FORGEL_TEST_EVENT {"duration": 0.427158, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_a_structured_non_usage_error_is_not_a_missing_command", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language (0.435s)
FORGEL_TEST_EVENT {"duration": 0.434716, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_detection_does_not_depend_on_the_message_language", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object (0.428s)
FORGEL_TEST_EVENT {"duration": 0.42803, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_missing_engine_command_with_json_flag_emits_one_object", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged (0.436s)
FORGEL_TEST_EVENT {"duration": 0.436293, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_other_engine_errors_are_passed_through_unchanged", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command (0.423s)
FORGEL_TEST_EVENT {"duration": 0.423072, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_rework_reports_a_missing_engine_command", "type": "test_finish"}
running tests.test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers", "type": "test_start"}
passed tests.test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052639, "status": "passed", "test": "tests.test_cli.MissingEngineCommandTest.test_the_client_has_no_english_error_markers", "type": "test_finish"}
running tests.test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib", "type": "test_start"}
passed tests.test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib (0.320s)
FORGEL_TEST_EVENT {"duration": 0.320133, "status": "passed", "test": "tests.test_cli.NoEngineImportTest.test_client_sources_import_only_stdlib", "type": "test_finish"}
running tests.test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package", "type": "test_start"}
passed tests.test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004419, "status": "passed", "test": "tests.test_cli.NoEngineImportTest.test_client_sources_never_mention_the_engine_package", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone", "type": "test_start"}
running tests.test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone
passed tests.test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone (0.425s)
FORGEL_TEST_EVENT {"duration": 0.42466, "status": "passed", "test": "tests.test_cli.PlanShapeTest.test_a_goal_alone_is_never_read_as_a_milestone", "type": "test_finish"}
running tests.test_cli.PlanShapeTest.test_free_text_is_the_goal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.PlanShapeTest.test_free_text_is_the_goal", "type": "test_start"}
passed tests.test_cli.PlanShapeTest.test_free_text_is_the_goal (0.410s)
FORGEL_TEST_EVENT {"duration": 0.410157, "status": "passed", "test": "tests.test_cli.PlanShapeTest.test_free_text_is_the_goal", "type": "test_finish"}
running tests.test_cli.PlanShapeTest.test_milestone_is_an_explicit_option
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.PlanShapeTest.test_milestone_is_an_explicit_option", "type": "test_start"}
passed tests.test_cli.PlanShapeTest.test_milestone_is_an_explicit_option (0.434s)
FORGEL_TEST_EVENT {"duration": 0.434475, "status": "passed", "test": "tests.test_cli.PlanShapeTest.test_milestone_is_an_explicit_option", "type": "test_finish"}
running tests.test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project", "type": "test_start"}
passed tests.test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project (0.713s)
FORGEL_TEST_EVENT {"duration": 0.713268, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_an_installation_command_is_sent_without_the_project", "type": "test_finish"}
running tests.test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed", "type": "test_start"}
passed tests.test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed (0.578s)
FORGEL_TEST_EVENT {"duration": 0.578065, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_json_envelope_reports_the_project_actually_passed", "type": "test_finish"}
running tests.test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command", "type": "test_start"}
passed tests.test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command (1.151s)
FORGEL_TEST_EVENT {"duration": 1.151361, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_selected_project_reaches_every_scoped_command", "type": "test_finish"}
running tests.test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project", "type": "test_start"}
passed tests.test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052761, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_the_scope_table_names_no_command_that_takes_no_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed", "type": "test_start"}
running tests.test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed
passed tests.test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed (1.368s)
FORGEL_TEST_EVENT {"duration": 1.367908, "status": "passed", "test": "tests.test_cli.ProjectPropagationTest.test_without_use_no_project_is_passed", "type": "test_finish"}
running tests.test_cli.ReworkTest.test_rejected_use_does_not_change_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ReworkTest.test_rejected_use_does_not_change_the_session", "type": "test_start"}
passed tests.test_cli.ReworkTest.test_rejected_use_does_not_change_the_session (0.439s)
FORGEL_TEST_EVENT {"duration": 0.439003, "status": "passed", "test": "tests.test_cli.ReworkTest.test_rejected_use_does_not_change_the_session", "type": "test_finish"}
running tests.test_cli.ReworkTest.test_rework_reaches_the_engine_and_carries_remarks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ReworkTest.test_rework_reaches_the_engine_and_carries_remarks", "type": "test_start"}
passed tests.test_cli.ReworkTest.test_rework_reaches_the_engine_and_carries_remarks (0.421s)
FORGEL_TEST_EVENT {"duration": 0.420528, "status": "passed", "test": "tests.test_cli.ReworkTest.test_rework_reaches_the_engine_and_carries_remarks", "type": "test_finish"}
running tests.test_cli.ReworkTest.test_rework_reports_the_engine_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ReworkTest.test_rework_reports_the_engine_error", "type": "test_start"}
passed tests.test_cli.ReworkTest.test_rework_reports_the_engine_error (0.425s)
FORGEL_TEST_EVENT {"duration": 0.42473, "status": "passed", "test": "tests.test_cli.ReworkTest.test_rework_reports_the_engine_error", "type": "test_finish"}
running tests.test_cli.ReworkTest.test_rework_requires_remarks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ReworkTest.test_rework_requires_remarks", "type": "test_start"}
passed tests.test_cli.ReworkTest.test_rework_requires_remarks (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052728, "status": "passed", "test": "tests.test_cli.ReworkTest.test_rework_requires_remarks", "type": "test_finish"}
running tests.test_cli.ReworkTest.test_selected_project_is_passed_to_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.ReworkTest.test_selected_project_is_passed_to_the_engine", "type": "test_start"}
passed tests.test_cli.ReworkTest.test_selected_project_is_passed_to_the_engine (0.503s)
FORGEL_TEST_EVENT {"duration": 0.503449, "status": "passed", "test": "tests.test_cli.ReworkTest.test_selected_project_is_passed_to_the_engine", "type": "test_finish"}
running tests.test_cli.SessionTest.test_default_project_is_not_selected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.SessionTest.test_default_project_is_not_selected", "type": "test_start"}
passed tests.test_cli.SessionTest.test_default_project_is_not_selected (0.053s)
running tests.test_cli.SessionTest.test_projects_command_goes_to_the_engine
FORGEL_TEST_EVENT {"duration": 0.053011, "status": "passed", "test": "tests.test_cli.SessionTest.test_default_project_is_not_selected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.SessionTest.test_projects_command_goes_to_the_engine", "type": "test_start"}
passed tests.test_cli.SessionTest.test_projects_command_goes_to_the_engine (0.423s)
FORGEL_TEST_EVENT {"duration": 0.422893, "status": "passed", "test": "tests.test_cli.SessionTest.test_projects_command_goes_to_the_engine", "type": "test_finish"}
running tests.test_cli.SessionTest.test_use_persists_the_active_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.SessionTest.test_use_persists_the_active_project", "type": "test_start"}
passed tests.test_cli.SessionTest.test_use_persists_the_active_project (0.426s)
FORGEL_TEST_EVENT {"duration": 0.425724, "status": "passed", "test": "tests.test_cli.SessionTest.test_use_persists_the_active_project", "type": "test_finish"}
running tests.test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_start"}
passed tests.test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure (0.438s)
FORGEL_TEST_EVENT {"duration": 0.437752, "status": "passed", "test": "tests.test_cli.StructuredErrorTest.test_ok_false_with_exit_zero_is_a_failure", "type": "test_finish"}
running tests.test_cli.StructuredErrorTest.test_string_error_is_carried_through
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StructuredErrorTest.test_string_error_is_carried_through", "type": "test_start"}
passed tests.test_cli.StructuredErrorTest.test_string_error_is_carried_through (0.444s)
FORGEL_TEST_EVENT {"duration": 0.443786, "status": "passed", "test": "tests.test_cli.StructuredErrorTest.test_string_error_is_carried_through", "type": "test_finish"}
running tests.test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object", "type": "test_start"}
passed tests.test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object (0.698s)
FORGEL_TEST_EVENT {"duration": 0.697837, "status": "passed", "test": "tests.test_cli.StructuredErrorTest.test_structured_fields_reach_the_json_object", "type": "test_finish"}
running tests.test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes", "type": "test_start"}
passed tests.test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes (0.458s)
FORGEL_TEST_EVENT {"duration": 0.457976, "status": "passed", "test": "tests.test_cli.StubContractTest.test_stub_accepts_the_calls_the_client_makes", "type": "test_finish"}
running tests.test_cli.StubContractTest.test_stub_rejects_a_missing_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StubContractTest.test_stub_rejects_a_missing_action", "type": "test_start"}
passed tests.test_cli.StubContractTest.test_stub_rejects_a_missing_action (0.458s)
FORGEL_TEST_EVENT {"duration": 0.457676, "status": "passed", "test": "tests.test_cli.StubContractTest.test_stub_rejects_a_missing_action", "type": "test_finish"}
running tests.test_cli.StubContractTest.test_stub_rejects_an_unknown_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StubContractTest.test_stub_rejects_an_unknown_action", "type": "test_start"}
passed tests.test_cli.StubContractTest.test_stub_rejects_an_unknown_action (0.406s)
FORGEL_TEST_EVENT {"duration": 0.40628, "status": "passed", "test": "tests.test_cli.StubContractTest.test_stub_rejects_an_unknown_action", "type": "test_finish"}
running tests.test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send", "type": "test_start"}
passed tests.test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send (0.458s)
FORGEL_TEST_EVENT {"duration": 0.458413, "status": "passed", "test": "tests.test_cli.StubContractTest.test_stub_rejects_the_unknown_options_the_client_must_not_send", "type": "test_finish"}
running tests.test_cli.TaskLookupTest.test_ambiguous_task_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_ambiguous_task_is_an_error", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.432806, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_ambiguous_task_is_an_error", "type": "test_finish"}
passed tests.test_cli.TaskLookupTest.test_ambiguous_task_is_an_error (0.433s)
running tests.test_cli.TaskLookupTest.test_only_top_level_entries_are_matched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_only_top_level_entries_are_matched", "type": "test_start"}
passed tests.test_cli.TaskLookupTest.test_only_top_level_entries_are_matched (0.412s)
FORGEL_TEST_EVENT {"duration": 0.411997, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_only_top_level_entries_are_matched", "type": "test_finish"}
running tests.test_cli.TaskLookupTest.test_task_id_field_is_understood
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_task_id_field_is_understood", "type": "test_start"}
passed tests.test_cli.TaskLookupTest.test_task_id_field_is_understood (0.431s)
FORGEL_TEST_EVENT {"duration": 0.430597, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_task_id_field_is_understood", "type": "test_finish"}
running tests.test_cli.TaskLookupTest.test_task_shows_only_the_requested_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_task_shows_only_the_requested_task", "type": "test_start"}
passed tests.test_cli.TaskLookupTest.test_task_shows_only_the_requested_task (0.429s)
FORGEL_TEST_EVENT {"duration": 0.428538, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_task_shows_only_the_requested_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_cli.TaskLookupTest.test_unknown_task_is_reported", "type": "test_start"}
running tests.test_cli.TaskLookupTest.test_unknown_task_is_reported
passed tests.test_cli.TaskLookupTest.test_unknown_task_is_reported (0.510s)
FORGEL_TEST_EVENT {"duration": 0.509952, "status": "passed", "test": "tests.test_cli.TaskLookupTest.test_unknown_task_is_reported", "type": "test_finish"}
running tests.test_extras.FallbackParserTest.test_the_fallback_agrees_with_tomllib_on_the_sample
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.FallbackParserTest.test_the_fallback_agrees_with_tomllib_on_the_sample", "type": "test_start"}
passed tests.test_extras.FallbackParserTest.test_the_fallback_agrees_with_tomllib_on_the_sample (0.107s)
FORGEL_TEST_EVENT {"duration": 0.10669, "status": "passed", "test": "tests.test_extras.FallbackParserTest.test_the_fallback_agrees_with_tomllib_on_the_sample", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.FallbackParserTest.test_the_fallback_declares_no_build_requirement", "type": "test_start"}
running tests.test_extras.FallbackParserTest.test_the_fallback_declares_no_build_requirement
passed tests.test_extras.FallbackParserTest.test_the_fallback_declares_no_build_requirement (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102971, "status": "passed", "test": "tests.test_extras.FallbackParserTest.test_the_fallback_declares_no_build_requirement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.FallbackParserTest.test_the_fallback_handles_comments_and_quote_styles", "type": "test_start"}
running tests.test_extras.FallbackParserTest.test_the_fallback_handles_comments_and_quote_styles
passed tests.test_extras.FallbackParserTest.test_the_fallback_handles_comments_and_quote_styles (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102617, "status": "passed", "test": "tests.test_extras.FallbackParserTest.test_the_fallback_handles_comments_and_quote_styles", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.FallbackParserTest.test_the_fallback_handles_the_empty_table", "type": "test_start"}
running tests.test_extras.FallbackParserTest.test_the_fallback_handles_the_empty_table
passed tests.test_extras.FallbackParserTest.test_the_fallback_handles_the_empty_table (0.108s)
running tests.test_extras.FallbackParserTest.test_the_fallback_metadata_is_byte_identical
FORGEL_TEST_EVENT {"duration": 0.108338, "status": "passed", "test": "tests.test_extras.FallbackParserTest.test_the_fallback_handles_the_empty_table", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.FallbackParserTest.test_the_fallback_metadata_is_byte_identical", "type": "test_start"}
passed tests.test_extras.FallbackParserTest.test_the_fallback_metadata_is_byte_identical (0.110s)
FORGEL_TEST_EVENT {"duration": 0.110101, "status": "passed", "test": "tests.test_extras.FallbackParserTest.test_the_fallback_metadata_is_byte_identical", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.FallbackParserTest.test_the_fallback_returns_the_real_table", "type": "test_start"}
running tests.test_extras.FallbackParserTest.test_the_fallback_returns_the_real_table
passed tests.test_extras.FallbackParserTest.test_the_fallback_returns_the_real_table (0.120s)
FORGEL_TEST_EVENT {"duration": 0.119882, "status": "passed", "test": "tests.test_extras.FallbackParserTest.test_the_fallback_returns_the_real_table", "type": "test_finish"}
running tests.test_extras.OfflineExtraInstallTest.test_offline_install_exits_zero
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.OfflineExtraInstallTest.test_offline_install_exits_zero", "type": "test_start"}
passed tests.test_extras.OfflineExtraInstallTest.test_offline_install_exits_zero (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000193, "status": "passed", "test": "tests.test_extras.OfflineExtraInstallTest.test_offline_install_exits_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.OfflineExtraInstallTest.test_offline_install_metadata_declares_the_extra", "type": "test_start"}
running tests.test_extras.OfflineExtraInstallTest.test_offline_install_metadata_declares_the_extra
passed tests.test_extras.OfflineExtraInstallTest.test_offline_install_metadata_declares_the_extra (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001704, "status": "passed", "test": "tests.test_extras.OfflineExtraInstallTest.test_offline_install_metadata_declares_the_extra", "type": "test_finish"}
running tests.test_extras.PyprojectExtrasTest.test_pyproject_declares_exactly_one_extra_named_test
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.PyprojectExtrasTest.test_pyproject_declares_exactly_one_extra_named_test", "type": "test_start"}
passed tests.test_extras.PyprojectExtrasTest.test_pyproject_declares_exactly_one_extra_named_test (0.001s)
running tests.test_extras.PyprojectExtrasTest.test_the_backend_does_not_restate_the_requirement
FORGEL_TEST_EVENT {"duration": 0.000569, "status": "passed", "test": "tests.test_extras.PyprojectExtrasTest.test_pyproject_declares_exactly_one_extra_named_test", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.PyprojectExtrasTest.test_the_backend_does_not_restate_the_requirement", "type": "test_start"}
passed tests.test_extras.PyprojectExtrasTest.test_the_backend_does_not_restate_the_requirement (0.001s)
running tests.test_extras.PyprojectExtrasTest.test_the_extra_declares_one_requirement
FORGEL_TEST_EVENT {"duration": 0.000557, "status": "passed", "test": "tests.test_extras.PyprojectExtrasTest.test_the_backend_does_not_restate_the_requirement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.PyprojectExtrasTest.test_the_extra_declares_one_requirement", "type": "test_start"}
passed tests.test_extras.PyprojectExtrasTest.test_the_extra_declares_one_requirement (0.000s)
running tests.test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library
FORGEL_TEST_EVENT {"duration": 0.000365, "status": "passed", "test": "tests.test_extras.PyprojectExtrasTest.test_the_extra_declares_one_requirement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library", "type": "test_start"}
passed tests.test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002154, "status": "passed", "test": "tests.test_extras.PyprojectExtrasTest.test_the_only_runtime_dependency_is_the_daemon_client_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.PyprojectExtrasTest.test_the_requirement_is_pytest_with_a_lower_bound_only", "type": "test_start"}
running tests.test_extras.PyprojectExtrasTest.test_the_requirement_is_pytest_with_a_lower_bound_only
passed tests.test_extras.PyprojectExtrasTest.test_the_requirement_is_pytest_with_a_lower_bound_only (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00052, "status": "passed", "test": "tests.test_extras.PyprojectExtrasTest.test_the_requirement_is_pytest_with_a_lower_bound_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.SdistExtrasTest.test_sdist_pkg_info_matches_the_wheel_metadata", "type": "test_start"}
running tests.test_extras.SdistExtrasTest.test_sdist_pkg_info_matches_the_wheel_metadata
passed tests.test_extras.SdistExtrasTest.test_sdist_pkg_info_matches_the_wheel_metadata (0.295s)
FORGEL_TEST_EVENT {"duration": 0.294617, "status": "passed", "test": "tests.test_extras.SdistExtrasTest.test_sdist_pkg_info_matches_the_wheel_metadata", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_metadata", "type": "test_start"}
running tests.test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_metadata
passed tests.test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_metadata (0.169s)
FORGEL_TEST_EVENT {"duration": 0.169438, "status": "passed", "test": "tests.test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_metadata", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_sdist", "type": "test_start"}
running tests.test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_sdist
passed tests.test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_sdist (0.276s)
FORGEL_TEST_EVENT {"duration": 0.27582, "status": "passed", "test": "tests.test_extras.SingleSourceTest.test_single_source_rewriting_the_table_changes_the_sdist", "type": "test_finish"}
running tests.test_extras.WheelExtrasTest.test_no_drift_between_pyproject_and_wheel_metadata
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.WheelExtrasTest.test_no_drift_between_pyproject_and_wheel_metadata", "type": "test_start"}
passed tests.test_extras.WheelExtrasTest.test_no_drift_between_pyproject_and_wheel_metadata (0.171s)
FORGEL_TEST_EVENT {"duration": 0.170809, "status": "passed", "test": "tests.test_extras.WheelExtrasTest.test_no_drift_between_pyproject_and_wheel_metadata", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.WheelExtrasTest.test_prepared_metadata_matches_the_wheel", "type": "test_start"}
running tests.test_extras.WheelExtrasTest.test_prepared_metadata_matches_the_wheel
passed tests.test_extras.WheelExtrasTest.test_prepared_metadata_matches_the_wheel (0.170s)
running tests.test_extras.WheelExtrasTest.test_the_build_needs_no_requirements
FORGEL_TEST_EVENT {"duration": 0.169939, "status": "passed", "test": "tests.test_extras.WheelExtrasTest.test_prepared_metadata_matches_the_wheel", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.WheelExtrasTest.test_the_build_needs_no_requirements", "type": "test_start"}
passed tests.test_extras.WheelExtrasTest.test_the_build_needs_no_requirements (0.124s)
FORGEL_TEST_EVENT {"duration": 0.124418, "status": "passed", "test": "tests.test_extras.WheelExtrasTest.test_the_build_needs_no_requirements", "type": "test_finish"}
running tests.test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency", "type": "test_start"}
passed tests.test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency (0.160s)
FORGEL_TEST_EVENT {"duration": 0.160093, "status": "passed", "test": "tests.test_extras.WheelExtrasTest.test_wheel_metadata_declares_the_one_runtime_dependency", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.WheelExtrasTest.test_wheel_metadata_provides_the_test_extra", "type": "test_start"}
running tests.test_extras.WheelExtrasTest.test_wheel_metadata_provides_the_test_extra
passed tests.test_extras.WheelExtrasTest.test_wheel_metadata_provides_the_test_extra (0.163s)
FORGEL_TEST_EVENT {"duration": 0.162516, "status": "passed", "test": "tests.test_extras.WheelExtrasTest.test_wheel_metadata_provides_the_test_extra", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.WheelExtrasTest.test_wheel_metadata_requires_pytest_behind_the_marker", "type": "test_start"}
running tests.test_extras.WheelExtrasTest.test_wheel_metadata_requires_pytest_behind_the_marker
passed tests.test_extras.WheelExtrasTest.test_wheel_metadata_requires_pytest_behind_the_marker (0.170s)
FORGEL_TEST_EVENT {"duration": 0.169878, "status": "passed", "test": "tests.test_extras.WheelExtrasTest.test_wheel_metadata_requires_pytest_behind_the_marker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_extras.WheelExtrasTest.test_wheel_requirement_equals_the_pyproject_requirement", "type": "test_start"}
running tests.test_extras.WheelExtrasTest.test_wheel_requirement_equals_the_pyproject_requirement
passed tests.test_extras.WheelExtrasTest.test_wheel_requirement_equals_the_pyproject_requirement (0.164s)
FORGEL_TEST_EVENT {"duration": 0.164112, "status": "passed", "test": "tests.test_extras.WheelExtrasTest.test_wheel_requirement_equals_the_pyproject_requirement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTest.test_backend_needs_no_build_requirements", "type": "test_start"}
running tests.test_packaging.BuildBackendTest.test_backend_needs_no_build_requirements
passed tests.test_packaging.BuildBackendTest.test_backend_needs_no_build_requirements (0.123s)
FORGEL_TEST_EVENT {"duration": 0.122654, "status": "passed", "test": "tests.test_packaging.BuildBackendTest.test_backend_needs_no_build_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTest.test_metadata_names_the_project_and_the_license", "type": "test_start"}
running tests.test_packaging.BuildBackendTest.test_metadata_names_the_project_and_the_license
passed tests.test_packaging.BuildBackendTest.test_metadata_names_the_project_and_the_license (0.121s)
FORGEL_TEST_EVENT {"duration": 0.12141, "status": "passed", "test": "tests.test_packaging.BuildBackendTest.test_metadata_names_the_project_and_the_license", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTest.test_sdist_and_wheel_contents", "type": "test_start"}
running tests.test_packaging.BuildBackendTest.test_sdist_and_wheel_contents
FORGEL_TEST_EVENT {"duration": 0.301445, "status": "passed", "test": "tests.test_packaging.BuildBackendTest.test_sdist_and_wheel_contents", "type": "test_finish"}
passed tests.test_packaging.BuildBackendTest.test_sdist_and_wheel_contents (0.301s)
running tests.test_packaging.BuildBackendTest.test_sdist_is_pep625_shaped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTest.test_sdist_is_pep625_shaped", "type": "test_start"}
passed tests.test_packaging.BuildBackendTest.test_sdist_is_pep625_shaped (0.260s)
FORGEL_TEST_EVENT {"duration": 0.259661, "status": "passed", "test": "tests.test_packaging.BuildBackendTest.test_sdist_is_pep625_shaped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTest.test_sdist_pkg_info_names_the_version", "type": "test_start"}
running tests.test_packaging.BuildBackendTest.test_sdist_pkg_info_names_the_version
passed tests.test_packaging.BuildBackendTest.test_sdist_pkg_info_names_the_version (0.241s)
running tests.test_packaging.BuildBackendTest.test_wheel_carries_subpackages_and_package_data
FORGEL_TEST_EVENT {"duration": 0.240593, "status": "passed", "test": "tests.test_packaging.BuildBackendTest.test_sdist_pkg_info_names_the_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTest.test_wheel_carries_subpackages_and_package_data", "type": "test_start"}
passed tests.test_packaging.BuildBackendTest.test_wheel_carries_subpackages_and_package_data (0.147s)
FORGEL_TEST_EVENT {"duration": 0.147452, "status": "passed", "test": "tests.test_packaging.BuildBackendTest.test_wheel_carries_subpackages_and_package_data", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTest.test_wheel_contains_the_client_and_the_console_script", "type": "test_start"}
running tests.test_packaging.BuildBackendTest.test_wheel_contains_the_client_and_the_console_script
passed tests.test_packaging.BuildBackendTest.test_wheel_contains_the_client_and_the_console_script (0.152s)
FORGEL_TEST_EVENT {"duration": 0.15168, "status": "passed", "test": "tests.test_packaging.BuildBackendTest.test_wheel_contains_the_client_and_the_console_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.PyprojectTest.test_pyproject_declares_the_in_tree_backend", "type": "test_start"}
running tests.test_packaging.PyprojectTest.test_pyproject_declares_the_in_tree_backend
passed tests.test_packaging.PyprojectTest.test_pyproject_declares_the_in_tree_backend (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00021, "status": "passed", "test": "tests.test_packaging.PyprojectTest.test_pyproject_declares_the_in_tree_backend", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.VersionSourceTest.test_backend_reads_the_package_version", "type": "test_start"}
running tests.test_packaging.VersionSourceTest.test_backend_reads_the_package_version
passed tests.test_packaging.VersionSourceTest.test_backend_reads_the_package_version (0.111s)
FORGEL_TEST_EVENT {"duration": 0.111138, "status": "passed", "test": "tests.test_packaging.VersionSourceTest.test_backend_reads_the_package_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.VersionSourceTest.test_built_metadata_matches_the_package_version", "type": "test_start"}
running tests.test_packaging.VersionSourceTest.test_built_metadata_matches_the_package_version
passed tests.test_packaging.VersionSourceTest.test_built_metadata_matches_the_package_version (0.125s)
running tests.test_packaging.VersionSourceTest.test_pyproject_does_not_duplicate_the_version
FORGEL_TEST_EVENT {"duration": 0.124642, "status": "passed", "test": "tests.test_packaging.VersionSourceTest.test_built_metadata_matches_the_package_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.VersionSourceTest.test_pyproject_does_not_duplicate_the_version", "type": "test_start"}
passed tests.test_packaging.VersionSourceTest.test_pyproject_does_not_duplicate_the_version (0.129s)
FORGEL_TEST_EVENT {"duration": 0.129405, "status": "passed", "test": "tests.test_packaging.VersionSourceTest.test_pyproject_does_not_duplicate_the_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.VersionSourceTest.test_version_option_matches_built_metadata", "type": "test_start"}
running tests.test_packaging.VersionSourceTest.test_version_option_matches_built_metadata
passed tests.test_packaging.VersionSourceTest.test_version_option_matches_built_metadata (0.153s)
FORGEL_TEST_EVENT {"duration": 0.153114, "status": "passed", "test": "tests.test_packaging.VersionSourceTest.test_version_option_matches_built_metadata", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.VersionSourceTest.test_version_option_prints_the_single_source", "type": "test_start"}
running tests.test_packaging.VersionSourceTest.test_version_option_prints_the_single_source
passed tests.test_packaging.VersionSourceTest.test_version_option_prints_the_single_source (0.103s)
FORGEL_TEST_EVENT {"duration": 0.103427, "status": "passed", "test": "tests.test_packaging.VersionSourceTest.test_version_option_prints_the_single_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.VersionSourceTest.test_wheel_metadata_version_matches_the_version_option", "type": "test_start"}
running tests.test_packaging.VersionSourceTest.test_wheel_metadata_version_matches_the_version_option
passed tests.test_packaging.VersionSourceTest.test_wheel_metadata_version_matches_the_version_option (0.149s)
FORGEL_TEST_EVENT {"duration": 0.14944, "status": "passed", "test": "tests.test_packaging.VersionSourceTest.test_wheel_metadata_version_matches_the_version_option", "type": "test_finish"}

----------------------------------------------------------------------
Ran 132 tests in 37.374s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 132, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
