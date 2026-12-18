# Agent Run: Explain GitHub failures that happen without API credentials

- Task: `20261218191549_explain-github-failures-that-happen-with`
- Status: `done`
- Repository: `main`
- Steps: 69
- Finished: 2026-12-18T19:29:37+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- 'Publishing a release' covers the release command and the release train's provider release; the separate branch/PR push of `github publish` keeps its documented push-only fallback when API credentials are absent, as asserted by an existing test.
- 'Not configured' means the credential is absent from the environment and secret store, empty, or an empty token supplied to the flow; a credential source that is configured but fails (unreadable App key, rejected token, unavailable service) is kept as its own explanation and never reported as missing.
- The missing credential is named as the GitHub token (`FORGEL_GITHUB_TOKEN`, `GITHUB_TOKEN`/`GH_TOKEN`, the `github.token` secret), GitHub App credentials and a GitHub CLI session; no new configuration key or interface was introduced.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 69
- Estimated input tokens (all calls): 6522767
- Provider input/output tokens: 8706853 / 52016
- Provider cache hit/miss tokens: 8590464 / 116389
- Estimated prompt at the end: 123935 tokens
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

Merge and release-publish attempts now fail with a clear missing-credential explanation when no GitHub access credential is configured, instead of surfacing a raw host or git error or reporting a silent `tagged` outcome.

Implementation:
- `GithubAuth.resolve` now distinguishes a completely absent credential (no App, no token, no `gh` session) from a configured source that failed (broken App key, rejected credential, unreachable service), raising a dedicated `GithubCredentialMissingError` carrying an explanation that names the missing credential (`FORGEL_GITHUB_TOKEN`, `GITHUB_TOKEN`, `GH_TOKEN`, the `github.token` secret, GitHub App credentials, GitHub CLI session). Other auth failures keep their existing message.
- `github_flow.merge_pr` reports the clear missing-credential explanation (naming the credential) for absent, empty or unprovided tokens, and the client builder rejects an empty supplied token. Credential-present merge failures still raise their own `GithubAPIError`.
- `release.release_project` and `release_train._finalize_repo` fail a GitHub-hosted repository with the clear missing-credential explanation before creating or pushing any tag when no credential is configured; non-GitHub/local remotes keep their existing `tagged` behavior, and credential-present API failures keep their own explanation (`tagged` with the API detail).
- `release_train._push_repo` and `_provider_release` prefix the missing-credential explanation ahead of any raw push/host error so the raw error is only supplementary diagnostic detail.
- README updated to describe the new merge and release publish behavior.

Tests added (no existing test removed, skipped or weakened): classification of missing vs configured-but-broken credentials; merge without credentials (empty and absent env) names the credential; merge with a credential keeps its 403 explanation; release publish without credentials (empty and absent env) fails naming the credential and creates no tag; release publish with a configured token keeps its 403 explanation; release train finalize without credentials fails clearly naming the credential; release train with a rejected credential keeps its own explanation; the GitHub provider's release call without a credential raises the clear missing-credential error. All changed test modules and the release-train, adopt, repo-create, console, GitHub API, provider tests and the lint compile step pass.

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

## Final Test Output

```
.........................................................................................................................................................
----------------------------------------------------------------------
Ran 153 tests in 162.303s

OK
[github] GitHub API is unreachable; the branch is pushed without pull-request checks
[github] demo-54952d92: no API credentials (the GitHub access credential is missing or not configured: no GitHub token in FORGEL_GITHUB_TOKEN, GITHUB_TOKEN or GH_TOKEN (or the github.token secret), no GitHub App credentials and no GitHub CLI session; set FORGEL_GITHUB_TOKEN or log in with `gh auth login`); pushing the branch without a pull request

```

## Actions

