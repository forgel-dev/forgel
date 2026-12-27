# Task QA: Keep a sent message visible until the work output for it appears

- Task: `20261227174240_keep-a-sent-message-visible-until-the-wo`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-27T19:31:58+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=enter_send python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [Users/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-0fjqnrz3/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.1.0 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-0fjqnrz3/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-0fjqnrz3/client/bin/forgel-code, which reports forgel-code 0.15.0 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.15.0' and the engine running in this stack reports '0.24.0-alpha.2']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-13323b91", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-13323b91) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-13323b91", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-13323b91', expected 'terminal-e2e-13323b91']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [, 'text': 'Daemon is running (pid 25808, engine 0.24.0-alpha.2). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 25808, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 25808, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::enter_send ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::enter_send", "type": "test_start"}
PASS enter_send: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-0fjqnrz3 before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS session: the installed client draws its prompt on the terminal [e: ready for the next message release: unknown in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS enter sends: the message typed in the input window is shown there before Enter is pressed [ unknown in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> Describe the fixture after one Enter. │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS enter sends: a single Enter sends the typed message to the engine and the engine's reply appears in the session [nter. in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS enter sends: the sent message no longer stays in the input window [nter. in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS enter_send: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS enter_send: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 25859, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.2', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 25859, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 25859, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS enter_send: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS enter_send: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :20809; still running: none]
SCENARIO run_client_terminal_e2e.py::enter_send ... passed in 8.287s
FORGEL_TEST_EVENT {"duration": 8.287224, "status": "passed", "test": "run_client_terminal_e2e.py::enter_send", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 1 of 1 scenario(s) and reported the finished outcome of 1; missing: none]
PASS state reset: the run stays within its duration budget and the reset between scenarios is not its dominant cost [the 1 scenario(s) ran in 8.3s of the 1800s budget and the state reset between them took 1.08s (limit 2.07s)]
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
PASS client terminal e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 1, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_sent_message_visible
# cwd: /Users/okalistratov/Documents/sites/code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output", "type": "test_start"}
running tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output
passed tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output (0.480s)
FORGEL_TEST_EVENT {"duration": 0.480369, "status": "passed", "test": "tests.test_sent_message_visible.OneMessagePerSendTest.test_one_sent_message_appears_once_and_remains_after_the_output", "type": "test_finish"}
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure", "type": "test_start"}
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure (0.067s)
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears
FORGEL_TEST_EVENT {"duration": 0.066829, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_failed_request_keeps_its_message_with_the_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears", "type": "test_start"}
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears (1.080s)
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal
FORGEL_TEST_EVENT {"duration": 1.079675, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_forwarded_command_stays_visible_until_its_output_appears", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal", "type": "test_start"}
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068782, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_a_refused_request_keeps_its_message_with_the_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption", "type": "test_start"}
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption (0.066s)
running tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order
FORGEL_TEST_EVENT {"duration": 0.066236, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_an_interrupted_request_keeps_its_message_with_the_interruption", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order", "type": "test_start"}
passed tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order (1.489s)
FORGEL_TEST_EVENT {"duration": 1.488681, "status": "passed", "test": "tests.test_sent_message_visible.QueuedFailureAndCommandTest.test_two_messages_sent_before_the_first_answer_are_visible_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output", "type": "test_start"}
running tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output
passed tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output (0.875s)
running tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity
FORGEL_TEST_EVENT {"duration": 0.87525, "status": "passed", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_sent_message_is_visible_from_sending_until_its_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity", "type": "test_start"}
passed tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity (1.900s)
FORGEL_TEST_EVENT {"duration": 1.900462, "status": "passed", "test": "tests.test_sent_message_visible.SentMessageVisibilityTest.test_a_waiting_message_stays_visible_through_every_screen_activity", "type": "test_finish"}

----------------------------------------------------------------------
Ran 8 tests in 6.027s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 8, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
