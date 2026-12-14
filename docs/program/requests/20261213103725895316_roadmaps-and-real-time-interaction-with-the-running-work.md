# Feature: Roadmaps and real-time interaction with the running work

## Document Information

| Field | Value |
|-------|-------|
| Feature | Roadmaps and real-time interaction with the running work |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-13T10:37:25+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The product agent estimates the volume of a new request, researches when the estimate needs it, and decides whether the request goes to the planner as one release or is split into several. Only the first release is planned; the later releases and the functionality each covers are recorded on a roadmap. The planner and the auditor know that a release carries a bounded volume of work and judge it against the first release instead of the owner's full request. The roadmap is living: the owner can add, remove, change and move items between releases. While work runs, the owner can ask about the roadmap, the current release and its stage, the current task and its stage and how control passes between agents, and can request changes that the chat agent either performs or routes to the owning agent on the next iteration of the main loop, without interrupting the iteration in progress.

## Product Intent

The owner wants Forgel to stop treating every request as one release. A request that genuinely needs several large iterations must be cut into a sequence of releases held on a roadmap, with only the first planned now, and that roadmap must stay a working tool the owner edits and the chat agent reads. In parallel, the chat agent must become an operative channel over the running work: the owner asks where the work stands and gets a true answer about the roadmap, the release, the task and the control flow, and any change the owner asks for is identified and performed or handed to the agent that owns it, on the next iteration of the main loop.

## User Experience

The owner writes a large request as usual. Before any plan exists, Forgel states the sizing it took: either the request is one release and planning starts, or it is several releases, the first of which is planned and the rest appear as named later releases with their functionality. While the release runs, the owner types at any time: where are we, and gets the current stage of the release and of the running task; drop that task, change what a task must do, replan the release with this added feature, stop this release, move that item to the next release, and each is carried out or handed to the owning agent, with the answer stating which. Nothing the owner says waits for the running iteration to end, and nothing the owner says cuts the running iteration short.

## Roadmap

- Estimate the volume of a new product request with research at hand, and decide between one release and a split into several releases
- Record the later releases of a split request, with the functionality each covers, on a roadmap that only the first release is planned from
- Make the planner and the auditor account for the bounded volume of one release and for the roadmap instead of the owner's full request
- Let the owner add, remove, change and move roadmap items, and give the chat agent access to the roadmap
- Give the chat agent live access to the roadmap, the current release and its stage, the current task and its stage, and the order in which control passes between agents
- Handle an owner message during a running release on the next iteration of the main loop without interrupting the iteration in progress
- Give the chat agent the actions the owner may ask for while work runs: cancel a task, change a task's requirements, replan the release, stop the release, and update the roadmap
- Prove the whole behaviour in a real interactive session against the real engine

## Goals

- A large request is split into releases by volume before any plan exists, and only the first release is planned.
- The later releases and their functionality stay available on a roadmap the owner edits and the chat agent reads.
- Every agent that works from the owner's decisions judges a release by its own bounded scope.
- The owner can ask where the work stands at any moment and get a true answer about the release, the task and the flow of control.
- The owner can change the work while it runs, and the change is carried out or routed without disturbing the iteration in progress.

## Non-Goals

- Starting a later roadmap release automatically once the first one is published.
- Letting an agent change the roadmap without an owner decision.
- Replacing the recorded agent question mechanism, project modes, command surface or terminal behaviour.
- Changing the release version or tag policy.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-053 | Before planning, the product agent estimates the volume of work and decides whether the request goes to the planner as one release or is split into several. | Owner message, item 1 |
| D-054 | The product agent has access to the full repository-reading toolset and to web search and web fetch so it can research when the volume estimate needs it. | Owner message, item 1 |
| D-055 | The split is decided by the volume of work and not by the number of independent work streams: a relatively compact request stays one release, and one release may contain several unrelated features. | Owner message, item 1 |
| D-056 | Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | Owner message, item 1 |
| D-057 | The agents that work with the owner's decisions, the planner and the auditor, must know the new behaviour and account for the bounded volume of one release, instead of working from the owner's full request. | Owner message, item 1 |
| D-058 | The roadmap is living: the owner can later add to it, remove from it, change items and move them from one release to another. | Owner message, item 1 |
| D-059 | The chat agent has access to the roadmap as an operative working tool. | Owner message, item 1 |
| D-060 | At any moment during a release the owner can ask for the current status and request any changes. | Owner message, item 2 |
| D-061 | An owner message is handled in the main loop on the nearest iteration, and the iteration in progress is not interrupted. | Owner message, item 2 |
| D-062 | The chat agent has access to the roadmap, the current release and its current stage, the current task and its stage, and the runtime's control flow, and answers any question about them. | Owner message, item 2 |
| D-063 | The chat agent determines the action a request needs and can call it directly or hand control to another agent. | Owner message, item 2 |
| D-064 | The owner may ask, while work runs, for actions related or unrelated to the current release: add or remove functionality, cancel or change a specific task, add to or correct their own requirements, stop the work on a release, and add to or change the plans for later releases. | Owner message, item 2 |
| D-065 | The chat agent needs the ability to cancel a task, to change a task's requirements, to replan a release with the new requirements, to stop the work on a release and to update the roadmap; some of this already works and the rest must be added. | Owner message, item 2 |

## Functional Requirements

