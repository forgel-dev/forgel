# Task QA: Measure Forgel Code typing latency in the real terminal and fail on regression

- Task: `20261227143232_measure-forgel-code-typing-latency-in-th`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-27T15:23:34+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=typing python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [Users/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-p0yi038b/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.1.0 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-p0yi038b/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-p0yi038b/client/bin/forgel-code, which reports forgel-code 0.15.0-alpha.1 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.15.0-alpha.1' and the engine running in this stack reports '0.22.0']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-60b4f5a8", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-60b4f5a8) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-60b4f5a8", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-60b4f5a8', expected 'terminal-e2e-60b4f5a8']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation ['kind': 'daemon', 'text': 'Daemon is running (pid 13859, engine 0.22.0). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 13859, 'host': 'Mac-mini.local', 'version': '0.22.0', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 13859, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::typing ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::typing", "type": "test_start"}
PASS typing: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-p0yi038b before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS session: the installed client draws its prompt on the terminal [e: ready for the next message release: unknown in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS typing: the whole message is echoed and nothing above it is rewritten [prompt rows show '0103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingLatencyProbe │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘'; the rows above the input line are the same as the ones the terminal already had]
PASS typing: a typed character is on the screen at once [the first keystroke 'T' was measured at 0.0 ms (bound 100.0 ms)]
PASS typing: the character typed last is not delayed [the last keystroke 'e' was measured at 0.0 ms (bound 100.0 ms)]
PASS typing latency: the scripted answer starts arriving progressively on the terminal [rives in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS typing latency: the answer kept arriving progressively on the terminal while the message was typed [260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingWhileStreaming │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS typing latency: the live work condition runs with a populated session on screen [, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: read_file app/fixture_notes/for_the_owner/written_for_the_activity_view/and_kept_… ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS typing latency: live work events arrived on the terminal while the message was typed [ess: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: search_files app ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingWhileWorkRuns │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS typing latency: every keystroke typed in the idle and settled condition appears within 100 ms [0.0 ms (observation 1.4 ms), #4 'w' 0.0 ms (observation 1.5 ms), #5 'L' 0.0 ms (observation 1.7 ms), #6 'i' 0.0 ms (observation 1.4 ms), #7 'v' 0.0 ms (observation 2.2 ms), #8 'e' 0.0 ms (observation 1.7 ms), #9 'W' 0.0 ms (observation 1.6 ms), #10 'o' 0.0 ms (observation 1.6 ms), #11 'r' 0.0 ms (observation 1.8 ms), #12 'k' 0.0 ms (observation 1.7 ms); every keystroke is within the 100.0 ms bound]
PASS typing latency: every keystroke typed in the answer arriving progressively condition appears within 100 ms [ (observation 2.5 ms), #12 'S' 0.0 ms (observation 1.6 ms), #13 't' 0.0 ms (observation 1.4 ms), #14 'r' 0.0 ms (observation 1.5 ms), #15 'e' 0.0 ms (observation 1.6 ms), #16 'a' 0.0 ms (observation 1.6 ms), #17 'm' 0.0 ms (observation 1.7 ms), #18 'i' 0.0 ms (observation 1.7 ms), #19 'n' 0.0 ms (observation 1.5 ms), #20 'g' 0.0 ms (observation 1.5 ms); every keystroke is within the 100.0 ms bound]
PASS typing latency: every keystroke typed in the live work events with a populated session condition appears within 100 ms [ (observation 1.5 ms), #11 'e' 0.0 ms (observation 1.5 ms), #12 'W' 0.0 ms (observation 1.5 ms), #13 'o' 0.0 ms (observation 1.7 ms), #14 'r' 0.0 ms (observation 1.4 ms), #15 'k' 0.0 ms (observation 1.4 ms), #16 'R' 0.0 ms (observation 1.5 ms), #17 'u' 0.0 ms (observation 1.9 ms), #18 'n' 0.0 ms (observation 2.0 ms), #19 's' 0.0 ms (observation 1.8 ms); every keystroke is within the 100.0 ms bound]
PASS typing latency: the slowest measured keystroke of the run is reported and within 100 ms [the slowest measured keystroke of the run is 'v' (#7) at 0.0 ms in the idle and settled condition (bound 100.0 ms)]
PASS typing: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS typing: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ork access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 13890, 'host': 'Mac-mini.local', 'version': '0.22.0', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 13890, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 13890, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS typing: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS typing: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :26706; still running: none]
SCENARIO run_client_terminal_e2e.py::typing ... passed in 34.670s
FORGEL_TEST_EVENT {"duration": 34.670264, "status": "passed", "test": "run_client_terminal_e2e.py::typing", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 1 of 1 scenario(s) and reported the finished outcome of 1; missing: none]
PASS state reset: the run stays within its duration budget and the reset between scenarios is not its dominant cost [the 1 scenario(s) ran in 34.7s of the 1800s budget and the state reset between them took 1.02s (limit 8.67s)]
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
PASS client terminal e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 1, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_typing_latency tests.test_client_terminal_gate
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_typing_latency.BoundTest.test_a_character_at_the_bound_passes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_a_character_at_the_bound_passes", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000199, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_a_character_at_the_bound_passes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_a_character_beyond_the_bound_fails", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.3e-05, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_a_character_beyond_the_bound_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_a_character_just_inside_the_bound_passes", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_a_character_just_inside_the_bound_passes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_no_older_looser_bound_is_accepted", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_no_older_looser_bound_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.BoundTest.test_the_bound_is_one_hundred_milliseconds", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3e-05, "status": "passed", "test": "tests.test_typing_latency.BoundTest.test_the_bound_is_one_hundred_milliseconds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_condition_with_no_measured_keystroke_is_not_ok", "type": "test_start"}
passed tests.test_typing_latency.BoundTest.test_a_character_at_the_bound_passes (0.000s)
running tests.test_typing_latency.BoundTest.test_a_character_beyond_the_bound_fails
passed tests.test_typing_latency.BoundTest.test_a_character_beyond_the_bound_fails (0.000s)
running tests.test_typing_latency.BoundTest.test_a_character_just_inside_the_bound_passes
passed tests.test_typing_latency.BoundTest.test_a_character_just_inside_the_bound_passes (0.000s)
running tests.test_typing_latency.BoundTest.test_no_older_looser_bound_is_accepted
passed tests.test_typing_latency.BoundTest.test_no_older_looser_bound_is_accepted (0.000s)
running tests.test_typing_latency.BoundTest.test_the_bound_is_one_hundred_milliseconds
passed tests.test_typing_latency.BoundTest.test_the_bound_is_one_hundred_milliseconds (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_a_condition_with_no_measured_keystroke_is_not_ok
passed tests.test_typing_latency.ConditionVerdictTest.test_a_condition_with_no_measured_keystroke_is_not_ok (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_a_failing_verdict_carries_the_value_condition_and_keystroke
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_condition_with_no_measured_keystroke_is_not_ok", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_failing_verdict_carries_the_value_condition_and_keystroke", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_failing_verdict_carries_the_value_condition_and_keystroke", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_missing_or_unverifiable_keystroke_fails_the_condition", "type": "test_start"}
passed tests.test_typing_latency.ConditionVerdictTest.test_a_failing_verdict_carries_the_value_condition_and_keystroke (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_a_missing_or_unverifiable_keystroke_fails_the_condition
passed tests.test_typing_latency.ConditionVerdictTest.test_a_missing_or_unverifiable_keystroke_fails_the_condition (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000134, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_a_missing_or_unverifiable_keystroke_fails_the_condition", "type": "test_finish"}
running tests.test_typing_latency.ConditionVerdictTest.test_every_keystroke_is_reported_and_the_slowest_is_named
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_every_keystroke_is_reported_and_the_slowest_is_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000123, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_every_keystroke_is_reported_and_the_slowest_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_the_boundary_holds_on_both_sides_of_the_verdict", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_the_boundary_holds_on_both_sides_of_the_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ConditionVerdictTest.test_the_slowest_measured_keystroke_is_the_largest_value", "type": "test_start"}
passed tests.test_typing_latency.ConditionVerdictTest.test_every_keystroke_is_reported_and_the_slowest_is_named (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_the_boundary_holds_on_both_sides_of_the_verdict
passed tests.test_typing_latency.ConditionVerdictTest.test_the_boundary_holds_on_both_sides_of_the_verdict (0.000s)
running tests.test_typing_latency.ConditionVerdictTest.test_the_slowest_measured_keystroke_is_the_largest_value
passed tests.test_typing_latency.ConditionVerdictTest.test_the_slowest_measured_keystroke_is_the_largest_value (0.000s)
running tests.test_typing_latency.ElapsedTimeTest.test_only_the_deciding_observations_cost_is_recorded
FORGEL_TEST_EVENT {"duration": 3.7e-05, "status": "passed", "test": "tests.test_typing_latency.ConditionVerdictTest.test_the_slowest_measured_keystroke_is_the_largest_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ElapsedTimeTest.test_only_the_deciding_observations_cost_is_recorded", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_typing_latency.ElapsedTimeTest.test_only_the_deciding_observations_cost_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ElapsedTimeTest.test_the_latency_runs_from_the_key_event_to_the_observation_start", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_typing_latency.ElapsedTimeTest.test_the_latency_runs_from_the_key_event_to_the_observation_start", "type": "test_finish"}
passed tests.test_typing_latency.ElapsedTimeTest.test_only_the_deciding_observations_cost_is_recorded (0.000s)
running tests.test_typing_latency.ElapsedTimeTest.test_the_latency_runs_from_the_key_event_to_the_observation_start
passed tests.test_typing_latency.ElapsedTimeTest.test_the_latency_runs_from_the_key_event_to_the_observation_start (0.000s)
running tests.test_typing_latency.MissingCharacterTest.test_a_character_that_never_appears_is_reported_failed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.MissingCharacterTest.test_a_character_that_never_appears_is_reported_failed", "type": "test_start"}
passed tests.test_typing_latency.MissingCharacterTest.test_a_character_that_never_appears_is_reported_failed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00015, "status": "passed", "test": "tests.test_typing_latency.MissingCharacterTest.test_a_character_that_never_appears_is_reported_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ObservationCostTest.test_a_coarse_intermediate_observation_makes_the_measurement_unverifiable", "type": "test_start"}
running tests.test_typing_latency.ObservationCostTest.test_a_coarse_intermediate_observation_makes_the_measurement_unverifiable
passed tests.test_typing_latency.ObservationCostTest.test_a_coarse_intermediate_observation_makes_the_measurement_unverifiable (0.000s)
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_typing_latency.ObservationCostTest.test_a_coarse_intermediate_observation_makes_the_measurement_unverifiable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ObservationCostTest.test_a_slow_reading_does_not_add_its_duration_to_the_value", "type": "test_start"}
running tests.test_typing_latency.ObservationCostTest.test_a_slow_reading_does_not_add_its_duration_to_the_value
passed tests.test_typing_latency.ObservationCostTest.test_a_slow_reading_does_not_add_its_duration_to_the_value (0.000s)
running tests.test_typing_latency.ObservationCostTest.test_an_observation_inside_the_resolution_is_not_unverifiable
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_typing_latency.ObservationCostTest.test_a_slow_reading_does_not_add_its_duration_to_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ObservationCostTest.test_an_observation_inside_the_resolution_is_not_unverifiable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "tests.test_typing_latency.ObservationCostTest.test_an_observation_inside_the_resolution_is_not_unverifiable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_latency.ObservationCostTest.test_an_observation_too_coarse_to_resolve_the_bound_fails_as_unverifiable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_typing_latency.ObservationCostTest.test_an_observation_too_coarse_to_resolve_the_bound_fails_as_unverifiable", "type": "test_finish"}
passed tests.test_typing_latency.ObservationCostTest.test_an_observation_inside_the_resolution_is_not_unverifiable (0.000s)
running tests.test_typing_latency.ObservationCostTest.test_an_observation_too_coarse_to_resolve_the_bound_fails_as_unverifiable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_start"}
passed tests.test_typing_latency.ObservationCostTest.test_an_observation_too_coarse_to_resolve_the_bound_fails_as_unverifiable (0.000s)
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times (0.001s)
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers
FORGEL_TEST_EVENT {"duration": 0.001133, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers (0.000s)
running tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically
FORGEL_TEST_EVENT {"duration": 0.000387, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000137, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically (0.000s)
running tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed
passed tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000175, "status": "passed", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_start"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000242, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_finish"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000219, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_finish"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read (0.000s)
running tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository
passed tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository (0.262s)
FORGEL_TEST_EVENT {"duration": 0.262063, "status": "passed", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_finish"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000128, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_start"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal (0.000s)
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named (0.001s)
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named
FORGEL_TEST_EVENT {"duration": 0.000934, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_start"}
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named (0.000s)
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared
FORGEL_TEST_EVENT {"duration": 0.000192, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_start"}
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared (0.229s)
FORGEL_TEST_EVENT {"duration": 0.229172, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_start"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children (0.277s)
FORGEL_TEST_EVENT {"duration": 0.276952, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_finish"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough (0.000s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining
FORGEL_TEST_EVENT {"duration": 0.000329, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.7e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining (0.000s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step
FORGEL_TEST_EVENT {"duration": 0.000137, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step (0.001s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
FORGEL_TEST_EVENT {"duration": 0.000517, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002462, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001081, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
running tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_start"}
passed tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005532, "status": "passed", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_start"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_finish"}
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears (0.000s)
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_start"}
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly (0.205s)
FORGEL_TEST_EVENT {"duration": 0.204589, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_finish"}

----------------------------------------------------------------------
Ran 44 tests in 0.991s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 44, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
