# Task QA: Prove remote-daemon connection from the real terminal client end-to-end

- Task: `20261226223742_prove-remote-daemon-connection-from-the-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-27T06:51:49+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=remote_daemon python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [Users/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-tsnzdxph/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.1.0 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-tsnzdxph/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-tsnzdxph/client/bin/forgel-code, which reports forgel-code 0.14.0-alpha.5 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.14.0-alpha.5' and the engine running in this stack reports '0.22.0-alpha.1']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-a01dd6f9", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-a01dd6f9) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-a01dd6f9", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-a01dd6f9', expected 'terminal-e2e-a01dd6f9']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [, 'text': 'Daemon is running (pid 31389, engine 0.22.0-alpha.1). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 31389, 'host': 'Mac-mini.local', 'version': '0.22.0-alpha.1', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 31389, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::remote_daemon", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::remote_daemon ... started
PASS remote_daemon: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-tsnzdxph before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS remote daemon: the remotely addressed daemon runs with network access enabled on its loopback listener, with an owner-created access token and a real protected-channel entry point in front of it [expected a real daemon whose network access the owner enabled on its loopback listener, an owner-created access token and a real TLS-terminating reverse proxy in front of the daemon; ensure exit 0, status running True, network access enabled True, loopback endpoint True, token created True, entry point listening True]
PASS remote daemon: the daemon itself terminates no encrypted connection [expected the daemon's own loopback listener to accept a connection and refuse a TLS handshake; observed: {"connected": true, "handshake": false, "error": "_ssl.c:1063: The handshake operation timed out"}]
PASS remote session: the installed client started with the explicit remote address and access token opens its session on the real terminal and draws its prompt [───────────────── project: remote-prospect-dd5a2b09 (from the startup folder) state: ready for the next message release: unknown no task in progress, nothing completed and nothing queued ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS remote session: the startup identity shows the logo, the client's own version and the engine version named by the engine's own version report [expected a text-art logo above the client version '0.14.0-alpha.5' and the engine version '0.22.0-alpha.1' the engine's own version report names; the screen shows client '0.14.0-alpha.5', engine '0.22.0-alpha.1' and logo rows ' .' | ' / \\' | ' / . \\' | ' / / \\ \\' | ' /_/ \\_\\']
PASS remote session: the session's active project is the one the remotely addressed daemon holds and no project of the local engine [───────────────── project: remote-prospect-dd5a2b09 (from the startup folder) state: ready for the next message release: unknown no task in progress, nothing completed and nothing queued ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS remote session: the message typed in the terminal reaches the remotely addressed daemon and its answer is shown on the terminal [──────────────────────────────────── The remote daemon answered through the protected channel. state: ready for the next message no task in progress, nothing completed and nothing queued ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS remote session: the daemon's own recorded state shows the work performed there [expected the remote daemon's recorded conversation to hold the typed message and its own ledger to record the completed agent call; conversation holds: user: Describe the fixture through the remote daemon.; recorded stages: agent/completed]
PASS remote session: the connection was established over the verified protected channel of the entry point and forwarded to the daemon [asks'}, {'method': 'POST', 'target': '/v1/operations/status'}, {'method': 'POST', 'target': '/v1/operations/session'}, {'method': 'POST', 'target': '/v1/operations/session'}, {'method': 'POST', 'target': '/v1/operations/tasks'}, {'method': 'POST', 'target': '/v1/operations/status'}], daemon handshake {'connected': True, 'handshake': False, 'error': '_ssl.c:1063: The handshake operation timed out'}]
PASS remote session: no local daemon is started and no local access record is used or created for the remote session [expected no local daemon running and no local endpoint or credential before or after the remote session, and no local work recorded for it; local daemon running before False and after False; local access record absent before True and after True; local work recorded False]
PASS incomplete remote target: with the address but no access token the terminal states a clear error naming the missing token [emote address was supplied without a usable access t oken ── state ─────────────────────────────────────────────────── project: none (no project is set) state: ready for the next message ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS incomplete remote target: with the address but no token the client sends no request to the daemon, performs no work and starts nothing locally [ 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3'], 'handshake_errors': []}; remote history unchanged True; remote tasks unchanged True; model requests before 2 and after 2; model prompts before 1 and after 1; local daemon running False; local access record absent True; local work recorded False]
PASS incomplete remote target: with the access token but no address the terminal states a clear error naming the missing address [cess token was [redacted] without a usable remote address ── state ─────────────────────────────────────────────────── project: none (no project is set) state: ready for the next message ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS incomplete remote target: with the token but no address the client sends no request to the daemon, performs no work and starts nothing locally [ 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3', 'TLSv1.3'], 'handshake_errors': []}; remote history unchanged True; remote tasks unchanged True; model requests before 2 and after 2; model prompts before 1 and after 1; local daemon running False; local access record absent True; local work recorded False]
PASS wrong token: a request carrying a wrong access token is refused by the daemon and the client states that refusal clearly in the terminal [ access: the request carries no valid remote access token ── state ─────────────────────────────────────────────────── project: none (no project is set) state: ready for the next message ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS wrong token: the refused attempt performs no work and starts nothing locally [expected the refused attempt to perform no work and start nothing locally; remote history unchanged True; remote tasks unchanged True; model requests before 2 and after 2; model prompts before 1 and after 1; local daemon running False; local access record absent True; local work recorded False]
PASS revoked token: after the owner revokes the token that had been served a later terminal attempt carrying it is refused clearly by the daemon [ access: the request carries no valid remote access token ── state ─────────────────────────────────────────────────── project: none (no project is set) state: ready for the next message ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS revoked token: the refused attempt performs no work, and the daemon keeps serving afterwards [expected no new work from the refused attempt and the daemon to keep serving afterwards; remote history unchanged True; remote tasks unchanged True; model requests before 2 and after 2; model prompts before 1 and after 1; local daemon running False; local access record absent True; local work recorded False; daemon projects request ok True naming the remote project True; daemon still running True]
PASS remote scenario: the access token's secret appears nowhere on the terminal screen and nowhere in the run's recorded observations [expected the secret of the owner-created access token to appear in no terminal screen and in no recorded observation; the secret is present: False; terminal screens observed: 7; recorded engine calls: 3; token store present: True]
PASS remote scenario: the client used the engine executable only for the engine's own version report and performed no engine life-cycle operation [expected the recorded engine invocations to be only the engine's own version report, with no daemon life cycle or other operation; recorded invocations: version --json; version --json; version --json; kinds: version-report, version-report, version-report; forbidden: none]
PASS refused attempts: after them no local daemon was started, no engine life-cycle operation was performed, no local access record was created and no new work was recorded locally or remotely [expected no local daemon, no engine life-cycle operation, no local access record and no new work after the refused attempts; local daemon running False; local access record absent True; local work recorded False; remote history unchanged True; remote tasks unchanged True; model requests 2 -> 2; model prompts 1 -> 1; engine invocations only the version report True]
PASS remote_daemon: the client used the engine executable only for the engine's own version report and performed no engine life-cycle operation [expected only the engine's own version report and no daemon life cycle or other operation; recorded engine invocations: version --json; version --json; version --json; kinds: version-report, version-report, version-report; forbidden: none]
PASS remote_daemon: no local daemon was started and no engine life-cycle operation served the scenario [nario and no daemon life-cycle invocation; before pids none, after pids none, engine status {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}, lifecycle results none, recorded kinds version-report, version-report, version-report]
PASS remote_daemon: no local access record was created or used [expected no local daemon endpoint or local access credential for the run's home; daemon endpoint present: False; daemon credential present: False]
SCENARIO run_client_terminal_e2e.py::remote_daemon ... passed in 25.204s
FORGEL_TEST_EVENT {"duration": 25.203551, "status": "passed", "test": "run_client_terminal_e2e.py::remote_daemon", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 1 of 1 scenario(s) and reported the finished outcome of 1; missing: none]
PASS state reset: the run stays within its duration budget and the reset between scenarios is not its dominant cost [the 1 scenario(s) ran in 25.2s of the 1800s budget and the state reset between them took 1.15s (limit 6.30s)]
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
PASS client terminal e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 1, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_client_terminal_remote
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record", "type": "test_start"}
passed tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record (0.002s)
running tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record
FORGEL_TEST_EVENT {"duration": 0.001938, "status": "passed", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record", "type": "test_start"}
passed tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000803, "status": "passed", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised", "type": "test_start"}
running tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised
passed tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000139, "status": "passed", "test": "tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised", "type": "test_finish"}
running tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct
passed tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct (0.000s)
running tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece", "type": "test_start"}
passed tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece (0.001s)
running tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named
FORGEL_TEST_EVENT {"duration": 0.000895, "status": "passed", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named", "type": "test_start"}
passed tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000107, "status": "passed", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named", "type": "test_start"}
running tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named
passed tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named (0.000s)
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds", "type": "test_start"}
running tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds
passed tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds (0.000s)
running tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold", "type": "test_start"}
passed tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold (0.000s)
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised", "type": "test_start"}
running tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal
passed tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal (0.000s)
running tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised
passed tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000123, "status": "passed", "test": "tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised", "type": "test_finish"}
running tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold", "type": "test_start"}
passed tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold (0.000s)
running tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds
FORGEL_TEST_EVENT {"duration": 0.000348, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable", "type": "test_start"}
passed tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds (0.000s)
running tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable
passed tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002563, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable", "type": "test_finish"}
running tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected", "type": "test_finish"}
passed tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order (0.000s)
running tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected
passed tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected (0.000s)

----------------------------------------------------------------------
Ran 16 tests in 0.008s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 16, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
