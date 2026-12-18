# Task Review: Explain GitHub failures that happen without API credentials

- Task: `20261218191549_explain-github-failures-that-happen-with`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T23:04:41+00:00

## Summary

The change adds a dedicated missing-credential condition (GithubCredentialMissingError with an owner-facing message naming the GitHub token sources) to the GitHub auth resolution, distinguishes it from configured-but-failing credentials, and surfaces it consistently on both paths the requirements name: merging a pull request (github_flow) and publishing a release (the manual release flow and the release train's finalize/push/provider-release steps). Credential-present behavior is preserved — the plain GithubAuthError and API errors keep their own explanations, and only the new subclass is mapped to the missing-credential wording; subclassing GithubAuthError keeps every existing error handling path intact. The README is updated to state the new publish behavior accurately, the new unit tests cover absent, unprovided, configured-but-broken and credential-present rejection cases, no test was removed or weakened, and the QA gate reports the repository test command green.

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

- FR-1: merging or publishing without a configured hosting credential fails with a clear owner-facing explanation that names the missing credential, rather than only the raw service error.: pass — GithubAuth.resolve now raises GithubCredentialMissingError carrying MISSING_CREDENTIAL_DETAIL (names FORGEL_GITHUB_TOKEN/GITHUB_TOKEN/GH_TOKEN, the github.token secret, GitHub App, gh session). merge_pr wraps it into 'merging a pull request needs an API token: <detail>'; release and release_train surface the same detail as the failure reason.
- FR-2: the same explanation applies to both merging and publishing, for absent and unprovided credential configuration, with no silent success or unrelated error.: pass — merge_pr raises GithubFlowError with the detail for absent credentials and for an explicitly supplied empty AuthToken (new _client guard); release_project fails the GitHub-hosted repo entry with the detail, and release_train._finalize_repo returns status 'failed' with the detail before tagging, so publishing cannot silently succeed.
- FR-3: credential-present success and credential-present failures keep their own explanation and are never classified as missing credential.: pass — resolve marks the credential as configured whenever any source is present or raises, so only a completely unconfigured state produces GithubCredentialMissingError; 403/permission/network API errors propagate unchanged, and tests assert a 403 keeps 'Resource not accessible by integration' without the missing-credential wording.
- FR-4 / AC-4: the engine's complete unit suite is green and no existing test was removed, skipped or weakened.: pass — QA reports the task test command passing; the attributed diff only adds tests and strengthens an existing merge-without-token assertion, with no removals or skips.
- AC-1: with no credential, merge and publish attempts fail with a missing/unconfigured explanation naming the credential, not only the raw service error.: pass — Covered by the new github_auth, github_flow, release and release_train tests and by the production code paths inspected.
- AC-2: the outcome is observed for both merging and publishing, for absent and unprovided configuration, without silent success or unrelated error.: pass — Separate tests exercise the absent and explicitly-unprovided cases for merge; release/release_train fail with the same detail and never create/push a tag for an uncredentialed GitHub repository.
- AC-3: with a configured credential, successful merge/publish and credential-present failure explanations are unchanged.: pass — The new branch is gated on the missing-credential subclass only; successful flows and configured-but-broken App and API rejection paths keep their previous messages.
- Scope/quality: no unrelated, temporary or debug files, no unrequested features, no documentation test.: pass — Attributed files are the auth, merge, release and release-train modules, their unit tests and the matching README behavior paragraphs; the README states user-visible behavior only and no test reads documentation.

## Blocking

- none

## Test Removals

- none


