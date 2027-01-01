# Task QA: Keep the work-state area and its selection intact on the real terminal

- Task: `20270101171659_keep-the-work-state-area-and-its-selecti`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2027-01-01T21:26:40+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=work_state,work_movement,work_block_live,select_and_copy,idle,typing python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [ts/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-p60kb3cu/forgel-client-terminal-2om8uezf/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.3.0a1 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-p60kb3cu/forgel-client-terminal-2om8uezf/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-p60kb3cu/forgel-client-terminal-2om8uezf/client/bin/forgel-code, which reports forgel-code 0.18.0-alpha.5 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.18.0-alpha.5' and the engine running in this stack reports '0.27.0-alpha.9']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-a30c5d7c", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-a30c5d7c) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-a30c5d7c", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-a30c5d7c', expected 'terminal-e2e-a30c5d7c']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [, 'text': 'Daemon is running (pid 78748, engine 0.27.0-alpha.9). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 78748, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 78748, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::work_state ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::work_state", "type": "test_start"}
PASS work_state: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-p60kb3cu/forgel-client-terminal-2om8uezf before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS work state: the selected project's work is drawn in an area of at most two rows [expected the work of 'terminal e2e' in no more than two rows above the input line; the terminal drew 2 row(s) naming a task of a fixture project, above the input line: True: 23: in progress: 20260101000104_tern-task tern | 24: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: the area names the task in progress, the last completed task and the next queued task with their counts [expected kite, tern, wren, with 3 completed and 3 still queued; the area names kite, tern, wren and states the numbers 20260101000103, 20260101000104, 20260101000105, 3: 23: in progress: 20260101000104_tern-task tern | 24: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: the project's completed tasks are not printed as one continuous list [expected no listing of the finished tasks on the first screen; the screen names the tasks kite, tern, wren in 2 row(s) and names no task outside the area: 23: in progress: 20260101000104_tern-task tern | 24: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: a selection over the area stays put and copies it [l pointer drag over the area selected the tasks kite, tern, wren; after the pointer moved over the screen the terminal still owned the selection: True and it still held it unchanged; the copy holds '01000104_tern-task tern: execution → implementing the change in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite']
PASS work_state: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS work_state: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 78785, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 78785, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 78785, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS work_state: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS work_state: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :8180; still running: none]
SCENARIO run_client_terminal_e2e.py::work_state ... passed in 8.117s
SCENARIO run_client_terminal_e2e.py::work_movement ... started
FORGEL_TEST_EVENT {"duration": 8.116598, "status": "passed", "test": "run_client_terminal_e2e.py::work_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::work_movement", "type": "test_start"}
PASS work_movement: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-p60kb3cu/forgel-client-terminal-2om8uezf before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS work movement: the message sent while the session stayed open is answered within its limit [260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark … current action: answer the owner terminal e2e ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS work movement: the same area now names the new task in progress, the task that has just finished and the next queued task with their counts [task finished and the next queued task started while the session stayed open; expected kite, lark, tern, with 4 completed and 2 still queued; the area names kite, lark, tern and states the numbers 2, 20260101000104, 20260101000105, 20260101000106, 4: 34: in progress: 20260101000105_kite-task kite | 35: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS work movement: the area moved in place without a new line per change or a reprinted history block [expected the area in the same place, its 2 row(s) holding the moved work and nothing of the finished history; the rows naming a task sat at [-3, -2] before the work moved and [-4, -3] after it, and the screen names the tasks kite, lark, tern: 34: in progress: 20260101000105_kite-task kite | 35: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS work_movement: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS work_movement: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 78950, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 78950, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 78950, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS work_movement: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS work_movement: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :8181; still running: none]
SCENARIO run_client_terminal_e2e.py::work_movement ... passed in 8.511s
FORGEL_TEST_EVENT {"duration": 8.510833, "status": "passed", "test": "run_client_terminal_e2e.py::work_movement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::work_block_live", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::work_block_live ... started
PASS work_block_live: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-p60kb3cu/forgel-client-terminal-2om8uezf before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS work block: two lines directly below the input window name the current project, release and task with the engine's stages and task counts [────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e empty · release: the verification release · stage: working on the release tasks · tasks: 1 of 3 finished task: 20260102000002_beryl-task the beryl task · stage: implementing the change]
PASS work block: the block changes by itself while the session stays open through planning, execution, verification, review, audit and finalization and keeps its two lines directly below the input window with no artefacts elsewhere [──────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e empty · release: the verification release · stage: finalizing and publishing the release · tasks: 3 of 3 finished no task under way; failed: none]
PASS work_block_live: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS work_block_live: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 79130, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 79130, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 79130, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS work_block_live: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS work_block_live: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :8182; still running: none]
SCENARIO run_client_terminal_e2e.py::work_block_live ... passed in 12.738s
FORGEL_TEST_EVENT {"duration": 12.738006, "status": "passed", "test": "run_client_terminal_e2e.py::work_block_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::select_and_copy", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::select_and_copy ... started
PASS select_and_copy: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-p60kb3cu/forgel-client-terminal-2om8uezf before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS session: the installed client draws its prompt on the terminal [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS selection: a dragged selection stays after the pointer is released [after scrolling back 0 wheel turns a drag down to row 7 at y=98 selected 'The fixture is a single repository with two files.' and the terminal still owns that selection after the release: True]
PASS selection: the selection stays while the pointer moves over it [after the pointer moved over the screen the terminal still owns the selection and it still holds 8 row(s) unchanged: True]
PASS copy: the terminal copies exactly the selected text [te: the agent is working, the answer arrives as it is written ── answer ────────────────────────────────────────────────── The fixture is a single repository with two files.' and the selection held 'be the fixture briefly. state: the agent is working, the answer arrives as it is written ── answer ────────────────────────────────────────────────── The fixture is a single repository with two files.']
PASS selection: selecting and copying leave the screen as it was [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS select_and_copy: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS select_and_copy: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 79327, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 79327, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 79327, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS select_and_copy: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS select_and_copy: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :8183; still running: none]
SCENARIO run_client_terminal_e2e.py::select_and_copy ... passed in 51.285s
FORGEL_TEST_EVENT {"duration": 51.2851, "status": "passed", "test": "run_client_terminal_e2e.py::select_and_copy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::idle", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::idle ... started
PASS idle: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-p60kb3cu/forgel-client-terminal-2om8uezf before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS idle: an idle session writes nothing [the terminal read the same before and after five idle seconds: True; the screen it rests on is: ───────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way; changed rows: none]
PASS idle: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS idle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 80031, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 80031, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 80031, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS idle: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS idle: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :8184; still running: none]
SCENARIO run_client_terminal_e2e.py::idle ... passed in 13.737s
SCENARIO run_client_terminal_e2e.py::typing ... started
FORGEL_TEST_EVENT {"duration": 13.736513, "status": "passed", "test": "run_client_terminal_e2e.py::idle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::typing", "type": "test_start"}
PASS typing: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-p60kb3cu/forgel-client-terminal-2om8uezf before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS typing: the whole message is echoed and nothing above it is rewritten [prompt rows show '0103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingLatencyProbe │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘'; the rows above the input line are the same as the ones the terminal already had]
PASS typing: a typed character is on the screen at once [the first keystroke 'T' was measured at 0.0 ms (bound 100.0 ms)]
PASS typing: the character typed last is not delayed [the last keystroke 'e' was measured at 0.0 ms (bound 100.0 ms)]
PASS typing latency: the scripted answer starts arriving progressively on the terminal [ast: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: the answer kept arriving progressively on the terminal while the message was typed [k wren · queued 3, next: 20260101000105_kite-task kite … current action: answer the owner terminal e2e ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingWhileStreaming │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: the live work condition runs with a populated session on screen [ast: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: live work events arrived on the terminal while the message was typed [ction: read_file app/fixture_notes/for_the_owner/written_for_the_activity_view/and_kept_… ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingWhileWorkRunsDuringLiveWork │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: every keystroke typed in the idle and settled condition appears within 100 ms [0.0 ms (observation 1.5 ms), #4 'w' 0.0 ms (observation 1.5 ms), #5 'L' 0.0 ms (observation 1.5 ms), #6 'i' 0.0 ms (observation 1.4 ms), #7 'v' 0.0 ms (observation 1.4 ms), #8 'e' 0.0 ms (observation 2.1 ms), #9 'W' 0.0 ms (observation 1.8 ms), #10 'o' 0.0 ms (observation 2.0 ms), #11 'r' 0.0 ms (observation 1.5 ms), #12 'k' 0.0 ms (observation 1.5 ms); every keystroke is within the 100.0 ms bound]
PASS typing latency: every keystroke typed in the answer arriving progressively condition appears within 100 ms [ (observation 1.4 ms), #12 'S' 0.0 ms (observation 1.4 ms), #13 't' 0.0 ms (observation 1.4 ms), #14 'r' 0.0 ms (observation 1.8 ms), #15 'e' 0.0 ms (observation 2.1 ms), #16 'a' 1.8 ms (observation 1.5 ms), #17 'm' 1.5 ms (observation 1.4 ms), #18 'i' 0.0 ms (observation 1.5 ms), #19 'n' 0.0 ms (observation 1.5 ms), #20 'g' 1.5 ms (observation 1.8 ms); every keystroke is within the 100.0 ms bound]
PASS typing latency: every keystroke typed in the live work events with a populated session condition appears within 100 ms [ (observation 1.4 ms), #25 'g' 1.5 ms (observation 1.5 ms), #26 'L' 1.6 ms (observation 1.8 ms), #27 'i' 2.3 ms (observation 2.0 ms), #28 'v' 1.8 ms (observation 1.5 ms), #29 'e' 1.6 ms (observation 1.7 ms), #30 'W' 1.5 ms (observation 1.5 ms), #31 'o' 1.4 ms (observation 2.2 ms), #32 'r' 2.3 ms (observation 1.8 ms), #33 'k' 1.5 ms (observation 1.5 ms); every keystroke is within the 100.0 ms bound]
PASS typing latency: the slowest measured keystroke of the run is reported and within 100 ms [the slowest measured keystroke of the run is 'y' (#2) at 2.6 ms in the live work events with a populated session condition (bound 100.0 ms)]
PASS typing: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS typing: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 80328, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 80328, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 80328, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS typing: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS typing: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :8185; still running: none]
SCENARIO run_client_terminal_e2e.py::typing ... passed in 35.283s
FORGEL_TEST_EVENT {"duration": 35.282669, "status": "passed", "test": "run_client_terminal_e2e.py::typing", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 6 of 6 scenario(s) and reported the finished outcome of 6; missing: none]
INFO state reset: the 6 scenario(s) ran in 129.7s and the state reset between them took 6.89s (observation only)
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
PASS client terminal e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 6, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_work_state_intact tests.test_redraw_scope tests.test_work_as_it_moves
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_work_state_intact.AreaIntactTest.test_a_change_of_the_work_state_writes_only_the_rows_that_changed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state_intact.AreaIntactTest.test_a_change_of_the_work_state_writes_only_the_rows_that_changed", "type": "test_start"}
passed tests.test_work_state_intact.AreaIntactTest.test_a_change_of_the_work_state_writes_only_the_rows_that_changed (0.001s)
running tests.test_work_state_intact.AreaIntactTest.test_an_arriving_answer_leaves_the_work_rows_untouched
FORGEL_TEST_EVENT {"duration": 0.001298, "status": "passed", "test": "tests.test_work_state_intact.AreaIntactTest.test_a_change_of_the_work_state_writes_only_the_rows_that_changed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state_intact.AreaIntactTest.test_an_arriving_answer_leaves_the_work_rows_untouched", "type": "test_start"}
passed tests.test_work_state_intact.AreaIntactTest.test_an_arriving_answer_leaves_the_work_rows_untouched (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005375, "status": "passed", "test": "tests.test_work_state_intact.AreaIntactTest.test_an_arriving_answer_leaves_the_work_rows_untouched", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state_intact.AreaIntactTest.test_an_unchanged_report_and_an_idle_session_write_nothing", "type": "test_start"}
running tests.test_work_state_intact.AreaIntactTest.test_an_unchanged_report_and_an_idle_session_write_nothing
passed tests.test_work_state_intact.AreaIntactTest.test_an_unchanged_report_and_an_idle_session_write_nothing (0.001s)
running tests.test_work_state_intact.AreaIntactTest.test_no_project_and_nothing_under_way_are_stated_in_their_rows
FORGEL_TEST_EVENT {"duration": 0.000836, "status": "passed", "test": "tests.test_work_state_intact.AreaIntactTest.test_an_unchanged_report_and_an_idle_session_write_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state_intact.AreaIntactTest.test_no_project_and_nothing_under_way_are_stated_in_their_rows", "type": "test_start"}
passed tests.test_work_state_intact.AreaIntactTest.test_no_project_and_nothing_under_way_are_stated_in_their_rows (0.002s)
running tests.test_work_state_intact.AreaIntactTest.test_the_area_keeps_its_shape_and_colour_at_every_window_size
FORGEL_TEST_EVENT {"duration": 0.001585, "status": "passed", "test": "tests.test_work_state_intact.AreaIntactTest.test_no_project_and_nothing_under_way_are_stated_in_their_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state_intact.AreaIntactTest.test_the_area_keeps_its_shape_and_colour_at_every_window_size", "type": "test_start"}
passed tests.test_work_state_intact.AreaIntactTest.test_the_area_keeps_its_shape_and_colour_at_every_window_size (0.005s)
running tests.test_work_state_intact.AreaIntactTest.test_the_frame_keeps_its_whole_width_on_a_terminal_that_wraps
FORGEL_TEST_EVENT {"duration": 0.004819, "status": "passed", "test": "tests.test_work_state_intact.AreaIntactTest.test_the_area_keeps_its_shape_and_colour_at_every_window_size", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state_intact.AreaIntactTest.test_the_frame_keeps_its_whole_width_on_a_terminal_that_wraps", "type": "test_start"}
passed tests.test_work_state_intact.AreaIntactTest.test_the_frame_keeps_its_whole_width_on_a_terminal_that_wraps (0.001s)
running tests.test_work_state_intact.AreaIntactTest.test_the_work_rows_stay_in_their_own_places_through_the_session
FORGEL_TEST_EVENT {"duration": 0.000914, "status": "passed", "test": "tests.test_work_state_intact.AreaIntactTest.test_the_frame_keeps_its_whole_width_on_a_terminal_that_wraps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state_intact.AreaIntactTest.test_the_work_rows_stay_in_their_own_places_through_the_session", "type": "test_start"}
passed tests.test_work_state_intact.AreaIntactTest.test_the_work_rows_stay_in_their_own_places_through_the_session (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005822, "status": "passed", "test": "tests.test_work_state_intact.AreaIntactTest.test_the_work_rows_stay_in_their_own_places_through_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with", "type": "test_start"}
running tests.test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with
passed tests.test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with (0.001s)
running tests.test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once
FORGEL_TEST_EVENT {"duration": 0.000869, "status": "passed", "test": "tests.test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once", "type": "test_start"}
passed tests.test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once (0.001s)
running tests.test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced
FORGEL_TEST_EVENT {"duration": 0.000927, "status": "passed", "test": "tests.test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced", "type": "test_start"}
passed tests.test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced (0.002s)
running tests.test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line
FORGEL_TEST_EVENT {"duration": 0.001588, "status": "passed", "test": "tests.test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line", "type": "test_start"}
passed tests.test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line (0.001s)
running tests.test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line
FORGEL_TEST_EVENT {"duration": 0.001028, "status": "passed", "test": "tests.test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line", "type": "test_start"}
passed tests.test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line (0.001s)
running tests.test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all
FORGEL_TEST_EVENT {"duration": 0.000656, "status": "passed", "test": "tests.test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all", "type": "test_start"}
passed tests.test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all (0.001s)
running tests.test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows
FORGEL_TEST_EVENT {"duration": 0.000528, "status": "passed", "test": "tests.test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows", "type": "test_start"}
passed tests.test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005451, "status": "passed", "test": "tests.test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows", "type": "test_finish"}
running tests.test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change", "type": "test_start"}
passed tests.test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000681, "status": "passed", "test": "tests.test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change", "type": "test_finish"}
running tests.test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line", "type": "test_start"}
passed tests.test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line (0.003s)
FORGEL_TEST_EVENT {"duration": 0.0025, "status": "passed", "test": "tests.test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line", "type": "test_finish"}
running tests.test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row", "type": "test_start"}
passed tests.test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000873, "status": "passed", "test": "tests.test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows", "type": "test_start"}
running tests.test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows
passed tests.test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000606, "status": "passed", "test": "tests.test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_start"}
running tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended
passed tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended (0.426s)
FORGEL_TEST_EVENT {"duration": 0.425945, "status": "passed", "test": "tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_finish"}
running tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_start"}
passed tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion (0.433s)
FORGEL_TEST_EVENT {"duration": 0.432583, "status": "passed", "test": "tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands (0.066s)
FORGEL_TEST_EVENT {"duration": 0.06638, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place (0.065s)
running tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.065395, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071015, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work
FORGEL_TEST_EVENT {"duration": 0.066146, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work (0.066s)
running tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are
FORGEL_TEST_EVENT {"duration": 0.070342, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are (0.070s)
running tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged
passed tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068503, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064328, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area
passed tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area (0.084s)
FORGEL_TEST_EVENT {"duration": 0.083781, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window (0.071s)
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied
FORGEL_TEST_EVENT {"duration": 0.070626, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068924, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068754, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered (0.092s)
FORGEL_TEST_EVENT {"duration": 0.092349, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_start"}
running tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open
passed tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open (1.029s)
FORGEL_TEST_EVENT {"duration": 1.028539, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns (3.824s)
FORGEL_TEST_EVENT {"duration": 3.823602, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current (1.068s)
FORGEL_TEST_EVENT {"duration": 1.068181, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_start"}
running tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered
passed tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered (0.843s)
FORGEL_TEST_EVENT {"duration": 0.84271, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen (0.991s)
FORGEL_TEST_EVENT {"duration": 0.991116, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal (1.899s)
FORGEL_TEST_EVENT {"duration": 1.899252, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport (1.977s)
FORGEL_TEST_EVENT {"duration": 1.976511, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen (2.748s)
FORGEL_TEST_EVENT {"duration": 2.747881, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal (9.309s)
FORGEL_TEST_EVENT {"duration": 9.309355, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_finish"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing (0.001s)
running tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written
FORGEL_TEST_EVENT {"duration": 0.000509, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000495, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_start"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself
passed tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself (0.001s)
running tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room
FORGEL_TEST_EVENT {"duration": 0.000522, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000351, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_finish"}

----------------------------------------------------------------------
Ran 45 tests in 25.445s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 45, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
