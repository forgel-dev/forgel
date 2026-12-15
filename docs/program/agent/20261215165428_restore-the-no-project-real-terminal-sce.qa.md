# Task QA: Restore the no-project real-terminal scenarios in the client

- Task: `20261215165428_restore-the-no-project-real-terminal-sce`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2026-12-15T23:09:06+00:00

## Checks

- environment e2e: fail (exit 1) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=no_project,work_movement,other_project,no_inheritance env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-i2ckmxmb/client/bin/forgel-code, which reports forgel-code 0.11.0-alpha.1 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.11.0-alpha.1' and the engine running in this stack reports '0.9.0-alpha.1']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-44efe5df", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-44efe5df) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-44efe5df", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-44efe5df', expected 'terminal-e2e-44efe5df']
PASS session: the installed client draws its prompt on the terminal [e: ready for the next message release: unknown in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS work movement: the same area now names the new task in progress, the task that has just finished and the next queued task with their counts [task finished and the next queued task started while the session stayed open; expected kite, lark, tern, with 4 completed and 2 still queued; the area names kite, lark, tern and states the numbers 2, 20260101000104, 20260101000105, 20260101000106, 4: 20: in progress: 20260101000105_kite-task kite | 21: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS work movement: the area moved in place without a new line per change or a reprinted history block [expected the area in the same place, its 2 row(s) holding the moved work and nothing of the finished history; the rows naming a task sat at [-3, -2] before the work moved and [-3, -2] after it, and the screen names the tasks kite, lark, tern: 20: in progress: 20260101000105_kite-task kite | 21: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS work state: a session on another project names that project's task in progress, last completed task and next queued task with their counts [expected finch, plover, snipe, with 1 completed and 1 still queued, for 'terminal e2e second'; the area names finch, plover, snipe and states the numbers 1, 20260101000201, 20260101000202, 20260101000203: 12: in progress: 20260101000202_finch-task finch | 13: completed 1, last: 20260101000201_plover-task plover · queued 1, next: 20260101000203_snipe-task sn…]
PASS work state: the session of the other project names no task or count of the first project [expected no task and none of the counts 3 of 'terminal e2e'; the screen of 'terminal e2e second' names no task of the other project and states the numbers 1, 20260101000201, 20260101000202, 20260101000203: 12: in progress: 20260101000202_finch-task finch | 13: completed 1, last: 20260101000201_plover-task plover · queued 1, next: 20260101000203_snipe-task sn…]
PASS no inheritance: the engine is working on a project while no fixture task runs [every fixture task was parked and 'terminal e2e''s release was in progress; expected the engine to name 'terminal-e2e-44efe5df', it named 'terminal-e2e-44efe5df']
PASS no inheritance: a session started where neither the folder nor a command names a project states the unfiltered mode and presents no project as active [erminal e2e (terminal-e2e-44efe5df) completed 5, last: 20260101000105_kite-task kite terminal e2e second (terminal-e2e-second-2ef25a53) completed 2, last: 20260101000202_finch-task finch ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS no inheritance: the engine's current project is not presented as the active project and no source names the engine [expected no project row to name 'terminal e2e', the project the engine was working on, and no row to state an engine source; the rows that state a project, with the source each states, are: project: none (no project is set) []]
PASS no inheritance: the unfiltered session still shows the daemon's work while naming no project of its own [erminal e2e (terminal-e2e-44efe5df) completed 5, last: 20260101000105_kite-task kite terminal e2e second (terminal-e2e-second-2ef25a53) completed 2, last: 20260101000202_finch-task finch ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS no project: a session with no project selected states plainly that none is selected and names no project of its own [, last: 20260101000105_kite-task kite terminal e2e second (terminal-e2e-second-2ef25a53) in progress: 20260101000201_plover-task plover completed 1, last: 20260101000202_finch-task finch ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
FAIL no project: the session shows the work the daemon holds for every project with none withheld [, last: 20260101000105_kite-task kite terminal e2e second (terminal-e2e-second-2ef25a53) in progress: 20260101000201_plover-task plover completed 1, last: 20260101000202_finch-task finch ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
FAIL no project: each project's work is attributed to the project it belongs to and to no other project's name [, last: 20260101000105_kite-task kite terminal e2e second (terminal-e2e-second-2ef25a53) in progress: 20260101000201_plover-task plover completed 1, last: 20260101000202_finch-task finch ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
FAIL client terminal e2e is red: no project: the session shows the work the daemon holds for every project with none withheld, no project: each project's work is attributed to the project it belongs to and to no other project's name
$ python3 -m unittest tests.test_idle_session tests.test_work_as_it_moves tests.test_work_section tests.test_live_work tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message
# cwd: /Users/okalistratov/Documents/sites/code
................................................................................................................
----------------------------------------------------------------------
Ran 112 tests in 235.463s

OK

```
