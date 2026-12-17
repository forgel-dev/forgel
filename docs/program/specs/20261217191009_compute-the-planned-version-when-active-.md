# Task Spec: Compute the planned version when active work on the release begins

## Document Information

| Field | Value |
|-------|-------|
| Feature | Compute the planned version when active work on the release begins |
| Project | — |
| Task | `20261217191009_compute-the-planned-version-when-active-` |
| Plan | `20261217190100_give-every-model-using-agent-native-tool` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T19:10:09+00:00 |
| Source | Plan `20261217190100_give-every-model-using-agent-native-tool` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A release's version is worked out while the release is being planned, and that planning-time value can be stale by the moment the release actually starts active work, because other versions may have been published in between. The version a release works towards must therefore not be frozen at planning time.

**Outcome:** When active work on a release begins, the version the release targets is determined from the actual latest version at that moment. A value recorded during planning is not authoritative and never determines the release version while the actual latest version can be determined at the start of active work. The version fixed at the start of active work is the one the release reports and records for the remainder of that release, unchanged by pausing and resuming, and a release that never begins active work publishes no version.

## Product Intent

The owner's release-process requirement: the version a release carries is calculated at the start of active work on that release, from the actual latest version at that moment, not at planning time, because the planning record may be stale by then. This is one of three added engine behaviours of the current release; the next-release selection stage and roadmap-item activation are separate tasks of the same release, and every existing task of the current release stays unchanged.

## User Experience

The owner plans a release, possibly waits while other releases finish, and then the release starts active work. The version it will carry reflects whatever was actually the latest version at that moment, not what was true when it was planned. Nothing else in the owner's experience changes: no extra question, no manual step, no additional planning or confirmation round, and the reported version of the release stays stable while the release runs.

## Roadmap

—

## Goals

- A release's target version is determined when active work on that release begins, from the actual latest version at that moment.
- A planning-time version value never determines the release version once active work has begun.
- The release reports and records one fixed version for the rest of that release, unaffected by pause and resume.
- A release that never begins active work publishes no version.
- No hard limit or retry counter is introduced, no automated check reading documentation text is added, and the current release's existing tasks stay intact.

## Non-Goals

- Changing which part of the product assigns or publishes versions, or changing the version format.
- Changing the standing rule that a published version is immutable and that a change after a release is a new version.
- Changing the rule that internal pre-release versions are replaced by the final version only after a release passes its audit.
- Adding or changing the next-release selection stage, roadmap-item activation, or the version-timing rules of any stage other than the start of active work on a release.
- Introducing a hard limit, retry counter or attempt cap that interrupts the development loop.
- Reworking, replacing or removing any existing task of the current release.
- Adding an automated check that reads documentation text; correctness of documentation is judged by review.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-091 (also recorded as D-098 and D-101): the version a release carries is calculated when active work on the release begins, from the actual latest version at that moment, not at planning time. | Owner message stating that the version is counted at the start of work on the release, not at planning time |
| — | D-088: keep all existing tasks of the current release unchanged and add the new next-release selection, roadmap-item activation and version-timing requirements alongside them. | Owner message beginning with the request to replan the current release and keep the existing tasks as they are |
| — | D-085 and D-087: no hard limits or retry counters that interrupt the development loop may be introduced. | Owner message stating that no hard limits or repeat counters interrupting the development loop are to be introduced |
| — | D-092: the owner decisions D-120 through D-127 recorded in the project instructions are binding. | Owner message recording that those decisions are binding |

## Functional Requirements

