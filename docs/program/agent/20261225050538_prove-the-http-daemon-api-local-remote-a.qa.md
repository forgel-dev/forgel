# Task QA: Prove the HTTP daemon API local, remote and revoked-token behaviour in a declared end-to-end run

- Task: `20261225050538_prove-the-http-daemon-api-local-remote-a`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-25T11:55:22+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=http_local_access,http_remote_token_access python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_daemon_api_e2e.py::http_local_access ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::http_local_access", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::http_local_access ... passed in 4.086s
SCENARIO run_daemon_api_e2e.py::http_remote_token_access ... started
FORGEL_TEST_EVENT {"duration": 4.08636, "status": "passed", "test": "run_daemon_api_e2e.py::http_local_access", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::http_remote_token_access", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::http_remote_token_access ... passed in 10.175s
SCENARIO run_daemon_api_e2e.py::http_remote_token_access ... started
FORGEL_TEST_EVENT {"duration": 10.174905, "status": "passed", "test": "run_daemon_api_e2e.py::http_remote_token_access", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::http_remote_token_access", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::http_remote_token_access ... passed in 10.046s
SCENARIO run_daemon_api_e2e.py::http_local_access ... started
FORGEL_TEST_EVENT {"duration": 10.045903, "status": "passed", "test": "run_daemon_api_e2e.py::http_remote_token_access", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_daemon_api_e2e.py::http_local_access", "type": "test_start"}
SCENARIO run_daemon_api_e2e.py::http_local_access ... passed in 4.102s
FORGEL_TEST_EVENT {"duration": 4.101952, "status": "passed", "test": "run_daemon_api_e2e.py::http_local_access", "type": "test_finish"}
=== DAEMON API E2E ===
PASS a same-machine client reaches the daemon over HTTP with nothing configured, receives the streamed output, live events, an owner question and its answer, interruption and the result in real time while other access is refused
PASS a client from another machine reaches the daemon through a TLS-terminating reverse proxy with an owner-created token and receives the same real-time service as a local client
PASS a client from another machine reaches the daemon through a TLS-terminating reverse proxy with an owner-created token and receives the same real-time service as a local client
PASS a same-machine client reaches the daemon over HTTP with nothing configured, receives the streamed output, live events, an owner question and its answer, interruption and the result in real time while other access is refused
PASS http_local_access: repeated in another order gives the same outcome [first run: {'facts': {'every scenario starts from freshly reset state with its own daemon, credential, tokens and project state': True, 'the local credential and its endpoint are kept private to the current user on the loopback interface': True, 'a client with nothing configured performs client operations over HTTP and receives the documented results': True, 'the local credential appears in no client output, in no command output and in no project record': True, 'an access without the local credential, with another credential or through a file the current user cannot trust is not served as trusted local access': True, 'the daemon keeps running and serves later operations normally': True, 'a subscribed client receives the snapshot first and every live event is attributed': True, 'the operation streams its documented text progress before the operation ends': True, 'the live work-event stream reports the running activity while the request is in flight': True, 'events arrive in the order the daemon produced them and by subscription alone': True, 'the operation delivers its documented result when the work ends': True, 'the conversation records the message and the answer': True, "an in-flight request streams its partial answer and is interrupted at the client's request": True, 'the interrupted request ends interrupted with the delivered part and no further text': True, 'the conversation records the interrupted answer': True, 'an owner question asked during planning is delivered to the client with its options': True, 'the answer the client gives is applied and the question leaves the pending list': True, "the daemon continues after the client's answer with the answer reaching the agent": True, 'the continued plan records its task and release': True}}; repeated run: {'facts': {'every scenario starts from freshly reset state with its own daemon, credential, tokens and project state': True, 'the local credential and its endpoint are kept private to the current user on the loopback interface': True, 'a client with nothing configured performs client operations over HTTP and receives the documented results': True, 'the local credential appears in no client output, in no command output and in no project record': True, 'an access without the local credential, with another credential or through a file the current user cannot trust is not served as trusted local access': True, 'the daemon keeps running and serves later operations normally': True, 'a subscribed client receives the snapshot first and every live event is attributed': True, 'the operation streams its documented text progress before the operation ends': True, 'the live work-event stream reports the running activity while the request is in flight': True, 'events arrive in the order the daemon produced them and by subscription alone': True, 'the operation delivers its documented result when the work ends': True, 'the conversation records the message and the answer': True, "an in-flight request streams its partial answer and is interrupted at the client's request": True, 'the interrupted request ends interrupted with the delivered part and no further text': True, 'the conversation records the interrupted answer': True, 'an owner question asked during planning is delivered to the client with its options': True, 'the answer the client gives is applied and the question leaves the pending list': True, "the daemon continues after the client's answer with the answer reaching the agent": True, 'the continued plan records its task and release': True}}]
PASS http_remote_token_access: repeated in another order gives the same outcome [first run: {'facts': {'the owner creates a token whose secret is shown only at creation and is never stored in the clear': True, "a later listing shows the token's name, creation time and last use with no secret": True, 'no operation and no reply returns the secret again': True, 'the remote request reaches the daemon through a TLS-terminating reverse proxy while the daemon terminates no TLS connection': True, 'the forwarded remote request carrying a valid owner-created token is served by the daemon of this engine home': True, 'a same-machine client with no token keeps being served while the remote token is in use': True, 'a subscribed client receives the snapshot first and every live event is attributed': True, 'the operation streams its documented text progress before the operation ends': True, 'the live work-event stream reports the running activity while the request is in flight': True, 'events arrive in the order the daemon produced them and by subscription alone': True, 'the operation delivers its documented result when the work ends': True, 'the conversation records the message and the answer': True, "an in-flight request streams its partial answer and is interrupted at the client's request": True, 'the interrupted request ends interrupted with the delivered part and no further text': True, 'the conversation records the interrupted answer': True, 'an owner question asked during planning is delivered to the client with its options': True, 'the answer the client gives is applied and the question leaves the pending list': True, "the daemon continues after the client's answer with the answer reaching the agent": True, 'the continued plan records its task and release': True}}; repeated run: {'facts': {'the owner creates a token whose secret is shown only at creation and is never stored in the clear': True, "a later listing shows the token's name, creation time and last use with no secret": True, 'no operation and no reply returns the secret again': True, 'the remote request reaches the daemon through a TLS-terminating reverse proxy while the daemon terminates no TLS connection': True, 'the forwarded remote request carrying a valid owner-created token is served by the daemon of this engine home': True, 'a same-machine client with no token keeps being served while the remote token is in use': True, 'a subscribed client receives the snapshot first and every live event is attributed': True, 'the operation streams its documented text progress before the operation ends': True, 'the live work-event stream reports the running activity while the request is in flight': True, 'events arrive in the order the daemon produced them and by subscription alone': True, 'the operation delivers its documented result when the work ends': True, 'the conversation records the message and the answer': True, "an in-flight request streams its partial answer and is interrupted at the client's request": True, 'the interrupted request ends interrupted with the delivered part and no further text': True, 'the conversation records the interrupted answer': True, 'an owner question asked during planning is delivered to the client with its options': True, 'the answer the client gives is applied and the question leaves the pending list': True, "the daemon continues after the client's answer with the answer reaching the agent": True, 'the continued plan records its task and release': True}}]
PASS state reset: every scenario starts from a fresh engine home and the reset stays proportionate [the scenarios ran 2 time(s) in two orders taking 28.4s and their fresh-state reset took 0.02s (limit 21.31s)]
PASS structured progress events were produced for every scenario and none was lost
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 4, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_daemon_api_e2e
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
FORGEL_TEST_EVENT {"duration": 0.00052, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099483, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00202, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001482, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.005s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.005026, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001707, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001478, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.00143, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001467, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001579, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001568, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001611, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001411, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate
FORGEL_TEST_EVENT {"duration": 0.00175, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate (0.003s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002591, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001568, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001724, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.001544, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.002s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
FORGEL_TEST_EVENT {"duration": 0.001641, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.002s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
FORGEL_TEST_EVENT {"duration": 0.001617, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.002s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.001589, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001646, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.002s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.001518, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.001s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
FORGEL_TEST_EVENT {"duration": 0.00146, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.001s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
FORGEL_TEST_EVENT {"duration": 0.001461, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001484, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.001s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.001476, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.001s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
FORGEL_TEST_EVENT {"duration": 0.001467, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008992, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}

----------------------------------------------------------------------
Ran 29 tests in 0.156s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 29, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
