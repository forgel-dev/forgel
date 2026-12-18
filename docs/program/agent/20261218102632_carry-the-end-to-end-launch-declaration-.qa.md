# Task QA: Carry the end-to-end launch declaration into the acceptance repository

- Task: `20261218102632_carry-the-end-to-end-launch-declaration-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-18T10:42:31+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env PYTHONPATH=src python tests/e2e/run_control_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CONTROL REPOSITORY E2E ===
PASS the control repository is separate [/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-7oesp__x/probe-program]
PASS the working repository keeps its instructions
PASS the control repository gets project instructions
PASS both working repositories are in the program manifest
PASS the acceptance repository is recorded [/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-7oesp__x/probe-e2e]
PASS the acceptance repository declares the e2e commands [('python -c "print(\'e2e\')"',)]
PASS the acceptance repository names the scenarios each exposes
PASS the acceptance repository prepares by installing the engine
PASS the working repository declares no e2e runs
PASS the working repository keeps its own declarations
PASS the acceptance repository holds no QA stage logic
PASS preparing the project again keeps one declaration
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
TMP /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-7oesp__x
$ python3 -m unittest tests.test_e2e_layout tests.test_environment tests.test_e2e
# cwd: /Users/okalistratov/Documents/sites/metaharness
............................................................................................
----------------------------------------------------------------------
Ran 92 tests in 13.341s

OK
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

```
