# Task QA: Process every engine command inside the daemon main loop with the CLI forwarding it

- Task: `20261218143701_process-every-engine-command-inside-the-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2026-12-19T09:15:33+00:00

## Checks

- task test command: fail (exit 1) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_command_forwarding tests.test_live tests.test_costs tests.test_daemon tests.test_daemon_lifecycle tests.test_daemon_lock tests.test_daemon_command_surface_gate tests.test_client tests.test_client_terminal_decisions tests.test_console tests.test_model tests.test_pending_messages tests.test_project_resolution tests.test_proposed_changes tests.test_questions
# cwd: /Users/okalistratov/Documents/sites/metaharness
................................................................................................................F..............................................error: The session could not be continued: unknown project 'missing-project'
.error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp_l01k7nm/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp_l01k7nm/model-script.json does not exist
.........[spec] task 1/1: writing
[plan] client-c7fdfca5: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
.................error: task 20261219091514_broken-change is not complete (failed); its state is unchanged
.error: task 20261219091514_add-a-health-endpoint needs --notes with the reason it is sent back
...................................................[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
...................................................error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpn47ncwbu/no-such-folder does not exist or cannot be read: [Errno 2] No such file or directory: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpn47ncwbu/no-such-folder'
........error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp3dogas8l/private cannot be read: [Errno 13] Permission denied: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp3dogas8l/private'
...............................[spec] task 1/1: writing
[plan] proposals-9f403efe: 1 task(s) recorded and queued
........................................
======================================================================
FAIL: test_stop_does_not_end_another_engine_worker (tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_another_engine_worker)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/tests/test_daemon_lifecycle.py", line 436, in test_stop_does_not_end_another_engine_worker
    self.assertEqual(code, 0)
    ~~~~~~~~~~~~~~~~^^^^^^^^^
AssertionError: 1 != 0

----------------------------------------------------------------------
Ran 374 tests in 168.349s

FAILED (failures=1)

```
