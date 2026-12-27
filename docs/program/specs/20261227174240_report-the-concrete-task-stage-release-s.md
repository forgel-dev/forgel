# Task Spec: Report the concrete task stage, release stage with counts, work actions and release history on the live work stream

## Document Information

| Field | Value |
|-------|-------|
| Feature | Report the concrete task stage, release stage with counts, work actions and release history on the live work stream |
| Project | — |
| Task | `20261227174240_report-the-concrete-task-stage-release-s` |
| Plan | `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-27T17:42:41+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine's live work reporting does not carry everything a client needs to show the truth while work runs: the current release's stage across its whole life together with how many of its tasks are finished out of the total, the concrete stage of the task being worked rather than only a coarse state, and the history of the work on the release rather than only transitions between tasks. A client can only display live state the engine actually reports, so truthful live visibility of the work cannot be delivered until the engine reports it.

**Outcome:** A client that follows a project's live work receives, while the work runs and without asking again, the current project, the current release with its stage from planning through the work on its tasks and their verification to the release's audit and finalization together with the finished and total task counts, the current task with its concrete stage naming the role or stage it is in, every concrete action as it is taken with who takes it and what it acts on, and the history of the work on the release — the stages it passed through, the tasks that went through it and the actions taken on it. Every reported value equals what the project records at that moment, and a client that joins mid-way first receives the current state and the history before any later change.

## Product Intent

The owner wants Forgel Code to be a trustworthy live window into the work: what the owner types never vanishes into nothing, a message the owner sends is picked up at the very next step of whatever agent is working so the owner never waits for an agent to finish or hand over, and the screen always shows where the work really stands — the current project, the current release with its stage and task counts, the current task with its concrete stage, the actual actions being taken, the code changes being made, and the history of the release — together with a chat agent that answers about the current state truthfully, matching live reality at every stage, in words a user understands instead of internal process labels.

## User Experience

The owner works in Forgel Code in a real terminal. Directly below the input window a two-line block shows the current project, the current release and the current task; the task line carries the concrete stage the task is in and the release line carries the release's stage from planning through audit and finalization together with how many tasks are done out of the total, all updating live as the work moves. The main area shows the individual actions of the work as they happen and keeps the history of work on the release rather than only task transitions. This engine-side change is what makes those displays truthful: the stage, the counts, the concrete stages, the actions and the history the owner sees come from what the engine reports while the work is happening.

## Roadmap

—

## Goals

- A client following a project's work learns the current release's stage across its whole life, from planning through audit and finalization, as the work enters each stage.
- The same follower learns how many tasks of the release are finished out of how many it has, updated as tasks finish.
- The follower learns the concrete stage of the task being worked, naming the role or stage it passes through, and each change of that stage.
- The follower learns each concrete action as it is taken — a call to the model, a tool or command, and an operation of the work's own control — at every stage of the release.
- The follower can obtain the history of the work on the release, not only transitions between tasks.
- A client joining while work is already running receives the current state and the history before any later change.
- Every reported value equals what the project records at the moment it is reported, and the product's documented description and its declared real end-to-end run reflect the reporting.

## Non-Goals

- Rendering anything in the Forgel Code client — the two-line block below the input window, the shortening of a long change to one page, and the presentation of the main area are client work specified separately.
- Picking up an owner message between the steps of the working agent; that behaviour and its verification are separate work of the same release.
- The wording of the chat agent's answers about the current state.
- Changing the stages, gates, owners or release policy of the work itself; this task reports them truthfully and does not change them.
- Changing how the project records the work; the record stays the source of truth.
- A new repository, a new user-facing surface or a new messaging channel.
- Any automated check that reads a documentation file; the product's documentation is judged by review of its text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-159: the task line shows the task's concrete stage — every role and stage it passes through, such as coding and review — updated in real time, not only a coarse state; the release line shows every stage from planning through audit and finalization together with the total and finished task counts. | User decision log D-159 (owner's current message, item 3) |
| — | D-160: the main area shows concrete actions (model steps, runtime operations), code diffs limited to at most one page with a truncation marker, and the history of work on the release, not only transitions between tasks. | User decision log D-160 (owner's current message, item 4) |
| — | D-158: the current project, current release and current task are shown in a separate block of two lines directly below the input window, updating in real time as work on the task and release progresses. | User decision log D-158 (owner's current message, item 3) |
| — | D-162: changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | User decision log D-162 (owner's current message, opening paragraph) |
| — | D-066: the client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously, without the owner asking. | User decision log D-066 |
| — | D-039: the client must show current progress on the task or release in real time. | User decision log D-039 |
| — | D-122: every end-to-end scenario has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal. | User decision log D-122 (binding end-to-end rules) |
| — | D-123: automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log D-123 |

## Functional Requirements

- **FR-1**: While a release is being worked, a client that follows the project's live work learns the release's stage as the work moves through the whole life of the release — from planning, through the work on its tasks and their verification, to the release's audit and finalization — and learns each change of that stage as it happens.
- **FR-2**: The same follower learns how many tasks of that release are finished and how many the release has in total, and those counts change as the release's tasks finish.
- **FR-3**: Reports of the release's stage and of the task counts reach the follower as the work moves and without the follower asking again, including between one task and the next and while the release's audit and finalization run.
- **FR-4**: For the task the project is working on, a client that follows the project's live work learns the concrete stage that task is in, naming the role or stage the task passes through — such as writing its requirements, coding, quality verification or review — and not only a coarse state such as queued, running or done.
- **FR-5**: The reported concrete stage of that task changes as the task moves from one stage to the next, and a task that returns to an earlier stage is reported at that earlier stage again.
- **FR-6**: Each concrete action of the work is reported to a follower as it is taken — a call to the model, a use of a tool or a run of a command, and an operation of the work's own control — naming who takes it and what it acts on, at every stage of the release including its audit and finalization.
- **FR-7**: An action is reported when it begins and again when it ends; an action that fails states its failure, and an action still under way stays distinguishable as still under way.
- **FR-8**: Reports of actions reach the follower while the work continues and without the follower asking again, and no report waits for a task, a stage or a release to end.
- **FR-9**: A client that starts following while work is already running first receives the current state — the project, the current release with its stage and its finished and total task counts, and the current task with its concrete stage — before any later change.
- **FR-10**: A follower can obtain the history of the work on the release — the stages the release passed through, the tasks that went through it and the actions taken on it — in the order they happened, both while the work runs and after joining once it had begun, and that history is not reduced to transitions between tasks.
- **FR-11**: Every report names the project whose work it belongs to, and a follower attached to one project receives no other project's work.
- **FR-12**: What is reported never contradicts what the project records: a stage, a status, a count or an action is reported only after the record holds it, and the reported value equals the record at the moment it is reported.
- **FR-13**: The product's own description of its live work reporting states the release's stage across the whole life of the release, the finished and total task counts of the release, the concrete stage of the current task, the concrete actions of the work and the history of the work on the release.
- **FR-14**: The reporting holds in the product's declared set of real end-to-end scenarios, exercised against a running engine with real work.

## User Stories

- As the owner, I want the engine to report the real stage of the current release and how many of its tasks are done out of the total, so that the block below the input window shows where the work truly stands instead of a bare status.
- As the owner, I want the engine to report the concrete stage of the task being worked — coding, quality verification, review, rework — so that I can see the task moving through its stages rather than only a coarse running state.
- As the owner, I want the engine to report each action as it is taken, at every stage including the audit and finalization of the release, so that the window stays a live account of the work rather than a list of task transitions.
- As the owner, I want the engine to report the history of the work on the release, so that I can see what has already been done on it and not only the last transition.
- As the owner, I want what the engine reports to match what the project records at every moment, including when I join in the middle of the work, so that I can trust what I see.

## Acceptance Criteria

- **AC-1**: In a real run against a running engine with real work, a release that moves from planning, through the work on its tasks and their verification, to its audit and finalization is reported at each of those stages as it enters it, and no stage the release has not entered is reported.
- **AC-2**: As the release's tasks finish one after another, the reported finished and total counts change in step with what the project records for that release, and at no sampled moment does the reported pair contradict that record.
- **AC-3**: Reports of the release's stage and of the task counts arrive while the work still runs — between two tasks, and during the audit and finalization of the release — without the follower asking again.
- **AC-4**: While a task is worked, the reported concrete stage names the role or stage the task is at and changes as the task moves between them, so a coarse state alone is never presented as the task's concrete stage.
- **AC-5**: A task that goes back to an earlier stage — for example back to coding after review — is reported at that earlier stage again, and each such change arrives while the task is still running.
- **AC-6**: In a real run, actions of a call to the model, of a tool or command and of the work's own control reach a follower while the work still runs, at every stage of a release including its audit and finalization, and each report names who takes the action and what it acts on.
- **AC-7**: The beginning and the end of one action appear as one action; an action that fails reports its failure; an action still under way keeps being reported as still under way until it ends.
- **AC-8**: No action report waits for a task, a stage or a release to end: each reaches the follower while the work that produced it is still running and without the follower asking again.
- **AC-9**: A client that starts following while a release is being worked first receives the current project, the release with its stage and its finished and total task counts, and the current task with its concrete stage, before any later change.
- **AC-10**: A follower receives the release's stages, the tasks that went through it and the actions taken on it in the order they happened, both during the work and after joining once it had begun, and that history is not limited to transitions between tasks.
- **AC-11**: Every report names its project; a follower attached to one project receives no other project's work; and each reported stage, status and count equals what the project records at the moment it is reported, never anticipating a state the record does not yet hold.
- **AC-12**: Review of the product's documented description of its live work reporting confirms it states the release's stage across the whole life of the release, the finished and total task counts, the concrete stage of the current task, the concrete actions and the history of the work on the release, in terms of behaviour rather than internal detail.
- **AC-13**: The product's declared real end-to-end run against a running engine with real work shows the release's stage, the finished and total task counts, the current task's concrete stage, the concrete actions and the release's history arriving while the work runs, and reports failure when any of them is missing or contradicts what the project records.

## Work Packages

### 1. Release stage and task counts of the running release
- While a release is being worked, a client that follows the project's live work learns the release's stage as the work moves through the whole life of the release — from planning, through the work on its tasks and their verification, to the release's audit and finalization — and learns each change of that stage as it happens.
- The same follower learns how many tasks of that release are finished and how many the release has in total, and those counts change as the release's tasks finish.
- Reports of the release's stage and of the task counts reach the follower as the work moves and without the follower asking again, including between one task and the next and while the release's audit and finalization run.
- In a real run against a running engine with real work, a release that moves from planning, through the work on its tasks and their verification, to its audit and finalization is reported at each of those stages as it enters it, and no stage the release has not entered is reported.
- As the release's tasks finish one after another, the reported finished and total counts change in step with what the project records for that release, and at no sampled moment does the reported pair contradict that record.
- Reports of the release's stage and of the task counts arrive while the work still runs — between two tasks, and during the audit and finalization of the release — without the follower asking again.

### 2. Concrete stage of the current task
- For the task the project is working on, a client that follows the project's live work learns the concrete stage that task is in, naming the role or stage the task passes through — such as writing its requirements, coding, quality verification or review — and not only a coarse state such as queued, running or done.
- The reported concrete stage of that task changes as the task moves from one stage to the next, and a task that returns to an earlier stage is reported at that earlier stage again.
- While a task is worked, the reported concrete stage names the role or stage the task is at and changes as the task moves between them, so a coarse state alone is never presented as the task's concrete stage.
- A task that goes back to an earlier stage — for example back to coding after review — is reported at that earlier stage again, and each such change arrives while the task is still running.

### 3. Concrete actions of the work as they happen
- Each concrete action of the work is reported to a follower as it is taken — a call to the model, a use of a tool or a run of a command, and an operation of the work's own control — naming who takes it and what it acts on, at every stage of the release including its audit and finalization.
- An action is reported when it begins and again when it ends; an action that fails states its failure, and an action still under way stays distinguishable as still under way.
- Reports of actions reach the follower while the work continues and without the follower asking again, and no report waits for a task, a stage or a release to end.
- In a real run, actions of a call to the model, of a tool or command and of the work's own control reach a follower while the work still runs, at every stage of a release including its audit and finalization, and each report names who takes the action and what it acts on.
- The beginning and the end of one action appear as one action; an action that fails reports its failure; an action still under way keeps being reported as still under way until it ends.
- No action report waits for a task, a stage or a release to end: each reaches the follower while the work that produced it is still running and without the follower asking again.

### 4. Joining mid-way, release history and truthfulness of what is reported
- A client that starts following while work is already running first receives the current state — the project, the current release with its stage and its finished and total task counts, and the current task with its concrete stage — before any later change.
- A follower can obtain the history of the work on the release — the stages the release passed through, the tasks that went through it and the actions taken on it — in the order they happened, both while the work runs and after joining once it had begun, and that history is not reduced to transitions between tasks.
- Every report names the project whose work it belongs to, and a follower attached to one project receives no other project's work.
- What is reported never contradicts what the project records: a stage, a status, a count or an action is reported only after the record holds it, and the reported value equals the record at the moment it is reported.
- A client that starts following while a release is being worked first receives the current project, the release with its stage and its finished and total task counts, and the current task with its concrete stage, before any later change.
- A follower receives the release's stages, the tasks that went through it and the actions taken on it in the order they happened, both during the work and after joining once it had begun, and that history is not limited to transitions between tasks.
- Every report names its project; a follower attached to one project receives no other project's work; and each reported stage, status and count equals what the project records at the moment it is reported, never anticipating a state the record does not yet hold.

### 5. Documented description and real end-to-end proof of the reporting
- The product's own description of its live work reporting states the release's stage across the whole life of the release, the finished and total task counts of the release, the concrete stage of the current task, the concrete actions of the work and the history of the work on the release.
- The reporting holds in the product's declared set of real end-to-end scenarios, exercised against a running engine with real work.
- Review of the product's documented description of its live work reporting confirms it states the release's stage across the whole life of the release, the finished and total task counts, the concrete stage of the current task, the concrete actions and the history of the work on the release, in terms of behaviour rather than internal detail.
- The product's declared real end-to-end run against a running engine with real work shows the release's stage, the finished and total task counts, the current task's concrete stage, the concrete actions and the release's history arriving while the work runs, and reports failure when any of them is missing or contradicts what the project records.

## End-to-end Scope

—

## Scope Boundaries

- Reporting the current release's stage across the whole life of the release — from planning, through the work on its tasks and their verification, to the release's audit and finalization.
- Reporting how many tasks of the current release are finished and how many it has in total, updated as tasks finish.
- Reporting the concrete stage of the task the project is working on, naming the role or stage it passes through, including a return to an earlier stage for rework.
- Reporting each concrete action of the work as it is taken — a call to the model, a tool or command, and an operation of the work's own control — with who takes it and what it acts on, at every stage of the release including its audit and finalization.
- Reporting the history of the work on the release — the stages it passed through, the tasks that went through it and the actions taken on it — in the order it happened, for a client that joins while the work runs and after it has begun.
- Giving a client that starts following while work is already running the current state and the history before any later change.
- Keeping every reported value equal to what the project records, keeping one project's follower free of another project's work, and keeping the product's documented description of its live work reporting in step with what is reported.
- Rendering anything in the Forgel Code client — the two-line block below the input window, the shortening of a long change to one page, and the presentation of the main area are client work specified separately.
- Picking up an owner message between the steps of the working agent; that behaviour and its verification are separate work of the same release.
- The wording of the chat agent's answers about the current state.
- Changing the stages, gates, owners or release policy of the work itself; this task reports them truthfully and does not change them.
- Changing how the project records the work; the record stays the source of truth.
- A new repository, a new user-facing surface or a new messaging channel.
- Any automated check that reads a documentation file; the product's documentation is judged by review of its text.

## Risks

- The project's record may not name the concrete stage a task passes through at every moment; deriving it wrongly would break the truthfulness the owner asked for, so any derivation must follow the recorded work and the process description.
- Reading a release's task records on every reporting cycle can become heavy and slow either the reporting or the work it reports on, which would contradict the rule that following never delays the work.
- A history held only while a client stays attached would be lost on a restart and would make what the owner sees depend on when the client joined.
- The reported stages and counts are consumed by the client display and by the product's documented description, both delivered alongside this task; a divergence among the three leaves the screen or the documentation contradicting the report.
- Driving real release work inside a declared real end-to-end scenario can introduce order or timing dependence; under the binding end-to-end rules an unstable scenario must have its criterion changed or be removed with justification, never left flaky.
- The product's process description and documentation already name stages and owners; a reporting vocabulary that disagrees with them makes the reported truth contradictory, and no automated check may catch a documentation divergence — review must.

## Open Questions

- None.

## Assumptions

- The existing live work reporting — the sequence of actions the work records, the task status and release stage changes the work records, and the current-state report a follower receives when it starts following — is the base of this task and is extended rather than rebuilt.
- The concrete stage a task is passing through is derivable from what the project already records for that task, its recorded actions and the product's process description; where the record does not name that stage, the reported stage is derived from the recorded work rather than guessed.
- Finished counts refer to the tasks of the current release that have reached their completed end in the project's record, and the total is the number of tasks that release carries.
- The history of the release comes from what the project itself keeps, so it survives a daemon restart and does not depend on when a client started following.
- Plain wording for the stages is a presentation choice of the client; the engine reports the stages the process description and the work's record hold, so the client's wording can match reality.
- Proving the owner-visible behaviour in a real terminal belongs to separate work of the same release; this task's own real end-to-end proof is against a running engine with real work.
- The recorded owner answer about the next-release selection agent's ranking criteria concerns a different mechanism and does not bear on this task.

## Related Documents

- docs/daemon-api.md
- docs/engine-behaviour.md
- tests/e2e/README.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification
- 1.1.0 — grouped requirements and acceptance into work packages of at most four acceptance criteria each, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions
- 1.2.0 — named each work package with a title
