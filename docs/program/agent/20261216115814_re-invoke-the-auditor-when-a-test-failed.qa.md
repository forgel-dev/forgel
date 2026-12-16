# Task QA: Re-invoke the auditor when a test failed despite a PASS verdict

- Task: `20261216115814_re-invoke-the-auditor-when-a-test-failed`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-16T12:14:26+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest discover -s tests -p test_release_train.py -k reinvok -k against_failing -k contradicted -k trigger_the_reinvocation
# cwd: /Users/okalistratov/Documents/sites/metaharness
........
----------------------------------------------------------------------
Ran 8 tests in 8.774s

OK

```
