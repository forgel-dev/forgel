# Task QA: Present the release task list as a structured colour-coded view with a structured detail view

- Task: `20261214190835_present-the-release-task-list-as-a-struc`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-15T04:21:03+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=details env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-p93yul9c/client/bin/forgel-code, which reports forgel-code 0.10.0-alpha.4 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.10.0-alpha.4' and the engine running in this stack reports '0.8.0-alpha.1']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-f0bfdb73", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-f0bfdb73) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-f0bfdb73", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-f0bfdb73', expected 'terminal-e2e-f0bfdb73']
PASS session: the installed client draws its prompt on the terminal [e: ready for the next message release: unknown in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS detailed view: the session shows the actions the turn took [, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: read_file app/fixture_notes/for_the_owner/written_for_the_activity_view/and_kept_… ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS detailed view: the detailed view opens and carries the activity of the session [, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: read_file app/fixture_notes/for_the_owner/written_for_the_activity_view/and_kept_… ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS detailed view: the session returns to the ordinary view and stays usable [s once more. state: ready for the next message in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS client terminal e2e is green
$ python3 -m unittest tests.test_task_list_view
# cwd: /Users/okalistratov/Documents/sites/code
...............
----------------------------------------------------------------------
Ran 15 tests in 11.174s

OK

```
