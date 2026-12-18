# Task QA: Verify the daemon single command surface in a real end-to-end run

- Task: `20261218143701_verify-the-daemon-single-command-surface`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-18T16:26:42+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=daemon_command_surface env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== RELEASE SESSION E2E ===
PASS the installed engine and the delivered client installation keep the daemon command surface behaviour in a real terminal run [terminal: True; installed engine 0.14.0-alpha.1 at /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-daemon-surface-daemon_command_surface-0x2iewuc/home/.local/share/forgel/versions/0.14.0-alpha.1-66075; daemon counts 0/1/1/1/1/0/1/0; daemon pids 66159/66593; client installation exit 0 with Worker: running worker replaced on engine 0.14.0-alpha.1.; every checked fact holds]
PASS daemon_command_surface: repeated in another order gives the same outcome [first run: {'facts': {'the installed engine runs the commands from a real interactive terminal session': True, 'reporting with no daemon runs directly and starts no daemon': True, 'the first command with no daemon starts exactly one daemon and completes through it': True, 'a later command is answered by the same daemon without starting another': True, 'a failing command keeps its baseline outcome and leaves the daemon running and usable': True, 'the command surface waits for the running daemon instead of completing outside it': True, "the delivered client installation reports the worker state, stops the engine's own worker and starts a worker": True, "reporting and stopping stay direct lifecycle operations and stop only the engine's own daemon": True, 'starting yields one daemon and stopping it leaves no daemon running': True}, 'client_returncode': 0, 'daemon_counts': [0, 1, 1, 1, 1, 0, 1, 0], 'terminal_ok': True}; repeated run: {'facts': {'the installed engine runs the commands from a real interactive terminal session': True, 'reporting with no daemon runs directly and starts no daemon': True, 'the first command with no daemon starts exactly one daemon and completes through it': True, 'a later command is answered by the same daemon without starting another': True, 'a failing command keeps its baseline outcome and leaves the daemon running and usable': True, 'the command surface waits for the running daemon instead of completing outside it': True, "the delivered client installation reports the worker state, stops the engine's own worker and starts a worker": True, "reporting and stopping stay direct lifecycle operations and stop only the engine's own daemon": True, 'starting yields one daemon and stopping it leaves no daemon running': True}, 'client_returncode': 0, 'daemon_counts': [0, 1, 1, 1, 1, 0, 1, 0], 'terminal_ok': True}]
PASS state reset: every scenario starts from a fresh project state and the reset stays proportionate [the scenarios ran 1 time(s) in two orders taking 35.5s and their fresh-state reset took 0.97s (limit 26.62s)]
PASS release session e2e is green
$ python3 -m unittest tests.test_daemon_command_surface_gate
# cwd: /Users/okalistratov/Documents/sites/metaharness
..............................
----------------------------------------------------------------------
Ran 30 tests in 0.051s

OK

```
