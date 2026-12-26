# Task QA: Serve all projects from one supervisor with routed operations, messages and events

- Task: `20261225151842_serve-all-projects-from-one-supervisor-w`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-26T12:17:24+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=daemon_lifecycle,contract_errors,live_delivery,questions_and_answers,interrupt_in_flight python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... passed in 2.818s
SCENARIO run_daemon_api_e2e.py::contract_errors ... started
FORGEL_TEST_EVENT {"duration": 2.817847, "status": "passed", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::contract_errors ... passed in 1.342s
FORGEL_TEST_EVENT {"duration": 1.34197, "status": "passed", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::live_delivery ... started
SCENARIO run_daemon_api_e2e.py::live_delivery ... passed in 1.848s
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... started
FORGEL_TEST_EVENT {"duration": 1.847701, "status": "passed", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... passed in 2.103s
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... started
FORGEL_TEST_EVENT {"duration": 2.10326, "status": "passed", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... passed in 2.455s
FORGEL_TEST_EVENT {"duration": 2.455013, "status": "passed", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... started
SCENARIO run_daemon_api_e2e.py::interrupt_in_flight ... passed in 2.567s
FORGEL_TEST_EVENT {"duration": 2.566661, "status": "passed", "test": "run_daemon_api_e2e.py::interrupt_in_flight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... started
SCENARIO run_daemon_api_e2e.py::questions_and_answers ... passed in 2.296s
SCENARIO run_daemon_api_e2e.py::live_delivery ... started
FORGEL_TEST_EVENT {"duration": 2.296453, "status": "passed", "test": "run_daemon_api_e2e.py::questions_and_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::live_delivery ... passed in 1.876s
SCENARIO run_daemon_api_e2e.py::contract_errors ... started
FORGEL_TEST_EVENT {"duration": 1.876379, "status": "passed", "test": "run_daemon_api_e2e.py::live_delivery", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::contract_errors ... passed in 1.345s
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... started
FORGEL_TEST_EVENT {"duration": 1.34468, "status": "passed", "test": "run_daemon_api_e2e.py::contract_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::daemon_lifecycle ... passed in 2.851s
FORGEL_TEST_EVENT {"duration": 2.851374, "status": "passed", "test": "run_daemon_api_e2e.py::daemon_lifecycle", "type": "test_finish"}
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
PASS state reset: every scenario starts from a fresh engine home and the reset stays proportionate [the scenarios ran 5 time(s) in two orders taking 21.5s and their fresh-state reset took 0.04s (limit 16.13s)]
PASS structured progress events were produced for every scenario and none was lost
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 10, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_supervisor_routing
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project (0.080s)
FORGEL_TEST_EVENT {"duration": 0.079632, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_failing_request_changes_nothing_in_another_project", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events (0.259s)
FORGEL_TEST_EVENT {"duration": 0.258962, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_late_subscriber_receives_state_then_live_events", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006437, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_a_request_thread_watcher_reports_to_the_request_stream", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work (0.049s)
running tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project
FORGEL_TEST_EVENT {"duration": 0.048912, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_operation_addressed_to_a_project_is_its_own_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project (0.088s)
FORGEL_TEST_EVENT {"duration": 0.08782, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_an_owner_message_preempts_only_the_addressed_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams (0.041s)
running tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held
FORGEL_TEST_EVENT {"duration": 0.040682, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_command_project_resolution_never_swaps_process_streams", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held (0.144s)
FORGEL_TEST_EVENT {"duration": 0.144354, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_global_operations_answer_while_projects_are_held", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request (0.611s)
FORGEL_TEST_EVENT {"duration": 0.610542, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_interruption_stops_only_the_named_projects_request", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds (0.262s)
FORGEL_TEST_EVENT {"duration": 0.261949, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_operations_of_one_project_are_serial_and_another_proceeds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project (0.068s)
FORGEL_TEST_EVENT {"duration": 0.068465, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_question_listing_and_answer_reach_only_the_addressed_project", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held (0.048s)
FORGEL_TEST_EVENT {"duration": 0.04766, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_refusals_change_nothing_while_a_project_step_is_held", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006467, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_runtime_warnings_stay_out_of_a_request_output_stream", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events", "type": "test_start"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x109faf880>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x109faf970>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08c4f0>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08c400>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08c5e0>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08ce50>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08d210>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08d300>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08cf40>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08d120>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08d030>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08d3f0>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08d4e0>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08d5d0>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x109faf4c0>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08da80>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08db70>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08e6b0>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08e4d0>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a08e5c0>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a0c88b0>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a10fc40>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a1d4400>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a1d44f0>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a1d4d60>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a1d62f0>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a1d5120>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a10e110>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a1d6020>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/contextlib.py:108: ResourceWarning: unclosed database in <sqlite3.Connection object at 0x10a1d6110>
  def __init__(self, func, args, kwds):
ResourceWarning: Enable tracemalloc to get the object allocation traceback
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events (0.290s)
FORGEL_TEST_EVENT {"duration": 0.289684, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_shared_stream_attributes_concurrent_projects_events", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055814, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_task_state_writes_stay_readable_for_concurrent_readers", "type": "test_finish"}
running tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work", "type": "test_start"}
passed tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053828, "status": "passed", "test": "tests.test_supervisor_routing.SupervisorRoutingTest.test_the_daemon_lock_stays_with_the_supervisor_while_projects_work", "type": "test_finish"}

----------------------------------------------------------------------
Ran 15 tests in 2.063s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 15, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
