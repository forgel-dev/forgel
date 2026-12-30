# Feature: Forgel Code live work visibility, step-level message handling and accurate status answers

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code live work visibility, step-level message handling and accurate status answers |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-27T17:03:00+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- Repository inspection (main): a step-level interruption capability exists and is invoked at model and tool boundaries in several places — the native tool-calling path, repository tools, the product agent, the watchdog judge, the coding agent and command forwarding — so interruption between steps is partly present, but the owner is not sure it holds at every step of every agent at every stage; the request therefore treats full step-level coverage as to be verified and closed end to end.
- Repository inspection (main): the owner's earlier request about taking user messages inside the daemon between steps was recorded in an earlier release, so part of item 2 may already exist and must be verified against the actual behaviour rather than rebuilt blindly.

## Overview

The owner reports five things about Forgel Code and the work reporting behind it: a message sent in the client vanishes for a while instead of staying visible; a user message must be taken up between individual steps (one model call, one tool call, one command) of whatever agent is working, at every stage, not only at handovers between agents; the current project, release and task belong in a separate two-line block directly below the input window, updated in real time with the concrete stage of the task and of the release (from planning to audit and finalization) plus the finished and total task counts; the main area must show concrete actions, code diffs limited to one page with a truncation marker, and the history of work on the release, not only transitions between tasks; and the chat agent must answer any question about the current state of the work accurately and in plain language, including while a release is being planned. The changes concern Forgel Code mainly, with engine changes where they are needed.

## Product Intent

The owner wants Forgel Code to be a trustworthy live window into the work: what the owner types never vanishes into nothing, a message the owner sends is picked up at the very next step of whatever agent is working so the owner never waits for an agent to finish or hand over, and the screen always shows where the work really stands — the current project, the current release with its stage and task counts, the current task with its concrete stage, the actual actions being taken, the code changes being made, and the history of the release — together with a chat agent that answers about the current state truthfully, matching live reality at every stage, in words a user understands instead of internal process labels.

## User Experience

The owner works in Forgel Code in a real terminal. The owner types a message and presses Enter: the message stays on screen continuously until the work output for it appears. When the owner sends a message while an agent is working, the agent finishes its current single step — one model call, one tool call or one command — and the message is handled immediately at every stage of every agent, including planning, specification, coding, quality verification, review, audit and release finalization. Directly below the input window a two-line block shows the current project, the current release and the current task; the task line carries the concrete stage the task is in and the release line carries the release's stage from planning through audit and finalization together with how many tasks are done out of the total, all updating live as the work moves. The main area shows the individual actions of the work as they happen, shows code diffs with an oversized diff shortened to one page and marked as shortened, and keeps the history of work on the release rather than only task transitions. Asking the chat agent about the work at any moment — including right after a release has been chosen and while planning is under way — returns an accurate plain-language answer about the current release and its stage, the current task and its stage, which agent is working and what it is doing, and the roadmap. This replaces the current client behaviour where the sent message disappears, the work area shows only task-to-task transitions, the block under the input does not exist, and the chat agent reports no active release during planning and answers in process jargon.

## Roadmap

- Keep a message sent in Forgel Code continuously visible from the moment it is sent until the work output for it appears, so it never disappears while the engine accepts it, queues it or starts work on it.
- Take a queued owner message between individual steps of every agent at every stage of the work — one model call, one tool call or one command — instead of waiting for an agent handover, a task end or a release stage end.
- Show the current project, the current release with its stage and task counts, and the current task with its concrete stage in a separate two-line block directly below the input window, updated in real time.
- Show the concrete actions of the work in the main area — model steps, runtime operations, code diffs shortened to one page with a truncation marker, and the history of work on the release — instead of only transitions between tasks.
- Make the chat agent answer any question about the current state of the work in full correspondence with live reality at every stage, including during planning, in plain language a user understands.

## Goals