- **FR-1**: R-1: At the moment active work on a release begins, the system determines the version that release targets from the actual latest version at that moment.
- **FR-2**: R-2: A version value recorded while the release was being planned is not authoritative once active work begins, and it never determines the release version while an actual latest version can be determined at the start of active work.
- **FR-3**: R-3: When the actual latest version changed between the planning of a release and the start of its active work, the version the release targets reflects the actual latest version at the start of active work.
- **FR-4**: R-4: Determining the version at the start of active work requires no owner action and adds no extra planning, approval or confirmation step before the release's active work continues.
- **FR-5**: R-5: After the version has been fixed at the start of active work, everything the release reports and records as its version for the remainder of that release is that fixed value.
- **FR-6**: R-6: Pausing and resuming the same release does not recompute or change the version already fixed at the start of its active work.
- **FR-7**: R-7: A release that never begins active work publishes no version, and its planning-time value is not presented as a released or final version.
- **FR-8**: R-8: The change is confined to the part of the product that owns release-lifecycle behaviour; no other part of the product needs to change for it.
- **FR-9**: R-9: No hard limit, retry counter or attempt cap is introduced that interrupts the development loop; work continues until a result is reached or an already accepted stopping cause applies.
- **FR-10**: R-10: Existing recorded product decisions and the standing release rules remain in force, including that versions are assigned by the running process, that no role promises or rewrites a version, and that a published version is immutable.
- **FR-11**: R-11: The current release's existing tasks remain present and unchanged by this work.

## User Stories

- As the owner I want a release's version to be calculated when work on it actually starts, so that a release planned earlier does not carry a stale version.
- As the owner I want the version fixed at the start of active work to stay the release's version, so that what I am told about the release does not change while the work is running.

## Acceptance Criteria

- **AC-1**: A-1: Beginning active work on a planned release, when no newer version was published since planning, yields a version derived from the actual latest version at that moment and the release proceeds with it.
- **AC-2**: A-2: Beginning active work on a planned release, after a newer version was published since planning, yields a version derived from that newer actual latest version; the planning-time value is not what the release uses.
- **AC-3**: A-3: When the planning record already holds a version value, that value no longer appears as the release's version after active work begins; the release's reported and recorded version is the value determined at the start of active work.
- **AC-4**: A-4: Beginning active work needs no owner action and no additional planning or confirmation step; the release moves directly into its active work with the determined version.
- **AC-5**: A-5: After the version is fixed, what the release reports and records as its version stays that fixed value for the remainder of the release.
- **AC-6**: A-6: Pausing and resuming the same release leaves the version fixed at the start of its active work unchanged.
- **AC-7**: A-7: A release that never begins active work shows no published version, and its planning-time value is not presented as a released or final version.
- **AC-8**: A-8: Review confirms that no hard limit, retry counter or attempt cap interrupting the development loop was added, that the current release's existing tasks remain present and unchanged, and that the work stayed within the part of the product that owns release-lifecycle behaviour.

## Work Packages

### 1. Version determined at the start of active work
- R-1: At the moment active work on a release begins, the system determines the version that release targets from the actual latest version at that moment.
- R-2: A version value recorded while the release was being planned is not authoritative once active work begins, and it never determines the release version while an actual latest version can be determined at the start of active work.
- R-3: When the actual latest version changed between the planning of a release and the start of its active work, the version the release targets reflects the actual latest version at the start of active work.
- R-4: Determining the version at the start of active work requires no owner action and adds no extra planning, approval or confirmation step before the release's active work continues.
- A-1: Beginning active work on a planned release, when no newer version was published since planning, yields a version derived from the actual latest version at that moment and the release proceeds with it.
- A-2: Beginning active work on a planned release, after a newer version was published since planning, yields a version derived from that newer actual latest version; the planning-time value is not what the release uses.
- A-3: When the planning record already holds a version value, that value no longer appears as the release's version after active work begins; the release's reported and recorded version is the value determined at the start of active work.
- A-4: Beginning active work needs no owner action and no additional planning or confirmation step; the release moves directly into its active work with the determined version.

### 2. One stable version for the remainder of the release
- R-5: After the version has been fixed at the start of active work, everything the release reports and records as its version for the remainder of that release is that fixed value.
- R-6: Pausing and resuming the same release does not recompute or change the version already fixed at the start of its active work.
- R-7: A release that never begins active work publishes no version, and its planning-time value is not presented as a released or final version.
- A-5: After the version is fixed, what the release reports and records as its version stays that fixed value for the remainder of the release.
- A-6: Pausing and resuming the same release leaves the version fixed at the start of its active work unchanged.
- A-7: A release that never begins active work shows no published version, and its planning-time value is not presented as a released or final version.

