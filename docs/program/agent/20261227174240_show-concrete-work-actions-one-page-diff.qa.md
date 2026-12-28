# Task QA: Show concrete work actions, one-page diffs with a truncation marker and release history in the main area

- Task: `20261227174240_show-concrete-work-actions-one-page-diff`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2026-12-28T18:49:37+00:00

## Checks

- environment e2e: fail (exit 1) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=live_activity,live_progress,diff,select_and_copy,scrolling,typing,resize_live,resize_cleanup,bounded_history python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [Users/okalistratov/Documents/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-q1v6ettj/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.1.0 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-q1v6ettj/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-q1v6ettj/client/bin/forgel-code, which reports forgel-code 0.16.0-alpha.2 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.16.0-alpha.2' and the engine running in this stack reports '0.24.0-alpha.4']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-7f4b29bf", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-7f4b29bf) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-7f4b29bf", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-7f4b29bf', expected 'terminal-e2e-7f4b29bf']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [, 'text': 'Daemon is running (pid 38011, engine 0.24.0-alpha.4). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 38011, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 38011, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::live_activity ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::live_activity", "type": "test_start"}
PASS live_activity: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-q1v6ettj before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
FAIL live activity: the concrete work actions and their results are shown as the request runs [ite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing and publishing the r… task: 20260102000004_checks-task the checks task · stage: implementing the change]
PASS live activity: the actions arrive successively over time rather than in one block at the end [ite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing and publishing the r… task: 20260102000004_checks-task the checks task · stage: implementing the change]
PASS live activity: a task status change is shown without the owner asking [ite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing and publishing the r… task: 20260102000004_checks-task the checks task · stage: implementing the change]
PASS live activity: a release stage transition is shown without the owner asking [ite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing and publishing the r… task: 20260102000004_checks-task the checks task · stage: implementing the change]
PASS live activity: the task status change and release stage transition appeared while the request was in flight [ease stage: finalization | ▸ release stage: working on the release tasks · release the live activity release | • release stage the live activity release: running → finalizing done | ▸ release stage: execution · release the live activity release | ▸ release stage: finalization · release the live activity release | in progress: 20260102000004_checks-task the checks task · release stage: finalization]
PASS live activity: running the verification checks is shown as an action with its result [ ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing and publishing the r… task: 20260102000004_checks-task the checks task · stage: running the quality checks]
PASS live activity: editing the project is shown as a change and its result applies on the owner's decision [ ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing and publishing the r… task: 20260102000004_checks-task the checks task · stage: running the quality checks]
PASS session: the installed client draws its prompt on the terminal [5_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live activity release · stage: finalizing the release task: 20260102000004_checks-task the checks task · stage: quality verification]
PASS live_activity: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS live_activity: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [38044, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 38044, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 38044, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 38044, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS live_activity: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS live_activity: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :22232, :22233; still running: none]
SCENARIO run_client_terminal_e2e.py::live_activity ... failed in 26.746s
SCENARIO run_client_terminal_e2e.py::live_progress ... started
FORGEL_TEST_EVENT {"duration": 26.746259, "status": "failed", "test": "run_client_terminal_e2e.py::live_activity", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::live_progress", "type": "test_start"}
PASS live_progress: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-q1v6ettj before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS live progress: sending a task shows the work in progress while the engine works [g on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live work of the selected project · stage: planning the releas… task: 20260101000104_tern-task tern · stage: implementing the change]
PASS live progress: the work shown keeps moving while the engine works [inished and the next queued task started while the request was still running; expected kite, lark, tern with the numbers 2, 4; the area names kite, lark, tern and states 2, 20260101000104, 20260101000105, 20260101000106, 4: 42: in progress: 20260101000105_kite-task kite · release stage: execution | 43: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS live progress: the session settles on the answer once the work ends [6_lark-task lark ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live work of the selected project · stage: working on the rele… task: 20260101000105_kite-task kite · stage: implementing the change]
PASS live progress: the visible progress names the release the engine is running with its current stage [6_lark-task lark ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live work of the selected project · stage: working on the rele… task: 20260101000105_kite-task kite · stage: implementing the change]
PASS live progress: the running work stays in one compact area that moved in place [expected the work in no more than two rows, drawn as one block, in the place it held before the work moved; the rows naming a task sit at [-3, -2], they sat at [-3, -2], and the area holds: 21: in progress: 20260101000105_kite-task kite · release stage: working on the release tasks | 22: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS live progress: the release stage named follows the release while it runs [6_lark-task lark ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · release: the live work of the selected project · stage: finalizing and publ… task: 20260101000105_kite-task kite · stage: implementing the change]
PASS live_progress: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS live_progress: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 38511, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 38511, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 38511, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS live_progress: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS live_progress: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :22234; still running: none]
SCENARIO run_client_terminal_e2e.py::live_progress ... passed in 30.253s
FORGEL_TEST_EVENT {"duration": 30.253491, "status": "passed", "test": "run_client_terminal_e2e.py::live_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::diff", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::diff ... started
PASS diff: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-q1v6ettj before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS diff: a change is drawn as a diff before anything is applied [the terminal names the file ['app/greeting.py +1 / -1'], marks the added line ["+ return 'hello there'"] and the removed line ["- return 'hello'"], and describes the change as 'Change the greeting into a friendly one.'; the file on disk is still "def greet() -> str:\n return 'hello'\n"]
FAIL diff: the session asks for the decision on the shown change [shows the whole diff.; while it waited the session wrote nothing for three seconds: False; it shows: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS diff: deciding the change applies exactly the shown diff [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS diff: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS diff: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 38951, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 38951, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 38951, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS diff: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS diff: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :22235; still running: none]
SCENARIO run_client_terminal_e2e.py::diff ... failed in 18.884s
SCENARIO run_client_terminal_e2e.py::select_and_copy ... started
FORGEL_TEST_EVENT {"duration": 18.883707, "status": "failed", "test": "run_client_terminal_e2e.py::diff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::select_and_copy", "type": "test_start"}
PASS select_and_copy: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-q1v6ettj before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS selection: a dragged selection stays after the pointer is released [after scrolling back 0 wheel turns a drag down to row 15 at y=203 selected 'The fixture is a single repository with two files.' and the terminal still owns that selection after the release: True]
PASS selection: the selection stays while the pointer moves over it [after the pointer moved over the screen the terminal still owns the selection and it still holds 16 row(s) unchanged: True]
PASS copy: the terminal copies exactly the selected text [te: the agent is working, the answer arrives as it is written ── answer ────────────────────────────────────────────────── The fixture is a single repository with two files.' and the selection held 'be the fixture briefly. state: the agent is working, the answer arrives as it is written ── answer ────────────────────────────────────────────────── The fixture is a single repository with two files.']
PASS selection: selecting and copying leave the screen as it was [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS select_and_copy: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS select_and_copy: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 39256, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 39256, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 39256, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS select_and_copy: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS select_and_copy: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :22236; still running: none]
SCENARIO run_client_terminal_e2e.py::select_and_copy ... passed in 50.952s
SCENARIO run_client_terminal_e2e.py::scrolling ... started
FORGEL_TEST_EVENT {"duration": 50.95188, "status": "passed", "test": "run_client_terminal_e2e.py::select_and_copy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::scrolling", "type": "test_start"}
PASS scrolling: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-q1v6ettj before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS scrolling: earlier output scrolls back intact [ad on a terminal that scrolls. Section 001 of the report, written to be read on a terminal that scrolls. Section 002 of the report, written to be read on a terminal that scrolls. Section 003 of the report, written to be read on a terminal that scrolls. Section 004 of the report, written to be read on a terminal that scrolls. Section 005 of the report, written to be read on a terminal that scrolls.]
PASS scrolling: scrolling neither reprints nor duplicates a row [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS scrolling: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS scrolling: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 39973, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 39973, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 39973, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS scrolling: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS scrolling: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :22237; still running: none]
SCENARIO run_client_terminal_e2e.py::scrolling ... passed in 61.723s
SCENARIO run_client_terminal_e2e.py::typing ... started
FORGEL_TEST_EVENT {"duration": 61.7232, "status": "passed", "test": "run_client_terminal_e2e.py::scrolling", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::typing", "type": "test_start"}
PASS typing: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-q1v6ettj before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS typing: the whole message is echoed and nothing above it is rewritten [prompt rows show '0103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingLatencyProbe │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘'; the rows above the input line are the same as the ones the terminal already had]
PASS typing: a typed character is on the screen at once [the first keystroke 'T' was measured at 0.0 ms (bound 100.0 ms)]
PASS typing: the character typed last is not delayed [the last keystroke 'e' was measured at 0.0 ms (bound 100.0 ms)]
PASS typing latency: the scripted answer starts arriving progressively on the terminal [ast: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: the answer kept arriving progressively on the terminal while the message was typed [ren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingWhileStreaming │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: the live work condition runs with a populated session on screen [ast: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: live work events arrived on the terminal while the message was typed [3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: search_files app ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> T │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: every keystroke typed in the idle and settled condition appears within 100 ms [0.0 ms (observation 1.7 ms), #4 'w' 0.0 ms (observation 1.8 ms), #5 'L' 0.0 ms (observation 2.0 ms), #6 'i' 0.0 ms (observation 1.7 ms), #7 'v' 0.0 ms (observation 1.7 ms), #8 'e' 0.0 ms (observation 1.7 ms), #9 'W' 0.0 ms (observation 1.5 ms), #10 'o' 0.0 ms (observation 1.6 ms), #11 'r' 0.0 ms (observation 1.2 ms), #12 'k' 0.0 ms (observation 1.6 ms); every keystroke is within the 100.0 ms bound]
PASS typing latency: every keystroke typed in the answer arriving progressively condition appears within 100 ms [ (observation 1.7 ms), #12 'S' 0.0 ms (observation 1.7 ms), #13 't' 0.0 ms (observation 2.1 ms), #14 'r' 0.0 ms (observation 1.6 ms), #15 'e' 0.0 ms (observation 1.5 ms), #16 'a' 0.0 ms (observation 1.6 ms), #17 'm' 0.0 ms (observation 1.5 ms), #18 'i' 0.0 ms (observation 1.6 ms), #19 'n' 0.0 ms (observation 1.7 ms), #20 'g' 0.0 ms (observation 1.7 ms); every keystroke is within the 100.0 ms bound]
FAIL typing latency: every keystroke typed in the live work events with a populated session condition appears within 100 ms [no keystroke of the live work events with a populated session condition was measured; every keystroke: #1 'T' never appeared; failed: the keystroke 'T' (#1) typed in the live work events with a populated session condition never appeared on the terminal screen in the input window]
FAIL typing latency: the slowest measured keystroke of the run is reported and within 100 ms [the slowest measured keystroke of the run is 'p' (#3) at 0.0 ms in the answer arriving progressively condition (bound 100.0 ms); failed: the keystroke 'T' (#1) typed in the live work events with a populated session condition never appeared on the terminal screen in the input window]
PASS typing: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS typing: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 40725, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 40725, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 40725, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS typing: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS typing: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :22238; still running: none]
SCENARIO run_client_terminal_e2e.py::typing ... failed in 41.665s
SCENARIO run_client_terminal_e2e.py::resize_live ... started
FORGEL_TEST_EVENT {"duration": 41.664531, "status": "failed", "test": "run_client_terminal_e2e.py::typing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::resize_live", "type": "test_start"}
PASS resize_live: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-q1v6ettj before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS resize live: repeated resizes while the input area holds text leave exactly one clean input frame and keep the input [k wren · queued 3, next: 20260101000105_kite-task kite ┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> This text must survive the resize. │ └───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
FAIL resize live: repeated resizes while work content is on screen leave exactly one clean input frame without stray fragments or duplicated borders [ed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS resize_live: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS resize_live: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [41415, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 41415, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 41415, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 41415, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS resize_live: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS resize_live: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :22239, :22240; still running: none]
SCENARIO run_client_terminal_e2e.py::resize_live ... failed in 36.291s
FORGEL_TEST_EVENT {"duration": 36.290848, "status": "failed", "test": "run_client_terminal_e2e.py::resize_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::resize_cleanup", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::resize_cleanup ... started
PASS resize_cleanup: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-q1v6ettj before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS resize cleanup: repeated resizes, narrower and wider than the start, leave no stray frame character or misplaced text [-line block stands directly below the frame; 60x18: the two-line block stands directly below the frame; 120x36: the two-line block stands directly below the frame; 46x16: the two-line block stands directly below the frame; 110x32: the two-line block stands directly below the frame; 64x20: the two-line block stands directly below the frame; 100x30: the two-line block stands directly below the frame]
PASS resize cleanup: the screen settles at the final size and writes nothing more [-line block stands directly below the frame; 60x18: the two-line block stands directly below the frame; 120x36: the two-line block stands directly below the frame; 46x16: the two-line block stands directly below the frame; 110x32: the two-line block stands directly below the frame; 64x20: the two-line block stands directly below the frame; 100x30: the two-line block stands directly below the frame]
PASS resize cleanup: a resize with text in the input window keeps the input content whole [expected the input window to keep 'This text must survive the resize.'; it holds 'This text must survive the resize.']
PASS resize cleanup: the cursor stays where it was in the input after the resizes [expected the next typed character '!' to land at the end of 'This text must survive the resize.'; the window holds 'This text must survive the resize.!']
PASS resize cleanup: a resize while an answer is drawn leaves a readable screen with the answer shown once [ed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS resize_cleanup: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS resize_cleanup: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 41916, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 41916, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 41916, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS resize_cleanup: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS resize_cleanup: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :22241; still running: none]
SCENARIO run_client_terminal_e2e.py::resize_cleanup ... passed in 38.680s
SCENARIO run_client_terminal_e2e.py::bounded_history ... started
FORGEL_TEST_EVENT {"duration": 38.68037, "status": "passed", "test": "run_client_terminal_e2e.py::resize_cleanup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::bounded_history", "type": "test_start"}
PASS bounded_history: the scenario begins with no daemon serving the run's home [ serving /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-q1v6ettj before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
FAIL bounded_history: the scenario could be exercised on the real terminal [stage intake and control · task 20260101000104_tern-task · retry of handle the owner m essage Describe the fixture briefly. ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS bounded_history: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS bounded_history: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [42477, 'host': 'Mac-mini.local', 'version': '0.24.0-alpha.4', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 42477, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 42477, 'started': False, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 42477, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS bounded_history: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS bounded_history: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :22242, :22243; still running: none]
SCENARIO run_client_terminal_e2e.py::bounded_history ... failed in 60.165s
FORGEL_TEST_EVENT {"duration": 60.164954, "status": "failed", "test": "run_client_terminal_e2e.py::bounded_history", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 9 of 9 scenario(s) and reported the finished outcome of 9; missing: none]
PASS state reset: the run stays within its duration budget and the reset between scenarios is not its dominant cost [the 9 scenario(s) ran in 365.4s of the 1800s budget and the state reset between them took 9.09s (limit 91.34s)]
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
FAIL client terminal e2e is red: live activity: the concrete work actions and their results are shown as the request runs, diff: the session asks for the decision on the shown change, typing latency: every keystroke typed in the live work events with a populated session condition appears within 100 ms, typing latency: the slowest measured keystroke of the run is reported and within 100 ms, resize live: repeated resizes while work content is on screen leave exactly one clean input frame without stray fragments or duplicated borders, bounded_history: the scenario could be exercised on the real terminal
FORGEL_TEST_EVENT {"failed": 5, "passed": 4, "skipped": 0, "status": "failed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_work_history_and_diffs tests.test_proposal tests.test_work_feed tests.test_live_activity tests.test_live_order
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_work_history_and_diffs.ConcreteActionTest.test_a_running_action_updates_in_place_with_progress_and_a_retry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_a_running_action_updates_in_place_with_progress_and_a_retry", "type": "test_start"}
passed tests.test_work_history_and_diffs.ConcreteActionTest.test_a_running_action_updates_in_place_with_progress_and_a_retry (0.160s)
running tests.test_work_history_and_diffs.ConcreteActionTest.test_quiet_reports_add_nothing_and_project_scope_holds
FORGEL_TEST_EVENT {"duration": 0.159944, "status": "passed", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_a_running_action_updates_in_place_with_progress_and_a_retry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_quiet_reports_add_nothing_and_project_scope_holds", "type": "test_start"}
passed tests.test_work_history_and_diffs.ConcreteActionTest.test_quiet_reports_add_nothing_and_project_scope_holds (0.513s)
FORGEL_TEST_EVENT {"duration": 0.512569, "status": "passed", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_quiet_reports_add_nothing_and_project_scope_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_release_stage_entries_name_their_project_and_respect_scope", "type": "test_start"}
running tests.test_work_history_and_diffs.ConcreteActionTest.test_release_stage_entries_name_their_project_and_respect_scope
passed tests.test_work_history_and_diffs.ConcreteActionTest.test_release_stage_entries_name_their_project_and_respect_scope (0.108s)
FORGEL_TEST_EVENT {"duration": 0.10753, "status": "passed", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_release_stage_entries_name_their_project_and_respect_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_with_no_project_each_action_names_its_project", "type": "test_start"}
running tests.test_work_history_and_diffs.ConcreteActionTest.test_with_no_project_each_action_names_its_project
passed tests.test_work_history_and_diffs.ConcreteActionTest.test_with_no_project_each_action_names_its_project (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085545, "status": "passed", "test": "tests.test_work_history_and_diffs.ConcreteActionTest.test_with_no_project_each_action_names_its_project", "type": "test_finish"}
running tests.test_work_history_and_diffs.DiffPageTest.test_the_page_follows_window_height_and_marks_a_shortened_diff
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_the_page_follows_window_height_and_marks_a_shortened_diff", "type": "test_start"}
passed tests.test_work_history_and_diffs.DiffPageTest.test_the_page_follows_window_height_and_marks_a_shortened_diff (0.004s)
running tests.test_work_history_and_diffs.DiffPageTest.test_the_rest_of_a_shortened_change_is_reachable_without_running_work
FORGEL_TEST_EVENT {"duration": 0.004112, "status": "passed", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_the_page_follows_window_height_and_marks_a_shortened_diff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_the_rest_of_a_shortened_change_is_reachable_without_running_work", "type": "test_start"}
passed tests.test_work_history_and_diffs.DiffPageTest.test_the_rest_of_a_shortened_change_is_reachable_without_running_work (0.002s)
running tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_feed_action_that_stays_running_keeps_later_entries_moving
FORGEL_TEST_EVENT {"duration": 0.001899, "status": "passed", "test": "tests.test_work_history_and_diffs.DiffPageTest.test_the_rest_of_a_shortened_change_is_reachable_without_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_feed_action_that_stays_running_keeps_later_entries_moving", "type": "test_start"}
passed tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_feed_action_that_stays_running_keeps_later_entries_moving (2.148s)
FORGEL_TEST_EVENT {"duration": 2.148089, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_feed_action_that_stays_running_keeps_later_entries_moving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_pending_feed_action_is_shown_when_the_request_ends", "type": "test_start"}
running tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_pending_feed_action_is_shown_when_the_request_ends
passed tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_pending_feed_action_is_shown_when_the_request_ends (1.339s)
FORGEL_TEST_EVENT {"duration": 1.338903, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_pending_feed_action_is_shown_when_the_request_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_proposal_diff_is_drawn_while_a_started_action_waits", "type": "test_start"}
running tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_proposal_diff_is_drawn_while_a_started_action_waits
passed tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_proposal_diff_is_drawn_while_a_started_action_waits (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052189, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_proposal_diff_is_drawn_while_a_started_action_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_action_holds_later_entries_in_order_until_its_block_ends", "type": "test_start"}
running tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_action_holds_later_entries_in_order_until_its_block_ends
passed tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_action_holds_later_entries_in_order_until_its_block_ends (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059445, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_action_holds_later_entries_in_order_until_its_block_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_feed_action_never_holds_back_later_entries", "type": "test_start"}
running tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_feed_action_never_holds_back_later_entries
passed tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_feed_action_never_holds_back_later_entries (0.160s)
FORGEL_TEST_EVENT {"duration": 0.159913, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_running_feed_action_never_holds_back_later_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_started_request_action_is_drawn_once_with_its_outcome_behind_it", "type": "test_start"}
running tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_started_request_action_is_drawn_once_with_its_outcome_behind_it
passed tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_started_request_action_is_drawn_once_with_its_outcome_behind_it (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052301, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnLiveOrderTest.test_a_started_request_action_is_drawn_once_with_its_outcome_behind_it", "type": "test_finish"}
running tests.test_work_history_and_diffs.DrawnScreenTest.test_the_drawn_terminal_shows_the_settled_action_result_and_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnScreenTest.test_the_drawn_terminal_shows_the_settled_action_result_and_reason", "type": "test_start"}
passed tests.test_work_history_and_diffs.DrawnScreenTest.test_the_drawn_terminal_shows_the_settled_action_result_and_reason (0.157s)
FORGEL_TEST_EVENT {"duration": 0.156603, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnScreenTest.test_the_drawn_terminal_shows_the_settled_action_result_and_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.DrawnShortDiffTest.test_a_shortened_feed_diff_stays_reachable_after_later_entries", "type": "test_start"}
running tests.test_work_history_and_diffs.DrawnShortDiffTest.test_a_shortened_feed_diff_stays_reachable_after_later_entries
passed tests.test_work_history_and_diffs.DrawnShortDiffTest.test_a_shortened_feed_diff_stays_reachable_after_later_entries (0.108s)
FORGEL_TEST_EVENT {"duration": 0.108254, "status": "passed", "test": "tests.test_work_history_and_diffs.DrawnShortDiffTest.test_a_shortened_feed_diff_stays_reachable_after_later_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.FeedDetailTest.test_the_reported_detail_is_the_result_or_the_failure_cause", "type": "test_start"}
running tests.test_work_history_and_diffs.FeedDetailTest.test_the_reported_detail_is_the_result_or_the_failure_cause
passed tests.test_work_history_and_diffs.FeedDetailTest.test_the_reported_detail_is_the_result_or_the_failure_cause (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000663, "status": "passed", "test": "tests.test_work_history_and_diffs.FeedDetailTest.test_the_reported_detail_is_the_result_or_the_failure_cause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.FeedMaskingTest.test_engine_reported_key_material_never_reaches_the_screen", "type": "test_start"}
running tests.test_work_history_and_diffs.FeedMaskingTest.test_engine_reported_key_material_never_reaches_the_screen
passed tests.test_work_history_and_diffs.FeedMaskingTest.test_engine_reported_key_material_never_reaches_the_screen (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057447, "status": "passed", "test": "tests.test_work_history_and_diffs.FeedMaskingTest.test_engine_reported_key_material_never_reaches_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReleaseRowTest.test_the_release_row_names_the_stage_and_follows_it", "type": "test_start"}
running tests.test_work_history_and_diffs.ReleaseRowTest.test_the_release_row_names_the_stage_and_follows_it
passed tests.test_work_history_and_diffs.ReleaseRowTest.test_the_release_row_names_the_stage_and_follows_it (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057809, "status": "passed", "test": "tests.test_work_history_and_diffs.ReleaseRowTest.test_the_release_row_names_the_stage_and_follows_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.RepeatedActionTest.test_reports_without_an_id_update_one_entry_without_new_output", "type": "test_start"}
running tests.test_work_history_and_diffs.RepeatedActionTest.test_reports_without_an_id_update_one_entry_without_new_output
passed tests.test_work_history_and_diffs.RepeatedActionTest.test_reports_without_an_id_update_one_entry_without_new_output (0.561s)
FORGEL_TEST_EVENT {"duration": 0.56084, "status": "passed", "test": "tests.test_work_history_and_diffs.RepeatedActionTest.test_reports_without_an_id_update_one_entry_without_new_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReportedChangeTest.test_a_reported_code_change_is_shown_as_a_diff_with_the_rest_on_request", "type": "test_start"}
running tests.test_work_history_and_diffs.ReportedChangeTest.test_a_reported_code_change_is_shown_as_a_diff_with_the_rest_on_request
passed tests.test_work_history_and_diffs.ReportedChangeTest.test_a_reported_code_change_is_shown_as_a_diff_with_the_rest_on_request (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052149, "status": "passed", "test": "tests.test_work_history_and_diffs.ReportedChangeTest.test_a_reported_code_change_is_shown_as_a_diff_with_the_rest_on_request", "type": "test_finish"}
running tests.test_work_history_and_diffs.ReportedHistoryTest.test_a_long_reported_history_is_bounded_to_one_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_a_long_reported_history_is_bounded_to_one_page", "type": "test_start"}
passed tests.test_work_history_and_diffs.ReportedHistoryTest.test_a_long_reported_history_is_bounded_to_one_page (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052035, "status": "passed", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_a_long_reported_history_is_bounded_to_one_page", "type": "test_finish"}
running tests.test_work_history_and_diffs.ReportedHistoryTest.test_recent_history_and_current_stage_are_shown_once_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_recent_history_and_current_stage_are_shown_once_in_order", "type": "test_start"}
passed tests.test_work_history_and_diffs.ReportedHistoryTest.test_recent_history_and_current_stage_are_shown_once_in_order (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051624, "status": "passed", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_recent_history_and_current_stage_are_shown_once_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_is_shown_in_order_without_a_replayed_stage", "type": "test_start"}
running tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_is_shown_in_order_without_a_replayed_stage
passed tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_is_shown_in_order_without_a_replayed_stage (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052268, "status": "passed", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_is_shown_in_order_without_a_replayed_stage", "type": "test_finish"}
running tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_shows_the_stage_passed_through
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_shows_the_stage_passed_through", "type": "test_start"}
passed tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_shows_the_stage_passed_through (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052242, "status": "passed", "test": "tests.test_work_history_and_diffs.ReportedHistoryTest.test_reported_history_shows_the_stage_passed_through", "type": "test_finish"}
running tests.test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing", "type": "test_start"}
passed tests.test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing (3.197s)
FORGEL_TEST_EVENT {"duration": 3.19702, "status": "passed", "test": "tests.test_proposal.EndingDuringDecisionTest.test_ending_the_session_while_the_decision_waits_applies_nothing", "type": "test_finish"}
running tests.test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given", "type": "test_start"}
passed tests.test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given (0.085s)
FORGEL_TEST_EVENT {"duration": 0.084642, "status": "passed", "test": "tests.test_proposal.LanguageTest.test_the_labels_follow_the_owner_while_the_content_stays_as_given", "type": "test_finish"}
running tests.test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown", "type": "test_start"}
passed tests.test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown (0.172s)
FORGEL_TEST_EVENT {"duration": 0.17193, "status": "passed", "test": "tests.test_proposal.LargeProposalTest.test_the_decision_is_reachable_before_every_line_is_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently
FORGEL_TEST_EVENT {"duration": 0.083876, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen", "type": "test_start"}
passed tests.test_proposal.LiveProposalTest.test_a_rejection_is_delivered_and_reads_differently (0.084s)
running tests.test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen
passed tests.test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen (0.082s)
FORGEL_TEST_EVENT {"duration": 0.08243, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_answer_and_the_named_diffs_stay_on_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for
passed tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for (0.103s)
running tests.test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues
FORGEL_TEST_EVENT {"duration": 0.102938, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues", "type": "test_start"}
passed tests.test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues (0.083s)
FORGEL_TEST_EVENT {"duration": 0.083392, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_decision_is_taken_with_one_key_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart
passed tests.test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart (0.101s)
FORGEL_TEST_EVENT {"duration": 0.100513, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_decision_stays_with_its_proposal_after_a_restart", "type": "test_finish"}
running tests.test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away", "type": "test_start"}
passed tests.test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away (0.090s)
FORGEL_TEST_EVENT {"duration": 0.0904, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_the_whole_diff_of_a_tall_proposal_is_one_key_away", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits", "type": "test_start"}
running tests.test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits
passed tests.test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits (0.088s)
FORGEL_TEST_EVENT {"duration": 0.087817, "status": "passed", "test": "tests.test_proposal.LiveProposalTest.test_typed_text_never_reaches_the_agent_while_the_decision_waits", "type": "test_finish"}
running tests.test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so", "type": "test_start"}
passed tests.test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000188, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_a_file_without_lines_this_session_can_read_says_so", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden", "type": "test_start"}
running tests.test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden
passed tests.test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000203, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_a_part_that_cannot_be_shown_is_named_instead_of_hidden", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show", "type": "test_start"}
running tests.test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show
passed tests.test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000513, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_a_taller_diff_states_the_lines_it_does_not_show", "type": "test_finish"}
running tests.test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour", "type": "test_start"}
passed tests.test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000208, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_added_and_removed_content_is_marked_without_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff", "type": "test_start"}
running tests.test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff
passed tests.test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000191, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_each_file_is_one_named_diff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it", "type": "test_start"}
running tests.test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it
passed tests.test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it (0.000s)
running tests.test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language
FORGEL_TEST_EVENT {"duration": 0.000261, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_the_counts_of_each_file_and_of_the_proposal_match_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language", "type": "test_start"}
passed tests.test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000211, "status": "passed", "test": "tests.test_proposal.ProposalDrawingTest.test_the_session_wording_follows_the_owner_language", "type": "test_finish"}
running tests.test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing", "type": "test_start"}
passed tests.test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing (0.000s)
running tests.test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_a_file_whose_lines_cannot_be_read_is_named_as_missing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own", "type": "test_start"}
passed tests.test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own (0.000s)
running tests.test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_a_proposal_is_an_event_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines", "type": "test_start"}
passed tests.test_proposal.ProposalEventTest.test_a_proposal_without_file_changes_is_no_event (0.000s)
running tests.test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines
passed tests.test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines (0.000s)
running tests.test_proposal.ProposalEventTest.test_an_action_is_still_an_action
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_a_unified_diff_is_read_as_its_added_and_removed_lines", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_an_action_is_still_an_action", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_an_action_is_still_an_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in", "type": "test_start"}
passed tests.test_proposal.ProposalEventTest.test_an_action_is_still_an_action (0.000s)
running tests.test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in
passed tests.test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in (0.000s)
running tests.test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_proposal.ProposalEventTest.test_the_lines_of_a_file_keep_the_order_they_were_reported_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide", "type": "test_start"}
passed tests.test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide (0.522s)
FORGEL_TEST_EVENT {"duration": 0.521836, "status": "passed", "test": "tests.test_proposal.ScriptedRunTest.test_a_scripted_request_is_never_asked_to_decide", "type": "test_finish"}
running tests.test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance", "type": "test_start"}
passed tests.test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053311, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_a_decision_that_cannot_be_delivered_is_not_an_acceptance", "type": "test_finish"}
running tests.test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing", "type": "test_start"}
passed tests.test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing (0.064s)
FORGEL_TEST_EVENT {"duration": 0.0641, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_a_proposal_without_file_changes_asks_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted", "type": "test_start"}
running tests.test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted
passed tests.test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted (0.102s)
FORGEL_TEST_EVENT {"duration": 0.101514, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_an_error_answer_does_not_mark_the_proposal_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided", "type": "test_start"}
running tests.test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided
passed tests.test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066745, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_an_error_before_the_decision_is_stated_as_undecided", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session", "type": "test_start"}
running tests.test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session
passed tests.test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session (0.100s)
FORGEL_TEST_EVENT {"duration": 0.100227, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_cancelling_the_prompt_applies_nothing_and_keeps_the_session", "type": "test_finish"}
running tests.test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing", "type": "test_start"}
passed tests.test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing (0.085s)
FORGEL_TEST_EVENT {"duration": 0.085087, "status": "passed", "test": "tests.test_proposal.UndecidedProposalTest.test_interrupting_the_prompt_applies_nothing", "type": "test_finish"}
running tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated", "type": "test_start"}
passed tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated (0.088s)
FORGEL_TEST_EVENT {"duration": 0.087774, "status": "passed", "test": "tests.test_work_feed.AnswerInputEndTest.test_owner_input_reaches_the_running_request_and_its_end_is_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running", "type": "test_start"}
running tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running
passed tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055156, "status": "passed", "test": "tests.test_work_feed.EngineLifecycleTest.test_a_work_request_starts_the_local_daemon_when_none_is_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted", "type": "test_start"}
running tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted
passed tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065741, "status": "passed", "test": "tests.test_work_feed.InterruptOutcomeTest.test_a_completed_request_is_not_reported_interrupted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged", "type": "test_start"}
running tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged
passed tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051851, "status": "passed", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupt_with_no_request_running_leaves_the_session_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text", "type": "test_start"}
running tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text
passed tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084444, "status": "passed", "test": "tests.test_work_feed.InterruptOutcomeTest.test_an_interrupted_request_reaches_the_daemon_and_keeps_the_shown_text", "type": "test_finish"}
running tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only", "type": "test_start"}
passed tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only (0.514s)
running tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered
FORGEL_TEST_EVENT {"duration": 0.513557, "status": "passed", "test": "tests.test_work_feed.ProjectScopeTest.test_with_a_project_set_the_feed_subscribes_to_that_project_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered", "type": "test_start"}
passed tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered (0.513s)
FORGEL_TEST_EVENT {"duration": 0.513217, "status": "passed", "test": "tests.test_work_feed.ProjectScopeTest.test_with_no_project_set_the_feed_shows_every_project_unfiltered", "type": "test_finish"}
running tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues", "type": "test_start"}
passed tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues (0.074s)
FORGEL_TEST_EVENT {"duration": 0.073964, "status": "passed", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_incompatible_protocol_version_is_reported_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues", "type": "test_start"}
running tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues
passed tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues (0.124s)
FORGEL_TEST_EVENT {"duration": 0.123897, "status": "passed", "test": "tests.test_work_feed.ProtocolFailureTest.test_an_unavailable_daemon_is_reported_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot", "type": "test_start"}
running tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot
passed tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot (0.381s)
FORGEL_TEST_EVENT {"duration": 0.381288, "status": "passed", "test": "tests.test_work_feed.RestoredSubscriptionTest.test_a_restored_subscription_continues_from_a_fresh_snapshot", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion", "type": "test_start"}
running tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion
passed tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion (0.000s)
running tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed
FORGEL_TEST_EVENT {"duration": 0.000324, "status": "passed", "test": "tests.test_work_feed.RunnerCompletionTest.test_an_interrupt_during_the_outcome_still_reports_the_completion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed", "type": "test_start"}
passed tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed (0.000s)
running tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it
FORGEL_TEST_EVENT {"duration": 0.000365, "status": "passed", "test": "tests.test_work_feed.RunnerCompletionTest.test_interrupt_after_the_outcome_arrived_keeps_the_request_completed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it", "type": "test_start"}
passed tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it (0.105s)
running tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues
FORGEL_TEST_EVENT {"duration": 0.10475, "status": "passed", "test": "tests.test_work_feed.SnapshotAndEventsTest.test_a_snapshot_establishes_state_and_later_events_move_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues", "type": "test_start"}
passed tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues (0.085s)
running tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues
FORGEL_TEST_EVENT {"duration": 0.084821, "status": "passed", "test": "tests.test_work_feed.StreamFailureTest.test_a_failed_stream_after_text_keeps_the_shown_text_and_the_session_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues", "type": "test_start"}
passed tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072964, "status": "passed", "test": "tests.test_work_feed.StreamFailureTest.test_a_stream_that_ends_before_the_outcome_keeps_the_shown_text_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage", "type": "test_start"}
running tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage
passed tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage (0.738s)
FORGEL_TEST_EVENT {"duration": 0.737598, "status": "passed", "test": "tests.test_work_feed.WorkFrameShapeTest.test_action_activity_never_moves_a_task_status_or_the_release_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task", "type": "test_start"}
running tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task
passed tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055918, "status": "passed", "test": "tests.test_work_feed.WorkFrameShapeTest.test_the_snapshot_work_kind_never_becomes_a_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_start"}
running tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it
passed tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085604, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_finish"}
running tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_start"}
passed tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068743, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_start"}
running tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity
passed tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity (0.144s)
FORGEL_TEST_EVENT {"duration": 0.143981, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_start"}
running tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry
passed tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry (0.093s)
FORGEL_TEST_EVENT {"duration": 0.09261, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_start"}
running tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing
passed tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing (2.742s)
FORGEL_TEST_EVENT {"duration": 2.741794, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_finish"}
running tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_start"}
passed tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay (2.481s)
FORGEL_TEST_EVENT {"duration": 2.480762, "status": "passed", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_finish"}
running tests.test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first", "type": "test_start"}
passed tests.test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first (4.134s)
running tests.test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive
FORGEL_TEST_EVENT {"duration": 4.134426, "status": "passed", "test": "tests.test_live_order.LiveOrderTest.test_a_tool_activity_that_arrives_first_stays_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive", "type": "test_start"}
passed tests.test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive (3.190s)
FORGEL_TEST_EVENT {"duration": 3.190399, "status": "passed", "test": "tests.test_live_order.LiveOrderTest.test_shown_entries_keep_their_place_as_later_entries_arrive", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order", "type": "test_start"}
running tests.test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order
passed tests.test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order (3.084s)
FORGEL_TEST_EVENT {"duration": 3.084192, "status": "passed", "test": "tests.test_live_order.LiveOrderTest.test_task_change_tool_activity_and_stage_change_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries", "type": "test_start"}
running tests.test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries
passed tests.test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries (2.794s)
FORGEL_TEST_EVENT {"duration": 2.794014, "status": "passed", "test": "tests.test_live_order.LiveOrderTest.test_the_resting_section_summarises_without_reordering_the_entries", "type": "test_finish"}

----------------------------------------------------------------------
Ran 80 tests in 32.798s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 80, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
