# Task Spec: Release audit: A user running the documented default installation must end up with a working cl

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: A user running the documented default installation must end up with a working cl |
| Project | — |
| Task | `20261129180758_release-audit-a-user-running-the-documen` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-29T18:39:36+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Overview

The documented default installation promises that one action leaves a working client paired with a supported engine. That promise is only as good as the client's knowledge of the engine's published side: how the engine's own installation is obtained and asked which version it would provide, and which forms of an installed engine's version report are permitted. Today that knowledge exists only as a hand-maintained imitation of the engine, so an imitation that differs from the engine the project actually publishes satisfies every behavioural exercise while a real user's installation fails. The client also assumes exactly one shape for the engine's version report, so a report carrying its version in another permitted form is refused even though a supported engine is present.

**Outcome:** The project carries one recorded statement of every engine interface the client relies on, derived from the engine side the project publishes and reviewed as such. The installation and startup behaviour of the client is correct for every form that record permits and gives the documented actionable refusal for everything else. A user therefore either ends with a working client-and-engine pair or is told exactly what is wrong and what to do — never a bare missing-executable or unreadable-answer error.

## Product Intent

One documented installation action leaves a working client and a supported engine, with a clear actionable message instead of a bare missing-executable error.

## User Experience

A user who runs the documented default installation ends with a working client and a supported engine, or with a message naming the required minimum supported engine version, the version found or offered, and the action available to them. Asking the client about itself works with no engine present. A user whose engine is missing, unreadable, unconfirmed or too old is never shown a bare not-found error.

## Roadmap

—

## Goals

- One documented action leaves a working client together with a supported engine, or an actionable failure.
- The engine interfaces the client depends on are stated once, from the engine side the project publishes, instead of being duplicated in a substitute engine.
- A missing, unreadable, unconfirmed or too-old engine produces the documented actionable message rather than a bare missing-executable error.

## Non-Goals

- Changing the engine's own installer, its version report or its command surface.
- Changing the declared minimum supported engine version.
- Adding engine capabilities the client does not already use.
- Making the client import the engine, read project files or run checks itself.
- Changing the client installation's profile handling, fresh-shell verification, uninstall path or client-alone route.
- Publishing, versioning or releasing either program.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin interface over the engine's parameterized operations; it does not call the model, read project files or run checks itself, and model access, the sandbox, review and release approval stay in the engine. | D-002, User, 2026-11-16 18:31 |
| — | The base parameterized command line stays in the engine and the separate client replaces the interactive chat mode. | D-003, User, 2026-11-16 18:31 |
| — | The client's working name is Forgel Code; it is a Python client, follows a Pareto 20/80 scope and imports nothing from the engine. | D-004, User accepted the proposal, 2026-11-16 18:34 |
| — | The single free-text engine entry point remains the one free-text operation, every client-facing operation is a parameterized command with an optional single machine-readable object on standard output, and the active project is an engine-side session. | D-007, User accepted the proposal, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: [Engine recognition and refusal] The client reads the installed engine's version from every version-report form the project permits, and a leading version marker or trailing zero components do not change the version it reads.
- **FR-2**: [Engine recognition and refusal] An engine whose version report cannot be read, carries no usable version, or names a version below the declared minimum is refused, and the message names the declared minimum, the version found when one was found, and the upgrade action available to the user.
- **FR-3**: [Engine recognition and refusal] A missing engine produces a message that names the declared minimum, states that the engine could not be started, and points at the installation action that supplies a supported engine; no bare not-found error is shown.
- **FR-4**: [Engine recognition and refusal] Asking the client about itself succeeds with no engine present and reports the client's own version together with the declared minimum supported engine version.
- **FR-5**: [One-action installation] The documented default installation is a single action that leaves both the client and a supported engine in place, and the engine version it learns and installs is the released engine the configured engine source publishes; an unreleased engine is never offered or installed.
- **FR-6**: [One-action installation] The action learns which engine version the configured source would provide without installing anything and reads the version of an engine already in place, then decides: an absent engine is installed when the offered version satisfies the declared minimum, a present engine that satisfies the minimum is kept when the offered version is not strictly newer, a strictly newer offered version replaces it in place, and a version equal to or older than the one in place is never installed.
- **FR-7**: [One-action installation] When the engine source cannot be read, no offered version can be determined, or the offered version is below the declared minimum while no suitable engine is present, the action ends as a failure that names the declared minimum, the version found or offered, and the next action available; it never reports the pair as installed.
- **FR-8**: [One-action installation] A successful action states the engine version left in place and how it was obtained — installed, kept or replaced; the engine left in place always satisfies the declared minimum; the route that installs the client alone neither queries nor changes any engine.
- **FR-9**: [Recorded engine contract] The project records, in one place, every engine interface the client depends on: how the engine's own installation is obtained, how it is asked which version it would install, which forms of the installed engine's version report are permitted, and how the engine is identified when started; the record is derived from the engine side the project publishes and states which forms are guaranteed and which are not.
- **FR-10**: [Recorded engine contract] Every part of the client, and any substitute engine used to exercise the client without a real one, expresses only what that record states; no engine interface or further report form is asserted anywhere else, and a previously assumed form that the record does not permit is removed.

