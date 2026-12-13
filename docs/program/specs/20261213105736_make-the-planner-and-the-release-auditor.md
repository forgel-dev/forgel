# Task Spec: Make the planner and the release auditor work from the bounded release and the roadmap

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the planner and the release auditor work from the bounded release and the roadmap |
| Project | — |
| Task | `20261213105736_make-the-planner-and-the-release-auditor` |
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

A large request is now sized and split onto a roadmap with only the first release planned, but the planner and the release auditor still work from the owner's full multi-release request. A plan produced that way covers the whole roadmap at once, and an audit judges one release against functionality the roadmap deliberately postpones. Without this change the split has no effect: the runtime keeps producing one oversized plan and one unachievable audit per request.

**Outcome:** For a split request the planner plans only the release being planned, and the release auditor judges that release against its own bounded scope while both see the current roadmap. The plan and the audit each state the release they cover, later releases stay on the roadmap instead of being planned or reported as missing, and a request that was never split is planned and audited exactly as before.

## Product Intent

The owner wants Forgel to stop treating every request as one release. A request that genuinely needs several large iterations is cut into a sequence of releases held on a roadmap, only the first of which is planned now, and the roadmap stays a working tool the owner edits and the chat agent reads. For that to be real, every agent that works from the owner's decisions must judge a release by its own bounded scope rather than by the owner's full request.

## User Experience

The owner writes a large request and Forgel reports the split: several releases on the roadmap, the first sent to planning. The plan that comes back covers only that first release and names it. When the release is audited, the report names the release it judged, lists what of that release is missing, and does not complain that later roadmap releases were not delivered. A compact request that was never split is planned and audited exactly as before the roadmap existed.

## Roadmap

—

## Goals

- A split request's first release is planned against its own bounded scope and not against the owner's full request.
- The recorded plan of a split request contains only tasks of the release being planned and states which release it covers.
- The release audit judges one release against its own scope and the roadmap, reports that release's missing functionality and never reports later releases as missing.
- A request that was never split keeps its whole-request planning and audit behaviour unchanged.

## Non-Goals

- Deciding the split itself; the volume estimate and the split decision belong to the sizing step.
- Recording, editing or reordering roadmap items; the roadmap is written by the product description and changed only on the owner's decision.
- Starting a later roadmap release automatically once the first one is published.
- Letting any agent add, remove, change or reorder roadmap items on its own.
- Chat-agent answers or chat-agent actions over the running work.
- Replacing the agent question mechanism, the project modes, the command surface or the terminal behaviour.
- Changing the release version or tag policy.
- Changing the planner's task-decomposition rules or the audit's finding severities beyond what the bounded scope requires.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | D-056, owner message item 1 |
| — | The agents that work with the owner's decisions, the planner and the auditor, must know the new behaviour and account for the bounded volume of one release, instead of working from the owner's full request. | D-057, owner message item 1 |
| — | The split is decided by the volume of work and not by the number of independent work streams: a relatively compact request stays one release, and one release may contain several unrelated features. | D-055, owner message item 1 |
| — | The project keeps one product description with an optional roadmap, and that description reaches the planner, coder, reviewer and auditor; code or a requirement contradicting a decision is rejected at any gate. | D-119, recorded in FORGEL.md and AGENTS.md |
| — | The roadmap is living and changed only on the owner's decision; the chat agent has it as an operative working tool. | D-058 and D-059, owner message item 1 |

## Functional Requirements

