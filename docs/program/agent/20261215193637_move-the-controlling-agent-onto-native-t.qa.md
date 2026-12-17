# Task QA: Move the controlling agent onto native tool calling

- Task: `20261215193637_move-the-controlling-agent-onto-native-t`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-17T15:59:52+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env PYTHONPATH=src python tests/e2e/run_control_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CONTROL REPOSITORY E2E ===
PASS the control repository is separate [/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-gxu0fako/probe-program]
PASS the working repository keeps its instructions
PASS the control repository gets project instructions
PASS both working repositories are in the program manifest
PASS the plan is recorded
PASS the task is accepted [done]
PASS the control task exists
PASS the reviewed feature has an internal alpha tag
PASS the declared version is the internal alpha
PASS the final version is not present before publication
PASS the release is published
PASS tests and ignored files keep their internal versions
PASS the finalizer replaced the internal version
PASS the control repository is clean and pushed
PASS the task result names the internal version [{'version': '0.1.0-alpha.1', 'tag': 'v0.1.0-alpha.1', 'files': ['pyproject.toml'], 'push': {'status': 'pushed', 'branch': 'main', 'tag': 'v0.1.0-alpha.1'}, 'status': 'pushed'}]
PASS control repository gate is green
TMP /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-gxu0fako
$ python3 -m unittest tests.test_controller_native tests.test_controller
# cwd: /Users/okalistratov/Documents/sites/metaharness
.........................................
----------------------------------------------------------------------
Ran 41 tests in 1.173s

OK

```