## User Stories

- As a first-time user, I want the documented installation to leave both a working client and a supported engine, so that I do not have to find, install and version-match a second program.
- As a user whose engine is missing, unreadable or too old, I want a message that names the required minimum, the version found and what to do next, so that I can fix the situation without guessing.
- As a maintainer, I want one reviewed statement of the engine interfaces the client relies on, so that a divergence from the published engine is one visible change instead of a silent failure for users.

## Acceptance Criteria

- **AC-1**: [Engine recognition and refusal] With an engine present that reports its version in each form the recorded statement permits, an engine-backed operation succeeds and the engine is accepted at startup; a leading version marker or trailing zero components do not change the outcome.
- **AC-2**: [Engine recognition and refusal] An engine whose report cannot be read, carries no usable version, or names a version below the declared minimum makes an engine-backed operation fail, and both the human-readable and the machine-readable answer name the declared minimum, the version found, and the upgrade action.
- **AC-3**: [Engine recognition and refusal] With no engine present, an engine-backed operation fails with a message naming the declared minimum and the installation action that supplies a supported engine, and no bare not-found text appears in either answer.
- **AC-4**: [Engine recognition and refusal] With no engine present, asking the client about itself succeeds and reports the client's own version together with the declared minimum supported engine version.
- **AC-5**: [One-action installation] With no engine present and an offered version at or above the declared minimum, the action leaves a supported engine in place and reports that version and that it was installed.
- **AC-6**: [One-action installation] With a present supported engine and an offered version equal to or older than it, the action leaves that engine as it was and reports it as kept; with a strictly newer offered version the action replaces it and reports it as replaced.
- **AC-7**: [One-action installation] When the engine source cannot be read, no offered version can be determined, or the offered version is below the declared minimum with no suitable engine present, the action ends as a failure naming the declared minimum, the version found or offered, and the next action, and states nothing that presents the pair as installed.
- **AC-8**: [Recorded engine contract] Confirmed by review: the recorded statement exists in one place, covers each engine interface the client depends on, states which report forms are guaranteed and which are not, and is derived from the engine side the project publishes rather than from the client's own assumptions.
- **AC-9**: [Recorded engine contract] Confirmed by review: no engine interface or report form beyond the recorded statement is asserted anywhere in the client or in the substitute engine, and any previously assumed form the record does not permit has been removed.

## Work Packages

### 1. Engine recognition and actionable refusal at startup
- [Engine recognition and refusal] The client reads the installed engine's version from every version-report form the project permits, and a leading version marker or trailing zero components do not change the version it reads.
- [Engine recognition and refusal] An engine whose version report cannot be read, carries no usable version, or names a version below the declared minimum is refused, and the message names the declared minimum, the version found when one was found, and the upgrade action available to the user.
- [Engine recognition and refusal] A missing engine produces a message that names the declared minimum, states that the engine could not be started, and points at the installation action that supplies a supported engine; no bare not-found error is shown.
- [Engine recognition and refusal] Asking the client about itself succeeds with no engine present and reports the client's own version together with the declared minimum supported engine version.
- [Engine recognition and refusal] With an engine present that reports its version in each form the recorded statement permits, an engine-backed operation succeeds and the engine is accepted at startup; a leading version marker or trailing zero components do not change the outcome.
- [Engine recognition and refusal] An engine whose report cannot be read, carries no usable version, or names a version below the declared minimum makes an engine-backed operation fail, and both the human-readable and the machine-readable answer name the declared minimum, the version found, and the upgrade action.
- [Engine recognition and refusal] With no engine present, an engine-backed operation fails with a message naming the declared minimum and the installation action that supplies a supported engine, and no bare not-found text appears in either answer.
- [Engine recognition and refusal] With no engine present, asking the client about itself succeeds and reports the client's own version together with the declared minimum supported engine version.

