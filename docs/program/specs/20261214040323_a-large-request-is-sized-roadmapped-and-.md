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
| Created | 2026-12-14T04:40:06+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel currently answers every owner request as if it were one release. A request whose volume genuinely needs several large iterations therefore produces a single oversized plan, there is no record anywhere of the releases that were not planned yet, and nothing in the real interactive session proves that the sizing decision happens before a plan exists, that only the first release is planned and that its tasks then run in order while the session stays open.

**Outcome:** In a real interactive session, a large product request is answered before any plan exists with an explicit sizing decision that names every release the request was split into and the functionality each covers; the later releases are recorded on the roadmap in order, while only the first release is planned and the plan holds that release's tasks in the plan's order. The planned tasks run one after another while the session stays open and the running release visibly makes progress. A compact request — including one that combines several unrelated features — is answered as one release and records no later release.

## Product Intent

The owner wants Forgel to stop treating every request as one release. A request that genuinely needs several large iterations must be cut by volume into a sequence of releases held on a roadmap, with only the first planned now, and the sizing must be visible in the client the owner actually uses, so an oversized plan cannot silently appear again.

## User Experience

The owner writes a large request as usual. The answer comes back before any plan appears: Forgel states whether the request is one release or several, and for several it names each release and what it covers, saying which one is being planned now. The owner then sees the later releases on the roadmap in order, sees a plan that holds only the first release's tasks, and, while the session stays open, sees those tasks run one after another with the release progressing in front of them.

## Roadmap

—

## Goals

- A large request is answered by volume before any plan exists, as one release or as several named releases with the functionality each covers.
- The later releases stay available on the roadmap in order, and only the first release is planned.
- The first release's tasks run one after another while the session stays open, with the release visibly progressing.
- A compact request, including one combining several unrelated features, stays a single release with nothing recorded as a later release.

## Non-Goals

- Starting a later roadmap release automatically once the first one is published
- Letting an agent add, remove, change or reorder roadmap items without an owner decision
- Answering owner status questions about the running release, the running task and the order in which control passes between agents — that capability belongs to another task of the same release
- Handling an owner message that arrives during a running iteration on the next iteration of the main loop — that belongs to another task of the same release
- The chat agent's actions of cancelling a task, changing a task's requirements, replanning a release, stopping a release and editing the roadmap — those belong to other tasks of the same release
- Making the release auditor judge a release against its own bounded scope and the roadmap — that belongs to the auditor-side task of the same release
- Replacing the agent question mechanism, the project modes, the command surface or the terminal-behaviour decisions already recorded
- Changing the release version or tag policy

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Before planning, the product agent estimates the volume of work and decides whether the request goes to the planner as one release or is split into several. | docs/program/decisions.md D-053 (owner message, item 1) |
| — | The product agent has access to the full repository-reading toolset and to web search and web fetch so it can research when the volume estimate needs it. | docs/program/decisions.md D-054 (owner message, item 1) |
| — | The split is decided by the volume of work and not by the number of independent work streams: a relatively compact request stays one release, and one release may contain several unrelated features. | docs/program/decisions.md D-055 (owner message, item 1) |
| — | Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | docs/program/decisions.md D-056 (owner message, item 1) |
| — | The agents that work with the owner's decisions, the planner and the auditor, must know the new behaviour and account for the bounded volume of one release, instead of working from the owner's full request. | docs/program/decisions.md D-057 (owner message, item 1) |
| — | The project keeps one binding product description — goal, stacks, repository responsibilities, recorded product decisions and an optional roadmap — which reaches the planner, coder, reviewer and auditor. | FORGEL.md / AGENTS.md, decision D-119 |

## Functional Requirements

