# Task Spec: Record the later releases of a split request on a living roadmap

## Document Information

| Field | Value |
|-------|-------|
| Feature | Record the later releases of a split request on a living roadmap |
| Project | — |
| Task | `20261213105736_record-the-later-releases-of-a-split-req` |
| Plan | `20261213103833_size-a-large-product-request-by-volume-i` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T10:57:36+00:00 |
| Source | Plan `20261213103833_size-a-large-product-request-by-volume-i` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Every owner request is planned as one release, so a request that genuinely needs several large iterations is either planned as an oversized release or silently loses the parts that do not fit. The later parts have no place to live and the owner cannot tell which release will deliver which functionality.

**Outcome:** When the owner's request is sized as several releases, the releases after the first are recorded on the project's roadmap in their sequence with the functionality each covers, and planning receives only the first release. Nothing in the request is dropped or duplicated, and the owner reads the recorded releases with their functionality in the product description.

## Product Intent

Forgel stops treating every request as one release: a request that needs several large iterations becomes a sequence of releases held on a living roadmap, with only the first one planned now, so the owner keeps the whole product picture while the engine works a bounded release.

## User Experience

The owner writes a large request. Before any plan exists Forgel states that it is several releases, plans the first one and names the rest with what each will contain. The owner opens the product description and finds those later releases listed in order with their functionality, and sees that no plan, task or work has been started for them.

## Roadmap

—

## Goals

- Every later release of a split request is recorded with the functionality it covers and nothing in the request is lost.
- Planning and execution see only the first release of a split request.
- The owner can read the recorded releases and their functionality from the product description.

## Non-Goals

- Starting a later recorded release automatically, or planning it before the owner brings it forward.
- The owner adding, removing, changing or moving roadmap items: that editing capability is delivered separately.
- Letting any agent add, remove or reorder recorded releases on its own initiative.
- Making the planner and the release auditor judge a release against the roadmap and its own bounded scope: delivered separately.
- The chat agent reading the roadmap and answering questions about it, and the chat agent's running-work actions: delivered separately.
- Replacing the recorded agent question mechanism, project modes, command surface, terminal behaviour or release version policy.
- The real interactive-session proof of the whole behaviour: it is the separate closing task of this line of work.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The split is decided by the volume of work and not by the number of independent work streams: a relatively compact request stays one release, and one release may contain several unrelated features. | D-055, docs/program/decisions.md (owner message, item 1) |
| — | Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | D-056, docs/program/decisions.md (owner message, item 1) |
| — | The roadmap is living: the owner can later add to it, remove from it, change items and move them from one release to another. | D-058, docs/program/decisions.md (owner message, item 1) |
| — | The chat agent has access to the roadmap as an operative working tool. | D-059, docs/program/decisions.md (owner message, item 1) |
| — | The product is one binding description holding goal, stacks, repository responsibilities, owner decisions and an optional roadmap; the roadmap is recorded and edited there rather than in a new subsystem. | D-119, FORGEL.md and AGENTS.md |

## Functional Requirements

- **FR-1**: When the sizing of the owner's request is several releases, every release after the first is recorded on the project's roadmap in its sequence, and each recorded release names the functionality it covers.
- **FR-2**: When the sizing of the owner's request is a single release, no later release is recorded for it and the project's roadmap gains no entry for that request.
- **FR-3**: Every part of a split request belongs to exactly one release: no functionality of the request is dropped and none is listed in two releases.
- **FR-4**: Only the first release of a split request is handed to planning; the recorded later releases are not planned and no planning, task or started work exists for them.
- **FR-5**: The recorded later releases appear in the product description the owner reads, in their sequence, each with the functionality it covers, so the owner can see which releases were recorded and what each one contains.
- **FR-6**: The recorded releases are durable: they read back identically after the same request is sized again, after a planning attempt and after the project is reopened, with no duplicate release created.
- **FR-7**: A recorded later release exists only as the consequence of the owner's request being sized as a split; no agent adds, renames or removes a recorded release on its own initiative.

## User Stories

- As the owner, I want the later parts of a large request kept as named releases with their functionality so that nothing I asked for disappears when only the first release is planned.
- As the owner, I want to read the recorded releases in the product description so that I can see what comes after the current release and what each one will contain.
- As the owner, I want nothing planned or started for later releases so that the current release stays bounded and finishes.

## Acceptance Criteria