- A message sent in Forgel Code stays visible without any gap until its work output appears.
- An owner message is picked up between individual steps of whatever agent is working, at every stage of the work and for every agent.
- The current project, release and task are visible in a two-line block below the input window, with the concrete stage of the task and of the release and the finished/total task count, updating live.
- The main area shows the concrete actions of the work, code diffs shortened to one page with a clear marker, and the history of work on the release.
- The chat agent's answers about the current state match live reality at every stage, including during planning, and are phrased in plain language.

## Non-Goals

- Changing the stages, gates or release policy of the work itself; the request asks for accurate reporting of them, not a different process.
- Adding a new repository, a new client surface or a new messaging channel.
- Re-opening the typing-latency requirement already delivered for the input window; it stays in force but is not the subject of this request.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-156 | A message sent in Forgel Code must stay continuously visible: it must not disappear while the engine accepts it or starts work on it. | Current message, item 1 |
| D-157 | Any user message is taken up at the next completed step of whatever agent is working — one model call, one tool call or one command — at every stage of every agent, not only between large units such as a handover between agents. | Current message, item 2 |
| D-158 | The current project, current release and current task are shown in a separate block of two lines directly below the input window, updating in real time as work on the task and release progresses. | Current message, item 3 |
| D-159 | The task line shows the task's concrete stage — every role and stage it passes through, such as coding and review — updated in real time, not only a coarse state; the release line shows every stage from planning through audit and finalization together with the total and finished task counts. | Current message, item 3 |
| D-160 | The main area shows concrete actions (model steps, runtime operations), code diffs limited to at most one page with a truncation marker, and the history of work on the release, not only transitions between tasks. | Current message, item 4 |
| D-161 | The chat agent must answer any question about the current state of the work with full correspondence to actual reality — the current release and its stage, the current task and its stage, which agent works and what it does at every stage — and its answers must not use internal jargon the owner cannot understand. | Current message, item 5 |
| D-162 | Changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | Current message, opening paragraph |

## Functional Requirements

- **FR-1**: A message the owner sends in Forgel Code stays continuously visible in the window from the moment of sending until the work output for it appears; there is no interval in which the sent message is absent from the screen, including while the engine is receiving it, while it is queued and while work on it is being started.
- **FR-2**: A queued owner message is taken up at the next completed step of the agent that is working, at every stage of the work and for every agent, including planning, requirements writing, coding, quality verification, review, release audit and release finalization.
- **FR-3**: A step is the smallest unit of agent work — one model call, one tool call or one command; that step is allowed to finish, and the remaining steps of the agent wait until the queued owner message has been handled.
- **FR-4**: A queued owner message is never required to wait for a handover between agents, for the end of a task, for the end of a work stage or for the end of a release before it is taken up.
- **FR-5**: Forgel Code shows a separate block of two lines directly below the input window carrying the current project, the current release and the current task.
- **FR-6**: The task line shows the concrete stage the task is at — every role and stage the task passes through, such as coding, quality verification and review — and updates in real time as the task moves from one stage to the next, not only a coarse state.
- **FR-7**: The release line shows the current stage of the release, from planning through every stage of the work up to audit and finalization, together with the total number of tasks in the release and how many of them are finished, updated in real time.
- **FR-8**: The block below the input window updates in real time by itself as the project, the release or the task changes, without any action by the owner.
- **FR-9**: The main area of the window shows the concrete actions of the work as they happen — model steps, runtime operations and other actions — instead of only the change from one task to the next.
- **FR-10**: When the work changes code, the main area shows the diff of the change; a diff larger than one page is shown as at most one page together with a clear marker that it has been shortened and a way to reach the rest.
- **FR-11**: The main area also shows the history of the work on the release, so the owner follows the progress of the release and not only its tasks.
- **FR-12**: The chat agent answers any question about the current state of the work accurately and completely: the current release and its stage, the current task and its stage, which agent is working at that moment and what it is doing, and the roadmap; the answer matches the actual state at that moment, including while a release has been chosen and is being planned and while any other stage is under way.
- **FR-13**: Answers about the state of the work are phrased in plain product language a user can follow, naming what is happening and what comes next, without internal process labels or jargon that mean nothing to the owner.