### 2. One documented action leaves a supported pair, or an actionable failure
- [One-action installation] The documented default installation is a single action that leaves both the client and a supported engine in place, and the engine version it learns and installs is the released engine the configured engine source publishes; an unreleased engine is never offered or installed.
- [One-action installation] The action learns which engine version the configured source would provide without installing anything and reads the version of an engine already in place, then decides: an absent engine is installed when the offered version satisfies the declared minimum, a present engine that satisfies the minimum is kept when the offered version is not strictly newer, a strictly newer offered version replaces it in place, and a version equal to or older than the one in place is never installed.
- [One-action installation] When the engine source cannot be read, no offered version can be determined, or the offered version is below the declared minimum while no suitable engine is present, the action ends as a failure that names the declared minimum, the version found or offered, and the next action available; it never reports the pair as installed.
- [One-action installation] A successful action states the engine version left in place and how it was obtained — installed, kept or replaced; the engine left in place always satisfies the declared minimum; the route that installs the client alone neither queries nor changes any engine.
- [One-action installation] With no engine present and an offered version at or above the declared minimum, the action leaves a supported engine in place and reports that version and that it was installed.
- [One-action installation] With a present supported engine and an offered version equal to or older than it, the action leaves that engine as it was and reports it as kept; with a strictly newer offered version the action replaces it and reports it as replaced.
- [One-action installation] When the engine source cannot be read, no offered version can be determined, or the offered version is below the declared minimum with no suitable engine present, the action ends as a failure naming the declared minimum, the version found or offered, and the next action, and states nothing that presents the pair as installed.

### 3. One recorded engine contract that everything else expresses
- [Recorded engine contract] The project records, in one place, every engine interface the client depends on: how the engine's own installation is obtained, how it is asked which version it would install, which forms of the installed engine's version report are permitted, and how the engine is identified when started; the record is derived from the engine side the project publishes and states which forms are guaranteed and which are not.
- [Recorded engine contract] Every part of the client, and any substitute engine used to exercise the client without a real one, expresses only what that record states; no engine interface or further report form is asserted anywhere else, and a previously assumed form that the record does not permit is removed.
- [Recorded engine contract] Confirmed by review: the recorded statement exists in one place, covers each engine interface the client depends on, states which report forms are guaranteed and which are not, and is derived from the engine side the project publishes rather than from the client's own assumptions.
- [Recorded engine contract] Confirmed by review: no engine interface or report form beyond the recorded statement is asserted anywhere in the client or in the substitute engine, and any previously assumed form the record does not permit has been removed.

## Scope Boundaries

- One recorded statement of every engine interface the client depends on, derived from the engine side the project publishes.
- Accepting every form of an installed engine's version report that the recorded statement permits, and refusing the rest.
- The actionable refusal, human-readable and machine-readable, for a missing, unreadable, unconfirmed or too-old engine at startup.
- The combined installation decision: learn the offered engine version without installing, decide, install only when the decision calls for it, and report the outcome.
- The actionable failure of the combined installation when the engine source cannot be read, no offered version can be determined, or the offered version is below the declared minimum with no suitable engine in place.
- Bringing the project's existing behavioural exercises and its substitute engine in line with the recorded statement and with these behaviours.
- Changing the engine's own installer, its version report or its command surface.
- Changing the declared minimum supported engine version.
- Adding engine capabilities the client does not already use.
- Making the client import the engine, read project files or run checks itself.
- Changing the client installation's profile handling, fresh-shell verification, uninstall path or client-alone route.
- Publishing, versioning or releasing either program.

## Risks

- The engine's authoritative published interfaces are not reachable from the client side, so the recorded statement may still be written from the client's understanding; the original divergence would then not be closed and could recur.
- Permitting more than one version-report form risks accepting an answer that names a version unrelated to the engine actually installed, weakening the guarantee.
- The client cannot exercise the engine's real installation itself, so a divergence outside the recorded forms still surfaces only for a real user.
- The one-action installation depends on the engine source publishing released source that carries its own installation; if it publishes development state only, the action cannot work for any user.
- A reviewer without knowledge of the engine's published interfaces can judge the record's internal consistency and coverage, but not fully its accuracy.
- Softening the minimum check or widening the tolerated forms would trade the user guarantee for passing exercises; this specification forbids that trade.

## Open Questions

- None.

## Assumptions

- The engine's own installation published with the engine source already offers a way to report which version it would install without installing it; the client only obtains it and delegates.
- Exactly the report forms the project records are permitted; no further form exists, and the client accepts all permitted forms and refuses the rest.
- The existing installation behaviour of the client — profile handling, fresh-shell verification, uninstall path, configurable engine source and client-alone route — stays as it is.
- The substitute engine used to exercise the client without a real engine stays the vehicle for the behavioural acceptance and is narrowed to what the record permits.
- Every behavioural acceptance criterion is judged by the project's existing behavioural exercises, and the two contract criteria are judged by review.

## Related Documents

- README.md
- CHANGELOG.md
- releases/0.2.0/release.md
- tests/stub_engine/install.sh
- tests/test_stub_contract.py
- tests/test_version_report.py

## Revision History

- 1.0 — first specification for the release-audit behaviour gap.
- 1.1 — regrouped into three work packages of at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions; stated the guaranteed report forms through the recorded contract.
- 1.2 — every work package now carries an explicit title.
