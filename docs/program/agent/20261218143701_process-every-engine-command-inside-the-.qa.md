# Task QA: Process every engine command inside the daemon main loop with the CLI forwarding it

- Task: `20261218143701_process-every-engine-command-inside-the-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-19T12:56:15+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_command_forwarding tests.test_live tests.test_costs tests.test_daemon tests.test_daemon_lifecycle tests.test_daemon_lock tests.test_daemon_command_surface_gate tests.test_client tests.test_client_terminal_decisions tests.test_console tests.test_model tests.test_pending_messages tests.test_project_resolution tests.test_proposed_changes tests.test_questions
# cwd: /Users/okalistratov/Documents/sites/metaharness
.................................................................................................................................................................error: The session could not be continued: unknown project 'missing-project'
.error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmphb01qpit/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmphb01qpit/model-script.json does not exist
.........[spec] task 1/1: writing
[plan] client-a4f27f87: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
.................error: task 20261219125600_broken-change is not complete (failed); its state is unchanged
.error: task 20261219125600_add-a-health-endpoint needs --notes with the reason it is sent back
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
...................................................error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp6d6m_bfs/no-such-folder does not exist or cannot be read: [Errno 2] No such file or directory: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp6d6m_bfs/no-such-folder'
........error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpemrbeura/private cannot be read: [Errno 13] Permission denied: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpemrbeura/private'
...............................[spec] task 1/1: writing
[plan] proposals-d6699089: 1 task(s) recorded and queued
........................................
----------------------------------------------------------------------
Ran 376 tests in 120.402s

OK

```