- **FR-1**: Sizing decision: before any plan exists, the answer to an owner's product request states whether the request is one release or several releases, and the statement is made before any release and any task exists for that request.
- **FR-2**: Sizing decision: when the request is several releases, the answer names every release and, for each later release, the functionality that release covers, and it states which release is being planned now.
- **FR-3**: Sizing decision: the split follows the volume of the work only; a relatively compact request stays one release, and work that genuinely needs several large iterations is split, regardless of how many unrelated features the request contains.
- **FR-4**: Sizing decision: when the volume estimate needs it, the sizing is supported by research the agent performs itself over the project's material and public sources, and the answer still states the decision and the releases it produced.
- **FR-5**: Roadmap and first release: the releases that follow the first one are recorded on the roadmap in order, each with the functionality it covers, and the roadmap can afterwards be read back showing exactly those releases.
- **FR-6**: Roadmap and first release: only the first release of a split request is planned; a later recorded release is neither planned nor turned into tasks at this point.
- **FR-7**: Roadmap and first release: the plan of the first release holds the tasks of that release, in the order the plan sets, and holds no task belonging to a later recorded release.
- **FR-8**: Running the first release: the planned tasks run one after another while the session stays open, each task starting only after the previous one has finished.
- **FR-9**: Running the first release: while the tasks run, the running release visibly makes progress in the session — the current task, its passage from one stage to the next and the release's movement through its tasks are observable without the owner asking to refresh anything.
- **FR-10**: Compact request: a compact request is answered as one release and records no later release, including a compact request that combines several unrelated features; in that case the plan holds the whole request's tasks.

## User Stories

- As the owner, I want a large request sized before any plan exists so that I get a sequence of realistic releases instead of one plan that cannot fit.
- As the owner, I want to be told, in the answer itself, which releases my request was split into and what each covers, so that I know what comes later without opening anything else.
- As the owner, I want the later releases kept on a roadmap in order so that what comes next is visible instead of lost in one oversized plan.
- As the owner, I want the current release's tasks to run in order and to see the release progress while I keep the session open, so that I do not have to guess whether anything is happening.
- As the owner, I want a compact request — even one with several unrelated features — to stay one release, so that small work is not fragmented into roadmaps.

## Acceptance Criteria

- **AC-1**: Sizing decision: a large request answered in a real interactive session names, before any plan exists, every release it was split into and what each covers, with no release and no task yet existing for that request. Check: the real interactive session end-to-end run declared for this task.
- **AC-2**: Sizing decision: a compact request, and separately a compact request combining several unrelated features, is answered as one release and records no later release. Check: the real interactive session end-to-end run declared for this task.
- **AC-3**: Roadmap and first release: afterwards the roadmap lists the later releases in order with their functionality, while the plan covers only the first release and holds its tasks in the plan's order. Check: the real interactive session end-to-end run declared for this task, plus repository review of the recorded roadmap and plan of that session.
- **AC-4**: Running the first release: the planned tasks run one after another and the running release visibly makes progress while the session stays open. Check: the real interactive session end-to-end run declared for this task.

## Work Packages

### 1. All requirements
- Sizing decision: before any plan exists, the answer to an owner's product request states whether the request is one release or several releases, and the statement is made before any release and any task exists for that request.
- Sizing decision: when the request is several releases, the answer names every release and, for each later release, the functionality that release covers, and it states which release is being planned now.
- Sizing decision: the split follows the volume of the work only; a relatively compact request stays one release, and work that genuinely needs several large iterations is split, regardless of how many unrelated features the request contains.
- Sizing decision: when the volume estimate needs it, the sizing is supported by research the agent performs itself over the project's material and public sources, and the answer still states the decision and the releases it produced.
- Roadmap and first release: the releases that follow the first one are recorded on the roadmap in order, each with the functionality it covers, and the roadmap can afterwards be read back showing exactly those releases.
- Roadmap and first release: only the first release of a split request is planned; a later recorded release is neither planned nor turned into tasks at this point.
- Roadmap and first release: the plan of the first release holds the tasks of that release, in the order the plan sets, and holds no task belonging to a later recorded release.
- Running the first release: the planned tasks run one after another while the session stays open, each task starting only after the previous one has finished.
- Running the first release: while the tasks run, the running release visibly makes progress in the session — the current task, its passage from one stage to the next and the release's movement through its tasks are observable without the owner asking to refresh anything.
- Compact request: a compact request is answered as one release and records no later release, including a compact request that combines several unrelated features; in that case the plan holds the whole request's tasks.
- Sizing decision: a large request answered in a real interactive session names, before any plan exists, every release it was split into and what each covers, with no release and no task yet existing for that request. Check: the real interactive session end-to-end run declared for this task.
- Sizing decision: a compact request, and separately a compact request combining several unrelated features, is answered as one release and records no later release. Check: the real interactive session end-to-end run declared for this task.
- Roadmap and first release: afterwards the roadmap lists the later releases in order with their functionality, while the plan covers only the first release and holds its tasks in the plan's order. Check: the real interactive session end-to-end run declared for this task, plus repository review of the recorded roadmap and plan of that session.
- Running the first release: the planned tasks run one after another and the running release visibly makes progress while the session stays open. Check: the real interactive session end-to-end run declared for this task.