## User Stories

- As the owner, I want the message I just sent to stay on screen so that I know it was not lost while the engine picks it up.
- As the owner, I want my message to be taken between individual steps of the working agent so that I do not wait for an entire agent or handover before my correction is heard.
- As the owner, I want to see the current project, release and task with their real stages below the input window so that I always know where the work stands without asking.
- As the owner, I want the main area to show the concrete actions the work is taking and the code diffs and release history so that the window is a live account of the work, not a task list.
- As the owner, I want the chat agent to answer accurately about the current work at any moment, in words I understand, so that I can trust its status answers.

## Acceptance Criteria

- **AC-1**: In a real-terminal end-to-end run, a sent message is present on screen at every sampled moment between sending it and the first work output for it, with no gap in which it is absent.
- **AC-2**: In a real run, an owner message sent while an agent is in the middle of its work is taken up after the next completed single step of that agent; this holds for at least a planning agent, a coding agent and a review agent, and the agent's remaining steps wait for the message.
- **AC-3**: In a real-terminal end-to-end run, the two lines below the input window show the current project, the current release and the current task, and while the release advances the task line changes its concrete stage, the release line changes its stage, and the finished and total task counts update, with no action by the owner.
- **AC-4**: In a real-terminal end-to-end run, the main area shows individual actions of the work rather than only transitions between tasks, shows a code diff, shortens a diff larger than one page to at most one page with a visible marker that it is shortened, and shows entries about the history of the release.
- **AC-5**: Asked about the state while a release is being planned, the chat agent reports that release and that planning is under way, and its answer matches the actual state read at that moment.
- **AC-6**: Answers about the state of the work contain no unexplained internal stage or role jargon.
- **AC-7**: A real-terminal end-to-end run fails when any of these behaviours regresses, including the disappearance of the sent message and the real-time updates of the block below the input window.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- Changing the stages, gates or release policy of the work itself; the request asks for accurate reporting of them, not a different process.
- Adding a new repository, a new client surface or a new messaging channel.
- Re-opening the typing-latency requirement already delivered for the input window; it stays in force but is not the subject of this request.
- The changes concern Forgel Code mainly; the engine may be changed where that is required to deliver the behaviour.
- The previously delivered real-terminal requirements stay in force, including verification in a real terminal and failing on regression.
- End-to-end verification is mandatory and accepts no stub, fake screen, recorded transcript or simulated input as evidence.
- Documentation is verified by review of its text; no automated test may read a documentation file.

## Risks

- Reporting the concrete stage of every task and every release stage requires the engine to make stage information available as the work moves; where it is missing, live reporting is incomplete.
- Step-level interruption handles only part of the agents today; an agent whose steps are not interruption points would still hold a message until a later boundary.
- A live-updating block and diff rendering in the terminal can introduce redraw and latency problems that conflict with the already delivered terminal responsiveness requirements.
- Making the chat agent's state description truthful for the current stage requires the state given to it to describe the running stage, not a summary computed earlier.
- The accuracy of the chat agent's answers and the plainness of its wording are reviewable properties and can drift back in later changes.

## Open Questions

- None.

## Assumptions

- Item 2 is treated as a requirement to be verified and closed: where step-level interruption already exists it must be proven in a real run for every agent and stage, and where it is missing or partial it must be completed.
- The two-line block sits directly below the input window, as the owner stated, and is part of the terminal screen alongside the existing regions.
- One page for a diff means one visible page of the main area.
- Stage names shown to the owner are ordinary, understandable words representing the task's and the release's real stages, while the exact vocabulary is a presentation choice of the work.
- The previously delivered requirements for the client screen, colours, real-terminal verification and typing latency stay in force.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-27 — Initial request recorded.
