# Agent Run: Explain GitHub failures that happen without API credentials

- Task: `20261218191549_explain-github-failures-that-happen-with`
- Status: `done`
- Repository: `main`
- Steps: 93
- Finished: 2026-12-18T23:00:27+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The credential-absence helpers force every credential source (environment, stored secret, GitHub App, GitHub CLI session) to answer empty and block any urlopen call with an assertion, so the missing-credential path is exercised deterministically on any machine.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 93
- Estimated input tokens (all calls): 8587922
- Provider input/output tokens: 11107546 / 76398
- Provider cache hit/miss tokens: 10777472 / 330074
- Estimated prompt at the end: 223230 tokens
- State: not needed

## Specification (`docs/program/specs/20261218191549_explain-github-failures-that-happen-with.md`)

# Task Spec: Explain GitHub failures that happen without API credentials

## Document Information

| Field | Value |
|-------|-------|
| Feature | Explain GitHub failures that happen without API credentials |
| Project | — |
| Task | `20261218191549_explain-github-failures-that-happen-with` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T19:16:58+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Owners who attempt to merge a change or publish a release through the engine without a configured access credential for the hosting service receive an opaque raw error that does not explain what is missing, making the failure hard to diagnose and act on.

**Outcome:** Attempts to merge or publish without a configured hosting access credential fail with a clear owner-facing explanation that identifies the missing credential instead of only surfacing the service's raw error. Merge and publish behavior with a configured credential is unchanged, and the engine's complete unit suite is green.

## Product Intent

When the engine cannot perform an operation because its access credential for the hosting service is not configured, it should tell the owner plainly which credential is missing, so the failure is actionable rather than an unexplained raw error.

## User Experience

The owner attempts to merge a change or publish a release while no access credential for the hosting service is configured. The operation does not succeed silently; the engine reports that the required credential is missing or unconfigured and names it. When the credential is configured, the operation behaves as before.

## Roadmap

—

## Goals

- Make a missing hosting access credential immediately identifiable when merging or publishing through the engine.
- Apply the clear missing-credential explanation consistently to both merging and publishing.
- Preserve all credential-present behavior and distinguish missing credentials from other authorization failures.
- Finish with the engine's complete unit suite green and no tests weakened.

## Non-Goals

- Providing or provisioning credentials, changing authentication flows, or configuring external accounts.
- Changing the hosting service's API, request shapes, or raw behavior.
- Adding retry or recovery behavior beyond existing release policy.
- Changing merge or publish semantics when credentials are valid.
- Redesigning the interactive client or other user interfaces.
- Introducing a general-purpose error taxonomy beyond the missing-credential explanation.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-125: Unit tests belong to the repository gate; the engine's unit suite is the proof for this change. | FORGEL.md, decision D-125 |
| — | D-126: A failed publication never changes a task; a publication failure must not reopen, rework, or otherwise alter the completed task's state. | FORGEL.md, decision D-126 |

## Functional Requirements

- **FR-1**: When an owner attempts to merge a change or publish a release through the engine and no access credential for the hosting service is configured, the operation fails with a clear owner-facing explanation that the required credential is missing or not configured and identifies which credential is missing; the raw error returned by the hosting service is not presented as the explanation on its own.
- **FR-2**: The same clear missing-credential explanation is produced for both merging and publishing, including when the credential is entirely absent or not supplied to the engine, and the operation does not proceed silently or report an unrelated failure.
- **FR-3**: When a credential is configured, successful merge and publish behavior is unchanged, and failures that occur with a credential present, such as rejection, insufficient permission, or an unavailable service, keep their own explanation and are not misreported as a missing credential.
- **FR-4**: The engine's complete unit suite finishes green with all tests passing, and no existing test is removed, skipped, or weakened to accommodate the change.

## User Stories

- As a project owner, I want publishing a release through the engine to tell me clearly when the access credential for the hosting service is missing, so I know exactly what to configure instead of seeing an unexplained raw error.
- As a project owner, I want merging a change and publishing a release to give the same clear explanation when the access credential is missing, so either action fails in a way I can diagnose.
- As a project owner, I want failures caused by a configured but rejected credential not to be mislabeled as a missing credential, so I do not chase the wrong problem.

## Acceptance Criteria

