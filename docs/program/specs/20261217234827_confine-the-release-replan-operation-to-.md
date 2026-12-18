# Task Spec: Confine the release replan operation to its release

## Document Information

| Field | Value |
|-------|-------|
| Feature | Confine the release replan operation to its release |
| Project | — |
| Task | `20261217234827_confine-the-release-replan-operation-to-` |
| Plan | `20261217233745_confine-release-replanning-to-the-replan` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T23:48:27+00:00 |
| Source | Plan `20261217233745_confine-release-replanning-to-the-replan` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Replanning an existing release currently follows the full planning path, which starts volume sizing for the owner's added text, rewrites the roadmap of later releases, refreshes the product description and the requirements recorded for other requests, and recomputes sizing for other requests. Refining a running release therefore disturbs state that belongs to other releases and other requests.

**Outcome:** Replanning a release is a contained operation on that one release: the owner's added requirements enter the new plan of the replanned release, and the product description, the roadmap, the sizing recorded for other requests, the stored requirements of other requests and every other release record are identical before and after the replan. The confined behaviour is proven by the project's own verification, which compares the surrounding state before and after a replan.

## Product Intent

Release replanning must be a local, contained operation on one release, so that refining a running release never creates new plans, reshuffles the roadmap or disturbs the product description and other releases.

## User Experience

The owner replans a running release by adding requirements to it and sees only that release's plan change: no sizing step, no roadmap edit, no change to the product description or to other releases.

## Roadmap

—

## Goals

- A replan of an existing release cannot start sizing and cannot touch the roadmap, the product description, other requests' sizing or other releases.
- The owner's added requirements enter the new plan of the replanned release.
- The unchanged surrounding state is proven by the project's own verification comparing state before and after a replan.

## Non-Goals

- Changing how an ordinary new product request is sized and how its later releases are recorded on the roadmap.
- Letting a replan add, remove, change or move a roadmap item.
- Replanning producing new plans for other releases.
- Delivering the declared real-run release session scenario and its surrounding-state assertions, which another task owns.
- Introducing hard limits or retry counters that interrupt the development loop.
- Any requirement or acceptance that verifies documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-103: Replanning an existing release is fully confined to that release: no sizing, no recalculation or change of the roadmap, the product description, other requests' sizing or any other release; the requirements added during the replan belong to the replanned release and must enter its new plan; roadmap entries and the sizing of other requests stay untouched. | docs/program/decisions.md, D-103 (owner's message, requirement 1) |
| — | D-023: Checks that read instructional prose are forbidden; correctness of instructional prose is judged by reading it. | docs/program/decisions.md, D-023 |
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | docs/program/decisions.md, D-085 |

## Functional Requirements

- **FR-1**: Replanning an existing release starts no volume sizing for the requirements the owner adds and records no new sizing anywhere for the product.
- **FR-2**: Replanning an existing release does not change the product description: its goal, its technology stacks, its repository responsibilities and its recorded product decisions stay as they were.
- **FR-3**: Replanning an existing release does not change the roadmap: every roadmap item keeps its title, its functionality, its status, its release link and its request identity as they were.
- **FR-4**: Replanning an existing release does not change the sizing recorded for any other request, and does not change any other release's record, its tasks or its state.
- **FR-5**: Replanning an existing release does not rewrite the stored requirements of any other request.
- **FR-6**: The requirements the owner supplies while replanning belong to the replanned release and appear in that release's new plan.
- **FR-7**: The replanned release keeps its own identity and its own fields across the replan, and tasks of that release that were already completed stay completed.
- **FR-8**: The surrounding state is provably identical before and after a replan in the project's own verification: the product description, the roadmap, the sizing recorded for other requests, the stored requirements of other requests and every other release's record.

## User Stories

- As the owner, I want replanning a running release to affect only that release so that my refinement does not disturb the roadmap, the product description or other releases.
- As the owner, I want requirements I add during a replan to appear in that release's new plan so that the release is replanned around my clarification.
- As the owner, I want proof that the surrounding state is unchanged after a replan so that I can trust replanning a running release.

## Acceptance Criteria

- **AC-1**: After a replan that adds a requirement to a release, no sizing is recorded for the owner's added text and the recorded sizing of the product is unchanged; accepted when the project's own verification reports it.
- **AC-2**: After the same replan the product description and the roadmap are identical to their state before the replan; accepted when the project's own verification reports it.
- **AC-3**: After the same replan every other release record, with its tasks and state, is identical to its state before the replan; accepted when the project's own verification reports it.
- **AC-4**: After the same replan the sizing recorded for other requests is unchanged and the stored requirements of other requests are unchanged; accepted when the project's own verification reports it.
- **AC-5**: The new plan of the replanned release contains the requirement the owner added during the replan; accepted when the project's own verification reports it.
- **AC-6**: Tasks of the replanned release that were completed before the replan are still completed afterwards, and the release keeps its own identity and fields; accepted when the project's own verification reports it.
- **AC-7**: The project's own verification compares the surrounding state recorded before a replan with the state afterwards and shows it identical; accepted when its result reports it.