- **FR-1**: For a split request the planner plans only the release being planned: the functionality allocated to that release together with the part of the owner's request that belongs to it, never the owner's full multi-release request as the work to be planned.
- **FR-2**: A plan recorded for a split request contains only tasks that deliver functionality of the release being planned, and no task whose only purpose is functionality the roadmap allocates to a later release.
- **FR-3**: The bounded scope a release is planned from comes from the recorded split, so planning the same recorded release twice yields the same bounded scope and neither run produces a new volume estimate, a new split or a new roadmap entry.
- **FR-4**: The plan recorded for a split request states which release it covers.
- **FR-5**: The planner and the release auditor both work from the current roadmap: the later releases in their recorded order, each with the functionality it covers.
- **FR-6**: The roadmap an agent works from is the version currently recorded for the project, so a change the owner made to the roadmap before a run is what that run sees.
- **FR-7**: The release auditor judges the change set of a split release against the bounded scope of the release being audited, not against the owner's full request.
- **FR-8**: The release auditor reports functionality of the audited release that the change set does not deliver, and never reports functionality the roadmap allocates to a later release as missing from the release.
- **FR-9**: The audit report of a split release states the release scope it judged.
- **FR-10**: When a request was sized as a single release and no roadmap holds later releases, the planner and the release auditor judge the whole recorded request exactly as before.

## User Stories

- As the owner, I want a split request's first release planned against its own scope so that the plan I get is a realistic one-release plan instead of the whole request squeezed into one plan.
- As the owner, I want the plan to tell me which release it covers so that I know where I am on the roadmap.
- As the owner, I want the release audit to judge the release I am shipping and not the later releases I deliberately postponed, so that a release is not held back for work the roadmap already assigned elsewhere.
- As the owner, I want the audit to still report what my release actually failed to deliver so that the later releases on the roadmap do not hide a gap in the current one.
- As the owner, I want the roadmap change I make to be what planning and auditing see next time so that editing the roadmap actually steers the work.

## Acceptance Criteria

- **AC-1**: For a split request, a review of the recorded plan finds tasks for the functionality of the release being planned and no task whose only purpose is a later roadmap release's functionality.
- **AC-2**: Planning the same recorded release twice produces the same bounded scope, and neither run reports a new volume estimate, a new split or a new roadmap entry.
- **AC-3**: The recorded plan of a split request states the release it covers, so a reader can tell which release the plan belongs to.
- **AC-4**: The plan and the release audit of a split project both reflect the roadmap's later releases in their recorded order together with the functionality each covers.
- **AC-5**: After the roadmap of a project is changed and a release of that project is planned again, the new plan reflects the changed roadmap rather than the earlier one.
- **AC-6**: For a change set that delivers the whole scope of the audited release, the release audit reports no missing functionality of that release and the release proceeds as a passing audit does.
- **AC-7**: For a change set that leaves part of the audited release's own functionality undelivered, the audit reports it, and for functionality the roadmap allocates to a later release the audit does not report it as missing from the release.
- **AC-8**: The audit report of a split release states the release scope it judged, so a reader can tell that the judgement covered one release and not the owner's full request.
- **AC-9**: For a request that was never split and whose record holds no later releases, planning covers the whole recorded request and the audit judges the whole recorded request, with no roadmap requirement in either.

## Work Packages

### 1. Plan one release against its bounded scope
- For a split request the planner plans only the release being planned: the functionality allocated to that release together with the part of the owner's request that belongs to it, never the owner's full multi-release request as the work to be planned.
- A plan recorded for a split request contains only tasks that deliver functionality of the release being planned, and no task whose only purpose is functionality the roadmap allocates to a later release.
- The bounded scope a release is planned from comes from the recorded split, so planning the same recorded release twice yields the same bounded scope and neither run produces a new volume estimate, a new split or a new roadmap entry.
- The plan recorded for a split request states which release it covers.
- For a split request, a review of the recorded plan finds tasks for the functionality of the release being planned and no task whose only purpose is a later roadmap release's functionality.
- Planning the same recorded release twice produces the same bounded scope, and neither run reports a new volume estimate, a new split or a new roadmap entry.
- The recorded plan of a split request states the release it covers, so a reader can tell which release the plan belongs to.

### 2. Keep the current roadmap visible to planning and auditing
- The planner and the release auditor both work from the current roadmap: the later releases in their recorded order, each with the functionality it covers.
- The roadmap an agent works from is the version currently recorded for the project, so a change the owner made to the roadmap before a run is what that run sees.
- The plan and the release audit of a split project both reflect the roadmap's later releases in their recorded order together with the functionality each covers.
- After the roadmap of a project is changed and a release of that project is planned again, the new plan reflects the changed roadmap rather than the earlier one.

