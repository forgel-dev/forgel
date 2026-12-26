# Task QA: Serve all projects from one supervisor with routed operations, messages and events

- Task: `20261225151842_serve-all-projects-from-one-supervisor-w`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-26T12:26:37+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=daemon_lifecycle,contract_errors,live_delivery,questions_and_answers,interrupt_in_flight python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... passed in 2.820s
SCENARIO run_daemon_api_e2e.py::contract_errors ... started
FORGEL_TEST_EVENT {"duration": 2.820299, "status": "passed", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::contract_errors ... passed in 1.310s
FORGEL_TEST_EVENT {"duration": 1.310088, "status": "passed", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::live_delivery ... started
SCENARIO run_daemon_api_e2e.py::live_delivery ... passed in 1.868s
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... started
FORGEL_TEST_EVENT {"duration": 1.867672, "status": "passed", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... passed in 2.228s
FORGEL_TEST_EVENT {"duration": 2.227967, "status": "passed", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... started
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... passed in 2.334s
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... started
FORGEL_TEST_EVENT {"duration": 2.333858, "status": "passed", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... passed in 2.343s
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... started
FORGEL_TEST_EVENT {"duration": 2.342649, "status": "passed", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... passed in 2.150s
SCENARIO run_daemon_api_e2e.py::live_delivery ... started
FORGEL_TEST_EVENT {"duration": 2.150034, "status": "passed", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::live_delivery ... passed in 1.860s
SCENARIO run_daemon_api_e2e.py::contract_errors ... started
FORGEL_TEST_EVENT {"duration": 1.859793, "status": "passed", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::contract_errors ... passed in 1.359s
FORGEL_TEST_EVENT {"duration": 1.359254, "status": "passed", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... started
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... passed in 2.787s
FORGEL_TEST_EVENT {"duration": 2.786799, "status": "passed", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_finish"}
=== DAEMON API E2E ===
PASS the daemon life cycle stays direct while every project and state operation returns its documented result
PASS every contract-invalid request yields its documented structured error and the daemon keeps serving
PASS the live event stream and the streamed reply reach the contract client while the work is still in progress
PASS agent questions, their answers and the agent's continuation work through the contract against the real daemon
PASS an in-flight request is interrupted through the contract and the daemon keeps serving afterwards
PASS an in-flight request is interrupted through the contract and the daemon keeps serving afterwards
PASS agent questions, their answers and the agent's continuation work through the contract against the real daemon
PASS the live event stream and the streamed reply reach the contract client while the work is still in progress
PASS every contract-invalid request yields its documented structured error and the daemon keeps serving
PASS the daemon life cycle stays direct while every project and state operation returns its documented result
PASS daemon_lifecycle: repeated in another order gives the same outcome [first run: {'facts': {'the status operation reports no daemon before the start': True, 'the daemon starts through its own direct life-cycle operation': True, 'the status operation reports the running daemon and its process': True, 'a second ensure starts no second daemon': True, 'projects lists the project with its identity and selection': True, 'use selects the project for the session': True, 'session reads the selected project and its pending questions': True, 'projects reports the selected project': True, 'project-for resolves the project that owns a folder': True, 'active reads the project holding active work': True, 'pause reports the paused state': True, 'task queues a task and reports it': True, 'tasks lists the queued task with its documented fields': True, 'status reads the project and its task and release state': True, 'history reads the session conversation': True, 'resume reports the daemon running again': True, 'session releases the selected project': True, 'the daemon stops through its own direct life-cycle operation': True, 'the status operation reports the stopped daemon': True, 'no endpoint accepts a client connection after the stop': True}}; repeated run: {'facts': {'the status operation reports no daemon before the start': True, 'the daemon starts through its own direct life-cycle operation': True, 'the status operation reports the running daemon and its process': True, 'a second ensure starts no second daemon': True, 'projects lists the project with its identity and selection': True, 'use selects the project for the session': True, 'session reads the selected project and its pending questions': True, 'projects reports the selected project': True, 'project-for resolves the project that owns a folder': True, 'active reads the project holding active work': True, 'pause reports the paused state': True, 'task queues a task and reports it': True, 'tasks lists the queued task with its documented fields': True, 'status reads the project and its task and release state': True, 'history reads the session conversation': True, 'resume reports the daemon running again': True, 'session releases the selected project': True, 'the daemon stops through its own direct life-cycle operation': True, 'the status operation reports the stopped daemon': True, 'no endpoint accepts a client connection after the stop': True}}]
PASS contract_errors: repeated in another order gives the same outcome [first run: {'facts': {'an unknown parameter is rejected with the invalid-parameter error': True, 'a wrongly typed parameter is rejected with the invalid-parameter error': True, 'an unknown context field is rejected with the invalid-parameter error': True, 'a malformed request is rejected with the malformed-request error': True, 'a non-object parameter container is rejected as malformed': True, 'an unknown operation is rejected with the unsupported-operation error naming the supported operations': True, 'a failing operation is reported with the operation-failed error': True, 'the daemon keeps running and serves later operations normally': True}}; repeated run: {'facts': {'an unknown parameter is rejected with the invalid-parameter error': True, 'a wrongly typed parameter is rejected with the invalid-parameter error': True, 'an unknown context field is rejected with the invalid-parameter error': True, 'a malformed request is rejected with the malformed-request error': True, 'a non-object parameter container is rejected as malformed': True, 'an unknown operation is rejected with the unsupported-operation error naming the supported operations': True, 'a failing operation is reported with the operation-failed error': True, 'the daemon keeps running and serves later operations normally': True}}]
PASS live_delivery: repeated in another order gives the same outcome [first run: {'facts': {'the subscribed client is acknowledged and receives the snapshot first': True, 'the message produces the documented successful result with the reply': True, "the reply's own text arrives as documented live progress events before the operation completes": True, 'the live work-event stream reports the owner-message activity while the request is in flight': True, 'events arrive in the order the daemon produced them': True, 'events arrive by subscription without the client asking repeatedly': True, 'the conversation records the message and the answer': True}}; repeated run: {'facts': {'the subscribed client is acknowledged and receives the snapshot first': True, 'the message produces the documented successful result with the reply': True, "the reply's own text arrives as documented live progress events before the operation completes": True, 'the live work-event stream reports the owner-message activity while the request is in flight': True, 'events arrive in the order the daemon produced them': True, 'events arrive by subscription without the client asking repeatedly': True, 'the conversation records the message and the answer': True}}]
PASS questions_and_answers: repeated in another order gives the same outcome [first run: {'facts': {'an agent question asked during planning is recorded and reported to the caller': True, 'several pending questions are listed as one ordered list with their options and project': True, "a project-scoped listing returns only that project's question": True, 'a single-select question is answered with one offered option and the recorded decision matches': True, 'a multi-select question is answered with several choices and free text and the recorded decision matches': True, 'settled questions leave the pending list and a repeated answer is refused': True, 'the conversation history records the questions and the answers the client supplied': True, "the daemon continues after the client's answer with the recorded answer reaching the agent": True, 'the continued plan records its tasks and release state': True}}; repeated run: {'facts': {'an agent question asked during planning is recorded and reported to the caller': True, 'several pending questions are listed as one ordered list with their options and project': True, "a project-scoped listing returns only that project's question": True, 'a single-select question is answered with one offered option and the recorded decision matches': True, 'a multi-select question is answered with several choices and free text and the recorded decision matches': True, 'settled questions leave the pending list and a repeated answer is refused': True, 'the conversation history records the questions and the answers the client supplied': True, "the daemon continues after the client's answer with the recorded answer reaching the agent": True, 'the continued plan records its tasks and release state': True}}]
PASS interrupt_in_flight: repeated in another order gives the same outcome [first run: {'facts': {'the in-flight message streams part of its answer before the interrupt': True, 'an in-flight request is interrupted while it runs and reported as interrupted': True, 'the interrupted request delivers no further text and carries the part already delivered': True, 'the conversation records the interrupted answer and keeps it as the context of the next message': True, 'the daemon serves later operations normally after the interruption': True, 'interrupting an unknown request reports that nothing was interrupted': True}}; repeated run: {'facts': {'the in-flight message streams part of its answer before the interrupt': True, 'an in-flight request is interrupted while it runs and reported as interrupted': True, 'the interrupted request delivers no further text and carries the part already delivered': True, 'the conversation records the interrupted answer and keeps it as the context of the next message': True, 'the daemon serves later operations normally after the interruption': True, 'interrupting an unknown request reports that nothing was interrupted': True}}]
PASS state reset: every scenario starts from a fresh engine home and the reset stays proportionate [the scenarios ran 5 time(s) in two orders taking 21.1s and their fresh-state reset took 0.04s (limit 15.79s)]
PASS structured progress events were produced for every scenario and none was lost
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 10, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_supervisor_routing
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project (0.081s)
running tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events
FORGEL_TEST_EVENT {"duration": 0.080792, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events (0.258s)
FORGEL_TEST_EVENT {"duration": 0.257901, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005574, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work (0.050s)
FORGEL_TEST_EVENT {"duration": 0.050226, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084488, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040335, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held (0.141s)
FORGEL_TEST_EVENT {"duration": 0.140618, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request (0.577s)
FORGEL_TEST_EVENT {"duration": 0.577388, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds (0.257s)
FORGEL_TEST_EVENT {"duration": 0.257225, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_overlapping_requests_keep_their_own_input_streams", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_overlapping_requests_keep_their_own_input_streams
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025ccb80>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025ccc70>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025cd7b0>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025cd6c0>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025cd8a0>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025ce110>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025ce4d0>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025ce5c0>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025ce3e0>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025ce200>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025ce2f0>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025ce6b0>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025ce7a0>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025ce890>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025cc6d0>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025ced40>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025cee30>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025cf970>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025cf790>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1025cf880>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x1026a1b70>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10272cf40>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10272d7b0>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10272d6c0>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10272e020>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10272f5b0>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/gettext.py:496: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10272df30>
  if val:
ResourceWarning: Enable tracemalloc to get the object allocation traceback
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_overlapping_requests_keep_their_own_input_streams (0.102s)
FORGEL_TEST_EVENT {"duration": 0.102428, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_overlapping_requests_keep_their_own_input_streams", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project (0.066s)
running tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held
FORGEL_TEST_EVENT {"duration": 0.066303, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held (0.052s)
running tests.test_supervisor_routing.SupervisorRoutingTest.test_request_views_isolate_their_own_input_streams
FORGEL_TEST_EVENT {"duration": 0.051632, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_request_views_isolate_their_own_input_streams", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_request_views_isolate_their_own_input_streams (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005838, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_request_views_isolate_their_own_input_streams", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream (0.006s)
FORGEL_TEST_EVENT {"duration": 0.00586, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events (0.280s)
FORGEL_TEST_EVENT {"duration": 0.279534, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056089, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049997, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work", "type": "test_finish"}

----------------------------------------------------------------------
Ran 17 tests in 2.114s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 17, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