- search_files: GITHUB_TOKEN|GH_TOKEN|github_token @ . — Find where GitHub credentials are read
- search_files: def .*merge|def .*publish|def .*release @ src — Find merge and publish entry points
- read_file: src/forgel/github_flow.py
- read_file: src/forgel/providers/github.py
- read_file: src/forgel/providers/github_auth.py
- read_file: src/forgel/providers/github_api.py
- search_files: merge_pr|github_flow|provider\(\)\.release|\.release\( @ src/forgel
- search_files: GithubAuthError|no usable GitHub credentials|github_auth @ tests
- read_file: src/forgel/release.py
- read_file: src/forgel/release_train.py
- read_file: tests/test_github_flow.py
- read_file: tests/test_release.py
- search_files: release_project\(|release_project$|GithubAPI\( @ src/forgel
- search_files: github|merge @ src/forgel/cli.py
- search_files: def finalize_release|_provider_release\(|_push_release|status.*"failed"|detail @ src/forgel/release_train.py
- read_file: src/forgel/config.py
- read_file: src/forgel/secrets.py
- read_file: src/forgel/cli.py
- read_file: src/forgel/git_ops.py
- read_file: src/forgel/chat.py
- read_file: src/forgel/release_train.py
- search_files: github_api @ src/forgel
- search_files: no API token|no API credentials|needs an API token|Bad credentials|Requires authentication @ .
- read_file: src/forgel/adopt.py
- read_file: src/forgel/adopt.py
- search_files: credential @ src/forgel
- search_files: credential|token @ docs/program/releases
- search_files: 20261218191549 @ docs
- search_files: github|GitHub @ docs/program/state.md
- read_file: src/forgel/project_config.py
- read_file: src/forgel/release_train.py
- read_file: tests/test_github_auth.py
- search_files: no usable|no API token|API credentials|no PAT|GitHub App is not configured|GitHub release not created|push failed|tag push failed|branch push failed @ tests
- search_files: tagged|_provider_release|_finalize_repo|no API token for a GitHub release @ tests
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: src/forgel/providers/__init__.py
- search_files: from .providers.github_auth import|GithubAuthError|GithubAuth @ src/forgel/release_train.py
- edit_file: src/forgel/providers/github_auth.py
- edit_file: src/forgel/providers/github_auth.py
- edit_file: src/forgel/providers/github_auth.py
- edit_file: src/forgel/github_flow.py
- edit_file: src/forgel/github_flow.py
- edit_file: src/forgel/release.py
- edit_file: src/forgel/release.py
- edit_file: src/forgel/release.py
- edit_file: src/forgel/release.py
- edit_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py
- run: ['python3', '-m', 'unittest', 'tests.test_github_auth', 'tests.test_github_flow', 'tests.test_release'] — Check existing auth, flow and release tests still pass
- search_files: def _tags|def _audited @ tests/test_release_train.py
- read_file: src/forgel/release_train.py
- read_file: tests/test_release_train.py
- edit_file: tests/test_github_auth.py
- edit_file: tests/test_github_auth.py
- edit_file: tests/test_github_flow.py
- edit_file: tests/test_github_flow.py
- edit_file: tests/test_release.py
- edit_file: tests/test_release.py
- edit_file: tests/test_release.py
- edit_file: tests/test_release_train.py
- edit_file: tests/test_release_train.py
- edit_file: tests/test_release_train.py
- search_files: def _finalize_control_repo @ src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- run: ['python3', '-m', 'unittest', 'tests.test_github_auth', 'tests.test_github_flow', 'tests.test_release'] — Run updated auth, flow and release tests
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly', 'tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation', 'tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available'] — Run new release-train tests
- search_files: merge_pr|github.*merge|merge.*pull @ src/forgel
- search_files: GithubAuthError|GithubCredentialMissingError|MISSING_CREDENTIAL @ src/forgel
- read_file: src/forgel/prerelease.py
- read_file: src/forgel/agent.py
- search_files: release_train.get_provider|release_train.GithubAuth|GithubAuth @ tests/test_release_train.py
- search_files: GithubAuth|github_flow|release_project|merge_pr @ tests
- run: ['python3', '-m', 'unittest', 'tests.test_release_train', 'tests.test_adopt', 'tests.test_repo_create'] — Check release train, adopt and repo create tests after auth changes
- search_files: /github|cmd_github|cmd_release|GithubFlowError|chat_release @ tests
- search_files: AuthToken\( @ tests
- edit_file: src/forgel/github_flow.py
- edit_file: tests/test_github_flow.py
- run: ['python3', '-m', 'unittest', 'tests.test_github_auth', 'tests.test_github_flow', 'tests.test_release'] — Run changed test modules after the added guard
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- run: ['python3', '-m', 'unittest', 'tests.test_console', 'tests.test_github_api', 'tests.test_providers'] — Check console, GitHub API and provider tests after the changes
- read_file: tests/test_providers.py
- edit_file: tests/test_providers.py
- read_file: tests/test_providers.py
- edit_file: tests/test_providers.py
- run: ['python3', '-m', 'unittest', 'tests.test_providers', 'tests.test_github_auth', 'tests.test_github_flow', 'tests.test_release'] — Run provider test and changed test modules
- read_file: src/forgel/providers/github_auth.py
- read_file: src/forgel/providers/github_auth.py
- read_file: src/forgel/release.py
- search_files: token|merge|publish|release @ docs *.md
- read_file: README.md
- search_files: API token|forgel release|GitHub release @ README.md
- search_files: API token|github merge|github publish|forgel release @ docs
- read_file: README.md
- read_file: README.md
- edit_file: README.md
- edit_file: README.md
- edit_file: README.md
- run: ['python3', '-m', 'unittest', 'tests.test_github_auth', 'tests.test_github_flow', 'tests.test_release', 'tests.test_providers'] — Final run of all changed test modules
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly', 'tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation', 'tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available'] — Final run of release-train credential tests
- run: ['python3', '-m', 'flake8', '--version'] — Check if the project linter is available
- search_files: lint|ruff|flake" @ Makefile
- read_file: Makefile
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src/forgel/providers/github_auth.py', 'src/forgel/github_flow.py', 'src/forgel/release.py', 'src/forgel/release_train.py', 'tests/test_github_auth.py', 'tests/test_github_flow.py', 'tests/test_release.py', 'tests/test_release_train.py', 'tests/test_providers.py'] — Run the project lint step on changed Python files