### 3. Audit one release against its bounded scope and the roadmap
- The release auditor judges the change set of a split release against the bounded scope of the release being audited, not against the owner's full request.
- The release auditor reports functionality of the audited release that the change set does not deliver, and never reports functionality the roadmap allocates to a later release as missing from the release.
- The audit report of a split release states the release scope it judged.
- For a change set that delivers the whole scope of the audited release, the release audit reports no missing functionality of that release and the release proceeds as a passing audit does.
- For a change set that leaves part of the audited release's own functionality undelivered, the audit reports it, and for functionality the roadmap allocates to a later release the audit does not report it as missing from the release.
- The audit report of a split release states the release scope it judged, so a reader can tell that the judgement covered one release and not the owner's full request.

### 4. Unsplit requests keep their whole-request behaviour
- When a request was sized as a single release and no roadmap holds later releases, the planner and the release auditor judge the whole recorded request exactly as before.
- For a request that was never split and whose record holds no later releases, planning covers the whole recorded request and the audit judges the whole recorded request, with no roadmap requirement in either.

## End-to-end Scope

—

## Scope Boundaries

- Planning a split request's release against the bounded scope of that one release and the roadmap, not against the owner's full request.
- A recorded plan that delivers only the bounded scope of the release being planned and states which release it covers.
- A release audit that judges the change set against the audited release's bounded scope plus the roadmap and states the scope it judged.
- Keeping later roadmap releases out of planning and out of the audit's missing-functionality findings.
- Keeping unsplit requests planned and audited exactly as before.
- Deciding the split itself; the volume estimate and the split decision belong to the sizing step.
- Recording, editing or reordering roadmap items; the roadmap is written by the product description and changed only on the owner's decision.
- Starting a later roadmap release automatically once the first one is published.
- Letting any agent add, remove, change or reorder roadmap items on its own.
- Chat-agent answers or chat-agent actions over the running work.
- Replacing the agent question mechanism, the project modes, the command surface or the terminal behaviour.
- Changing the release version or tag policy.
- Changing the planner's task-decomposition rules or the audit's finding severities beyond what the bounded scope requires.

## Risks

- If the planner is given the bounded scope while the auditor still judges the owner's full request, or the reverse, the split takes effect on one side only and the release is still judged against work it was never meant to deliver.
- If the roadmap an agent works from is a capture taken earlier rather than the version currently recorded, the planner and the auditor work from different roadmaps and the divergence looks like a scope error in the change set.
- If a prerequisite the planned release needs for its own functionality is allocated only to a later release, the plan cannot deliver its own scope and the failure will look like a planning defect rather than a scope defect.
- An audit that treats the roadmap as an excuse can excuse genuinely missing functionality of the planned release by calling it a later release's work, and the release then passes without its own scope delivered.
- An audit that is only shown the roadmap, without being held to the audited release's own scope, can pass a release whose own functionality is missing.
- Estimating a release's scope from the request text alone, without the recorded allocation of each release, will drift from the split the sizing step already recorded.

## Open Questions

- None.

## Assumptions

- The preceding work records each split on the roadmap with the functionality of every release, identifies which release is the first, and hands only that release to planning; this task reads that record and does not create it.
- The bounded scope of the planned release is expressed in the recorded split: the functionality allocated to that release, read together with the owner's request, with the functionality allocated to later releases excluded from the work to plan.
- When the record holds no roadmap or holds a single release, no roadmap requirement applies and the existing whole-request behaviour is what an agent follows.
- Naming the release in the recorded plan and naming the scope in the audit report add to what is recorded today and replace nothing a reader already relies on.
- The roadmap an agent works from is the roadmap as recorded when that run starts, not a capture taken at the time of the split.
- A shared prerequisite that the planned release needs to deliver its own functionality belongs to the planned release's scope even when a later release needs it too.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification: planner and release auditor work from the bounded release and the roadmap.
- 1.1.0 — requirements and acceptance grouped into cohesive work packages; implementation wording removed.
- 1.2.0 — work package titles made explicit for every package.
