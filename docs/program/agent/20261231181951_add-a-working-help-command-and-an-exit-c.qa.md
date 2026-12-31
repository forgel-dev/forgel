# Task QA: Add a working help command and an exit command to Forgel Code

- Task: `20261231181951_add-a-working-help-command-and-an-exit-c`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-31T21:10:16+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=slash,command,hand_typed python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [ers/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-9kxz32gs/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.3.0a1 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-9kxz32gs/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-9kxz32gs/client/bin/forgel-code, which reports forgel-code 0.18.0-alpha.1 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.18.0-alpha.1' and the engine running in this stack reports '0.27.0-alpha.3']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-407d42a4", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-407d42a4) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-407d42a4", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-407d42a4', expected 'terminal-e2e-407d42a4']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [, 'text': 'Daemon is running (pid 24957, engine 0.27.0-alpha.3). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 24957, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.3', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 24957, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::slash ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::slash", "type": "test_start"}
PASS slash: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-9kxz32gs before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS session: the installed client draws its prompt on the terminal [rom the startup folder) state: ready for the next message release: unknown completed 4, last: 20260101000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS slash: a slash opens a visible list of the engine's commands and never offers the free-text entry point [expected the entries pause, plan, resume, status, task, tasks, use and no free-text entry; the list shows: ❯ pause | plan | resume | status | task | tasks | use]
PASS slash: typing a prefix narrows the list to the command it begins [expected only 'resume' after typing 'res'; the list shows: ❯ resume]
PASS slash: accepting the highlighted suggestion runs that engine command and the owner sees its answer [Daemon resumed for project terminal e2e. state: ready for the next message completed 4, last: 20260101000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS slash: the arrows move the highlight through the list and Enter runs the highlighted entry [e answer arrives as it is written completed 4, last: 20260101000104_tern-task tern … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS slash: a prefix that matches no command shows no entry and Enter sends nothing, leaving the text in the window [e runtime · stage intake and control completed 4, last: 20260101000104_tern-task tern no command begins with this text ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /zzz │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS slash: dismissing the list keeps what the owner typed and leaves no list row behind [sage • run the command resume done runtime · stage intake and control completed 4, last: 20260101000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> /zzz │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS slash: a failing forwarded command is reported as a failure with the daemon's stated reason rather than as an unreadable answer [send the reques t again. state: ready for the next message the work failed completed 4, last: 20260101000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS slash: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS slash: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 24993, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.3', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 24993, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 24993, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS slash: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS slash: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :18524; still running: none]
SCENARIO run_client_terminal_e2e.py::slash ... passed in 50.777s
SCENARIO run_client_terminal_e2e.py::command ... started
FORGEL_TEST_EVENT {"duration": 50.777476, "status": "passed", "test": "run_client_terminal_e2e.py::slash", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::command", "type": "test_start"}
PASS command: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-9kxz32gs before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS command: a command typed at the prompt is carried out [t message • run the command resume done runtime · stage intake and control completed 4, last: 20260101000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS command: resume after picking a project through the client continues that project's session [t message • run the command resume done runtime · stage intake and control completed 4, last: 20260101000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS command: the picked project stays the engine's session after resuming [expected the engine's session to continue 'terminal-e2e-407d42a4'; it holds 'terminal-e2e-407d42a4']
PASS command: the session is usable again after a command [the prompt is back: 01000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS command: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS command: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 25731, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.3', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 25731, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 25731, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS command: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS command: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :18525; still running: none]
SCENARIO run_client_terminal_e2e.py::command ... passed in 5.944s
FORGEL_TEST_EVENT {"duration": 5.943664, "status": "passed", "test": "run_client_terminal_e2e.py::command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::hand_typed", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::hand_typed ... started
PASS hand_typed: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-9kxz32gs before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS hand-typed command: the command typed by hand stays in the input window with no suggestion list open [expected '/resume' to stay in the input window and no list row to remain; the rows above the input are: none]
PASS hand-typed command: the command typed by hand runs on the engine and its answer appears [• handle the owner message /resume done runtime · stage intake and control completed 4, last: 20260101000104_tern-task tern ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS hand_typed: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS hand_typed: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 25889, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.3', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 25889, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 25889, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS hand_typed: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS hand_typed: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :18526; still running: none]
SCENARIO run_client_terminal_e2e.py::hand_typed ... passed in 9.195s
FORGEL_TEST_EVENT {"duration": 9.19485, "status": "passed", "test": "run_client_terminal_e2e.py::hand_typed", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 3 of 3 scenario(s) and reported the finished outcome of 3; missing: none]
PASS state reset: the run stays within its duration budget and the reset between scenarios is not its dominant cost [the 3 scenario(s) ran in 65.9s of the 1800s budget and the state reset between them took 3.35s (limit 16.48s)]
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
PASS client terminal e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 3, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_session_commands
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_session_commands.CommandEntryTest.test_help_and_exit_leave_the_offered_command_list_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.CommandEntryTest.test_help_and_exit_leave_the_offered_command_list_alone", "type": "test_start"}
passed tests.test_session_commands.CommandEntryTest.test_help_and_exit_leave_the_offered_command_list_alone (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053357, "status": "passed", "test": "tests.test_session_commands.CommandEntryTest.test_help_and_exit_leave_the_offered_command_list_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.CommandEntryTest.test_the_suggestions_and_a_forwarded_command_are_unchanged", "type": "test_start"}
running tests.test_session_commands.CommandEntryTest.test_the_suggestions_and_a_forwarded_command_are_unchanged
passed tests.test_session_commands.CommandEntryTest.test_the_suggestions_and_a_forwarded_command_are_unchanged (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069859, "status": "passed", "test": "tests.test_session_commands.CommandEntryTest.test_the_suggestions_and_a_forwarded_command_are_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.ExitCommandTest.test_every_session_ending_word_still_ends_the_session", "type": "test_start"}
running tests.test_session_commands.ExitCommandTest.test_every_session_ending_word_still_ends_the_session
passed tests.test_session_commands.ExitCommandTest.test_every_session_ending_word_still_ends_the_session (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052563, "status": "passed", "test": "tests.test_session_commands.ExitCommandTest.test_every_session_ending_word_still_ends_the_session", "type": "test_finish"}
running tests.test_session_commands.ExitCommandTest.test_exit_asks_nothing_of_the_engine_in_every_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.ExitCommandTest.test_exit_asks_nothing_of_the_engine_in_every_state", "type": "test_start"}
passed tests.test_session_commands.ExitCommandTest.test_exit_asks_nothing_of_the_engine_in_every_state (0.052s)
running tests.test_session_commands.ExitCommandTest.test_exit_ends_the_session_and_sends_nothing
FORGEL_TEST_EVENT {"duration": 0.052405, "status": "passed", "test": "tests.test_session_commands.ExitCommandTest.test_exit_asks_nothing_of_the_engine_in_every_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.ExitCommandTest.test_exit_ends_the_session_and_sends_nothing", "type": "test_start"}
passed tests.test_session_commands.ExitCommandTest.test_exit_ends_the_session_and_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053428, "status": "passed", "test": "tests.test_session_commands.ExitCommandTest.test_exit_ends_the_session_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.ExitCommandTest.test_exit_ends_the_session_while_a_request_is_in_flight", "type": "test_start"}
running tests.test_session_commands.ExitCommandTest.test_exit_ends_the_session_while_a_request_is_in_flight
passed tests.test_session_commands.ExitCommandTest.test_exit_ends_the_session_while_a_request_is_in_flight (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071266, "status": "passed", "test": "tests.test_session_commands.ExitCommandTest.test_exit_ends_the_session_while_a_request_is_in_flight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.ExitCommandTest.test_exit_ignores_surrounding_whitespace", "type": "test_start"}
running tests.test_session_commands.ExitCommandTest.test_exit_ignores_surrounding_whitespace
passed tests.test_session_commands.ExitCommandTest.test_exit_ignores_surrounding_whitespace (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052636, "status": "passed", "test": "tests.test_session_commands.ExitCommandTest.test_exit_ignores_surrounding_whitespace", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.HelpCommandTest.test_help_asks_nothing_of_the_engine_in_every_state", "type": "test_start"}
running tests.test_session_commands.HelpCommandTest.test_help_asks_nothing_of_the_engine_in_every_state
passed tests.test_session_commands.HelpCommandTest.test_help_asks_nothing_of_the_engine_in_every_state (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103626, "status": "passed", "test": "tests.test_session_commands.HelpCommandTest.test_help_asks_nothing_of_the_engine_in_every_state", "type": "test_finish"}
running tests.test_session_commands.HelpCommandTest.test_help_ignores_surrounding_whitespace
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.HelpCommandTest.test_help_ignores_surrounding_whitespace", "type": "test_start"}
passed tests.test_session_commands.HelpCommandTest.test_help_ignores_surrounding_whitespace (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052702, "status": "passed", "test": "tests.test_session_commands.HelpCommandTest.test_help_ignores_surrounding_whitespace", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.HelpCommandTest.test_help_writes_the_listing_into_the_session_output", "type": "test_start"}
running tests.test_session_commands.HelpCommandTest.test_help_writes_the_listing_into_the_session_output
passed tests.test_session_commands.HelpCommandTest.test_help_writes_the_listing_into_the_session_output (0.054s)
FORGEL_TEST_EVENT {"duration": 0.05351, "status": "passed", "test": "tests.test_session_commands.HelpCommandTest.test_help_writes_the_listing_into_the_session_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.HelpCommandTest.test_the_listing_speaks_the_language_of_the_session", "type": "test_start"}
running tests.test_session_commands.HelpCommandTest.test_the_listing_speaks_the_language_of_the_session
passed tests.test_session_commands.HelpCommandTest.test_the_listing_speaks_the_language_of_the_session (0.053s)
running tests.test_session_commands.ListingTest.test_every_entry_carries_a_syntax_and_a_description
FORGEL_TEST_EVENT {"duration": 0.053422, "status": "passed", "test": "tests.test_session_commands.HelpCommandTest.test_the_listing_speaks_the_language_of_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.ListingTest.test_every_entry_carries_a_syntax_and_a_description", "type": "test_start"}
passed tests.test_session_commands.ListingTest.test_every_entry_carries_a_syntax_and_a_description (0.000s)
running tests.test_session_commands.ListingTest.test_every_listed_command_is_one_the_session_carries_out
FORGEL_TEST_EVENT {"duration": 0.000222, "status": "passed", "test": "tests.test_session_commands.ListingTest.test_every_entry_carries_a_syntax_and_a_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.ListingTest.test_every_listed_command_is_one_the_session_carries_out", "type": "test_start"}
passed tests.test_session_commands.ListingTest.test_every_listed_command_is_one_the_session_carries_out (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000241, "status": "passed", "test": "tests.test_session_commands.ListingTest.test_every_listed_command_is_one_the_session_carries_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.ListingTest.test_the_listed_syntax_matches_how_each_command_is_invoked", "type": "test_start"}
running tests.test_session_commands.ListingTest.test_the_listed_syntax_matches_how_each_command_is_invoked
passed tests.test_session_commands.ListingTest.test_the_listed_syntax_matches_how_each_command_is_invoked (0.000s)
FORGEL_TEST_EVENT {"duration": 9.2e-05, "status": "passed", "test": "tests.test_session_commands.ListingTest.test_the_listed_syntax_matches_how_each_command_is_invoked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.ListingTest.test_the_listing_follows_the_session_language", "type": "test_start"}
running tests.test_session_commands.ListingTest.test_the_listing_follows_the_session_language
passed tests.test_session_commands.ListingTest.test_the_listing_follows_the_session_language (0.000s)
running tests.test_session_commands.ListingTest.test_the_listing_names_every_command_and_no_other
FORGEL_TEST_EVENT {"duration": 0.000143, "status": "passed", "test": "tests.test_session_commands.ListingTest.test_the_listing_follows_the_session_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_commands.ListingTest.test_the_listing_names_every_command_and_no_other", "type": "test_start"}
passed tests.test_session_commands.ListingTest.test_the_listing_names_every_command_and_no_other (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000211, "status": "passed", "test": "tests.test_session_commands.ListingTest.test_the_listing_names_every_command_and_no_other", "type": "test_finish"}

----------------------------------------------------------------------
Ran 16 tests in 0.671s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 16, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