### 3. Boundaries of the change
- R-8: The change is confined to the part of the product that owns release-lifecycle behaviour; no other part of the product needs to change for it.
- R-9: No hard limit, retry counter or attempt cap is introduced that interrupts the development loop; work continues until a result is reached or an already accepted stopping cause applies.
- R-10: Existing recorded product decisions and the standing release rules remain in force, including that versions are assigned by the running process, that no role promises or rewrites a version, and that a published version is immutable.
- R-11: The current release's existing tasks remain present and unchanged by this work.
- A-8: Review confirms that no hard limit, retry counter or attempt cap interrupting the development loop was added, that the current release's existing tasks remain present and unchanged, and that the work stayed within the part of the product that owns release-lifecycle behaviour.

## End-to-end Scope

—

## Scope Boundaries

- Determining the version a release targets at the moment active work on that release begins, from the actual latest version at that moment.
- Treating a version value recorded at planning time as non-authoritative once active work begins.
- Keeping the release's reported and recorded version equal to the value fixed at the start of active work for the remainder of that release, including across pause and resume.
- Leaving a release that never begins active work without any published version.
- Showing the new behaviour to be true for the affected release-lifecycle situation, including the case where the latest version changed between planning and the start of active work.
- Changing which part of the product assigns or publishes versions, or changing the version format.
- Changing the standing rule that a published version is immutable and that a change after a release is a new version.
- Changing the rule that internal pre-release versions are replaced by the final version only after a release passes its audit.
- Adding or changing the next-release selection stage, roadmap-item activation, or the version-timing rules of any stage other than the start of active work on a release.
- Introducing a hard limit, retry counter or attempt cap that interrupts the development loop.
- Reworking, replacing or removing any existing task of the current release.
- Adding an automated check that reads documentation text; correctness of documentation is judged by review.

## Risks

- The version fixed at the start of active work could still be recomputed later in the same release, so the version reported at the start would differ from the one published at the end.
- If the actual latest version cannot be read when active work starts, the release could silently fall back to the planning-time value and defeat the requirement.
- Version-related information written during planning may still be read elsewhere and keep leaking the stale value into what the release reports.
- The behaviour sits on the same release-lifecycle path that the declared real interactive scenarios exercise; a regression there would surface only in the separate real-run verification task of this release.
- An existing expectation may assert the older planning-time behaviour; it has to be adjusted to the new behaviour rather than removed, so the change cannot be done by dropping coverage.
- The release's other added behaviours (next-release selection and roadmap-item activation) are separate tasks; a change here must not pre-empt or conflict with them.

## Open Questions

- None.

## Assumptions

- The actual latest version can be determined at the start of active work from the product's own released state, without a model call and without owner involvement.
- Planning and the start of active work are distinct moments for a release: the version is determined at the second, not the first.
- The version fixed at the start of active work holds for the remainder of that release, including after a pause and a resume; only a new release, or an explicit replan that produces a new release, is a new determination point.
- A release that never begins active work (still planned, never selected, or cancelled before its active work starts) is not on the path that fixes a version.
- Where the product has not yet published any version at all, the determination uses the project's stated initial version baseline rather than leaving the version undefined.
- Verification of all three added behaviours of this release in a real interactive run is a separate task of the same release; this task is proven by the behaviour the product shows for the affected release-lifecycle situation together with review.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/state.md
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification for the version-timing task of the current release
- 1.1.0 — regrouped requirements and acceptance into three cohesive work packages, removed implementation detail from the normative sections, and kept the recorded decisions binding
- 1.2.0 — every work package now carries a title, and the judging descriptions name observable outcomes instead of internal mechanics