## Work Packages

### 1. A replan starts no sizing and leaves the product description and the roadmap alone
- Replanning an existing release starts no volume sizing for the requirements the owner adds and records no new sizing anywhere for the product.
- Replanning an existing release does not change the product description: its goal, its technology stacks, its repository responsibilities and its recorded product decisions stay as they were.
- Replanning an existing release does not change the roadmap: every roadmap item keeps its title, its functionality, its status, its release link and its request identity as they were.
- After a replan that adds a requirement to a release, no sizing is recorded for the owner's added text and the recorded sizing of the product is unchanged; accepted when the project's own verification reports it.
- After the same replan the product description and the roadmap are identical to their state before the replan; accepted when the project's own verification reports it.

### 2. A replan leaves other releases, other requests' sizing and other requests' stored requirements untouched
- Replanning an existing release does not change the sizing recorded for any other request, and does not change any other release's record, its tasks or its state.
- Replanning an existing release does not rewrite the stored requirements of any other request.
- After the same replan every other release record, with its tasks and state, is identical to its state before the replan; accepted when the project's own verification reports it.
- After the same replan the sizing recorded for other requests is unchanged and the stored requirements of other requests are unchanged; accepted when the project's own verification reports it.

### 3. The added requirements and the replanned release's own state are carried into its new plan
- The requirements the owner supplies while replanning belong to the replanned release and appear in that release's new plan.
- The replanned release keeps its own identity and its own fields across the replan, and tasks of that release that were already completed stay completed.
- The new plan of the replanned release contains the requirement the owner added during the replan; accepted when the project's own verification reports it.
- Tasks of the replanned release that were completed before the replan are still completed afterwards, and the release keeps its own identity and fields; accepted when the project's own verification reports it.

### 4. Surrounding state proven identical before and after a replan
- The surrounding state is provably identical before and after a replan in the project's own verification: the product description, the roadmap, the sizing recorded for other requests, the stored requirements of other requests and every other release's record.
- The project's own verification compares the surrounding state recorded before a replan with the state afterwards and shows it identical; accepted when its result reports it.

## End-to-end Scope

—

## Scope Boundaries

- The operation that replans an existing release starts no volume sizing for the owner's added text and records no sizing.
- Replanning leaves the product description, the roadmap, the sizing recorded for other requests, the stored requirements of other requests and every other release's record untouched.
- Requirements the owner supplies while replanning belong to the replanned release and appear in its new plan.
- The replanned release keeps its own identity and own fields, and work already completed in it stays completed.
- The surrounding state is proven unchanged in the project's own verification, which compares it before and after a replan.
- Changing how an ordinary new product request is sized and how its later releases are recorded on the roadmap.
- Letting a replan add, remove, change or move a roadmap item.
- Replanning producing new plans for other releases.
- Delivering the declared real-run release session scenario and its surrounding-state assertions, which another task owns.
- Introducing hard limits or retry counters that interrupt the development loop.
- Any requirement or acceptance that verifies documentation text.

## Risks

- The full planning path is shared with ordinary new requests; confining it by removing sizing and roadmap recording for every caller would break new-request sizing.
- Updating the replanned release's record after a confined plan can lose the release's own fields or re-queue work already completed in that release.
- A verification that only looks for the added requirement in the new plan would pass while the surrounding state still moves; the proof must compare surrounding state before and after.
- The declared real-run scenario is owned by another task; this task's proof must stand on its own verification and must not rely on that scenario being present or asserting the surrounding state.

## Open Questions

- None.

## Assumptions

- Replanning treats the owner's added text as a clarification of the running release, never as a new product request, so no sizing decision applies to it.
- The replanned release's own record, its tasks and completed work belong to that release and may change with the replan; everything outside it may not.
- The confinement is proven by the project's own verification at the level where a release is planned and recorded; the declared real-run release session scenario is delivered separately and is not claimed here.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the confinement of release replanning to the replanned release.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages, removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
- 1.2.0 — reworded the acceptance that referred to recorded request records so it never reads as verification of instructional prose; stated acceptance through the project's own verification.
- 1.3.0 — removed the declared real-run release session scenario claim from scope, requirements and acceptance and left the declared end-to-end list empty; this task owns only the confined path of the operation that replans a release and its own verification.
- 1.4.0 — restored explicit work packages grouping every requirement and acceptance index exactly once with at most four acceptance criteria each.
- 1.5.0 — gave every work package a title and removed remaining implementation-flavoured wording from the constraints and assumptions.
