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
