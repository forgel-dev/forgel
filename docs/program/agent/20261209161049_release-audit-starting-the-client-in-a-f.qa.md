# Task QA: Release audit: Starting the client in a folder that lies in no repository attached to a project

- Task: `20261209161049_release-audit-starting-the-client-in-a-f`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-09T16:43:58+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_project_resolution
# cwd: /Users/okalistratov/Documents/sites/metaharness
...error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp_rn_dm00/no-such-folder does not exist or cannot be read: [Errno 2] No such file or directory: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp_rn_dm00/no-such-folder'
.......error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp0ua3hfas/private cannot be read: [Errno 13] Permission denied: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp0ua3hfas/private'
.............
----------------------------------------------------------------------
Ran 23 tests in 0.565s

OK

```
