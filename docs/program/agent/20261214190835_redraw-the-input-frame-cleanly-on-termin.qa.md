# Task QA: Redraw the input frame cleanly on terminal resize

- Task: `20261214190835_redraw-the-input-frame-cleanly-on-termin`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-15T00:39:20+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=resize,resize_cleanup env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-client-terminal-brpilif_/client/bin/forgel-code, which reports forgel-code 0.10.0-alpha.2 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.10.0-alpha.2' and the engine running in this stack reports '0.8.0-alpha.1']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-ebb13123", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-ebb13123) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-ebb13123", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-ebb13123', expected 'terminal-e2e-ebb13123']
PASS session: the installed client draws its prompt on the terminal [e: ready for the next message release: unknown in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS resize: the session stays readable in the resized window [───────── project: terminal-e2e-ebb13123 (from the startup folder) state: ready for the next message release: unknown in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 2026010… ┌─────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └─────────────────────────────────────────────────────────────────────────┘]
PASS resize cleanup: repeated resizes, narrower and wider than the start, leave no stray frame character or misplaced text [e and nothing is drawn below it; 60x18: the frame stands alone and nothing is drawn below it; 120x36: the frame stands alone and nothing is drawn below it; 46x16: the frame stands alone and nothing is drawn below it; 110x32: the frame stands alone and nothing is drawn below it; 64x20: the frame stands alone and nothing is drawn below it; 100x30: the frame stands alone and nothing is drawn below it]
PASS resize cleanup: the screen settles at the final size and writes nothing more [e and nothing is drawn below it; 60x18: the frame stands alone and nothing is drawn below it; 120x36: the frame stands alone and nothing is drawn below it; 46x16: the frame stands alone and nothing is drawn below it; 110x32: the frame stands alone and nothing is drawn below it; 64x20: the frame stands alone and nothing is drawn below it; 100x30: the frame stands alone and nothing is drawn below it]
PASS resize cleanup: a resize with text in the input window keeps the input content whole [expected the input window to keep 'This text must survive the resize.'; it holds 'This text must survive the resize.']
PASS resize cleanup: the cursor stays where it was in the input after the resizes [expected the next typed character '!' to land at the end of 'This text must survive the resize.'; the window holds 'This text must survive the resize.!']
PASS resize cleanup: a resize while an answer is drawn leaves a readable screen with the answer shown once [next message in progress: 20260101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └───────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS client terminal e2e is green
$ python3 -m unittest tests.test_resize_redraw tests.test_redraw_scope
# cwd: /Users/okalistratov/Documents/sites/code
..................................................
----------------------------------------------------------------------
Ran 50 tests in 0.122s

OK

```