- **FR-1**: Before planning a request, the product agent estimates how much work the request carries and decides whether the request goes to the planner as a single release or is split into several releases.
- **FR-2**: The product agent can read the project's repositories and search and read the web when the volume estimate needs research.
- **FR-3**: The decision to split follows volume only: a relatively compact request stays one release, and work that genuinely needs several large iterations is split. The number of independent work streams does not by itself justify a split, and one release may contain several unrelated features.
- **FR-4**: When a request is split, only the first release is handed to the planner; every later release is recorded on the roadmap with its own set of functionality.
- **FR-5**: The roadmap lists the later releases of the current line of work in order, each with the functionality it covers.
- **FR-6**: The planner and the release auditor are aware that a release carries a bounded volume of work and judge their work against the first release and the roadmap instead of the owner's full request.
- **FR-7**: The roadmap can be changed on the owner's request: functionality can be added to it, removed from it, changed, or moved from one release to another.
- **FR-8**: The chat agent can read the roadmap at any time and answers questions about it and about the releases it holds.
- **FR-9**: At any moment while a release is in progress, the owner can ask for the current status and receives an answer about the roadmap, the current release and its current stage, the current task and its current stage, and the order in which control passes between agents.
- **FR-10**: At any moment while a release is in progress, the owner can request a change, and the chat agent identifies the action the request needs and either performs it directly or hands control to the agent that owns it.
- **FR-11**: A message from the owner that arrives during a running release is handled on the next iteration of the main loop; the iteration in progress is never interrupted.
- **FR-12**: The chat agent can stop the work on the current release.
- **FR-13**: The chat agent can cancel a specific task.
- **FR-14**: The chat agent can change the requirements of a specific task.
- **FR-15**: The chat agent can replan the current release with the owner's new requirements taken into account.
- **FR-16**: The chat agent can add functionality to the roadmap and change the plans it holds for later releases.
- **FR-17**: An answer about status or about a stage reflects the work actually in progress at the moment it is given.

## User Stories

- As the owner, I want a large request sized before planning so that I get a sequence of realistic releases instead of one plan that cannot fit.
- As the owner, I want the later releases of my request kept on a roadmap so that I can see and reorder what comes next.
- As the owner, I want to add, remove or move roadmap items so that the plan for later releases follows my priorities.
- As the owner, I want to ask where the work stands at any moment so that I do not have to guess the stage of the release or the task.
- As the owner, I want to change or stop the running work from chat so that a mistake is corrected without waiting for the release to finish.
- As the owner, I want my message to be taken at the next iteration without breaking the work in progress so that the running step is never wasted.

## Acceptance Criteria

- **AC-1**: A request whose volume is compact reaches planning as one release, and no later releases are recorded.
- **AC-2**: A request whose volume needs several large iterations produces a roadmap in which every later release names the functionality it covers, and only the first release reaches planning.
- **AC-3**: A request that combines several unrelated features of compact volume reaches planning as one release instead of being split.
- **AC-4**: The plan and the release audit of a split request judge the first release against its own scope and the roadmap, not against the owner's full request.
- **AC-5**: On the owner's instruction, functionality is added to the roadmap, removed from it, changed on it, and moved from one later release to another, and the roadmap afterwards shows the change.
- **AC-6**: While a release runs, a status question is answered with the current release and its stage, the current task and its stage, and the roadmap.
- **AC-7**: A question about how work moves between stages is answered correctly while a release runs.
- **AC-8**: An owner request to cancel a task, to change a task's requirements, to replan the release, to stop the release or to change the roadmap is carried out, or handed to the owning agent, and the answer states which.
- **AC-9**: An owner message that arrives while an iteration runs is acted on at the next iteration, and the iteration that was running completes without being cut short.
- **AC-10**: The real interactive session against the real engine shows the sizing decision, a roadmap of later releases, a status answer and a change carried out during a running release.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- Starting a later roadmap release automatically once the first one is published.
- Letting an agent change the roadmap without an owner decision.
- Replacing the recorded agent question mechanism, project modes, command surface or terminal behaviour.
- Changing the release version or tag policy.
- The decision to split a request depends on the volume of work, never on the number of independent features.
- Only the first release of a split request may be planned; later releases stay on the roadmap until the owner brings them forward.
- The roadmap is changed only on the owner's decision; no agent adds, removes or reorders roadmap items on its own.
- An owner message never interrupts an iteration that is already running.
- The status the chat agent reports is the state of the work at the moment of the answer, never a cached or assumed state.
- The agent question mechanism, the project modes, the command surface and the terminal-behaviour decisions already recorded stay in force and are neither narrowed nor replaced.

## Risks

- Estimating volume too conservatively turns every request into a roadmap and starves the planner; estimating too generously recreates the oversized releases this request removes.
- A roadmap that drifts from the owner's real priorities becomes a decoration instead of a working tool.
- A status answer built from stale state tells the owner something untrue about the running work.
- Handling an owner message on the next iteration can be mistaken for interrupting the current one, and the running step is lost.
- Splitting a request that has several unrelated features only because it has several work streams would contradict the recorded decision.

## Open Questions

- None.

## Assumptions

- After the first release of a split request is published, Forgel stops and reports the roadmap; starting the next release stays the owner's decision until the owner says otherwise.
- The roadmap is kept as part of the project's own history so the owner and the chat agent read the same version.
- The sizing answer states the decision and, when the request is split, names the releases and what each covers.
- A roadmap change and a release replan are separate actions: moving an item into the current release is a replan, moving it between later releases is a roadmap change, and a request that does both performs both in that order.
- The chat agent's answers about the flow of control come from the project's current process description rather than from the chat agent's memory.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-13 — Initial request recorded.
