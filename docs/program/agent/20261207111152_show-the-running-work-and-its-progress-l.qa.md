# Task QA: Show the running work and its progress live in the client

- Task: `20261207111152_show-the-running-work-and-its-progress-l`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-09T01:00:41+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=work_movement env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-r85p3jh9/client/bin/forgel-code, which reports forgel-code 0.7.0-alpha.2 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.7.0-alpha.2' and the engine running in this stack reports '0.5.0-alpha.5']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-3e9246b2", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-3e9246b2) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-3e9246b2", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-3e9246b2', expected 'terminal-e2e-3e9246b2']
PASS session: the installed client draws its prompt on the terminal [0.7.0-alpha.2 Engine 0.5.0-alpha.5 ── state ─────────────────────────────────────────────────── project: terminal-e2e-3e9246b2 (from the startup folder) state: ready for the next message ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS work movement: the same area now names the new task in progress, the task that has just finished and the next queued task with their counts [task finished and the next queued task started while the session stayed open; expected kite, lark, tern, with 4 completed and 2 still queued; the area names kite, lark, tern and states the numbers 2, 20260101000104, 20260101000105, 20260101000106, 4: 28: in progress: 20260101000105_kite-task kite | 29: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS work movement: the area moved in place without a new line per change or a reprinted history block [expected the area in the same place, its 2 row(s) holding the moved work and nothing of the finished history; the rows naming a task sat at [-3, -2] before the work moved and [-3, -2] after it, and the screen names the tasks kite, lark, tern: 28: in progress: 20260101000105_kite-task kite | 29: completed 4, last: 20260101000104_tern-task tern · queued 2, next: 20260101000106_lark-task lark]
PASS client terminal e2e is green
$ python3 -m unittest tests.test_release_audit_session
# cwd: /Users/okalistratov/Documents/sites/code
....
----------------------------------------------------------------------
Ran 4 tests in 32.957s

OK

```
