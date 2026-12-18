# Task Review: Explain GitHub failures that happen without API credentials

- Task: `20261218191549_explain-github-failures-that-happen-with`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T19:39:59+00:00

## Summary

The change introduces a dedicated GithubCredentialMissingError with an owner-facing explanation that names the GitHub access credential, distinguishes absent/unprovided credentials from configured-but-failing ones, and routes it through the merge flow, the explicit release command and the release train so both merging and publishing fail with the clear explanation instead of a raw service/git error. Credential-present paths keep their existing behaviour and explanations, and the new tests cover absent, unprovided, configured-but-broken and credential-present rejection cases. The unit suite and the declared task test command are green (QA pass), no test was removed or skipped, and the README was updated to describe the new behaviour. One small inaccuracy remains in the module docstring of src/forgel/release.py, which still states that without an API token the tag is created and pushed; it is stale but not a behavioural defect.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `README.md`
- `src/forgel/github_flow.py`
- `src/forgel/providers/github_auth.py`
- `src/forgel/release.py`
- `src/forgel/release_train.py`
- `tests/test_github_auth.py`
- `tests/test_github_flow.py`
- `tests/test_providers.py`
- `tests/test_release.py`
- `tests/test_release_train.py`

## Requirements

- FR-1: With no hosting credential configured, merging or publishing a release through the engine fails with a clear owner-facing explanation that the credential is missing/unconfigured and names it, not relying on the raw service error alone.: pass — MISSING_CREDENTIAL_DETAIL names the token variables, the secret, the App credentials and the CLI session; merge_pr and release_project raise/produce this text instead of the raw push or API error. Credential-present push failures still append the raw detail as supplementary information only.
- FR-2: The missing-credential outcome applies to both merging and publishing, for absent as well as unprovided credential configuration, with no silent success and no unrelated failure.: pass — merge_pr catches GithubCredentialMissingError from both GithubAuth.resolve and an empty supplied AuthToken (test_merge_with_an_absent_credential_is_explained, test_merge_with_an_unprovided_credential_is_explained); release_project records the missing-credential detail and skips tag creation for GitHub remotes; release train _finalize_repo/_push_repo/_provider_release surface the same explanation with failed status.
- FR-3: With a credential configured, successful merge and publish behaviour and the explanations of credential-present failures are unchanged and are not misreported as a missing credential.: pass — The resolve loop only raises the missing-credential error when no source was configured; a configured source that fails (e.g. unreadable App key) still raises the ordinary GithubAuthError (test_a_configured_but_broken_app_is_not_a_missing_credential), and credential-present API rejections keep their own error (test_merge_failure_with_a_credential_keeps_its_explanation, RejectingReleaseAPI).
- FR-4: The engine's complete unit suite finishes green and no existing test is removed, skipped or weakened.: pass — QA reports the local and environment.yaml gate pass and the task test command exits 0; the attributed commit contains no test removals and existing assertions (e.g. 'needs an API token') are extended rather than relaxed.

## Blocking

- none

## Test Removals

- none