- **AC-1**: With no credential configured, attempts to merge and to publish each end in failure whose explanation clearly states that the access credential for the hosting service is missing or unconfigured and names the missing credential, rather than presenting the service's raw error as the only explanation.
- **AC-2**: The missing-credential outcome is observed for both merging and publishing and for absent as well as unprovided credential configuration, with no silent success and no unrelated error reported.
- **AC-3**: With a configured credential, successful merge and publish outcomes and the explanations of credential-present failures are unchanged, and no credential-present failure is classified as a missing credential.
- **AC-4**: The engine's complete unit suite finishes green with no failing tests, and no existing test was removed, skipped, or weakened.

## Work Packages

### 1. Clear missing-credential explanation for merging and publishing
- When an owner attempts to merge a change or publish a release through the engine and no access credential for the hosting service is configured, the operation fails with a clear owner-facing explanation that the required credential is missing or not configured and identifies which credential is missing; the raw error returned by the hosting service is not presented as the explanation on its own.
- The same clear missing-credential explanation is produced for both merging and publishing, including when the credential is entirely absent or not supplied to the engine, and the operation does not proceed silently or report an unrelated failure.
- With no credential configured, attempts to merge and to publish each end in failure whose explanation clearly states that the access credential for the hosting service is missing or unconfigured and names the missing credential, rather than presenting the service's raw error as the only explanation.
- The missing-credential outcome is observed for both merging and publishing and for absent as well as unprovided credential configuration, with no silent success and no unrelated error reported.

### 2. Preserve credential-present behavior and keep the unit suite green
- When a credential is configured, successful merge and publish behavior is unchanged, and failures that occur with a credential present, such as rejection, insufficient permission, or an unavailable service, keep their own explanation and are not misreported as a missing credential.
- The engine's complete unit suite finishes green with all tests passing, and no existing test is removed, skipped, or weakened to accommodate the change.
- With a configured credential, successful merge and publish outcomes and the explanations of credential-present failures are unchanged, and no credential-present failure is classified as a missing credential.
- The engine's complete unit suite finishes green with no failing tests, and no existing test was removed, skipped, or weakened.

## End-to-end Scope

—

## Scope Boundaries

- Detect and clearly report the absence or non-configuration of the hosting access credential for both merging and publishing.
- Preserve existing outcomes when the credential is configured.
- Preserve the distinction between a missing credential and failures that occur with a credential present, such as rejection or insufficient permission.
- Keep the engine's complete unit suite green.
- Providing or provisioning credentials, changing authentication flows, or configuring external accounts.
- Changing the hosting service's API, request shapes, or raw behavior.
- Adding retry or recovery behavior beyond existing release policy.
- Changing merge or publish semantics when credentials are valid.
- Redesigning the interactive client or other user interfaces.
- Introducing a general-purpose error taxonomy beyond the missing-credential explanation.

## Risks

- Merging and publishing may reach the hosting service through different paths, so fixing only one path could still leave the raw error exposed on the other.
- If authorization errors are not distinguished from configuration errors, a rejected or invalid credential could be misreported as a missing credential.
- If credential absence is detected only after contacting the hosting service, the engine may be unable to distinguish it from a permission failure or an outage.
- Existing tests may assert exact raw error wording and require careful updating without weakening coverage.
- Unrelated pre-existing failures in the engine unit suite could prevent the suite from finishing green.

## Open Questions

- None.

## Assumptions

- A credential is considered not configured when it is absent, empty, or not supplied to the engine; it is configured when supplied through the engine's normal configuration.
- Merging and publishing rely on the same hosting access credential, so both share the same missing-credential condition.
- The engine surfaces operation failures through its normal user-visible error reporting, so the explanation appears wherever merge and publish outcomes are reported.
- The raw error returned by the hosting service may remain available as supplementary diagnostic detail, but it must not be the sole explanation for a missing credential.
- The engine's own unit suite is the verification gate for this change.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification for explaining a missing hosting access credential during merging and publishing.
- 1.1.0 — Removed implementation wording from the user stories and aligned wording across the specification.


## Summary

Addressed the reviewer feedback on the credential-absence tests for merge and release-publish failures.

