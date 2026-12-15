# Task QA: Bound the history shown on client startup

- Task: `20261214190835_bound-the-history-shown-on-client-startu`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-15T04:05:07+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=startup_identity env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-_pxofviu/client/bin/forgel-code, which reports forgel-code 0.10.0-alpha.3 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.10.0-alpha.3' and the engine running in this stack reports '0.8.0-alpha.1']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-2964eaec", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-2964eaec) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-2964eaec", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-2964eaec', expected 'terminal-e2e-2964eaec']
PASS session: the installed client draws its prompt on the terminal [e: ready for the next message release: unknown in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS startup identity: the first screen shows a text-art logo of at least two rows above both versions [tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘; the logo rows it shows are ' .' | ' / \\' | ' / . \\' | ' / / \\ \\' | ' /_/ \\_\\']
PASS startup identity: the version beside the client's label is the installed client's version [the screen labels the client version '0.10.0-alpha.3'; the installed client of this run reports '0.10.0-alpha.3' as its own version]
PASS startup identity: the version beside the engine's label is the running engine's version [the screen labels the engine version '0.8.0-alpha.1'; the engine running in this stack reports '0.8.0-alpha.1' as its own version]
PASS startup identity: a selection over the startup identity block stays put and copies it [a real pointer drag from row 0 to row 7 selected '. / \\ / . \\ / / \\ \\ /_/ \\_\\ Forgel Code 0.10.0-alpha.3 Engine 0.8.0-alpha.1'; after the release the terminal owned the selection: True; after the pointer moved it still held it unchanged: True; the copy holds '. / \\ / . \\ / / \\ \\ /_/ \\_\\ Forgel Code 0.10.0-alpha.3 Engine 0.8.0-alpha.1'; the screen was unchanged afterwards: True]
PASS client terminal e2e is green
$ python3 -m unittest tests.test_startup_history
# cwd: /Users/okalistratov/Documents/sites/code
..........
----------------------------------------------------------------------
Ran 10 tests in 3.896s

OK

```
