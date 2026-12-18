# Task QA: Run the declared end-to-end commands from the acceptance repository

- Task: `20261218102632_run-the-declared-end-to-end-commands-fro`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-18T13:07:06+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env PYTHONPATH=src python tests/e2e/run_control_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
TMP /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-control_extraction-1nukkrp1
TMP /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-acceptance_e2e-jy7cbigr
=== CONTROL REPOSITORY E2E ===
PASS the control repository is separate [/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-control_extraction-1nukkrp1/probe-program]
PASS the working repository keeps its instructions
PASS the control repository gets project instructions
PASS both working repositories are in the program manifest
PASS the acceptance repository is recorded [/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-control_extraction-1nukkrp1/probe-e2e]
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
PASS the separated project has an acceptance repository [/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-acceptance_e2e-jy7cbigr/probe-e2e]
PASS the scenario material lives in the acceptance repository
PASS the working repository holds no engine sources
PASS the acceptance repository declaration is read, not the working repository's
PASS the declaration names the installed engine version [('python -m pip install forgel==0.13.0-alpha.2',)]
PASS the task e2e check runs the declared scenario from the acceptance repository [status=pass checks=[{'criterion': 'environment e2e', 'command': 'env FORGEL_E2E_SCENARIOS=second python e2e/check.py', 'exit_code': 0, 'verdict': 'pass', 'scope': 'e2e', 'repo': 'e2e', 'workdir': '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-acceptance_e2e-jy7cbigr/probe-e2e', 'output': '', 'failure': ''}] output=' cwd: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-acceptance_e2e-jy7cbigr/probe-e2e\nACCEPTANCE_E2E second\n$ python -c \'print(\'"\'"\'unit ok\'"\'"\')\'\n# cwd: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-acceptance_e2e-jy7cbigr/fixture\nunit ok\n']
PASS the release-level e2e run exercises the acceptance repository declaration [$ python e2e/check.py
exit 0
$ python e2e/check.py
# cwd: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-acceptance_e2e-jy7cbigr/probe-e2e
ACCEPTANCE_E2E]
PASS the launch declaration is unchanged by the verification
PASS the declared version succeeds when that installed engine version is installed [$ python e2e/check.py
exit 0
$ python e2e/check.py
# cwd: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-acceptance_e2e-jy7cbigr/matching/acceptance
ACCEPTANCE_E2E]
PASS an unavailable declared engine version fails instead of using working-repository sources [The declared end-to-end verification is unusable: the declared installed engine version 0.0.0-unavailable is unavailable (installed engine version: none); install forgel==0.0.0-unavailable; verification does not fall back to engine sources of a working repository]
PASS a different installed engine version fails the declared run [The declared end-to-end verification is unusable: the declared installed engine version 0.13.0-alpha.2 is unavailable (installed engine version: 9.9.9); install forgel==0.13.0-alpha.2; verification does not fall back to engine sources of a working repository]
PASS a missing acceptance declaration fails and states what must be provided [ers/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-control-e2e-acceptance_e2e-jy7cbigr/missing/acceptance/environment.yaml is missing); provide environment.yaml there declaring the end-to-end commands, their named scenarios, the e2e requirements and the installed engine version the scenarios run against]
PASS control repository gate is green
$ python3 -m unittest tests.test_e2e_layout tests.test_e2e
# cwd: /Users/okalistratov/Documents/sites/metaharness
.......................................................
----------------------------------------------------------------------
Ran 55 tests in 19.705s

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