This attempt changed only tests:
- Replaced the partial credential-absence helpers in `tests/test_github_flow.py`, `tests/test_release.py`, and `tests/test_providers.py` with a single context manager that neutralises every credential source the engine consults: it removes or empties all GitHub token, GitHub App, and API-base environment variables, forces the stored `github.token` secret (`pat`), `app_ready`, and the GitHub CLI session (`session_token`) to answer empty, and patches `urllib.request.urlopen` to fail with an assertion if a test ever reaches the GitHub API. Both the empty-value and absent-variable variants remain covered.
- Made the credential-present release tests deterministic by making the stored token the only credential source that can answer (environment cleared, App and CLI session disabled, network guarded), so host credentials cannot change the outcome.
- Added the same explicit session/network isolation to the missing-credential and broken-App tests in `tests/test_github_auth.py`, and guarded the release-train missing-credential test against any real API request in `tests/test_release_train.py`.
- No existing test was removed, skipped or weakened; all credential-present behaviour (successful merge/publish, rejection/403 explanations not misreported as missing) remains covered.

Verification:
- Ran the task test modules: 153 tests, OK.
- Re-ran the credential-absence tests with every credential source populated in the environment (`FORGEL_GITHUB_TOKEN`, `GITHUB_TOKEN`, `GH_TOKEN`, GitHub App variables, dead `FORGEL_GITHUB_API_BASE`): 12 tests, OK.
- Re-ran the credential-present merge/publish/rejection tests under the same hostile environment: 5 tests, OK.
- Ran the complete repository unit suite (`python3 -m unittest discover -s tests`) as requested: exit code 0, no failures or errors; the only conditional skips in the suite (root-readable folder, missing bash, non-POSIX, missing `/usr/bin/env`) do not apply on this host, so nothing was skipped.

## Files Changed

This task's own work only; work another task recorded is not part of it.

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

## Commands

- `["python3", "-m", "unittest", "tests.test_github_auth", "tests.test_github_flow", "tests.test_release"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_github_auth", "tests.test_github_flow", "tests.test_release"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train", "tests.test_adopt", "tests.test_repo_create"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_github_auth", "tests.test_github_flow", "tests.test_release"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console", "tests.test_github_api", "tests.test_providers"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_providers", "tests.test_github_auth", "tests.test_github_flow", "tests.test_release"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_github_auth", "tests.test_github_flow", "tests.test_release", "tests.test_providers"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available"]` → exit 0
- `["python3", "-m", "flake8", "--version"]` → exit 1
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src/forgel/providers/github_auth.py", "src/forgel/github_flow.py", "src/forgel/release.py", "src/forgel/release_train.py", "tests/test_github_auth.py", "tests/test_github_flow.py", "tests/test_release.py", "tests/test_release_train.py", "tests/test_providers.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_github_auth", "tests.test_github_flow", "tests.test_release", "tests.test_providers", "tests.test_release_train"]` → exit 0
- `["grep", "-n", "-i", "-E", "credential|no_token|missing|without.*token|403", "tests/test_github_flow.py", "tests/test_release.py", "tests/test_release_train.py", "tests/test_providers.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_github_auth", "tests.test_github_flow", "tests.test_release", "tests.test_providers", "tests.test_release_train"]` → exit 0
- `["env", "FORGEL_GITHUB_TOKEN=ghp_machine", "GITHUB_TOKEN=ghp_machine", "GH_TOKEN=ghp_machine", "FORGEL_GITHUB_APP_ID=1", "GITHUB_APP_ID=1", "FORGEL_GITHUB_APP_PRIVATE_KEY=not-a-key", "FORGEL_GITHUB_INSTALLATION_ID=1", "FORGEL_GITHUB_API_BASE=http://127.0.0.1:9", "python3", "-m", "unittest", "tests.test_github_auth.GithubAuthTest.test_missing_credentials", "tests.test_github_auth.GithubAuthTest.test_missing_credentials_are_reported_as_missing", "tests.test_github_auth.GithubAuthTest.test_a_configured_but_broken_app_is_not_a_missing_credential", "tests.test_github_auth.GithubAuthTest.test_app_needs_a_private_key_or_crypto", "tests.test_github_flow.GithubFlowTest.test_publish_without_api_credentials_pushes_only", "tests.test_github_flow.GithubFlowTest.test_merge_without_api_credentials_is_explained", "tests.test_github_flow.GithubFlowTest.test_merge_with_an_absent_credential_is_explained", "tests.test_release.ReleaseTest.test_a_release_tags_and_pushes_without_an_api_token", "tests.test_release.ReleaseTest.test_a_github_release_without_a_credential_fails_clearly", "tests.test_release.ReleaseTest.test_a_github_release_with_an_absent_credential_fails_clearly", "tests.test_providers.ProviderTest.test_a_release_without_a_credential_is_explained", "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly"]` → exit 0
- `["env", "FORGEL_GITHUB_TOKEN=ghp_machine", "GITHUB_TOKEN=ghp_machine", "GH_TOKEN=ghp_machine", "FORGEL_GITHUB_APP_ID=1", "FORGEL_GITHUB_APP_PRIVATE_KEY=not-a-key", "FORGEL_GITHUB_INSTALLATION_ID=1", "FORGEL_GITHUB_API_BASE=http://127.0.0.1:9", "python3", "-m", "unittest", "tests.test_release.ReleaseTest.test_an_api_release_is_created_when_a_token_exists", "tests.test_release.ReleaseTest.test_a_rejected_credential_keeps_its_own_explanation", "tests.test_github_flow.GithubFlowTest.test_merge_failure_with_a_credential_keeps_its_explanation", "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "compileall", "-q", "tests/test_github_auth.py", "tests/test_github_flow.py", "tests/test_release.py", "tests/test_providers.py", "tests/test_release_train.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_github_auth", "tests.test_github_flow", "tests.test_release", "tests.test_providers", "tests.test_release_train"]` → exit 0

