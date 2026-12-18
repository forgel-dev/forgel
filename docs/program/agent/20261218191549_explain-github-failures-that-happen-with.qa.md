# Task QA: Explain GitHub failures that happen without API credentials

- Task: `20261218191549_explain-github-failures-that-happen-with`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-18T19:32:14+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_github_auth tests.test_github_flow tests.test_release tests.test_providers tests.test_release_train
# cwd: /Users/okalistratov/Documents/sites/metaharness
.........................................................................................................................................................
----------------------------------------------------------------------
Ran 153 tests in 156.477s

OK
[github] GitHub API is unreachable; the branch is pushed without pull-request checks
[github] demo-fcfecd9b: no API credentials (the GitHub access credential is missing or not configured: no GitHub token in FORGEL_GITHUB_TOKEN, GITHUB_TOKEN or GH_TOKEN (or the github.token secret), no GitHub App credentials and no GitHub CLI session; set FORGEL_GITHUB_TOKEN or log in with `gh auth login`); pushing the branch without a pull request

```
