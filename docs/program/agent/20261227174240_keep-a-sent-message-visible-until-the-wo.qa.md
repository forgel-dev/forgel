# Task QA: Keep a sent message visible until the work output for it appears

- Task: `20261227174240_keep-a-sent-message-visible-until-the-wo`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-29T19:38:02+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=enter_send python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [Users/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-eb_zvosu/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.1.0 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-eb_zvosu/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-eb_zvosu/client/bin/forgel-code, which reports forgel-code 0.16.0-alpha.4 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.16.0-alpha.4' and the engine running in this stack reports '0.24.0-alpha.5']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-aee20bad", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-aee20bad) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-aee20bad", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-aee20bad', expected 'terminal-e2e-aee20bad']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [, 'text': 'Daemon is running (pid 77995, engine 0.24.0-alpha.5). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 77995, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.5', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 77995, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::enter_send ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::enter_send", "type": "test_start"}
PASS enter_send: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-eb_zvosu before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS session: the installed client draws its prompt on the terminal [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS enter sends: the message typed in the input window is shown there before Enter is pressed [, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> Describe the fixture after one Enter. │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS enter sends: a single Enter sends the typed message to the engine and the engine's reply appears in the session [260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: answer the owner terminal e2e ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS enter sends: the sent message no longer stays in the input window [260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: answer the owner terminal e2e ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS enter_send: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS enter_send: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 78030, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.5', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 78030, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 78030, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS enter_send: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS enter_send: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :6584; still running: none]
SCENARIO run_client_terminal_e2e.py::enter_send ... passed in 8.696s
FORGEL_TEST_EVENT {"duration": 8.696307, "status": "passed", "test": "run_client_terminal_e2e.py::enter_send", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 1 of 1 scenario(s) and reported the finished outcome of 1; missing: none]
PASS state reset: the run stays within its duration budget and the reset between scenarios is not its dominant cost [the 1 scenario(s) ran in 8.7s of the 1800s budget and the state reset between them took 1.02s (limit 2.17s)]
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
PASS client terminal e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 1, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_sent_message_visible
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_sent_message_visible.BoundedWaitingRowsTest.test_a_queued_message_longer_than_the_window_keeps_the_frame_and_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.BoundedWaitingRowsTest.test_a_queued_message_longer_than_the_window_keeps_the_frame_and_block", "type": "test_start"}
passed tests.test_sent_message_visible.BoundedWaitingRowsTest.test_a_queued_message_longer_than_the_window_keeps_the_frame_and_block (0.002s)
running tests.test_sent_message_visible.BoundedWaitingRowsTest.test_several_queued_messages_longer_than_the_window_keep_the_frame_and_block
FORGEL_TEST_EVENT {"duration": 0.001662, "status": "passed", "test": "tests.test_sent_message_visible.BoundedWaitingRowsTest.test_a_queued_message_longer_than_the_window_keeps_the_frame_and_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.BoundedWaitingRowsTest.test_several_queued_messages_longer_than_the_window_keep_the_frame_and_block", "type": "test_start"}
passed tests.test_sent_message_visible.BoundedWaitingRowsTest.test_several_queued_messages_longer_than_the_window_keep_the_frame_and_block (0.002s)
running tests.test_sent_message_visible.InterleavedEntryTest.test_a_waiting_message_keeps_its_answer_after_interleaved_entries
FORGEL_TEST_EVENT {"duration": 0.00156, "status": "passed", "test": "tests.test_sent_message_visible.BoundedWaitingRowsTest.test_several_queued_messages_longer_than_the_window_keep_the_frame_and_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.InterleavedEntryTest.test_a_waiting_message_keeps_its_answer_after_interleaved_entries", "type": "test_start"}
passed tests.test_sent_message_visible.InterleavedEntryTest.test_a_waiting_message_keeps_its_answer_after_interleaved_entries (0.062s)
running tests.test_sent_message_visible.InterleavedEntryTest.test_an_entry_written_before_the_request_starts_keeps_the_session_live
FORGEL_TEST_EVENT {"duration": 0.06162, "status": "passed", "test": "tests.test_sent_message_visible.InterleavedEntryTest.test_a_waiting_message_keeps_its_answer_after_interleaved_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.InterleavedEntryTest.test_an_entry_written_before_the_request_starts_keeps_the_session_live", "type": "test_start"}
passed tests.test_sent_message_visible.InterleavedEntryTest.test_an_entry_written_before_the_request_starts_keeps_the_session_live (0.378s)
running tests.test_sent_message_visible.InterleavedEntryTest.test_the_placed_answer_survives_an_entry_written_after_the_message
FORGEL_TEST_EVENT {"duration": 0.378441, "status": "passed", "test": "tests.test_sent_message_visible.InterleavedEntryTest.test_an_entry_written_before_the_request_starts_keeps_the_session_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.InterleavedEntryTest.test_the_placed_answer_survives_an_entry_written_after_the_message", "type": "test_start"}
passed tests.test_sent_message_visible.InterleavedEntryTest.test_the_placed_answer_survives_an_entry_written_after_the_message (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059297, "status": "passed", "test": "tests.test_sent_message_visible.InterleavedEntryTest.test_the_placed_answer_survives_an_entry_written_after_the_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output", "type": "test_start"}
running tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output
passed tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output (0.474s)
FORGEL_TEST_EVENT {"duration": 0.473894, "status": "passed", "test": "tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output", "type": "test_finish"}
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure", "type": "test_start"}
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure (0.072s)
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears
FORGEL_TEST_EVENT {"duration": 0.071521, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears", "type": "test_start"}
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears (1.085s)
FORGEL_TEST_EVENT {"duration": 1.084957, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears", "type": "test_finish"}
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal", "type": "test_start"}
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067335, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption", "type": "test_start"}
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064439, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order", "type": "test_start"}
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order (1.486s)
FORGEL_TEST_EVENT {"duration": 1.485565, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order", "type": "test_finish"}
running tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output", "type": "test_start"}
passed tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output (0.870s)
FORGEL_TEST_EVENT {"duration": 0.86998, "status": "passed", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity", "type": "test_start"}
running tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity
passed tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity (2.909s)
FORGEL_TEST_EVENT {"duration": 2.908662, "status": "passed", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity", "type": "test_finish"}

----------------------------------------------------------------------
Ran 13 tests in 7.530s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 13, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
