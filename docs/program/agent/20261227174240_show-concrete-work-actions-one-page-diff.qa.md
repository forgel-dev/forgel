# Task QA: Show concrete work actions, one-page diffs with a truncation marker and release history in the main area

- Task: `20261227174240_show-concrete-work-actions-one-page-diff`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-29T12:33:43+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=live_activity,live_progress,diff,select_and_copy,scrolling,typing,resize_live,resize_cleanup,bounded_history python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [Users/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-3f4kkb5e/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.1.0 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-3f4kkb5e/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-3f4kkb5e/client/bin/forgel-code, which reports forgel-code 0.16.0-alpha.3 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.16.0-alpha.3' and the engine running in this stack reports '0.24.0-alpha.4']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-390c8542", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-390c8542) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-390c8542", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-390c8542', expected 'terminal-e2e-390c8542']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [, 'text': 'Daemon is running (pid 71865, engine 0.24.0-alpha.4). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 71865, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 71865, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::live_activity ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::live_activity", "type": "test_start"}
PASS live_activity: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-3f4kkb5e before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS live activity: the concrete work actions and their results are shown as the request runs [ite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing and publishing the r… task: 20260102000004_checks-task the checks task · stage: implementing the change]
PASS live activity: the actions arrive successively over time rather than in one block at the end [ite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing and publishing the r… task: 20260102000004_checks-task the checks task · stage: implementing the change]
PASS live activity: a task status change is shown without the owner asking [ite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing and publishing the r… task: 20260102000004_checks-task the checks task · stage: implementing the change]
PASS live activity: a release stage transition is shown without the owner asking [ite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing and publishing the r… task: 20260102000004_checks-task the checks task · stage: implementing the change]
PASS live activity: the task status change and release stage transition appeared while the request was in flight [ease stage: finalization | ▸ release stage: working on the release tasks · release the live activity release | • release stage the live activity release: running → finalizing done | ▸ release stage: execution · release the live activity release | ▸ release stage: finalization · release the live activity release | in progress: 20260102000004_checks-task the checks task · release stage: finalization]
PASS live activity: running the verification checks is shown as an action with its result [ ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing and publishing the r… task: 20260102000004_checks-task the checks task · stage: running the quality checks]
PASS live activity: editing the project is shown as a change and its result applies on the owner's decision [ ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing and publishing the r… task: 20260102000004_checks-task the checks task · stage: running the quality checks]
PASS session: the installed client draws its prompt on the terminal [ ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing and publishing the r… task: 20260102000004_checks-task the checks task · stage: running the quality checks]
PASS live_activity: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS live_activity: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [71896, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 71896, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 71896, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 71896, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS live_activity: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS live_activity: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :11625, :11626; still running: none]
SCENARIO run_client_terminal_e2e.py::live_activity ... passed in 26.382s
SCENARIO run_client_terminal_e2e.py::live_progress ... started
FORGEL_TEST_EVENT {"duration": 26.381764, "status": "passed", "test": "run_client_terminal_e2e.py::live_activity", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::live_progress", "type": "test_start"}
PASS live_progress: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-3f4kkb5e before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS live progress: sending a task shows the work in progress while the engine works [g on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live work of the selected project · stage: planning the releas… task: 20260101000104_tern-task tern · stage: implementing the change]
PASS live progress: the work shown keeps moving while the engine works [inished and the next queued task started while the request was still running; expected kite, lark, tern with the numbers 2, 4; the area names kite, lark, tern and states 2, 20260101000104, 20260101000105, 20260101000106, 4: 41: in progress: 20260101000105_kite-task kite · release stage: execution | 42: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS live progress: the session settles on the answer once the work ends [6_lark-task lark ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live work of the selected project · stage: working on the rele… task: 20260101000105_kite-task kite · stage: implementing the change]
PASS live progress: the visible progress names the release the engine is running with its current stage [6_lark-task lark ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live work of the selected project · stage: working on the rele… task: 20260101000105_kite-task kite · stage: implementing the change]
PASS live progress: the running work stays in one compact area that moved in place [expected the work in no more than two rows, drawn as one block, in the place it held before the work moved; the rows naming a task sit at [-3, -2], they sat at [-3, -2], and the area holds: 23: in progress: 20260101000105_kite-task kite · release stage: working on the release tasks | 24: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS live progress: the release stage named follows the release while it runs [6_lark-task lark ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live work of the selected project · stage: finalizing and publ… task: 20260101000105_kite-task kite · stage: implementing the change]
PASS live_progress: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS live_progress: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 72373, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 72373, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 72373, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS live_progress: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS live_progress: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :11627; still running: none]
SCENARIO run_client_terminal_e2e.py::live_progress ... passed in 30.546s
FORGEL_TEST_EVENT {"duration": 30.545754, "status": "passed", "test": "run_client_terminal_e2e.py::live_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::diff", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::diff ... started
PASS diff: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-3f4kkb5e before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS diff: a change is drawn as a diff before anything is applied [the terminal names the file ['app/greeting.py +1 / -1'], marks the added line ["+ return 'hello there'"] and the removed line ["- return 'hello'"], and describes the change as 'Change the greeting into a friendly one.'; the file on disk is still "def greet() -> str:\n return 'hello'\n"]
PASS diff: the session asks for the decision on the shown change [ shows the whole diff.; while it waited the session wrote nothing for three seconds: True; it shows: the owner terminal e2e ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS diff: deciding the change applies exactly the shown diff [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS diff: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS diff: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 72839, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 72839, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 72839, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS diff: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS diff: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :11628; still running: none]
SCENARIO run_client_terminal_e2e.py::diff ... passed in 12.636s
SCENARIO run_client_terminal_e2e.py::select_and_copy ... started
FORGEL_TEST_EVENT {"duration": 12.636346, "status": "passed", "test": "run_client_terminal_e2e.py::diff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::select_and_copy", "type": "test_start"}
PASS select_and_copy: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-3f4kkb5e before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS selection: a dragged selection stays after the pointer is released [after scrolling back 0 wheel turns a drag down to row 13 at y=177 selected 'The fixture is a single repository with two files.' and the terminal still owns that selection after the release: True]
PASS selection: the selection stays while the pointer moves over it [after the pointer moved over the screen the terminal still owns the selection and it still holds 14 row(s) unchanged: True]
PASS copy: the terminal copies exactly the selected text [te: the agent is working, the answer arrives as it is written ── answer ────────────────────────────────────────────────── The fixture is a single repository with two files.' and the selection held 'be the fixture briefly. state: the agent is working, the answer arrives as it is written ── answer ────────────────────────────────────────────────── The fixture is a single repository with two files.']
PASS selection: selecting and copying leave the screen as it was [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS select_and_copy: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS select_and_copy: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 73021, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 73021, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 73021, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS select_and_copy: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS select_and_copy: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :11629; still running: none]
SCENARIO run_client_terminal_e2e.py::select_and_copy ... passed in 51.168s
SCENARIO run_client_terminal_e2e.py::scrolling ... started
FORGEL_TEST_EVENT {"duration": 51.167917, "status": "passed", "test": "run_client_terminal_e2e.py::select_and_copy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::scrolling", "type": "test_start"}
PASS scrolling: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-3f4kkb5e before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS scrolling: earlier output scrolls back intact [ad on a terminal that scrolls. Section 001 of the report, written to be read on a terminal that scrolls. Section 002 of the report, written to be read on a terminal that scrolls. Section 003 of the report, written to be read on a terminal that scrolls. Section 004 of the report, written to be read on a terminal that scrolls. Section 005 of the report, written to be read on a terminal that scrolls.]
PASS scrolling: scrolling neither reprints nor duplicates a row [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS scrolling: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS scrolling: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 73749, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 73749, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 73749, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS scrolling: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS scrolling: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :11630; still running: none]
SCENARIO run_client_terminal_e2e.py::scrolling ... passed in 62.042s
FORGEL_TEST_EVENT {"duration": 62.042007, "status": "passed", "test": "run_client_terminal_e2e.py::scrolling", "type": "test_finish"}
SCENARIO run_client_terminal_e2e.py::typing ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::typing", "type": "test_start"}
PASS typing: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-3f4kkb5e before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS typing: the whole message is echoed and nothing above it is rewritten [prompt rows show '0103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingLatencyProbe │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘'; the rows above the input line are the same as the ones the terminal already had]
PASS typing: a typed character is on the screen at once [the first keystroke 'T' was measured at 0.0 ms (bound 100.0 ms)]
PASS typing: the character typed last is not delayed [the last keystroke 'e' was measured at 0.0 ms (bound 100.0 ms)]
PASS typing latency: the scripted answer starts arriving progressively on the terminal [260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: answer the owner terminal e2e ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: the answer kept arriving progressively on the terminal while the message was typed [k wren · queued 3, next: 20260101000105_kite-task kite … current action: answer the owner terminal e2e ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingWhileStreaming │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: the live work condition runs with a populated session on screen [ast: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: live work events arrived on the terminal while the message was typed [ction: read_file app/fixture_notes/for_the_owner/written_for_the_activity_view/and_kept_… ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingWhileWorkRunsDuringLiveWork │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: every keystroke typed in the idle and settled condition appears within 100 ms [0.0 ms (observation 1.6 ms), #4 'w' 0.0 ms (observation 1.7 ms), #5 'L' 0.0 ms (observation 1.9 ms), #6 'i' 0.0 ms (observation 2.1 ms), #7 'v' 0.0 ms (observation 1.6 ms), #8 'e' 0.0 ms (observation 1.7 ms), #9 'W' 0.0 ms (observation 1.9 ms), #10 'o' 0.0 ms (observation 1.6 ms), #11 'r' 0.0 ms (observation 1.5 ms), #12 'k' 0.0 ms (observation 1.5 ms); every keystroke is within the 100.0 ms bound]
PASS typing latency: every keystroke typed in the answer arriving progressively condition appears within 100 ms [ (observation 2.5 ms), #12 'S' 2.5 ms (observation 2.2 ms), #13 't' 0.0 ms (observation 2.4 ms), #14 'r' 0.0 ms (observation 2.3 ms), #15 'e' 0.0 ms (observation 2.7 ms), #16 'a' 0.0 ms (observation 2.5 ms), #17 'm' 2.1 ms (observation 2.1 ms), #18 'i' 0.0 ms (observation 2.2 ms), #19 'n' 0.0 ms (observation 2.2 ms), #20 'g' 0.0 ms (observation 2.3 ms); every keystroke is within the 100.0 ms bound]
PASS typing latency: every keystroke typed in the live work events with a populated session condition appears within 100 ms [ (observation 1.4 ms), #25 'g' 1.5 ms (observation 1.5 ms), #26 'L' 0.0 ms (observation 1.8 ms), #27 'i' 1.7 ms (observation 2.2 ms), #28 'v' 1.9 ms (observation 1.8 ms), #29 'e' 1.8 ms (observation 1.9 ms), #30 'W' 3.1 ms (observation 2.7 ms), #31 'o' 2.1 ms (observation 1.8 ms), #32 'r' 1.8 ms (observation 1.9 ms), #33 'k' 2.1 ms (observation 1.7 ms); every keystroke is within the 100.0 ms bound]
PASS typing latency: the slowest measured keystroke of the run is reported and within 100 ms [the slowest measured keystroke of the run is 'W' (#30) at 3.1 ms in the live work events with a populated session condition (bound 100.0 ms)]
PASS typing: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS typing: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 74664, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 74664, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 74664, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS typing: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS typing: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :11631; still running: none]
SCENARIO run_client_terminal_e2e.py::typing ... passed in 35.460s
FORGEL_TEST_EVENT {"duration": 35.460108, "status": "passed", "test": "run_client_terminal_e2e.py::typing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::resize_live", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::resize_live ... started
PASS resize_live: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-3f4kkb5e before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS resize live: repeated resizes while the input area holds text leave exactly one clean input frame and keep the input [k wren · queued 3, next: 20260101000105_kite-task kite ┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> This text must survive the resize. │ └───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS resize live: repeated resizes while work content is on screen leave exactly one clean input frame without stray fragments or duplicated borders [ed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS resize_live: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS resize_live: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [75288, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 75288, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 75288, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 75288, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS resize_live: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS resize_live: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :11632, :11633; still running: none]
FORGEL_TEST_EVENT {"duration": 40.100626, "status": "passed", "test": "run_client_terminal_e2e.py::resize_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::resize_cleanup", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::resize_live ... passed in 40.101s
SCENARIO run_client_terminal_e2e.py::resize_cleanup ... started
PASS resize_cleanup: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-3f4kkb5e before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS resize cleanup: repeated resizes, narrower and wider than the start, leave no stray frame character or misplaced text [-line block stands directly below the frame; 60x18: the two-line block stands directly below the frame; 120x36: the two-line block stands directly below the frame; 46x16: the two-line block stands directly below the frame; 110x32: the two-line block stands directly below the frame; 64x20: the two-line block stands directly below the frame; 100x30: the two-line block stands directly below the frame]
PASS resize cleanup: the screen settles at the final size and writes nothing more [-line block stands directly below the frame; 60x18: the two-line block stands directly below the frame; 120x36: the two-line block stands directly below the frame; 46x16: the two-line block stands directly below the frame; 110x32: the two-line block stands directly below the frame; 64x20: the two-line block stands directly below the frame; 100x30: the two-line block stands directly below the frame]
PASS resize cleanup: a resize with text in the input window keeps the input content whole [expected the input window to keep 'This text must survive the resize.'; it holds 'This text must survive the resize.']
PASS resize cleanup: the cursor stays where it was in the input after the resizes [expected the next typed character '!' to land at the end of 'This text must survive the resize.'; the window holds 'This text must survive the resize.!']
PASS resize cleanup: a resize while an answer is drawn leaves a readable screen with the answer shown once [ed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS resize_cleanup: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS resize_cleanup: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 75902, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 75902, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 75902, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS resize_cleanup: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS resize_cleanup: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :11634; still running: none]
SCENARIO run_client_terminal_e2e.py::resize_cleanup ... passed in 41.224s
SCENARIO run_client_terminal_e2e.py::bounded_history ... started
FORGEL_TEST_EVENT {"duration": 41.224034, "status": "passed", "test": "run_client_terminal_e2e.py::resize_cleanup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::bounded_history", "type": "test_start"}
PASS bounded_history: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-3f4kkb5e before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS bounded history: a long stored history opens with a bounded visible history that does not fill the terminal [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS bounded history: the startup screen still shows the logo, both versions, the distinct coloured regions and a single input border [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS bounded_history: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS bounded_history: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [76645, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 76645, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 76645, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 76645, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS bounded_history: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS bounded_history: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :11635, :11636; still running: none]
SCENARIO run_client_terminal_e2e.py::bounded_history ... passed in 35.104s
FORGEL_TEST_EVENT {"duration": 35.104245, "status": "passed", "test": "run_client_terminal_e2e.py::bounded_history", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 9 of 9 scenario(s) and reported the finished outcome of 9; missing: none]
PASS state reset: the run stays within its duration budget and the reset between scenarios is not its dominant cost [the 9 scenario(s) ran in 334.7s of the 1800s budget and the state reset between them took 10.22s (limit 83.67s)]
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
PASS client terminal e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 9, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_work_history_and_diffs tests.test_actions tests.test_proposal tests.test_work_feed tests.test_live_activity tests.test_live_order
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_work_history_and_diffs.ConcreteActionTest.test_a_running_action_updates_in_place_with_progress_and_a_retry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_a_running_action_updates_in_place_with_progress_and_a_retry", "type": "test_start"}
passed tests.test_work_history_and_diffs.ConcreteActionTest.test_a_running_action_updates_in_place_with_progress_and_a_retry (0.158s)
running tests.test_work_history_and_diffs.ConcreteActionTest.test_quiet_reports_add_nothing_and_project_scope_holds
FORGEL_TEST_EVENT {"duration": 0.157874, "status": "passed", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_a_running_action_updates_in_place_with_progress_and_a_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_quiet_reports_add_nothing_and_project_scope_holds", "type": "test_start"}
passed tests.test_work_history_and_diffs.ConcreteActionTest.test_quiet_reports_add_nothing_and_project_scope_holds (0.512s)
running tests.test_work_history_and_diffs.ConcreteActionTest.test_release_stage_entries_name_their_project_and_respect_scope
FORGEL_TEST_EVENT {"duration": 0.51247, "status": "passed", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_quiet_reports_add_nothing_and_project_scope_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_release_stage_entries_name_their_project_and_respect_scope", "type": "test_start"}
passed tests.test_work_history_and_diffs.ConcreteActionTest.test_release_stage_entries_name_their_project_and_respect_scope (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104081, "status": "passed", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_release_stage_entries_name_their_project_and_respect_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_with_no_project_each_action_names_its_project", "type": "test_start"}
running tests.test_work_history_and_diffs.ConcreteActionTest.test_with_no_project_each_action_names_its_project
passed tests.test_work_history_and_diffs.ConcreteActionTest.test_with_no_project_each_action_names_its_project (0.055s)
FORGEL_TEST_EVENT {"duration": 0.05505, "status": "passed", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_with_no_project_each_action_names_its_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DecisionWaitTest.test_a_decision_that_waits_writes_nothing_while_work_reports", "type": "test_start"}
running tests.test_work_history_and_diffs.DecisionWaitTest.test_a_decision_that_waits_writes_nothing_while_work_reports
passed tests.test_work_history_and_diffs.DecisionWaitTest.test_a_decision_that_waits_writes_nothing_while_work_reports (0.107s)
FORGEL_TEST_EVENT {"duration": 0.106727, "status": "passed", "test": "tests.test_work_history_and_diffs.DecisionWaitTest.test_a_decision_that_waits_writes_nothing_while_work_reports", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DeferredActionTest.test_a_settled_action_stays_visible_while_the_answer_text_grows", "type": "test_start"}
running tests.test_work_history_and_diffs.DeferredActionTest.test_a_settled_action_stays_visible_while_the_answer_text_grows
passed tests.test_work_history_and_diffs.DeferredActionTest.test_a_settled_action_stays_visible_while_the_answer_text_grows (1.181s)
FORGEL_TEST_EVENT {"duration": 1.180503, "status": "passed", "test": "tests.test_work_history_and_diffs.DeferredActionTest.test_a_settled_action_stays_visible_while_the_answer_text_grows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_a_grown_turn_never_shows_the_same_change_twice", "type": "test_start"}
running tests.test_work_history_and_diffs.DiffPageTest.test_a_grown_turn_never_shows_the_same_change_twice
passed tests.test_work_history_and_diffs.DiffPageTest.test_a_grown_turn_never_shows_the_same_change_twice (0.003s)
running tests.test_work_history_and_diffs.DiffPageTest.test_the_page_follows_window_height_and_marks_a_shortened_diff
FORGEL_TEST_EVENT {"duration": 0.002829, "status": "passed", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_a_grown_turn_never_shows_the_same_change_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_the_page_follows_window_height_and_marks_a_shortened_diff", "type": "test_start"}
passed tests.test_work_history_and_diffs.DiffPageTest.test_the_page_follows_window_height_and_marks_a_shortened_diff (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002207, "status": "passed", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_the_page_follows_window_height_and_marks_a_shortened_diff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_the_rest_of_a_shortened_change_is_reachable_without_running_work", "type": "test_start"}
running tests.test_work_history_and_diffs.DiffPageTest.test_the_rest_of_a_shortened_change_is_reachable_without_running_work
passed tests.test_work_history_and_diffs.DiffPageTest.test_the_rest_of_a_shortened_change_is_reachable_without_running_work (0.001s)
running tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_feed_action_that_stays_running_keeps_later_entries_moving
FORGEL_TEST_EVENT {"duration": 0.001122, "status": "passed", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_the_rest_of_a_shortened_change_is_reachable_without_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_feed_action_that_stays_running_keeps_later_entries_moving", "type": "test_start"}
passed tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_feed_action_that_stays_running_keeps_later_entries_moving (2.142s)
FORGEL_TEST_EVENT {"duration": 2.142183, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_feed_action_that_stays_running_keeps_later_entries_moving", "type": "test_finish"}
running tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_pending_feed_action_is_shown_when_the_request_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_pending_feed_action_is_shown_when_the_request_ends", "type": "test_start"}
passed tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_pending_feed_action_is_shown_when_the_request_ends (1.340s)
running tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_proposal_diff_is_drawn_while_a_started_action_waits
FORGEL_TEST_EVENT {"duration": 1.340441, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_pending_feed_action_is_shown_when_the_request_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_proposal_diff_is_drawn_while_a_started_action_waits", "type": "test_start"}
passed tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_proposal_diff_is_drawn_while_a_started_action_waits (0.052s)
FORGEL_TEST_EVENT {"duration": 0.05167, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_proposal_diff_is_drawn_while_a_started_action_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_action_holds_later_entries_in_order_until_its_block_ends", "type": "test_start"}
running tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_action_holds_later_entries_in_order_until_its_block_ends
passed tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_action_holds_later_entries_in_order_until_its_block_ends (0.056s)
running tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_feed_action_never_holds_back_later_entries
FORGEL_TEST_EVENT {"duration": 0.055903, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_action_holds_later_entries_in_order_until_its_block_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_feed_action_never_holds_back_later_entries", "type": "test_start"}
passed tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_feed_action_never_holds_back_later_entries (0.156s)
running tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_started_request_action_is_drawn_once_with_its_outcome_behind_it
FORGEL_TEST_EVENT {"duration": 0.155608, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_feed_action_never_holds_back_later_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_started_request_action_is_drawn_once_with_its_outcome_behind_it", "type": "test_start"}
passed tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_started_request_action_is_drawn_once_with_its_outcome_behind_it (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051199, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_started_request_action_is_drawn_once_with_its_outcome_behind_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnScreenTest.test_the_drawn_terminal_shows_the_settled_action_result_and_reason", "type": "test_start"}
running tests.test_work_history_and_diffs.DrawnScreenTest.test_the_drawn_terminal_shows_the_settled_action_result_and_reason
passed tests.test_work_history_and_diffs.DrawnScreenTest.test_the_drawn_terminal_shows_the_settled_action_result_and_reason (0.157s)
running tests.test_work_history_and_diffs.DrawnShortDiffTest.test_a_shortened_feed_diff_stays_reachable_after_later_entries
FORGEL_TEST_EVENT {"duration": 0.156597, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnScreenTest.test_the_drawn_terminal_shows_the_settled_action_result_and_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnShortDiffTest.test_a_shortened_feed_diff_stays_reachable_after_later_entries", "type": "test_start"}
passed tests.test_work_history_and_diffs.DrawnShortDiffTest.test_a_shortened_feed_diff_stays_reachable_after_later_entries (0.105s)
FORGEL_TEST_EVENT {"duration": 0.105153, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnShortDiffTest.test_a_shortened_feed_diff_stays_reachable_after_later_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.EngineStepActivityTest.test_a_task_status_letter_names_the_task_and_both_states", "type": "test_start"}
running tests.test_work_history_and_diffs.EngineStepActivityTest.test_a_task_status_letter_names_the_task_and_both_states
passed tests.test_work_history_and_diffs.EngineStepActivityTest.test_a_task_status_letter_names_the_task_and_both_states (0.105s)
FORGEL_TEST_EVENT {"duration": 0.105158, "status": "passed", "test": "tests.test_work_history_and_diffs.EngineStepActivityTest.test_a_task_status_letter_names_the_task_and_both_states", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.EngineStepActivityTest.test_engine_step_actions_show_while_running_and_settle_once", "type": "test_start"}
running tests.test_work_history_and_diffs.EngineStepActivityTest.test_engine_step_actions_show_while_running_and_settle_once
passed tests.test_work_history_and_diffs.EngineStepActivityTest.test_engine_step_actions_show_while_running_and_settle_once (0.670s)
FORGEL_TEST_EVENT {"duration": 0.670222, "status": "passed", "test": "tests.test_work_history_and_diffs.EngineStepActivityTest.test_engine_step_actions_show_while_running_and_settle_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.EngineStepActivityTest.test_typing_keeps_its_row_while_live_actions_arrive", "type": "test_start"}
running tests.test_work_history_and_diffs.EngineStepActivityTest.test_typing_keeps_its_row_while_live_actions_arrive
passed tests.test_work_history_and_diffs.EngineStepActivityTest.test_typing_keeps_its_row_while_live_actions_arrive (3.282s)
FORGEL_TEST_EVENT {"duration": 3.282442, "status": "passed", "test": "tests.test_work_history_and_diffs.EngineStepActivityTest.test_typing_keeps_its_row_while_live_actions_arrive", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.EngineStepReportTest.test_a_step_event_carrying_its_own_ok_flag_is_still_an_action", "type": "test_start"}
running tests.test_work_history_and_diffs.EngineStepReportTest.test_a_step_event_carrying_its_own_ok_flag_is_still_an_action
passed tests.test_work_history_and_diffs.EngineStepReportTest.test_a_step_event_carrying_its_own_ok_flag_is_still_an_action (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00061, "status": "passed", "test": "tests.test_work_history_and_diffs.EngineStepReportTest.test_a_step_event_carrying_its_own_ok_flag_is_still_an_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.EntryWrapTest.test_a_long_work_entry_breaks_between_words_not_inside_a_word", "type": "test_start"}
running tests.test_work_history_and_diffs.EntryWrapTest.test_a_long_work_entry_breaks_between_words_not_inside_a_word
passed tests.test_work_history_and_diffs.EntryWrapTest.test_a_long_work_entry_breaks_between_words_not_inside_a_word (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000611, "status": "passed", "test": "tests.test_work_history_and_diffs.EntryWrapTest.test_a_long_work_entry_breaks_between_words_not_inside_a_word", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.FailedActionReasonTest.test_a_failed_action_carries_its_reason_and_stage_beneath_its_row", "type": "test_start"}
running tests.test_work_history_and_diffs.FailedActionReasonTest.test_a_failed_action_carries_its_reason_and_stage_beneath_its_row
passed tests.test_work_history_and_diffs.FailedActionReasonTest.test_a_failed_action_carries_its_reason_and_stage_beneath_its_row (0.108s)
FORGEL_TEST_EVENT {"duration": 0.108466, "status": "passed", "test": "tests.test_work_history_and_diffs.FailedActionReasonTest.test_a_failed_action_carries_its_reason_and_stage_beneath_its_row", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.FailedActionReasonTest.test_a_long_failure_reason_is_marked_shortened_and_whole_on_request", "type": "test_start"}
running tests.test_work_history_and_diffs.FailedActionReasonTest.test_a_long_failure_reason_is_marked_shortened_and_whole_on_request
passed tests.test_work_history_and_diffs.FailedActionReasonTest.test_a_long_failure_reason_is_marked_shortened_and_whole_on_request (0.111s)
running tests.test_work_history_and_diffs.FailedActionReasonTest.test_an_action_without_a_final_state_carries_its_reason_beneath
FORGEL_TEST_EVENT {"duration": 0.110514, "status": "passed", "test": "tests.test_work_history_and_diffs.FailedActionReasonTest.test_a_long_failure_reason_is_marked_shortened_and_whole_on_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.FailedActionReasonTest.test_an_action_without_a_final_state_carries_its_reason_beneath", "type": "test_start"}
passed tests.test_work_history_and_diffs.FailedActionReasonTest.test_an_action_without_a_final_state_carries_its_reason_beneath (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055372, "status": "passed", "test": "tests.test_work_history_and_diffs.FailedActionReasonTest.test_an_action_without_a_final_state_carries_its_reason_beneath", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.FeedDetailTest.test_the_reported_detail_is_the_result_or_the_failure_cause", "type": "test_start"}
running tests.test_work_history_and_diffs.FeedDetailTest.test_the_reported_detail_is_the_result_or_the_failure_cause
passed tests.test_work_history_and_diffs.FeedDetailTest.test_the_reported_detail_is_the_result_or_the_failure_cause (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000438, "status": "passed", "test": "tests.test_work_history_and_diffs.FeedDetailTest.test_the_reported_detail_is_the_result_or_the_failure_cause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_quiet_report_settles_the_projects_action_whatever_its_label", "type": "test_start"}
running tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_quiet_report_settles_the_projects_action_whatever_its_label
passed tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_quiet_report_settles_the_projects_action_whatever_its_label (0.106s)
FORGEL_TEST_EVENT {"duration": 0.106038, "status": "passed", "test": "tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_quiet_report_settles_the_projects_action_whatever_its_label", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_release_stage_on_another_event_names_its_release", "type": "test_start"}
running tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_release_stage_on_another_event_names_its_release
passed tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_release_stage_on_another_event_names_its_release (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056719, "status": "passed", "test": "tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_release_stage_on_another_event_names_its_release", "type": "test_finish"}
running tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_step_report_on_the_feed_is_shown_as_an_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_step_report_on_the_feed_is_shown_as_an_action", "type": "test_start"}
passed tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_step_report_on_the_feed_is_shown_as_an_action (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104526, "status": "passed", "test": "tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_step_report_on_the_feed_is_shown_as_an_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_task_progress_report_names_the_task_in_the_frames_task_field", "type": "test_start"}
running tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_task_progress_report_names_the_task_in_the_frames_task_field
passed tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_task_progress_report_names_the_task_in_the_frames_task_field (0.055s)
running tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_task_report_naming_only_its_title_moves_the_task_already_shown
FORGEL_TEST_EVENT {"duration": 0.054622, "status": "passed", "test": "tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_task_progress_report_names_the_task_in_the_frames_task_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_task_report_naming_only_its_title_moves_the_task_already_shown", "type": "test_start"}
passed tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_task_report_naming_only_its_title_moves_the_task_already_shown (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055074, "status": "passed", "test": "tests.test_work_history_and_diffs.FeedEventShapeTest.test_a_task_report_naming_only_its_title_moves_the_task_already_shown", "type": "test_finish"}
running tests.test_work_history_and_diffs.FeedMaskingTest.test_engine_reported_key_material_never_reaches_the_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.FeedMaskingTest.test_engine_reported_key_material_never_reaches_the_screen", "type": "test_start"}
passed tests.test_work_history_and_diffs.FeedMaskingTest.test_engine_reported_key_material_never_reaches_the_screen (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055302, "status": "passed", "test": "tests.test_work_history_and_diffs.FeedMaskingTest.test_engine_reported_key_material_never_reaches_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.FullScreenAnchorTest.test_the_live_part_stays_at_the_bottom_when_it_gets_shorter", "type": "test_start"}
running tests.test_work_history_and_diffs.FullScreenAnchorTest.test_the_live_part_stays_at_the_bottom_when_it_gets_shorter
FORGEL_TEST_EVENT {"duration": 0.008162, "status": "passed", "test": "tests.test_work_history_and_diffs.FullScreenAnchorTest.test_the_live_part_stays_at_the_bottom_when_it_gets_shorter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.IndicatorLiveWorkTest.test_the_indicator_names_the_live_work_action_while_a_request_runs", "type": "test_start"}
passed tests.test_work_history_and_diffs.FullScreenAnchorTest.test_the_live_part_stays_at_the_bottom_when_it_gets_shorter (0.008s)
running tests.test_work_history_and_diffs.IndicatorLiveWorkTest.test_the_indicator_names_the_live_work_action_while_a_request_runs
passed tests.test_work_history_and_diffs.IndicatorLiveWorkTest.test_the_indicator_names_the_live_work_action_while_a_request_runs (1.473s)
FORGEL_TEST_EVENT {"duration": 1.473091, "status": "passed", "test": "tests.test_work_history_and_diffs.IndicatorLiveWorkTest.test_the_indicator_names_the_live_work_action_while_a_request_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.LateFeedCompletionTest.test_a_feed_completion_after_the_result_settles_its_action_once", "type": "test_start"}
running tests.test_work_history_and_diffs.LateFeedCompletionTest.test_a_feed_completion_after_the_result_settles_its_action_once
FORGEL_TEST_EVENT {"duration": 0.434002, "status": "passed", "test": "tests.test_work_history_and_diffs.LateFeedCompletionTest.test_a_feed_completion_after_the_result_settles_its_action_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.LiveTextRowOrderTest.test_a_styled_answer_ending_its_line_is_written_before_its_action", "type": "test_start"}
passed tests.test_work_history_and_diffs.LateFeedCompletionTest.test_a_feed_completion_after_the_result_settles_its_action_once (0.434s)
running tests.test_work_history_and_diffs.LiveTextRowOrderTest.test_a_styled_answer_ending_its_line_is_written_before_its_action
passed tests.test_work_history_and_diffs.LiveTextRowOrderTest.test_a_styled_answer_ending_its_line_is_written_before_its_action (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052451, "status": "passed", "test": "tests.test_work_history_and_diffs.LiveTextRowOrderTest.test_a_styled_answer_ending_its_line_is_written_before_its_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.MultiLineActionRowTest.test_a_multiline_target_stays_one_row_through_progress_and_settling", "type": "test_start"}
running tests.test_work_history_and_diffs.MultiLineActionRowTest.test_a_multiline_target_stays_one_row_through_progress_and_settling
passed tests.test_work_history_and_diffs.MultiLineActionRowTest.test_a_multiline_target_stays_one_row_through_progress_and_settling (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104457, "status": "passed", "test": "tests.test_work_history_and_diffs.MultiLineActionRowTest.test_a_multiline_target_stays_one_row_through_progress_and_settling", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.OpeningScreenTopTest.test_the_identity_stands_at_the_top_and_the_state_lands_below_it", "type": "test_start"}
running tests.test_work_history_and_diffs.OpeningScreenTopTest.test_the_identity_stands_at_the_top_and_the_state_lands_below_it
passed tests.test_work_history_and_diffs.OpeningScreenTopTest.test_the_identity_stands_at_the_top_and_the_state_lands_below_it (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066683, "status": "passed", "test": "tests.test_work_history_and_diffs.OpeningScreenTopTest.test_the_identity_stands_at_the_top_and_the_state_lands_below_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.OpeningScreenTopTest.test_the_long_opening_history_stands_below_the_identity_on_50_rows", "type": "test_start"}
running tests.test_work_history_and_diffs.OpeningScreenTopTest.test_the_long_opening_history_stands_below_the_identity_on_50_rows
passed tests.test_work_history_and_diffs.OpeningScreenTopTest.test_the_long_opening_history_stands_below_the_identity_on_50_rows (0.061s)
running tests.test_work_history_and_diffs.OpeningStateAfterFirstPaintTest.test_the_logo_stays_the_first_visible_row_when_the_state_lands
FORGEL_TEST_EVENT {"duration": 0.061471, "status": "passed", "test": "tests.test_work_history_and_diffs.OpeningScreenTopTest.test_the_long_opening_history_stands_below_the_identity_on_50_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.OpeningStateAfterFirstPaintTest.test_the_logo_stays_the_first_visible_row_when_the_state_lands", "type": "test_start"}
passed tests.test_work_history_and_diffs.OpeningStateAfterFirstPaintTest.test_the_logo_stays_the_first_visible_row_when_the_state_lands (0.061s)
running tests.test_work_history_and_diffs.OutcomePairingTest.test_an_outcome_with_another_identifier_settles_the_running_action
FORGEL_TEST_EVENT {"duration": 0.06068, "status": "passed", "test": "tests.test_work_history_and_diffs.OpeningStateAfterFirstPaintTest.test_the_logo_stays_the_first_visible_row_when_the_state_lands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.OutcomePairingTest.test_an_outcome_with_another_identifier_settles_the_running_action", "type": "test_start"}
passed tests.test_work_history_and_diffs.OutcomePairingTest.test_an_outcome_with_another_identifier_settles_the_running_action (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052105, "status": "passed", "test": "tests.test_work_history_and_diffs.OutcomePairingTest.test_an_outcome_with_another_identifier_settles_the_running_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.PairedActionTest.test_feed_start_and_request_completion_settle_one_entry", "type": "test_start"}
running tests.test_work_history_and_diffs.PairedActionTest.test_feed_start_and_request_completion_settle_one_entry
passed tests.test_work_history_and_diffs.PairedActionTest.test_feed_start_and_request_completion_settle_one_entry (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051367, "status": "passed", "test": "tests.test_work_history_and_diffs.PairedActionTest.test_feed_start_and_request_completion_settle_one_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.PairedActionTest.test_request_start_and_feed_completion_settle_one_entry", "type": "test_start"}
running tests.test_work_history_and_diffs.PairedActionTest.test_request_start_and_feed_completion_settle_one_entry
passed tests.test_work_history_and_diffs.PairedActionTest.test_request_start_and_feed_completion_settle_one_entry (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052054, "status": "passed", "test": "tests.test_work_history_and_diffs.PairedActionTest.test_request_start_and_feed_completion_settle_one_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ProjectNameScopeTest.test_a_report_naming_the_project_by_its_readable_name_belongs_to_it", "type": "test_start"}
running tests.test_work_history_and_diffs.ProjectNameScopeTest.test_a_report_naming_the_project_by_its_readable_name_belongs_to_it
passed tests.test_work_history_and_diffs.ProjectNameScopeTest.test_a_report_naming_the_project_by_its_readable_name_belongs_to_it (0.054s)
running tests.test_work_history_and_diffs.ReleaseRowTest.test_the_release_row_names_the_stage_and_follows_it
FORGEL_TEST_EVENT {"duration": 0.054211, "status": "passed", "test": "tests.test_work_history_and_diffs.ProjectNameScopeTest.test_a_report_naming_the_project_by_its_readable_name_belongs_to_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReleaseRowTest.test_the_release_row_names_the_stage_and_follows_it", "type": "test_start"}
passed tests.test_work_history_and_diffs.ReleaseRowTest.test_the_release_row_names_the_stage_and_follows_it (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056984, "status": "passed", "test": "tests.test_work_history_and_diffs.ReleaseRowTest.test_the_release_row_names_the_stage_and_follows_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.RepeatedActionTest.test_reports_without_an_id_update_one_entry_without_new_output", "type": "test_start"}
running tests.test_work_history_and_diffs.RepeatedActionTest.test_reports_without_an_id_update_one_entry_without_new_output
passed tests.test_work_history_and_diffs.RepeatedActionTest.test_reports_without_an_id_update_one_entry_without_new_output (0.560s)
FORGEL_TEST_EVENT {"duration": 0.560099, "status": "passed", "test": "tests.test_work_history_and_diffs.RepeatedActionTest.test_reports_without_an_id_update_one_entry_without_new_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReportedActionHistoryTest.test_reported_recent_actions_are_bounded_to_one_page_and_repeat_adds_nothing", "type": "test_start"}
running tests.test_work_history_and_diffs.ReportedActionHistoryTest.test_reported_recent_actions_are_bounded_to_one_page_and_repeat_adds_nothing
passed tests.test_work_history_and_diffs.ReportedActionHistoryTest.test_reported_recent_actions_are_bounded_to_one_page_and_repeat_adds_nothing (0.661s)
FORGEL_TEST_EVENT {"duration": 0.661029, "status": "passed", "test": "tests.test_work_history_and_diffs.ReportedActionHistoryTest.test_reported_recent_actions_are_bounded_to_one_page_and_repeat_adds_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReportedChangeTest.test_a_reported_code_change_is_shown_as_a_diff_with_the_rest_on_request", "type": "test_start"}
running tests.test_work_history_and_diffs.ReportedChangeTest.test_a_reported_code_change_is_shown_as_a_diff_with_the_rest_on_request
passed tests.test_work_history_and_diffs.ReportedChangeTest.test_a_reported_code_change_is_shown_as_a_diff_with_the_rest_on_request (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052444, "status": "passed", "test": "tests.test_work_history_and_diffs.ReportedChangeTest.test_a_reported_code_change_is_shown_as_a_diff_with_the_rest_on_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_a_long_reported_history_is_bounded_to_one_page", "type": "test_start"}
running tests.test_work_history_and_diffs.ReportedHistoryTest.test_a_long_reported_history_is_bounded_to_one_page
passed tests.test_work_history_and_diffs.ReportedHistoryTest.test_a_long_reported_history_is_bounded_to_one_page (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051942, "status": "passed", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_a_long_reported_history_is_bounded_to_one_page", "type": "test_finish"}
running tests.test_work_history_and_diffs.ReportedHistoryTest.test_recent_history_and_current_stage_are_shown_once_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_recent_history_and_current_stage_are_shown_once_in_order", "type": "test_start"}
passed tests.test_work_history_and_diffs.ReportedHistoryTest.test_recent_history_and_current_stage_are_shown_once_in_order (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051287, "status": "passed", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_recent_history_and_current_stage_are_shown_once_in_order", "type": "test_finish"}
running tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_is_shown_in_order_without_a_replayed_stage
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_is_shown_in_order_without_a_replayed_stage", "type": "test_start"}
passed tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_is_shown_in_order_without_a_replayed_stage (0.052s)
running tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_shows_the_stage_passed_through
FORGEL_TEST_EVENT {"duration": 0.051646, "status": "passed", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_is_shown_in_order_without_a_replayed_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_shows_the_stage_passed_through", "type": "test_start"}
passed tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_shows_the_stage_passed_through (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052043, "status": "passed", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_shows_the_stage_passed_through", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.RequestStreamWorkProgressRegressionTest.test_a_task_progress_on_the_request_stream_does_not_stall_the_request", "type": "test_start"}
running tests.test_work_history_and_diffs.RequestStreamWorkProgressRegressionTest.test_a_task_progress_on_the_request_stream_does_not_stall_the_request
passed tests.test_work_history_and_diffs.RequestStreamWorkProgressRegressionTest.test_a_task_progress_on_the_request_stream_does_not_stall_the_request (0.308s)
FORGEL_TEST_EVENT {"duration": 0.307887, "status": "passed", "test": "tests.test_work_history_and_diffs.RequestStreamWorkProgressRegressionTest.test_a_task_progress_on_the_request_stream_does_not_stall_the_request", "type": "test_finish"}
running tests.test_work_history_and_diffs.RequestStreamWorkProgressTest.test_a_task_progress_on_the_request_stream_shows_the_arrow_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.RequestStreamWorkProgressTest.test_a_task_progress_on_the_request_stream_shows_the_arrow_once", "type": "test_start"}
passed tests.test_work_history_and_diffs.RequestStreamWorkProgressTest.test_a_task_progress_on_the_request_stream_shows_the_arrow_once (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054914, "status": "passed", "test": "tests.test_work_history_and_diffs.RequestStreamWorkProgressTest.test_a_task_progress_on_the_request_stream_shows_the_arrow_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.RestoredActionStateTest.test_a_restored_started_action_reads_not_completed_and_never_running", "type": "test_start"}
running tests.test_work_history_and_diffs.RestoredActionStateTest.test_a_restored_started_action_reads_not_completed_and_never_running
passed tests.test_work_history_and_diffs.RestoredActionStateTest.test_a_restored_started_action_reads_not_completed_and_never_running (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053756, "status": "passed", "test": "tests.test_work_history_and_diffs.RestoredActionStateTest.test_a_restored_started_action_reads_not_completed_and_never_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.RunningAreaTest.test_the_running_area_keeps_its_height_while_actions_change", "type": "test_start"}
running tests.test_work_history_and_diffs.RunningAreaTest.test_the_running_area_keeps_its_height_while_actions_change
passed tests.test_work_history_and_diffs.RunningAreaTest.test_the_running_area_keeps_its_height_while_actions_change (0.000s)
running tests.test_work_history_and_diffs.SettledDuringTextTest.test_a_further_action_with_a_new_identifier_opens_its_own_entry
FORGEL_TEST_EVENT {"duration": 0.000309, "status": "passed", "test": "tests.test_work_history_and_diffs.RunningAreaTest.test_the_running_area_keeps_its_height_while_actions_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.SettledDuringTextTest.test_a_further_action_with_a_new_identifier_opens_its_own_entry", "type": "test_start"}
passed tests.test_work_history_and_diffs.SettledDuringTextTest.test_a_further_action_with_a_new_identifier_opens_its_own_entry (0.157s)
FORGEL_TEST_EVENT {"duration": 0.157091, "status": "passed", "test": "tests.test_work_history_and_diffs.SettledDuringTextTest.test_a_further_action_with_a_new_identifier_opens_its_own_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.SettledDuringTextTest.test_a_settling_action_enters_the_journal_at_once_while_text_grows", "type": "test_start"}
running tests.test_work_history_and_diffs.SettledDuringTextTest.test_a_settling_action_enters_the_journal_at_once_while_text_grows
passed tests.test_work_history_and_diffs.SettledDuringTextTest.test_a_settling_action_enters_the_journal_at_once_while_text_grows (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052457, "status": "passed", "test": "tests.test_work_history_and_diffs.SettledDuringTextTest.test_a_settling_action_enters_the_journal_at_once_while_text_grows", "type": "test_finish"}
running tests.test_work_history_and_diffs.SettledDuringTextTest.test_a_stale_running_repeat_of_a_settled_action_adds_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.SettledDuringTextTest.test_a_stale_running_repeat_of_a_settled_action_adds_nothing", "type": "test_start"}
passed tests.test_work_history_and_diffs.SettledDuringTextTest.test_a_stale_running_repeat_of_a_settled_action_adds_nothing (0.564s)
FORGEL_TEST_EVENT {"duration": 0.563605, "status": "passed", "test": "tests.test_work_history_and_diffs.SettledDuringTextTest.test_a_stale_running_repeat_of_a_settled_action_adds_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.StreamedConstructTest.test_a_streamed_code_block_and_table_are_drawn_whole_and_once", "type": "test_start"}
running tests.test_work_history_and_diffs.StreamedConstructTest.test_a_streamed_code_block_and_table_are_drawn_whole_and_once
passed tests.test_work_history_and_diffs.StreamedConstructTest.test_a_streamed_code_block_and_table_are_drawn_whole_and_once (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003249, "status": "passed", "test": "tests.test_work_history_and_diffs.StreamedConstructTest.test_a_streamed_code_block_and_table_are_drawn_whole_and_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.TaskProgressShapeTest.test_task_progress_counts_and_stage_show_the_task_transition", "type": "test_start"}
running tests.test_work_history_and_diffs.TaskProgressShapeTest.test_task_progress_counts_and_stage_show_the_task_transition
passed tests.test_work_history_and_diffs.TaskProgressShapeTest.test_task_progress_counts_and_stage_show_the_task_transition (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055045, "status": "passed", "test": "tests.test_work_history_and_diffs.TaskProgressShapeTest.test_task_progress_counts_and_stage_show_the_task_transition", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.TaskProgressShapeTest.test_task_progress_with_old_status_and_new_stage_reads_stage", "type": "test_start"}
running tests.test_work_history_and_diffs.TaskProgressShapeTest.test_task_progress_with_old_status_and_new_stage_reads_stage
passed tests.test_work_history_and_diffs.TaskProgressShapeTest.test_task_progress_with_old_status_and_new_stage_reads_stage (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054032, "status": "passed", "test": "tests.test_work_history_and_diffs.TaskProgressShapeTest.test_task_progress_with_old_status_and_new_stage_reads_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_reused_identifier_names_the_second_action_on_its_own_entry", "type": "test_start"}
running tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_reused_identifier_names_the_second_action_on_its_own_entry
passed tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_reused_identifier_names_the_second_action_on_its_own_entry (1.397s)
FORGEL_TEST_EVENT {"duration": 1.396671, "status": "passed", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_reused_identifier_names_the_second_action_on_its_own_entry", "type": "test_finish"}
running tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_step_report_without_a_kind_field_is_still_an_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_step_report_without_a_kind_field_is_still_an_action", "type": "test_start"}
passed tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_step_report_without_a_kind_field_is_still_an_action (0.001s)
running tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_stream_retry_names_the_action_it_repeats_by_action_and_target
FORGEL_TEST_EVENT {"duration": 0.000631, "status": "passed", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_step_report_without_a_kind_field_is_still_an_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_stream_retry_names_the_action_it_repeats_by_action_and_target", "type": "test_start"}
passed tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_stream_retry_names_the_action_it_repeats_by_action_and_target (0.176s)
FORGEL_TEST_EVENT {"duration": 0.176004, "status": "passed", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_stream_retry_names_the_action_it_repeats_by_action_and_target", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_task_report_naming_the_task_by_its_title_in_the_task_field_moves_it", "type": "test_start"}
running tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_task_report_naming_the_task_by_its_title_in_the_task_field_moves_it
passed tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_task_report_naming_the_task_by_its_title_in_the_task_field_moves_it (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057446, "status": "passed", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_task_report_naming_the_task_by_its_title_in_the_task_field_moves_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_task_status_change_carried_as_a_task_object_shows_the_arrow_row", "type": "test_start"}
running tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_task_status_change_carried_as_a_task_object_shows_the_arrow_row
passed tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_task_status_change_carried_as_a_task_object_shows_the_arrow_row (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055995, "status": "passed", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_a_task_status_change_carried_as_a_task_object_shows_the_arrow_row", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_real_tool_records_show_running_and_settle_distinct_actions", "type": "test_start"}
running tests.test_work_history_and_diffs.TerminalActionShapeTest.test_real_tool_records_show_running_and_settle_distinct_actions
passed tests.test_work_history_and_diffs.TerminalActionShapeTest.test_real_tool_records_show_running_and_settle_distinct_actions (0.882s)
FORGEL_TEST_EVENT {"duration": 0.881927, "status": "passed", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_real_tool_records_show_running_and_settle_distinct_actions", "type": "test_finish"}
running tests.test_work_history_and_diffs.TerminalActionShapeTest.test_request_step_rows_read_as_the_terminal_parses_them
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_request_step_rows_read_as_the_terminal_parses_them", "type": "test_start"}
passed tests.test_work_history_and_diffs.TerminalActionShapeTest.test_request_step_rows_read_as_the_terminal_parses_them (0.775s)
FORGEL_TEST_EVENT {"duration": 0.775283, "status": "passed", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_request_step_rows_read_as_the_terminal_parses_them", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_the_real_task_progress_report_shows_the_arrow_row_in_the_main_area", "type": "test_start"}
running tests.test_work_history_and_diffs.TerminalActionShapeTest.test_the_real_task_progress_report_shows_the_arrow_row_in_the_main_area
passed tests.test_work_history_and_diffs.TerminalActionShapeTest.test_the_real_task_progress_report_shows_the_arrow_row_in_the_main_area (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055385, "status": "passed", "test": "tests.test_work_history_and_diffs.TerminalActionShapeTest.test_the_real_task_progress_report_shows_the_arrow_row_in_the_main_area", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.VisibleActionRowTest.test_a_long_target_keeps_one_row_and_the_state_word_last", "type": "test_start"}
running tests.test_work_history_and_diffs.VisibleActionRowTest.test_a_long_target_keeps_one_row_and_the_state_word_last
passed tests.test_work_history_and_diffs.VisibleActionRowTest.test_a_long_target_keeps_one_row_and_the_state_word_last (0.055s)
running tests.test_work_history_and_diffs.VisibleWorkScreenTest.test_the_final_40_row_screen_shows_the_actions_and_the_task_change
FORGEL_TEST_EVENT {"duration": 0.055183, "status": "passed", "test": "tests.test_work_history_and_diffs.VisibleActionRowTest.test_a_long_target_keeps_one_row_and_the_state_word_last", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.VisibleWorkScreenTest.test_the_final_40_row_screen_shows_the_actions_and_the_task_change", "type": "test_start"}
passed tests.test_work_history_and_diffs.VisibleWorkScreenTest.test_the_final_40_row_screen_shows_the_actions_and_the_task_change (0.405s)
FORGEL_TEST_EVENT {"duration": 0.405479, "status": "passed", "test": "tests.test_work_history_and_diffs.VisibleWorkScreenTest.test_the_final_40_row_screen_shows_the_actions_and_the_task_change", "type": "test_finish"}
running tests.test_actions.EntryTest.test_a_long_target_is_shortened_and_stays_reachable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.EntryTest.test_a_long_target_is_shortened_and_stays_reachable", "type": "test_start"}
passed tests.test_actions.EntryTest.test_a_long_target_is_shortened_and_stays_reachable (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000529, "status": "passed", "test": "tests.test_actions.EntryTest.test_a_long_target_is_shortened_and_stays_reachable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.EntryTest.test_a_request_without_actions_shows_no_entry", "type": "test_start"}
running tests.test_actions.EntryTest.test_a_request_without_actions_shows_no_entry
passed tests.test_actions.EntryTest.test_a_request_without_actions_shows_no_entry (0.000s)
FORGEL_TEST_EVENT {"duration": 9.2e-05, "status": "passed", "test": "tests.test_actions.EntryTest.test_a_request_without_actions_shows_no_entry", "type": "test_finish"}
running tests.test_actions.EntryTest.test_a_started_entry_never_stays_started_for_ever
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.EntryTest.test_a_started_entry_never_stays_started_for_ever", "type": "test_start"}
passed tests.test_actions.EntryTest.test_a_started_entry_never_stays_started_for_ever (0.000s)
FORGEL_TEST_EVENT {"duration": 9.2e-05, "status": "passed", "test": "tests.test_actions.EntryTest.test_a_started_entry_never_stays_started_for_ever", "type": "test_finish"}
running tests.test_actions.EntryTest.test_a_started_entry_settles_in_place
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.EntryTest.test_a_started_entry_settles_in_place", "type": "test_start"}
passed tests.test_actions.EntryTest.test_a_started_entry_settles_in_place (0.000s)
running tests.test_actions.EntryTest.test_an_entry_reads_as_its_own_kind_of_content
FORGEL_TEST_EVENT {"duration": 0.00013, "status": "passed", "test": "tests.test_actions.EntryTest.test_a_started_entry_settles_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.EntryTest.test_an_entry_reads_as_its_own_kind_of_content", "type": "test_start"}
passed tests.test_actions.EntryTest.test_an_entry_reads_as_its_own_kind_of_content (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000106, "status": "passed", "test": "tests.test_actions.EntryTest.test_an_entry_reads_as_its_own_kind_of_content", "type": "test_finish"}
running tests.test_actions.EntryTest.test_an_incoming_entry_does_not_move_a_scrolled_back_view
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.EntryTest.test_an_incoming_entry_does_not_move_a_scrolled_back_view", "type": "test_start"}
passed tests.test_actions.EntryTest.test_an_incoming_entry_does_not_move_a_scrolled_back_view (0.000s)
running tests.test_actions.EntryTest.test_each_action_is_one_entry_in_the_order_it_happened
FORGEL_TEST_EVENT {"duration": 0.000264, "status": "passed", "test": "tests.test_actions.EntryTest.test_an_incoming_entry_does_not_move_a_scrolled_back_view", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.EntryTest.test_each_action_is_one_entry_in_the_order_it_happened", "type": "test_start"}
passed tests.test_actions.EntryTest.test_each_action_is_one_entry_in_the_order_it_happened (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000141, "status": "passed", "test": "tests.test_actions.EntryTest.test_each_action_is_one_entry_in_the_order_it_happened", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.EntryTest.test_the_session_labelling_follows_the_owner_language", "type": "test_start"}
running tests.test_actions.EntryTest.test_the_session_labelling_follows_the_owner_language
passed tests.test_actions.EntryTest.test_the_session_labelling_follows_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_actions.EntryTest.test_the_session_labelling_follows_the_owner_language", "type": "test_finish"}
running tests.test_actions.LiveActionTest.test_a_failed_action_leaves_the_session_usable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.LiveActionTest.test_a_failed_action_leaves_the_session_usable", "type": "test_start"}
passed tests.test_actions.LiveActionTest.test_a_failed_action_leaves_the_session_usable (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072539, "status": "passed", "test": "tests.test_actions.LiveActionTest.test_a_failed_action_leaves_the_session_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.LiveActionTest.test_a_request_of_many_actions_shows_all_of_them_in_order", "type": "test_start"}
running tests.test_actions.LiveActionTest.test_a_request_of_many_actions_shows_all_of_them_in_order
passed tests.test_actions.LiveActionTest.test_a_request_of_many_actions_shows_all_of_them_in_order (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068555, "status": "passed", "test": "tests.test_actions.LiveActionTest.test_a_request_of_many_actions_shows_all_of_them_in_order", "type": "test_finish"}
running tests.test_actions.LiveActionTest.test_a_request_without_actions_shows_no_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.LiveActionTest.test_a_request_without_actions_shows_no_entry", "type": "test_start"}
passed tests.test_actions.LiveActionTest.test_a_request_without_actions_shows_no_entry (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068894, "status": "passed", "test": "tests.test_actions.LiveActionTest.test_a_request_without_actions_shows_no_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.LiveActionTest.test_a_started_action_shows_before_the_request_ends", "type": "test_start"}
running tests.test_actions.LiveActionTest.test_a_started_action_shows_before_the_request_ends
passed tests.test_actions.LiveActionTest.test_a_started_action_shows_before_the_request_ends (1.578s)
FORGEL_TEST_EVENT {"duration": 1.577502, "status": "passed", "test": "tests.test_actions.LiveActionTest.test_a_started_action_shows_before_the_request_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome", "type": "test_start"}
running tests.test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome
passed tests.test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064245, "status": "passed", "test": "tests.test_actions.LiveActionTest.test_an_action_reported_once_appears_once_as_its_outcome", "type": "test_finish"}
running tests.test_actions.LiveActionTest.test_the_entries_stay_with_their_turn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.LiveActionTest.test_the_entries_stay_with_their_turn", "type": "test_start"}
passed tests.test_actions.LiveActionTest.test_the_entries_stay_with_their_turn (0.092s)
running tests.test_actions.NonInterferenceTest.test_entries_arrive_without_touching_the_input_or_the_scroll
FORGEL_TEST_EVENT {"duration": 0.091887, "status": "passed", "test": "tests.test_actions.LiveActionTest.test_the_entries_stay_with_their_turn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.NonInterferenceTest.test_entries_arrive_without_touching_the_input_or_the_scroll", "type": "test_start"}
passed tests.test_actions.NonInterferenceTest.test_entries_arrive_without_touching_the_input_or_the_scroll (1.079s)
FORGEL_TEST_EVENT {"duration": 1.079155, "status": "passed", "test": "tests.test_actions.NonInterferenceTest.test_entries_arrive_without_touching_the_input_or_the_scroll", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.NonInterferenceTest.test_the_whole_target_is_one_key_away", "type": "test_start"}
running tests.test_actions.NonInterferenceTest.test_the_whole_target_is_one_key_away
passed tests.test_actions.NonInterferenceTest.test_the_whole_target_is_one_key_away (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069905, "status": "passed", "test": "tests.test_actions.NonInterferenceTest.test_the_whole_target_is_one_key_away", "type": "test_finish"}
running tests.test_actions.StreamEventTest.test_a_final_report_of_an_action_carries_its_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.StreamEventTest.test_a_final_report_of_an_action_carries_its_outcome", "type": "test_start"}
passed tests.test_actions.StreamEventTest.test_a_final_report_of_an_action_carries_its_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000197, "status": "passed", "test": "tests.test_actions.StreamEventTest.test_a_final_report_of_an_action_carries_its_outcome", "type": "test_finish"}
running tests.test_actions.StreamEventTest.test_a_single_report_is_the_final_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.StreamEventTest.test_a_single_report_is_the_final_outcome", "type": "test_start"}
passed tests.test_actions.StreamEventTest.test_a_single_report_is_the_final_outcome (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "tests.test_actions.StreamEventTest.test_a_single_report_is_the_final_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.StreamEventTest.test_a_started_action_is_an_event_of_its_own", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000132, "status": "passed", "test": "tests.test_actions.StreamEventTest.test_a_started_action_is_an_event_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.StreamEventTest.test_the_answer_text_is_still_text", "type": "test_start"}
running tests.test_actions.StreamEventTest.test_a_started_action_is_an_event_of_its_own
passed tests.test_actions.StreamEventTest.test_a_started_action_is_an_event_of_its_own (0.000s)
running tests.test_actions.StreamEventTest.test_the_answer_text_is_still_text
passed tests.test_actions.StreamEventTest.test_the_answer_text_is_still_text (0.000s)
running tests.test_actions.StreamEventTest.test_the_closing_envelope_is_not_an_event
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "tests.test_actions.StreamEventTest.test_the_answer_text_is_still_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.StreamEventTest.test_the_closing_envelope_is_not_an_event", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9e-05, "status": "passed", "test": "tests.test_actions.StreamEventTest.test_the_closing_envelope_is_not_an_event", "type": "test_finish"}
passed tests.test_actions.StreamEventTest.test_the_closing_envelope_is_not_an_event (0.000s)
running tests.test_actions.UnfinishedActionTest.test_an_engine_failure_marks_its_actions_not_completed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.UnfinishedActionTest.test_an_engine_failure_marks_its_actions_not_completed", "type": "test_start"}
passed tests.test_actions.UnfinishedActionTest.test_an_engine_failure_marks_its_actions_not_completed (0.072s)
FORGEL_TEST_EVENT {"duration": 0.072326, "status": "passed", "test": "tests.test_actions.UnfinishedActionTest.test_an_engine_failure_marks_its_actions_not_completed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_actions.UnfinishedActionTest.test_an_interrupted_request_marks_its_actions_not_completed", "type": "test_start"}
running tests.test_actions.UnfinishedActionTest.test_an_interrupted_request_marks_its_actions_not_completed
passed tests.test_actions.UnfinishedActionTest.test_an_interrupted_request_marks_its_actions_not_completed (0.106s)
FORGEL_TEST_EVENT {"duration": 0.105577, "status": "passed", "test": "tests.test_actions.UnfinishedActionTest.test_an_interrupted_request_marks_its_actions_not_completed", "type": "test_finish"}
running tests.test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing", "type": "test_start"}
passed tests.test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing (0.806s)
FORGEL_TEST_EVENT {"duration": 0.806479, "status": "passed", "test": "tests.test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing", "type": "test_finish"}
running tests.test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given", "type": "test_start"}
passed tests.test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given (0.088s)
running tests.test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown
FORGEL_TEST_EVENT {"duration": 0.088083, "status": "passed", "test": "tests.test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown", "type": "test_start"}
passed tests.test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown (0.211s)
FORGEL_TEST_EVENT {"duration": 0.210656, "status": "passed", "test": "tests.test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown", "type": "test_finish"}
running tests.test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently", "type": "test_start"}
passed tests.test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently (0.089s)
FORGEL_TEST_EVENT {"duration": 0.088828, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen
passed tests.test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen (0.084s)
FORGEL_TEST_EVENT {"duration": 0.08418, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for
passed tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for (0.101s)
FORGEL_TEST_EVENT {"duration": 0.100525, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues
passed tests.test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086686, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart
passed tests.test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart (0.100s)
FORGEL_TEST_EVENT {"duration": 0.09985, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away
passed tests.test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away (0.087s)
FORGEL_TEST_EVENT {"duration": 0.087492, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away", "type": "test_finish"}
running tests.test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits", "type": "test_start"}
passed tests.test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits (0.088s)
FORGEL_TEST_EVENT {"duration": 0.087538, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so", "type": "test_start"}
running tests.test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so
passed tests.test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000356, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so", "type": "test_finish"}
running tests.test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden", "type": "test_start"}
passed tests.test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000203, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show", "type": "test_start"}
running tests.test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show
passed tests.test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000726, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour", "type": "test_start"}
running tests.test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour
passed tests.test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000199, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour", "type": "test_finish"}
running tests.test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff", "type": "test_start"}
passed tests.test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000142, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff", "type": "test_finish"}
running tests.test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it", "type": "test_start"}
passed tests.test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000189, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it", "type": "test_finish"}
running tests.test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language", "type": "test_start"}
passed tests.test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000252, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language", "type": "test_finish"}
running tests.test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing", "type": "test_start"}
passed tests.test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing (0.000s)
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own", "type": "test_start"}
running tests.test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own
passed tests.test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own (0.000s)
running tests.test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own", "type": "test_finish"}
passed tests.test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event", "type": "test_start"}
running tests.test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_an_action_is_still_an_action", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00012, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_an_action_is_still_an_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide", "type": "test_start"}
passed tests.test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines (0.000s)
running tests.test_proposal.ProposalEventTest.test_an_action_is_still_an_action
passed tests.test_proposal.ProposalEventTest.test_an_action_is_still_an_action (0.000s)
running tests.test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in
passed tests.test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in (0.000s)
running tests.test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide
passed tests.test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide (0.520s)
FORGEL_TEST_EVENT {"duration": 0.519969, "status": "passed", "test": "tests.test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide", "type": "test_finish"}
running tests.test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance", "type": "test_start"}
passed tests.test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052302, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing", "type": "test_start"}
running tests.test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing
passed tests.test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064673, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted", "type": "test_start"}
running tests.test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted
passed tests.test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted (0.100s)
FORGEL_TEST_EVENT {"duration": 0.099661, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided", "type": "test_start"}
running tests.test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided
passed tests.test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063612, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided", "type": "test_finish"}
running tests.test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session", "type": "test_start"}
passed tests.test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session (0.101s)
running tests.test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing
FORGEL_TEST_EVENT {"duration": 0.101247, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing", "type": "test_start"}
passed tests.test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing (0.086s)
FORGEL_TEST_EVENT {"duration": 0.08579, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing", "type": "test_finish"}
running tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated", "type": "test_start"}
passed tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated (0.085s)
FORGEL_TEST_EVENT {"duration": 0.085224, "status": "passed", "test": "tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated", "type": "test_finish"}
running tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running", "type": "test_start"}
passed tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055016, "status": "passed", "test": "tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted", "type": "test_start"}
running tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted
passed tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060774, "status": "passed", "test": "tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted", "type": "test_finish"}
running tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged", "type": "test_start"}
passed tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052055, "status": "passed", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text", "type": "test_start"}
running tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text
passed tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text (0.083s)
FORGEL_TEST_EVENT {"duration": 0.083418, "status": "passed", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only", "type": "test_start"}
running tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only
passed tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only (0.510s)
FORGEL_TEST_EVENT {"duration": 0.510323, "status": "passed", "test": "tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered", "type": "test_start"}
running tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered
passed tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered (0.512s)
FORGEL_TEST_EVENT {"duration": 0.512236, "status": "passed", "test": "tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered", "type": "test_finish"}
running tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues", "type": "test_start"}
passed tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070333, "status": "passed", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues", "type": "test_finish"}
running tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues", "type": "test_start"}
passed tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues (0.123s)
running tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot
FORGEL_TEST_EVENT {"duration": 0.123193, "status": "passed", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot", "type": "test_start"}
passed tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot (0.379s)
FORGEL_TEST_EVENT {"duration": 0.378919, "status": "passed", "test": "tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion", "type": "test_start"}
running tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion
passed tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000404, "status": "passed", "test": "tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed", "type": "test_start"}
running tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed
passed tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000259, "status": "passed", "test": "tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed", "type": "test_finish"}
running tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it", "type": "test_start"}
passed tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it (0.107s)
FORGEL_TEST_EVENT {"duration": 0.107032, "status": "passed", "test": "tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues", "type": "test_start"}
running tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues
passed tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues (0.087s)
FORGEL_TEST_EVENT {"duration": 0.087224, "status": "passed", "test": "tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues", "type": "test_finish"}
running tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues", "type": "test_start"}
passed tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues (0.086s)
FORGEL_TEST_EVENT {"duration": 0.086018, "status": "passed", "test": "tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues", "type": "test_finish"}
running tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage", "type": "test_start"}
passed tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage (0.761s)
FORGEL_TEST_EVENT {"duration": 0.760858, "status": "passed", "test": "tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task", "type": "test_start"}
running tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task
passed tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054935, "status": "passed", "test": "tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_start"}
running tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it
passed tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it (0.075s)
FORGEL_TEST_EVENT {"duration": 0.07491, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_finish"}
running tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_start"}
passed tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064029, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_start"}
running tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity
passed tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity (0.075s)
FORGEL_TEST_EVENT {"duration": 0.074965, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_start"}
running tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry
passed tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry (0.080s)
FORGEL_TEST_EVENT {"duration": 0.080358, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_start"}
running tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing
passed tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing (2.643s)
FORGEL_TEST_EVENT {"duration": 2.643095, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_finish"}
running tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_start"}
passed tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay (2.503s)
FORGEL_TEST_EVENT {"duration": 2.50326, "status": "passed", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_finish"}
running tests.test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first", "type": "test_start"}
passed tests.test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first (3.399s)
FORGEL_TEST_EVENT {"duration": 3.398955, "status": "passed", "test": "tests.test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive", "type": "test_start"}
running tests.test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive
passed tests.test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive (4.043s)
FORGEL_TEST_EVENT {"duration": 4.042812, "status": "passed", "test": "tests.test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order", "type": "test_start"}
running tests.test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order
passed tests.test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order (3.095s)
FORGEL_TEST_EVENT {"duration": 3.095365, "status": "passed", "test": "tests.test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries", "type": "test_start"}
running tests.test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries
passed tests.test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries (2.807s)
FORGEL_TEST_EVENT {"duration": 2.807046, "status": "passed", "test": "tests.test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries", "type": "test_finish"}

----------------------------------------------------------------------
Ran 152 tests in 47.951s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 152, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
