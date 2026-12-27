# Task QA: Measure Forgel Code typing latency in the real terminal and fail on regression

- Task: `20261227143232_measure-forgel-code-typing-latency-in-th`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2026-12-27T15:15:39+00:00

## Checks

- environment e2e: fail (exit 1) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=typing python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [Users/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-k4l677wc/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.1.0 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-k4l677wc/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-k4l677wc/client/bin/forgel-code, which reports forgel-code 0.15.0-alpha.1 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.15.0-alpha.1' and the engine running in this stack reports '0.22.0']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-24b9b7d5", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-24b9b7d5) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-24b9b7d5", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-24b9b7d5', expected 'terminal-e2e-24b9b7d5']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [e, 'kind': 'daemon', 'text': 'Daemon is running (pid 7082, engine 0.22.0). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 7082, 'host': 'Mac-mini.local', 'version': '0.22.0', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 7082, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::typing ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::typing", "type": "test_start"}
PASS typing: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-k4l677wc before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS session: the installed client draws its prompt on the terminal [e: ready for the next message release: unknown in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS typing: the whole message is echoed and nothing above it is rewritten [prompt rows show '0103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingLatencyProbe │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘'; the rows above the input line are the same as the ones the terminal already had]
PASS typing: a typed character is on the screen at once [the first keystroke 'T' was measured at 0.0 ms (bound 100.0 ms)]
PASS typing: the character typed last is not delayed [the last keystroke 'e' was measured at 0.0 ms (bound 100.0 ms)]
PASS typing latency: the scripted answer starts arriving progressively on the terminal [rives in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
FAIL typing: the scenario could be exercised on the real terminal [the scenario could not be exercised: GateError: typing: the input window did not become empty while the answer was arriving progressively]
PASS typing: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS typing: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [etwork access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 7122, 'host': 'Mac-mini.local', 'version': '0.22.0', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 7122, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 7122, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS typing: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS typing: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :21481; still running: none]
SCENARIO run_client_terminal_e2e.py::typing ... failed in 16.064s
FORGEL_TEST_EVENT {"duration": 16.063945, "status": "failed", "test": "run_client_terminal_e2e.py::typing", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 1 of 1 scenario(s) and reported the finished outcome of 1; missing: none]
PASS state reset: the run stays within its duration budget and the reset between scenarios is not its dominant cost [the 1 scenario(s) ran in 16.1s of the 1800s budget and the state reset between them took 1.01s (limit 4.02s)]
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
FAIL client terminal e2e is red: typing: the scenario could be exercised on the real terminal
FORGEL_TEST_EVENT {"failed": 1, "passed": 0, "skipped": 0, "status": "failed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_typing_latency tests.test_client_terminal_gate
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_typing_latency.BoundTest.test_a_character_at_the_bound_passes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_a_character_at_the_bound_passes", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_a_character_at_the_bound_passes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_a_character_beyond_the_bound_fails", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_a_character_beyond_the_bound_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_a_character_just_inside_the_bound_passes", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_a_character_just_inside_the_bound_passes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_no_older_looser_bound_is_accepted", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000138, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_no_older_looser_bound_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_the_bound_is_one_hundred_milliseconds", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_the_bound_is_one_hundred_milliseconds", "type": "test_finish"}
passed tests.test_typing_latency.BoundTest.test_a_character_at_the_bound_passes (0.000s)
running tests.test_typing_latency.BoundTest.test_a_character_beyond_the_bound_fails
passed tests.test_typing_latency.BoundTest.test_a_character_beyond_the_bound_fails (0.000s)
running tests.test_typing_latency.BoundTest.test_a_character_just_inside_the_bound_passes
passed tests.test_typing_latency.BoundTest.test_a_character_just_inside_the_bound_passes (0.000s)
running tests.test_typing_latency.BoundTest.test_no_older_looser_bound_is_accepted
passed tests.test_typing_latency.BoundTest.test_no_older_looser_bound_is_accepted (0.000s)
running tests.test_typing_latency.BoundTest.test_the_bound_is_one_hundred_milliseconds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_condition_with_no_measured_keystroke_is_not_ok", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_condition_with_no_measured_keystroke_is_not_ok", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_failing_verdict_carries_the_value_condition_and_keystroke", "type": "test_start"}
passed tests.test_typing_latency.BoundTest.test_the_bound_is_one_hundred_milliseconds (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_a_condition_with_no_measured_keystroke_is_not_ok
FORGEL_TEST_EVENT {"duration": 0.000135, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_failing_verdict_carries_the_value_condition_and_keystroke", "type": "test_finish"}
passed tests.test_typing_latency.ConditionVerdictTest.test_a_condition_with_no_measured_keystroke_is_not_ok (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_a_failing_verdict_carries_the_value_condition_and_keystroke
passed tests.test_typing_latency.ConditionVerdictTest.test_a_failing_verdict_carries_the_value_condition_and_keystroke (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_a_missing_or_unverifiable_keystroke_fails_the_condition
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_missing_or_unverifiable_keystroke_fails_the_condition", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000151, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_missing_or_unverifiable_keystroke_fails_the_condition", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_every_keystroke_is_reported_and_the_slowest_is_named", "type": "test_start"}
passed tests.test_typing_latency.ConditionVerdictTest.test_a_missing_or_unverifiable_keystroke_fails_the_condition (0.000s)
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_every_keystroke_is_reported_and_the_slowest_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_the_boundary_holds_on_both_sides_of_the_verdict", "type": "test_start"}
running tests.test_typing_latency.ConditionVerdictTest.test_every_keystroke_is_reported_and_the_slowest_is_named
passed tests.test_typing_latency.ConditionVerdictTest.test_every_keystroke_is_reported_and_the_slowest_is_named (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_the_boundary_holds_on_both_sides_of_the_verdict
passed tests.test_typing_latency.ConditionVerdictTest.test_the_boundary_holds_on_both_sides_of_the_verdict (0.000s)
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_the_boundary_holds_on_both_sides_of_the_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_the_slowest_measured_keystroke_is_the_largest_value", "type": "test_start"}
running tests.test_typing_latency.ConditionVerdictTest.test_the_slowest_measured_keystroke_is_the_largest_value
passed tests.test_typing_latency.ConditionVerdictTest.test_the_slowest_measured_keystroke_is_the_largest_value (0.000s)
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_the_slowest_measured_keystroke_is_the_largest_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ElapsedTimeTest.test_only_the_deciding_observations_cost_is_recorded", "type": "test_start"}
running tests.test_typing_latency.ElapsedTimeTest.test_only_the_deciding_observations_cost_is_recorded
passed tests.test_typing_latency.ElapsedTimeTest.test_only_the_deciding_observations_cost_is_recorded (0.000s)
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_typing_latency.ElapsedTimeTest.test_only_the_deciding_observations_cost_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ElapsedTimeTest.test_the_latency_runs_from_the_key_event_to_the_observation_start", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.9e-05, "status": "passed", "test": "tests.test_typing_latency.ElapsedTimeTest.test_the_latency_runs_from_the_key_event_to_the_observation_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.MissingCharacterTest.test_a_character_that_never_appears_is_reported_failed", "type": "test_start"}
running tests.test_typing_latency.ElapsedTimeTest.test_the_latency_runs_from_the_key_event_to_the_observation_start
passed tests.test_typing_latency.ElapsedTimeTest.test_the_latency_runs_from_the_key_event_to_the_observation_start (0.000s)
running tests.test_typing_latency.MissingCharacterTest.test_a_character_that_never_appears_is_reported_failed
passed tests.test_typing_latency.MissingCharacterTest.test_a_character_that_never_appears_is_reported_failed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000198, "status": "passed", "test": "tests.test_typing_latency.MissingCharacterTest.test_a_character_that_never_appears_is_reported_failed", "type": "test_finish"}
running tests.test_typing_latency.ObservationCostTest.test_a_coarse_intermediate_observation_makes_the_measurement_unverifiable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ObservationCostTest.test_a_coarse_intermediate_observation_makes_the_measurement_unverifiable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000106, "status": "passed", "test": "tests.test_typing_latency.ObservationCostTest.test_a_coarse_intermediate_observation_makes_the_measurement_unverifiable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ObservationCostTest.test_a_slow_reading_does_not_add_its_duration_to_the_value", "type": "test_start"}
passed tests.test_typing_latency.ObservationCostTest.test_a_coarse_intermediate_observation_makes_the_measurement_unverifiable (0.000s)
running tests.test_typing_latency.ObservationCostTest.test_a_slow_reading_does_not_add_its_duration_to_the_value
passed tests.test_typing_latency.ObservationCostTest.test_a_slow_reading_does_not_add_its_duration_to_the_value (0.000s)
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "tests.test_typing_latency.ObservationCostTest.test_a_slow_reading_does_not_add_its_duration_to_the_value", "type": "test_finish"}
running tests.test_typing_latency.ObservationCostTest.test_an_observation_inside_the_resolution_is_not_unverifiable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ObservationCostTest.test_an_observation_inside_the_resolution_is_not_unverifiable", "type": "test_start"}
passed tests.test_typing_latency.ObservationCostTest.test_an_observation_inside_the_resolution_is_not_unverifiable (0.000s)
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_typing_latency.ObservationCostTest.test_an_observation_inside_the_resolution_is_not_unverifiable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ObservationCostTest.test_an_observation_too_coarse_to_resolve_the_bound_fails_as_unverifiable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_typing_latency.ObservationCostTest.test_an_observation_too_coarse_to_resolve_the_bound_fails_as_unverifiable", "type": "test_finish"}
running tests.test_typing_latency.ObservationCostTest.test_an_observation_too_coarse_to_resolve_the_bound_fails_as_unverifiable
passed tests.test_typing_latency.ObservationCostTest.test_an_observation_too_coarse_to_resolve_the_bound_fails_as_unverifiable (0.000s)
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001028, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_finish"}
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000558, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_finish"}
running tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000168, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_finish"}
running tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_start"}
passed tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000116, "status": "passed", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_finish"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000162, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_finish"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00022, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_start"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read (0.000s)
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_finish"}
running tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_start"}
passed tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository (0.265s)
FORGEL_TEST_EVENT {"duration": 0.265115, "status": "passed", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_finish"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000171, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_finish"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal (0.000s)
running tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000107, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_start"}
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named (0.001s)
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named
FORGEL_TEST_EVENT {"duration": 0.001038, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_start"}
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000255, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_start"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared (0.242s)
FORGEL_TEST_EVENT {"duration": 0.242348, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_finish"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_start"}
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children (0.295s)
FORGEL_TEST_EVENT {"duration": 0.295084, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_finish"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough (0.000s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining
FORGEL_TEST_EVENT {"duration": 0.000399, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining (0.000s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
FORGEL_TEST_EVENT {"duration": 0.000383, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.002s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is
FORGEL_TEST_EVENT {"duration": 0.002307, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001762, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_finish"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
running tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals
passed tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007206, "status": "passed", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000135, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_start"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears (0.000s)
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly (0.205s)
FORGEL_TEST_EVENT {"duration": 0.204621, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_finish"}

----------------------------------------------------------------------
Ran 44 tests in 1.029s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 44, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
