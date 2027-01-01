# Task QA: Keep the work-state area and its selection intact on the real terminal

- Task: `20270101171659_keep-the-work-state-area-and-its-selecti`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2027-01-01T21:09:32+00:00

## Checks

- environment e2e: fail (exit 1) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=work_state,work_movement,work_block_live,select_and_copy,idle,typing python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [ts/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-m2ysd3qv/forgel-client-terminal-ku_gma_c/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.3.0a1 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-m2ysd3qv/forgel-client-terminal-ku_gma_c/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-m2ysd3qv/forgel-client-terminal-ku_gma_c/client/bin/forgel-code, which reports forgel-code 0.18.0-alpha.5 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.18.0-alpha.5' and the engine running in this stack reports '0.27.0-alpha.9']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-16a730fb", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-16a730fb) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-16a730fb", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-16a730fb', expected 'terminal-e2e-16a730fb']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [, 'text': 'Daemon is running (pid 61461, engine 0.27.0-alpha.9). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 61461, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 61461, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::work_state ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::work_state", "type": "test_start"}
PASS work_state: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-m2ysd3qv/forgel-client-terminal-ku_gma_c before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS work state: the selected project's work is drawn in an area of at most two rows [expected the work of 'terminal e2e' in no more than two rows above the input line; the terminal drew 2 row(s) naming a task of a fixture project, above the input line: True: 23: in progress: 20260101000104_tern-task tern | 24: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: the area names the task in progress, the last completed task and the next queued task with their counts [expected kite, tern, wren, with 3 completed and 3 still queued; the area names kite, tern, wren and states the numbers 20260101000103, 20260101000104, 20260101000105, 3: 23: in progress: 20260101000104_tern-task tern | 24: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: the project's completed tasks are not printed as one continuous list [expected no listing of the finished tasks on the first screen; the screen names the tasks kite, tern, wren in 2 row(s) and names no task outside the area: 23: in progress: 20260101000104_tern-task tern | 24: completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite]
PASS work state: a selection over the area stays put and copies it [l pointer drag over the area selected the tasks kite, tern, wren; after the pointer moved over the screen the terminal still owned the selection: True and it still held it unchanged; the copy holds '01000104_tern-task tern: execution → implementing the change in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite']
PASS work_state: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS work_state: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 61501, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 61501, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 61501, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS work_state: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS work_state: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :18060; still running: none]
SCENARIO run_client_terminal_e2e.py::work_state ... passed in 8.987s
SCENARIO run_client_terminal_e2e.py::work_movement ... started
FORGEL_TEST_EVENT {"duration": 8.987115, "status": "passed", "test": "run_client_terminal_e2e.py::work_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::work_movement", "type": "test_start"}
PASS work_movement: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-m2ysd3qv/forgel-client-terminal-ku_gma_c before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS work movement: the message sent while the session stayed open is answered within its limit [: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark … current action: answer the owner terminal e2e ┌────────────────────────────────────────────────────────────────────────────────────────────────── │ forgel> └────────────────────────────────────────────────────────────────────────────────────────────────── project: terminal e2e · no release under way no task under way]
PASS work movement: the same area now names the new task in progress, the task that has just finished and the next queued task with their counts [task finished and the next queued task started while the session stayed open; expected kite, lark, tern, with 4 completed and 2 still queued; the area names kite, lark, tern and states the numbers 2, 20260101000104, 20260101000105, 20260101000106, 4: 34: in progress: 20260101000105_kite-task kite | 35: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS work movement: the area moved in place without a new line per change or a reprinted history block [expected the area in the same place, its 2 row(s) holding the moved work and nothing of the finished history; the rows naming a task sat at [-6, -5] before the work moved and [-7, -6] after it, and the screen names the tasks kite, lark, tern: 34: in progress: 20260101000105_kite-task kite | 35: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS work_movement: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS work_movement: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 61680, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 61680, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 61680, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS work_movement: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS work_movement: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :18061; still running: none]
SCENARIO run_client_terminal_e2e.py::work_movement ... passed in 8.537s
SCENARIO run_client_terminal_e2e.py::work_block_live ... started
FORGEL_TEST_EVENT {"duration": 8.53654, "status": "passed", "test": "run_client_terminal_e2e.py::work_movement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::work_block_live", "type": "test_start"}
PASS work_block_live: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-m2ysd3qv/forgel-client-terminal-ku_gma_c before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
FAIL work block: two lines directly below the input window name the current project, release and task with the engine's stages and task counts [───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── project: terminal e2e empty · release: the verification release · stage: working on the release tasks · tasks: 1 of 3 finished task: 20260102000002_beryl-task the beryl task · stage: implementing the change]
FAIL work block: the block changes by itself while the session stays open through planning, execution, verification, review, audit and finalization and keeps its two lines directly below the input window with no artefacts elsewhere [──────────────────────────────────────────────────────────────────────────────────────────────────── project: terminal e2e empty · release: the verification release · stage: auditing the release · tasks: 3 of 3 finished no task under way; failed: planning, execution, verification, review, execution of the next task with new counts, verification of the next task, release audit, release finalization]
PASS work_block_live: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; version --json; daemon --ensure --json; forbidden: none]
PASS work_block_live: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 61860, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 61860, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 61860, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS work_block_live: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS work_block_live: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :18062; still running: none]
SCENARIO run_client_terminal_e2e.py::work_block_live ... failed in 82.772s
FORGEL_TEST_EVENT {"duration": 82.772496, "status": "failed", "test": "run_client_terminal_e2e.py::work_block_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::select_and_copy", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::select_and_copy ... started
PASS select_and_copy: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-m2ysd3qv/forgel-client-terminal-ku_gma_c before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS session: the installed client draws its prompt on the terminal [ 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌────────────────────────────────────────────────────────────────────────────────────────────────── │ forgel> └────────────────────────────────────────────────────────────────────────────────────────────────── project: terminal e2e · no release under way no task under way]
PASS selection: a dragged selection stays after the pointer is released [after scrolling back 0 wheel turns a drag down to row 7 at y=98 selected 'The fixture is a single repository with two files.' and the terminal still owns that selection after the release: True]
PASS selection: the selection stays while the pointer moves over it [after the pointer moved over the screen the terminal still owns the selection and it still holds 8 row(s) unchanged: True]
PASS copy: the terminal copies exactly the selected text [te: the agent is working, the answer arrives as it is written ── answer ────────────────────────────────────────────────── The fixture is a single repository with two files.' and the selection held 'be the fixture briefly. state: the agent is working, the answer arrives as it is written ── answer ────────────────────────────────────────────────── The fixture is a single repository with two files.']
PASS selection: selecting and copying leave the screen as it was [ 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌────────────────────────────────────────────────────────────────────────────────────────────────── │ forgel> └────────────────────────────────────────────────────────────────────────────────────────────────── project: terminal e2e · no release under way no task under way]
PASS select_and_copy: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS select_and_copy: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 62984, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 62984, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 62984, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS select_and_copy: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS select_and_copy: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :18063; still running: none]
SCENARIO run_client_terminal_e2e.py::select_and_copy ... passed in 51.181s
SCENARIO run_client_terminal_e2e.py::idle ... started
FORGEL_TEST_EVENT {"duration": 51.180572, "status": "passed", "test": "run_client_terminal_e2e.py::select_and_copy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::idle", "type": "test_start"}
PASS idle: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-m2ysd3qv/forgel-client-terminal-ku_gma_c before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS idle: an idle session writes nothing [the terminal read the same before and after five idle seconds: True; the screen it rests on is: ─────────────────────────── │ forgel> └────────────────────────────────────────────────────────────────────────────────────────────────── project: terminal e2e · no release under way no task under way; changed rows: none]
PASS idle: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS idle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 63696, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 63696, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 63696, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS idle: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS idle: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :18064; still running: none]
SCENARIO run_client_terminal_e2e.py::idle ... passed in 13.407s
FORGEL_TEST_EVENT {"duration": 13.406784, "status": "passed", "test": "run_client_terminal_e2e.py::idle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::typing", "type": "test_start"}
SCENARIO run_client_terminal_e2e.py::typing ... started
PASS typing: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-m2ysd3qv/forgel-client-terminal-ku_gma_c before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
FAIL typing: the scenario could be exercised on the real terminal [ 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌────────────────────────────────────────────────────────────────────────────────────────────────── │ forgel> └────────────────────────────────────────────────────────────────────────────────────────────────── project: terminal e2e · no release under way no task under way]
PASS typing: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS typing: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 63879, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 63879, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 63879, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS typing: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS typing: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :18065; still running: none]
SCENARIO run_client_terminal_e2e.py::typing ... failed in 11.279s
FORGEL_TEST_EVENT {"duration": 11.278939, "status": "failed", "test": "run_client_terminal_e2e.py::typing", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 6 of 6 scenario(s) and reported the finished outcome of 6; missing: none]
INFO state reset: the 6 scenario(s) ran in 176.2s and the state reset between them took 7.17s (observation only)
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
FAIL client terminal e2e is red: work block: two lines directly below the input window name the current project, release and task with the engine's stages and task counts, work block: the block changes by itself while the session stays open through planning, execution, verification, review, audit and finalization and keeps its two lines directly below the input window with no artefacts elsewhere, typing: the scenario could be exercised on the real terminal
FORGEL_TEST_EVENT {"failed": 2, "passed": 4, "skipped": 0, "status": "failed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_work_state_intact tests.test_redraw_scope tests.test_work_as_it_moves
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_work_state_intact.AreaIntactTest.test_a_change_of_the_work_state_writes_only_the_rows_that_changed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state_intact.AreaIntactTest.test_a_change_of_the_work_state_writes_only_the_rows_that_changed", "type": "test_start"}
passed tests.test_work_state_intact.AreaIntactTest.test_a_change_of_the_work_state_writes_only_the_rows_that_changed (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001911, "status": "passed", "test": "tests.test_work_state_intact.AreaIntactTest.test_a_change_of_the_work_state_writes_only_the_rows_that_changed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state_intact.AreaIntactTest.test_an_arriving_answer_leaves_the_work_rows_untouched", "type": "test_start"}
running tests.test_work_state_intact.AreaIntactTest.test_an_arriving_answer_leaves_the_work_rows_untouched
passed tests.test_work_state_intact.AreaIntactTest.test_an_arriving_answer_leaves_the_work_rows_untouched (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005438, "status": "passed", "test": "tests.test_work_state_intact.AreaIntactTest.test_an_arriving_answer_leaves_the_work_rows_untouched", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state_intact.AreaIntactTest.test_an_unchanged_report_and_an_idle_session_write_nothing", "type": "test_start"}
running tests.test_work_state_intact.AreaIntactTest.test_an_unchanged_report_and_an_idle_session_write_nothing
passed tests.test_work_state_intact.AreaIntactTest.test_an_unchanged_report_and_an_idle_session_write_nothing (0.001s)
running tests.test_work_state_intact.AreaIntactTest.test_no_project_and_nothing_under_way_are_stated_in_their_rows
FORGEL_TEST_EVENT {"duration": 0.000789, "status": "passed", "test": "tests.test_work_state_intact.AreaIntactTest.test_an_unchanged_report_and_an_idle_session_write_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state_intact.AreaIntactTest.test_no_project_and_nothing_under_way_are_stated_in_their_rows", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.001411, "status": "passed", "test": "tests.test_work_state_intact.AreaIntactTest.test_no_project_and_nothing_under_way_are_stated_in_their_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state_intact.AreaIntactTest.test_the_area_keeps_its_shape_and_colour_at_every_window_size", "type": "test_start"}
passed tests.test_work_state_intact.AreaIntactTest.test_no_project_and_nothing_under_way_are_stated_in_their_rows (0.001s)
running tests.test_work_state_intact.AreaIntactTest.test_the_area_keeps_its_shape_and_colour_at_every_window_size
passed tests.test_work_state_intact.AreaIntactTest.test_the_area_keeps_its_shape_and_colour_at_every_window_size (0.007s)
running tests.test_work_state_intact.AreaIntactTest.test_the_work_rows_stay_in_their_own_places_through_the_session
FORGEL_TEST_EVENT {"duration": 0.006653, "status": "passed", "test": "tests.test_work_state_intact.AreaIntactTest.test_the_area_keeps_its_shape_and_colour_at_every_window_size", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_state_intact.AreaIntactTest.test_the_work_rows_stay_in_their_own_places_through_the_session", "type": "test_start"}
passed tests.test_work_state_intact.AreaIntactTest.test_the_work_rows_stay_in_their_own_places_through_the_session (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006134, "status": "passed", "test": "tests.test_work_state_intact.AreaIntactTest.test_the_work_rows_stay_in_their_own_places_through_the_session", "type": "test_finish"}
running tests.test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with", "type": "test_start"}
passed tests.test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with (0.001s)
running tests.test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once
FORGEL_TEST_EVENT {"duration": 0.000814, "status": "passed", "test": "tests.test_redraw_scope.FinishedRowsTest.test_a_finished_answer_keeps_the_rows_it_was_first_shown_with", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once", "type": "test_start"}
passed tests.test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once (0.001s)
running tests.test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced
FORGEL_TEST_EVENT {"duration": 0.000884, "status": "passed", "test": "tests.test_redraw_scope.FinishedRowsTest.test_an_answer_that_arrives_in_parts_appears_in_order_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced", "type": "test_start"}
passed tests.test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001559, "status": "passed", "test": "tests.test_redraw_scope.FinishedRowsTest.test_every_line_of_a_session_appears_once_in_the_order_produced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line", "type": "test_start"}
running tests.test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line
passed tests.test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001026, "status": "passed", "test": "tests.test_redraw_scope.RedrawScopeTest.test_a_growing_answer_touches_no_row_above_the_input_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line", "type": "test_start"}
running tests.test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line
passed tests.test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line (0.001s)
running tests.test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all
FORGEL_TEST_EVENT {"duration": 0.000864, "status": "passed", "test": "tests.test_redraw_scope.RedrawScopeTest.test_a_keystroke_rewrites_only_the_input_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all", "type": "test_start"}
passed tests.test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000667, "status": "passed", "test": "tests.test_redraw_scope.RedrawScopeTest.test_an_idle_session_writes_nothing_at_all", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows", "type": "test_start"}
running tests.test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows
passed tests.test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007101, "status": "passed", "test": "tests.test_redraw_scope.RedrawScopeTest.test_an_input_of_several_rows_rewrites_only_its_own_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change", "type": "test_start"}
running tests.test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change
passed tests.test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000652, "status": "passed", "test": "tests.test_redraw_scope.RedrawScopeTest.test_the_state_of_the_work_is_written_once_per_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line", "type": "test_start"}
running tests.test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line
passed tests.test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002396, "status": "passed", "test": "tests.test_redraw_scope.SessionRedrawTest.test_typing_rewrites_only_the_input_line", "type": "test_finish"}
running tests.test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row", "type": "test_start"}
passed tests.test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000802, "status": "passed", "test": "tests.test_redraw_scope.TerminalActionsTest.test_a_resize_rewrites_no_finished_row", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows", "type": "test_start"}
running tests.test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows
passed tests.test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000565, "status": "passed", "test": "tests.test_redraw_scope.TerminalActionsTest.test_a_session_left_alone_keeps_every_row_it_shows", "type": "test_finish"}
running tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_start"}
passed tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended (3.129s)
FORGEL_TEST_EVENT {"duration": 3.128924, "status": "passed", "test": "tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_start"}
running tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion
passed tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion (0.365s)
FORGEL_TEST_EVENT {"duration": 0.365009, "status": "passed", "test": "tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands (0.065s)
FORGEL_TEST_EVENT {"duration": 0.06487, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065255, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.073s)
running tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work
FORGEL_TEST_EVENT {"duration": 0.072794, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064706, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are
passed tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072542, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged (0.070s)
running tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown
FORGEL_TEST_EVENT {"duration": 0.069767, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065468, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area
passed tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area (0.081s)
FORGEL_TEST_EVENT {"duration": 0.081186, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window (0.069s)
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied
FORGEL_TEST_EVENT {"duration": 0.069444, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064276, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work (0.064s)
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered
FORGEL_TEST_EVENT {"duration": 0.064358, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered (0.093s)
FORGEL_TEST_EVENT {"duration": 0.092547, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open (1.073s)
FORGEL_TEST_EVENT {"duration": 1.072874, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns (4.048s)
FORGEL_TEST_EVENT {"duration": 4.048115, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current (1.044s)
FORGEL_TEST_EVENT {"duration": 1.044008, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_start"}
running tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered
passed tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered (0.913s)
FORGEL_TEST_EVENT {"duration": 0.913244, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen (0.940s)
FORGEL_TEST_EVENT {"duration": 0.940116, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal (1.963s)
FORGEL_TEST_EVENT {"duration": 1.963404, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport (1.801s)
FORGEL_TEST_EVENT {"duration": 1.800812, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen (2.725s)
FORGEL_TEST_EVENT {"duration": 2.724959, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal (9.178s)
FORGEL_TEST_EVENT {"duration": 9.177824, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_finish"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000522, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_start"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written
passed tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written (0.000s)
running tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself
FORGEL_TEST_EVENT {"duration": 0.000464, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000421, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_start"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room
passed tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000291, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_finish"}

----------------------------------------------------------------------
Ran 44 tests in 28.073s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 44, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