## End-to-end Scope

—

## Scope Boundaries

- Stating the sizing decision of a request before any plan exists, inside the real interactive session
- Naming every release of a split request together with the functionality each covers
- Recording the later releases of a split request on the roadmap, in order, with their functionality
- Planning only the first release of a split request, so the plan holds that release's tasks in the plan's order
- Running the planned tasks one after another while the session stays open
- Showing the running release making visible progress while those tasks run
- Answering a compact request as one release, including a request that combines several unrelated compact features
- Starting a later roadmap release automatically once the first one is published
- Letting an agent add, remove, change or reorder roadmap items without an owner decision
- Answering owner status questions about the running release, the running task and the order in which control passes between agents — that capability belongs to another task of the same release
- Handling an owner message that arrives during a running iteration on the next iteration of the main loop — that belongs to another task of the same release
- The chat agent's actions of cancelling a task, changing a task's requirements, replanning a release, stopping a release and editing the roadmap — those belong to other tasks of the same release
- Making the release auditor judge a release against its own bounded scope and the roadmap — that belongs to the auditor-side task of the same release
- Replacing the agent question mechanism, the project modes, the command surface or the terminal-behaviour decisions already recorded
- Changing the release version or tag policy

## Risks

- Estimating volume too conservatively turns every request into a roadmap and starves the planner; estimating too generously recreates exactly the oversized releases this request removes.
- A roadmap that drifts from the owner's real priorities becomes decoration instead of a working tool, especially once later tasks allow the owner to edit it.
- If the sizing decision is produced after planning has already started, the central promise of this task — state the decision before any plan exists — is silently lost while everything else still looks correct.
- A real interactive session can be shown to produce a roadmap and a plan yet fail to show a running release making visible progress within the duration of one run; without that observation the progress criterion is unproven.
- The auditor-side bounded-volume awareness is delivered by a sibling task; if that task does not land in the same release, a split release can be audited against the owner's full request even though this task is complete.
- Splitting a request only because it contains several unrelated features would directly contradict the recorded decision that the split follows volume.

## Open Questions

- None.

## Assumptions

- This task is one of several the release was cut into; the remaining capabilities of the same owner request (bounded-volume awareness for the auditor, owner roadmap editing, live status answers, next-iteration handling, chat actions on the running work) are delivered by sibling tasks of the same release and are not re-implemented here.
- The sizing decision is delivered as an ordinary answer in the session the owner already uses, not as a separate surface.
- The roadmap is kept among the project's own artifacts so the owner and the chat agent read the same version, as the product description permits.
- When the first release of a split request is published, Forgel stops and reports the roadmap; bringing the next release forward stays the owner's decision.
- The sizing answer states the decision and, when the request is split, names the releases and what each covers; it does not enumerate the tasks of later releases.
- The observable progress of a running release is the task currently being worked on and its movement through stages, not a percentage or a time estimate.

## Related Documents

- PLAN.md
- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the task that sizes a large request, records the later releases on the roadmap and plans only the first release inside the real interactive session.