- **AC-1**: For a request sized as several releases, the roadmap afterwards lists each later release in its recorded order and names the functionality that release covers.
- **AC-2**: For a request sized as one release, the roadmap afterwards contains no new later release for that request.
- **AC-3**: The first release and the recorded later releases together cover every part of the split request, each part appearing in one release only.
- **AC-4**: For a split request, planning and execution receive work of the first release only; no later release has planned work or a started task, and none of its functionality is worked on.
- **AC-5**: The product description the owner reads displays the recorded later releases in sequence with their functionality.
- **AC-6**: Sizing the same request again, and reopening the project later, both show the same recorded releases with the same functionality and no duplicated entry.
- **AC-7**: Independent review confirms that no recorded later release is added, renamed or removed other than as the consequence of the owner's request being sized as a split.

## Work Packages

### 1. Record the later releases of a split request
- When the sizing of the owner's request is several releases, every release after the first is recorded on the project's roadmap in its sequence, and each recorded release names the functionality it covers.
- When the sizing of the owner's request is a single release, no later release is recorded for it and the project's roadmap gains no entry for that request.
- Every part of a split request belongs to exactly one release: no functionality of the request is dropped and none is listed in two releases.
- For a request sized as several releases, the roadmap afterwards lists each later release in its recorded order and names the functionality that release covers.
- For a request sized as one release, the roadmap afterwards contains no new later release for that request.
- The first release and the recorded later releases together cover every part of the split request, each part appearing in one release only.

### 2. Plan only the first release
- Only the first release of a split request is handed to planning; the recorded later releases are not planned and no planning, task or started work exists for them.
- For a split request, planning and execution receive work of the first release only; no later release has planned work or a started task, and none of its functionality is worked on.

### 3. Keep the recorded roadmap readable, stable and owner-controlled
- The recorded later releases appear in the product description the owner reads, in their sequence, each with the functionality it covers, so the owner can see which releases were recorded and what each one contains.
- The recorded releases are durable: they read back identically after the same request is sized again, after a planning attempt and after the project is reopened, with no duplicate release created.
- A recorded later release exists only as the consequence of the owner's request being sized as a split; no agent adds, renames or removes a recorded release on its own initiative.
- The product description the owner reads displays the recorded later releases in sequence with their functionality.
- Sizing the same request again, and reopening the project later, both show the same recorded releases with the same functionality and no duplicated entry.
- Independent review confirms that no recorded later release is added, renamed or removed other than as the consequence of the owner's request being sized as a split.

## End-to-end Scope

—

## Scope Boundaries

- Recording every release after the first of a split request on the project's roadmap, in order, with the functionality it covers.
- Recording nothing beyond the plan when the request is sized as one release.
- Keeping every part of the split request in exactly one release, with none dropped and none duplicated.
- Handing only the first release to planning, with no work created for the recorded later releases.
- Showing the recorded releases and their functionality in the product description the owner reads.
- Keeping the recorded roadmap stable across repeated sizing, planning attempts and restarts, without duplicate releases.
- Starting a later recorded release automatically, or planning it before the owner brings it forward.
- The owner adding, removing, changing or moving roadmap items: that editing capability is delivered separately.
- Letting any agent add, remove or reorder recorded releases on its own initiative.
- Making the planner and the release auditor judge a release against the roadmap and its own bounded scope: delivered separately.
- The chat agent reading the roadmap and answering questions about it, and the chat agent's running-work actions: delivered separately.
- Replacing the recorded agent question mechanism, project modes, command surface, terminal behaviour or release version policy.
- The real interactive-session proof of the whole behaviour: it is the separate closing task of this line of work.

## Risks

- Recording a later release with functionality too vague to plan from later turns the roadmap into decoration and forces the owner to restate the request.
- A recording path that also plans or queues a later release would contradict the decision that only the first release is planned and would recreate the oversized release this work removes.
- If a part of the split request lands in no release, the owner loses it silently and the milestone goal is not met.
- Sizing the same request again can accumulate duplicate later releases and make the roadmap untrustworthy.
- Recording the later releases in a form that does not fit the roadmap the product description already shows makes the owner's view of what comes next contradictory.

## Open Questions

- None.

## Assumptions

- The first release of a split request is the one under planning; only the releases after it are recorded.
- The sizing decision and the statement of it to the owner come from a preceding task of this line of work; this task records what that decision produced and keeps planning to the first release.
- Owner editing of the roadmap is a separate task, so here a recorded release changes only when the owner's request is sized again.
- Recording a release names its functionality concretely enough that the release can be planned later without the owner restating the request.
- The release audit continues to judge the planned release against the roadmap rather than the owner's full request, as recorded.
- The real interactive-session proof of the whole behaviour is the closing task of this line of work; this task's change is verified by the checks the project already runs for its own work.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification from the recorded product request and the owner decisions D-055, D-056, D-058, D-059 and D-119.
- 1.1.0 — grouped the requirements and acceptance criteria into cohesive work packages and removed process and runtime detail from the constraints and assumptions.