## Final Test Output

```
.........................................................................................................................................................
----------------------------------------------------------------------
Ran 153 tests in 152.527s

OK
[github] GitHub API is unreachable; the branch is pushed without pull-request checks
[github] demo-564fd405: no API credentials (the GitHub access credential is missing or not configured: no GitHub token in FORGEL_GITHUB_TOKEN, GITHUB_TOKEN or GH_TOKEN (or the github.token secret), no GitHub App credentials and no GitHub CLI session; set FORGEL_GITHUB_TOKEN or log in with `gh auth login`); pushing the branch without a pull request

```

## Actions

- read_file: src/forgel/providers/github_auth.py
- read_file: tests/test_github_auth.py
- run: ['grep', '-n', '-i', '-E', 'credential|no_token|missing|without.*token|403', 'tests/test_github_flow.py', 'tests/test_release.py', 'tests/test_release_train.py', 'tests/test_providers.py'] — Locate the added credential-related tests to review isolation
- read_file: src/forgel/github_flow.py
- read_file: tests/test_github_flow.py
- read_file: tests/test_release.py
- read_file: tests/test_providers.py
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: src/forgel/secrets.py
- search_files: urlopen|def release @ src/forgel/providers — Confirm network entry points used by GitHub auth and provider release
- read_file: src/forgel/providers/github.py
- read_file: tests/test_github_flow.py
- read_file: tests/test_providers.py
- edit_file: tests/test_github_flow.py — Need context manager helpers for isolating credential sources
- edit_file: tests/test_github_flow.py — Isolate all credential sources and forbid any network request in absence tests
- edit_file: tests/test_github_flow.py — Use the isolated credential-free context
- edit_file: tests/test_github_flow.py — Use the isolated credential-free contexts for merge tests
- edit_file: tests/test_release.py — Need auth class and context helpers for isolated credential tests
- edit_file: tests/test_release.py — Isolate every credential source and block network in release absence tests
- edit_file: tests/test_release.py — Use the isolated credential-free context
- edit_file: tests/test_release.py — Use the isolated credential-free contexts for publish tests
- read_file: src/forgel/release.py
- edit_file: tests/test_providers.py — Isolate all credential sources and forbid network for provider absence test
- edit_file: tests/test_providers.py — Use the isolated credential-free context in the provider release test
- edit_file: tests/test_github_auth.py — Need a helper that neutralises environment and CLI credential sources
- edit_file: tests/test_github_auth.py — Make missing-credential tests independent of the host environment and CLI
- edit_file: tests/test_release.py — Provide a deterministic credential-present context for release tests
- edit_file: tests/test_release.py — Keep the credential-present release test independent of host credentials
- edit_file: tests/test_release.py — Keep the credential-present rejection test independent of host credentials
- edit_file: tests/test_github_auth.py — Prevent CLI session fallback from depending on the host in this test
- read_file: tests/test_release_train.py
- edit_file: tests/test_release_train.py — Guard the release-train missing-credential test against any real API request
- run: ['python3', '-m', 'unittest', 'tests.test_github_auth', 'tests.test_github_flow', 'tests.test_release', 'tests.test_providers', 'tests.test_release_train'] — Run the task test modules after the test isolation change
- run: ['env', 'FORGEL_GITHUB_TOKEN=ghp_machine', 'GITHUB_TOKEN=ghp_machine', 'GH_TOKEN=ghp_machine', 'FORGEL_GITHUB_APP_ID=1', 'GITHUB_APP_ID=1', 'FORGEL_GITHUB_APP_PRIVATE_KEY=not-a-key', 'FORGEL_GITHUB_INSTALLATION_ID=1', 'FORGEL_GITHUB_API_BASE=http://127.0.0.1:9', 'python3', '-m', 'unittest', 'tests.test_github_auth.GithubAuthTest.test_missing_credentials', 'tests.test_github_auth.GithubAuthTest.test_missing_credentials_are_reported_as_missing', 'tests.test_github_auth.GithubAuthTest.test_a_configured_but_broken_app_is_not_a_missing_credential', 'tests.test_github_auth.GithubAuthTest.test_app_needs_a_private_key_or_crypto', 'tests.test_github_flow.GithubFlowTest.test_publish_without_api_credentials_pushes_only', 'tests.test_github_flow.GithubFlowTest.test_merge_without_api_credentials_is_explained', 'tests.test_github_flow.GithubFlowTest.test_merge_with_an_absent_credential_is_explained', 'tests.test_release.ReleaseTest.test_a_release_tags_and_pushes_without_an_api_token', 'tests.test_release.ReleaseTest.test_a_github_release_without_a_credential_fails_clearly', 'tests.test_release.ReleaseTest.test_a_github_release_with_an_absent_credential_fails_clearly', 'tests.test_providers.ProviderTest.test_a_release_without_a_credential_is_explained', 'tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly'] — Prove the missing-credential tests are isolated from every host credential source
- run: ['env', 'FORGEL_GITHUB_TOKEN=ghp_machine', 'GITHUB_TOKEN=ghp_machine', 'GH_TOKEN=ghp_machine', 'FORGEL_GITHUB_APP_ID=1', 'FORGEL_GITHUB_APP_PRIVATE_KEY=not-a-key', 'FORGEL_GITHUB_INSTALLATION_ID=1', 'FORGEL_GITHUB_API_BASE=http://127.0.0.1:9', 'python3', '-m', 'unittest', 'tests.test_release.ReleaseTest.test_an_api_release_is_created_when_a_token_exists', 'tests.test_release.ReleaseTest.test_a_rejected_credential_keeps_its_own_explanation', 'tests.test_github_flow.GithubFlowTest.test_merge_failure_with_a_credential_keeps_its_explanation', 'tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available', 'tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation'] — Confirm credential-present tests also pass with host credentials present
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Confirm the complete repository unit suite finishes green as requested by the reviewer
- bash: python3 -m unittest discover -s tests 2>&1 | tail -8 — Capture the complete suite summary to verify no failures or skips
- search_files: unittest\.skip|skipTest|skipIf|skipUnless|pytest\.skip|@skip @ tests — Verify no test is skipped, given the full suite exited successfully
- recall — Recover the untruncated tail of the full unit suite run summary
- read_file: tests/test_project_resolution.py
- read_file: tests/test_install.py
- read_file: tests/test_qa_env_command.py
- search_files: _no_api_credentials|_absent_api_credentials @ tests — Ensure no replaced helper references remain
- run: ['python3', '-m', 'compileall', '-q', 'tests/test_github_auth.py', 'tests/test_github_flow.py', 'tests/test_release.py', 'tests/test_providers.py', 'tests/test_release_train.py'] — Check the edited test modules compile cleanly
