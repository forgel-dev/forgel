# Task Spec: A large request is sized, roadmapped and planned inside the real session

## Document Information

| Field | Value |
|-------|-------|
| Feature | A large request is sized, roadmapped and planned inside the real session |
| Project | — |
| Task | `20261214040323_a-large-request-is-sized-roadmapped-and-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-14T04:48:34+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel still treats a large product request as one release and one plan. Inside the real interactive session the owner gets no statement of how large the request is, no record of the releases that would follow the first, and no visible sign that the planned work is actually running and moving. A big request therefore either becomes one oversized plan or loses the releases it will need, and once a plan exists the owner cannot see the running work advance from task to task.

**Outcome:** When the owner writes a large product request in the real interactive session, the answer states before any plan of that request exists whether it is one release or several, names every later release together with the functionality each covers, and records the later releases on the roadmap. Only the first release is planned; the plan holds the tasks of that release and no task of a later one. Those tasks run one after another in the order the release's own queue decides while the session stays open, and the work is visibly moving from one task to the next. A compact request, including one bundling several unrelated compact features, stays a single planned release with no later releases recorded.

## Product Intent

Forgel must stop treating every request as one release: a request that genuinely needs several large iterations is cut, before planning, into a sequence of releases held on a living roadmap, with only the first release planned now, and the work of that release is carried out and visibly moves while the owner's interactive session stays open.

## User Experience

The owner writes a large request as usual. Before any plan appears, Forgel answers with the sizing it took: either the request is one release and planning starts, or it is several releases, the first of which is planned and the rest appear as named later releases with the functionality they cover, readable on the roadmap while work runs. The owner sees the plan of the first release only. Then, without closing the session or restating anything, the owner watches the planned tasks being worked one after another in the release's own order, sees the release continue after a task completes and take up the next one, and sees the state advance instead of freezing at one result. A small request, or a request bundling several small unrelated features, simply becomes one planned release with nothing recorded for later.

## Roadmap

—

## Goals

- A large request is sized by volume before any plan of it exists, and the owner is told the result.
- The later releases of a split request stay on a roadmap naming the functionality each covers.
- Only the first release is planned, with its own tasks, and the planner and auditor judge it by its own bounded scope.
- The planned tasks run and the work visibly moves while the owner's session stays open.
- The whole behaviour is demonstrated in one real interactive session and fails when any part of it is missing.

## Non-Goals

- Starting a later roadmap release automatically once the first one is published
- Letting any agent add, remove, reorder or change roadmap items without an owner decision
- The chat agent answering status questions about the running work and performing the owner's change requests while work runs; those behaviours belong to the sibling tasks of this release
- Replacing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour
- Changing the release version or tag policy
- Turning a request into a roadmap because it contains several independent work streams rather than because of its volume

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Before planning, the product agent estimates the volume of work and decides whether the request goes to the planner as one release or is split into several. | D-053 — owner message, item 1 |
| — | The product agent has access to the full repository-reading toolset and to web search and web fetch so it can research when the volume estimate needs it. | D-054 — owner message, item 1 |
| — | The split is decided by the volume of work and not by the number of independent work streams: a relatively compact request stays one release, and one release may contain several unrelated features. | D-055 — owner message, item 1 |
| — | Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | D-056 — owner message, item 1 |
| — | The agents that work with the owner's decisions, the planner and the auditor, must know the new behaviour and account for the bounded volume of one release, instead of working from the owner's full request. | D-057 — owner message, item 1 |
| — | End-to-end verification is the real user experience on the full product stack, an interactive console product is verified as a real interactive session, and a skipped end-to-end check is never a pass. | D-112 and FORGEL.md End-to-End Verification Rules |

## Functional Requirements

- **FR-1**: Before any plan of a new product request exists, the answer given to the owner states whether the request is handled as a single release or split into several releases.
- **FR-2**: The split is decided by the volume of work only: a relatively compact request stays one release even when it bundles several unrelated features, and only work that genuinely needs several large iterations is split into several releases.
- **FR-3**: When the volume estimate needs research, the sizing is made with the project's sources and public information available to be read, and the stated decision reflects what that research showed rather than the wording of the request alone.
- **FR-4**: When a request is split, every later release of it is recorded on the roadmap in order, each naming the functionality it covers, and the roadmap is readable as a working tool while the work runs.
- **FR-5**: Of a split request only the first release is planned, and the resulting plan holds the tasks of that release and no task of any later release.
- **FR-6**: The plan and the release audit of a split request judge the first release against its own scope and the roadmap, never against the owner's full request.
- **FR-7**: The planned tasks of the first release are taken one after another in the order the release's own queue decides, and none of them is chosen, skipped or cancelled by the run itself.
- **FR-8**: While the release runs, the observed state in the session advances from one task to the next, the release continues after a completed task and takes up the next planned task, and the session is not restarted to observe this.
- **FR-9**: The whole behaviour of this task is demonstrated in one real interactive session against the real engine, and a step that cannot be exercised counts as a failure naming the missing behaviour rather than as a skip.

## User Stories

- As the owner, I want a large request sized before planning so that I get a sequence of realistic releases instead of one plan that cannot fit.
- As the owner, I want the sizing decision stated to me so that I know why my request became one release or several.
- As the owner, I want the later releases of my request recorded with the functionality each covers so that I can see what comes next.
- As the owner, I want only the first release planned so that the plan in front of me has a bounded, deliverable scope.
- As the owner, I want the planned work to run while my session stays open and to see it move from task to task so that I know the release is progressing rather than stalled.
- As the owner, I want a small request, even one with several unrelated parts, to stay a single planned release so that sizing does not multiply my work.

## Acceptance Criteria

- **AC-1**: A request of compact volume reaches planning as one release and nothing is recorded for a later release.
- **AC-2**: A request that bundles several unrelated compact features reaches planning as one release and nothing is recorded for a later release.
- **AC-3**: A request whose volume needs several large iterations is answered, before any plan of it exists, with the sizing that was taken and with every resulting release named together with the functionality it covers.
- **AC-4**: For that split request the roadmap lists the later releases in order with their functionality, and the plan covers only the first release, holding its tasks and no task of a later release.
- **AC-5**: The plan and the release audit of the split request judge the first release against its own scope and the roadmap rather than against the owner's full request, as judged by review of the plan and of the audit report.
- **AC-6**: In the same session the planned tasks are taken in the order the release's own queue decides, the release continues after the second planned task and takes up the third, and no task is chosen, skipped or cancelled by the run.
- **AC-7**: The release is worked while the session stays open and the observed state advances from one task to the next without the session being restarted, so the work is visibly moving rather than reported once at the end.

## Work Packages

### 1. Sizing a request by volume before planning
- Before any plan of a new product request exists, the answer given to the owner states whether the request is handled as a single release or split into several releases.
- The split is decided by the volume of work only: a relatively compact request stays one release even when it bundles several unrelated features, and only work that genuinely needs several large iterations is split into several releases.
- When the volume estimate needs research, the sizing is made with the project's sources and public information available to be read, and the stated decision reflects what that research showed rather than the wording of the request alone.
- A request of compact volume reaches planning as one release and nothing is recorded for a later release.
- A request that bundles several unrelated compact features reaches planning as one release and nothing is recorded for a later release.
- A request whose volume needs several large iterations is answered, before any plan of it exists, with the sizing that was taken and with every resulting release named together with the functionality it covers.

### 2. Roadmap of later releases and only the first release planned
- When a request is split, every later release of it is recorded on the roadmap in order, each naming the functionality it covers, and the roadmap is readable as a working tool while the work runs.
- Of a split request only the first release is planned, and the resulting plan holds the tasks of that release and no task of any later release.
- For that split request the roadmap lists the later releases in order with their functionality, and the plan covers only the first release, holding its tasks and no task of a later release.

### 3. Bounded release scope for the planner and the auditor
- The plan and the release audit of a split request judge the first release against its own scope and the roadmap, never against the owner's full request.
- The plan and the release audit of the split request judge the first release against its own scope and the roadmap rather than against the owner's full request, as judged by review of the plan and of the audit report.

### 4. Running and visibly moving work demonstrated in the real session
- The planned tasks of the first release are taken one after another in the order the release's own queue decides, and none of them is chosen, skipped or cancelled by the run itself.
- While the release runs, the observed state in the session advances from one task to the next, the release continues after a completed task and takes up the next planned task, and the session is not restarted to observe this.
- The whole behaviour of this task is demonstrated in one real interactive session against the real engine, and a step that cannot be exercised counts as a failure naming the missing behaviour rather than as a skip.
- In the same session the planned tasks are taken in the order the release's own queue decides, the release continues after the second planned task and takes up the third, and no task is chosen, skipped or cancelled by the run.
- The release is worked while the session stays open and the observed state advances from one task to the next without the session being restarted, so the work is visibly moving rather than reported once at the end.

## End-to-end Scope

—

## Scope Boundaries

- Sizing a new product request by volume before any plan of it exists, and stating that sizing to the owner in the real interactive session
- Recording the later releases of a split request, in order, each naming the functionality it covers, on the roadmap
- Planning only the first release of a split request, with the plan holding that release's tasks
- Reading the roadmap while the release runs
- The planner and the release auditor judging a split release against its own bounded scope and the roadmap
- Running the planned tasks of the first release one after another while the session stays open, in the order the release's own queue decides
- The work visibly moving in the session as those tasks run
- Demonstrating the whole behaviour in one real interactive session against the real engine
- Starting a later roadmap release automatically once the first one is published
- Letting any agent add, remove, reorder or change roadmap items without an owner decision
- The chat agent answering status questions about the running work and performing the owner's change requests while work runs; those behaviours belong to the sibling tasks of this release
- Replacing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour
- Changing the release version or tag policy
- Turning a request into a roadmap because it contains several independent work streams rather than because of its volume

## Risks

- Estimating volume too conservatively turns every request into a roadmap and starves planning; estimating too generously recreates the oversized releases this task removes.
- Splitting a request only because it has several work streams would contradict the recorded volume-only rule.
- A roadmap that drifts from the owner's real priorities becomes decoration instead of a working tool.
- If a step of the real interactive verification is allowed to pass without being exercised, the acceptance of this task stops meaning anything.
- The same interactive verification also covers behaviour owned by sibling tasks of this release, so a failing run may name a missing behaviour outside this task; the task reports that honestly instead of narrowing the verification.
- A plan that quietly carries a later release's work would look sufficient while contradicting the bounded-release rule; the review of the plan and of the audit is what catches it.

## Open Questions

- None.

## Assumptions

- The declared real interactive session verification drives the product's own session against the real engine and the real runtime loop, so the behaviour observed there is the user's real experience.
- The sizing answer states the decision and, when the request is split, names the releases and what each covers, so the owner never has to ask what was decided.
- After the first release of a split request is published, Forgel stops and reports the roadmap; starting the next release stays the owner's decision.
- The roadmap is kept as part of the project's own history, so the owner and the agents read one version of it.
- A compact request containing several unrelated features is the normal single-release case and is not a reason to record a roadmap.
- Status answers and the owner's change requests during running work are proven by the sibling tasks of the same release and are not duplicated here.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-12-13 — Initial request recorded.
- 1.1.0 — 2026-12-13 — Declared the real interactive session verification for this task and tied acceptance to it instead of an undeclared run.
- 1.2.0 — 2026-12-13 — Grouped requirements and acceptance into four cohesive work packages of at most four acceptance criteria each.
- 1.3.0 — 2026-12-13 — Gave every work package an explicit title and kept the requirements, acceptance and verification unchanged.
