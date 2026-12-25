# Task Spec: Run each project in its own synchronous worker thread inside one daemon

## Document Information

| Field | Value |
|-------|-------|
| Feature | Run each project in its own synchronous worker thread inside one daemon |
| Project | — |
| Task | `20261225151842_run-each-project-in-its-own-synchronous-` |
| Plan | `20261225142331_parallel-work-on-several-projects-in-one` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-25T15:18:42+00:00 |
| Source | Plan `20261225142331_parallel-work-on-several-projects-in-one` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The daemon works on projects one after another in one sequence: while one project runs a long step — a unit or end-to-end test command, a model call, or simply a wait — every other independent project stands still. Projects share nothing, so this serialization loses time and makes the studio feel blocked whenever one project is slow.

**Outcome:** With several projects holding work, the one daemon works on them at the same time: a long step or a wait in one project never delays another. Inside each project nothing changes — sequential steps, one task or operation at a time, strict order, step-level interruption by owner messages, agent questions and request interruption, all confined to that project. The number of projects worked on simultaneously is configurable with a sensible default. There is still exactly one daemon serving all projects, its engine stays synchronous, and no daemon is started per project. The repository's own tests prove parallel progress, the limit, failure isolation and the preserved intra-project behaviour, and the declared daemon end-to-end scenario this change touches keeps the outcome it had before.

## Product Intent

Forgel is an autonomous studio in which one daemon drives several independent projects to reviewed, audited and published releases. Independent projects must not be serialized by one another's slow work: the daemon makes progress in each project on its own while each project keeps the guarantees the owner already relies on — order, step-level interruption, questions and interruption of a request. The architecture stays simple to run and supervise: one daemon, one engine that is not rewritten to an asynchronous model, and no daemon per project.

## User Experience

The owner starts one daemon and gives work to several projects. A full test run or a wait for an answer in one project no longer freezes the others: while one project is mid-step, another completes its steps, answers its own questions and moves on. Nothing about a single project changes: its steps still happen one at a time and in order, an owner message is still taken up after the step in progress and the work resumes from that step, an agent's question is still answered for its own project, and interrupting a running request stops just that request. The owner can set how many projects are worked on at once and otherwise gets a sensible default. A project that is waiting or a step that fails no longer holds up the rest.

## Roadmap

—

## Goals

- Each project is worked on independently inside the single daemon, so a long step or a wait in one project never delays another.
- Everything inside a project keeps today's behaviour: sequential, one task or operation at a time, strict order, step-level interruption by owner messages, agent questions and request interruption, each confined to its own project.
- The number of projects worked on simultaneously is configurable, with a sensible default that already allows more than one project at a time.
- A waiting or failing project never holds up other projects or the daemon; one daemon serves all projects and the engine keeps its synchronous execution model.
- The behaviour is proven by the repository's own proofs and by the declared daemon end-to-end scenario this change touches, both of which fail on a regression.

## Non-Goals

- Sending client operations, owner messages and interruptions to the project they address, serving of global operations (project list, status, project selection, sessions) and attribution of the event stream to projects — owned by the supervisor task of this release
- Making concurrent project work safe on the shared durable store: the required minimum version of the store engine and its check at start and in the health check, the documented installation requirement, images with a pinned freshly built store engine, storage use that is never shared between projects, short transactions with a busy timeout, schema preparation before projects are worked on in parallel and a single owner of space reclamation — separate tasks of this release
- Updating the documented ordering and concurrency semantics of the daemon API contract, or any other documentation — a separate review-only task of this release
- New end-to-end scenarios proving that two projects work in parallel, and the release-level proof that the store engine version check works — the final task of this release
- Rewriting the engine onto an asynchronous execution model, or starting a separate daemon for each project
- Rewriting Forgel Code, the SDK, the Telegram bot or the web interface — separate future releases
- Changing any rule of a project beyond keeping it: task order, planning, review, QA, release rules, human gates, question semantics, preemption semantics

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | User messages and all client operations are processed inside the daemon; a user message preempts background work after one completed step (a step inside an agent's work, not the whole task) for any agent, and the chat agent decides where to route the request. Step-level preemption therefore stays in force and is preserved per project by this task. | D-120 (also D-107, D-109, D-140) |
| — | End-to-end rules are binding on plans, specifications, acceptance criteria, implementation, verification, review and release audit: every scenario has a deterministic verifiable outcome (change the criterion or delete the scenario with justification), and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122 (also D-142) |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 (also D-143) |
| — | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | D-138 (also D-112) |
| — | The engine may be changed in this work if that is required to achieve the goal. | D-141 (also D-121) |
| — | The owner's recorded request for this release requires: one daemon in which each project is worked on independently in a synchronous way, unchanged behaviour inside a project, projects running in parallel, a configurable number of projects worked on simultaneously with a sensible default, no asynchronous rewrite and no daemon per project, updated ordering and concurrency semantics of the API contract, and proof by the repository's tests and end-to-end scenarios. | Roadmap entry 'Parallel work on several projects inside one daemon' recorded in the product roadmap |

## Functional Requirements

- **FR-1**: R1 — When more than one project holds pending work, the daemon works on those projects at the same time: each project advances through its own steps while the others are in the middle of theirs.
- **FR-2**: R2 — A long-running step in one project, such as a unit or end-to-end command that runs for a long time, never delays another project: while that step is still running, another project completes its own steps and finishes the work it was given.
- **FR-3**: R3 — A project that is waiting — for an owner answer to an agent's question, for a human decision at a staging gate, on a paused task, on a release the owner stopped or on a blocked task — never prevents other projects from being worked on, however many projects are waiting.
- **FR-4**: R4 — Projects are independent of one another: a project with nothing pending neither delays another project nor receives work because another project has some, and each project reaches the same recorded outcome whether it is worked on alone or alongside other projects.
- **FR-5**: R5 — Inside one project everything stays as it is today: one task or operation at a time, sequential steps and strict order; a project's own steps never overlap each other even while other projects run in parallel, and the relative order between different projects is undefined.
- **FR-6**: R6 — Step-level interruption by owner messages stays per project: a message addressed to a project is taken up after the single step that project has in progress, that project's work is suspended while the message is handled and resumes from the step it reached; a message addressed to one project never suspends, interrupts or reorders another project's work.
- **FR-7**: R7 — An agent's questions to the owner stay per project: while a project waits for an answer its own work is suspended and other projects continue, and an answer recorded for one project's question is never applied to a question of another project.
- **FR-8**: R8 — Request interruption stays per project: interrupting an in-flight request stops that request in its own project and leaves other projects' work untouched, and the interrupted project serves later operations afterwards as before.
- **FR-9**: R9 — The number of projects worked on simultaneously is configurable by the owner, with a default that already works on more than one project at a time; a configured value of one works on one project at a time, and a value that cannot be used is refused with a clear message instead of being silently applied or replaced.
- **FR-10**: R10 — When more projects hold work than the configured number, no more than that number is worked on at once, and a project that did not fit starts as soon as a place frees and is never held indefinitely while other projects are worked on repeatedly.
- **FR-11**: R11 — The change stays one daemon serving all projects: a second daemon never runs alongside the first, no daemon is started per project, the engine keeps its synchronous execution model, and the documented guarantees for the event stream, contract versioning, structured errors, interruption and preemption are preserved.
- **FR-12**: R12 — A failure inside one project's work — an error raised by a step, a failed task or a crash in that project's work — is recorded against that project only, leaves the daemon serving all other projects and leaves other projects' work continuing.
- **FR-13**: R13 — The declared daemon end-to-end scenario whose behaviour this change touches keeps its previous outcome in the real daemon: the daemon works on a project's task, owner messages are taken up in order after the single step in progress and before the next, and the task then resumes from the step it reached to completion.
- **FR-14**: R14 — The repository's own proofs of the new behaviour are deterministic and independent of the order in which they run, each starting from fully reset state, and they fail when parallel progress is missing, the limit is exceeded or ignored, a project's own steps overlap or lose their order, a message, question or interruption of one project reaches another project, or a failure in one project stops the daemon or another project.

## User Stories

- As an owner working on several projects at once, I want a long test run or a wait in one project to leave the other projects moving, so that I never wait for one project before another can progress.
- As an owner, I want everything that keeps a single project in order — one step at a time, owner messages taken up between steps, agent questions, interrupting a request — to stay exactly as it is while projects run side by side, so that parallelism changes nothing about how one project behaves.
- As an owner, I want to decide how many projects may be worked on at once, so that I can bound how much the daemon does in parallel on my machine.
- As an owner, I want one daemon on its synchronous engine and no daemon per project, so that the system stays as simple to start, supervise and stop as it is today.
- As an owner, I want a waiting or failing project to stay out of the way of the others, so that one blocked or broken project never freezes the rest of my work.

## Acceptance Criteria

- **AC-1**: AC1 — Two projects holding pending work both make progress at once: while one project's step is held in progress, the other project advances through its steps and finishes its work, and the held step completes afterwards.
- **AC-2**: AC2 — The project whose step was held then continues to completion and records exactly the outcome it reaches when worked on alone.
- **AC-3**: AC3 — A project waiting for an owner answer or for a human decision holds no other project back: another project finishes its work while the first is still waiting, and several waiting projects together still do not stop a project that holds work.
- **AC-4**: AC4 — Running the same pending work for a project alone and alongside another project produces the same recorded outcome for each, and a project with nothing pending neither delays another project nor receives work.
- **AC-5**: AC5 — A project's steps never overlap with one another and stay in the order they have today, while another project's steps run alongside them; a single project's own sequence is the same whether or not other projects are being worked on.
- **AC-6**: AC6 — An owner message addressed to one project is taken up after one step of that project, suspends only that project and lets it resume from the step it reached, while a project working at the same time is neither suspended nor reordered.
- **AC-7**: AC7 — An answer given to one project's agent question is recorded for that project only and is never applied to another project's question, and a project waiting for an answer does not stop other projects.
- **AC-8**: AC8 — Interrupting an in-flight request of one project ends only that request, delivers to its caller the part already produced exactly as today, and leaves other projects' work and results intact; the interrupted project serves later operations normally.
- **AC-9**: AC9 — With more projects holding work than the configured number, at most that number is in progress at once, the remaining projects start as places free, and every one of them finishes its work.
- **AC-10**: AC10 — The default setting works on more than one project at the same time, a configured value of one works on one project at a time, and an unusable value is refused with a clear message while the owner's configuration stays unchanged.
- **AC-11**: AC11 — While several projects are being worked on, exactly one daemon serves them, no second daemon runs for any project, and the engine keeps its synchronous execution model; the documented guarantees for the event stream, contract versioning, structured errors, interruption and preemption still hold.
- **AC-12**: AC12 — A step that fails inside one project leaves the daemon serving, leaves other projects' work continuing to completion, and records the failure against the failing project only.
- **AC-13**: AC13 — The declared daemon end-to-end scenario this change touches passes in the real daemon with its previous outcome: the task is worked on, two owner messages are taken up in order after one step and before the next, both answers are distinct and neither is merged, and the task resumes from the step it reached to completion.
- **AC-14**: AC14 — The repository's checks are green, and the new proofs fail when a long step in one project delays another project, when the configured limit is exceeded or ignored, when one project's steps overlap or lose their order, when an owner message, a question or an interruption of one project reaches another project, or when a failure in one project stops the daemon or another project.

## Work Packages

### 1. Parallel progress of independent projects
- R1 — When more than one project holds pending work, the daemon works on those projects at the same time: each project advances through its own steps while the others are in the middle of theirs.
- R2 — A long-running step in one project, such as a unit or end-to-end command that runs for a long time, never delays another project: while that step is still running, another project completes its own steps and finishes the work it was given.
- R3 — A project that is waiting — for an owner answer to an agent's question, for a human decision at a staging gate, on a paused task, on a release the owner stopped or on a blocked task — never prevents other projects from being worked on, however many projects are waiting.
- R4 — Projects are independent of one another: a project with nothing pending neither delays another project nor receives work because another project has some, and each project reaches the same recorded outcome whether it is worked on alone or alongside other projects.
- AC1 — Two projects holding pending work both make progress at once: while one project's step is held in progress, the other project advances through its steps and finishes its work, and the held step completes afterwards.
- AC2 — The project whose step was held then continues to completion and records exactly the outcome it reaches when worked on alone.
- AC3 — A project waiting for an owner answer or for a human decision holds no other project back: another project finishes its work while the first is still waiting, and several waiting projects together still do not stop a project that holds work.
- AC4 — Running the same pending work for a project alone and alongside another project produces the same recorded outcome for each, and a project with nothing pending neither delays another project nor receives work.

### 2. Unchanged behaviour inside one project
- R5 — Inside one project everything stays as it is today: one task or operation at a time, sequential steps and strict order; a project's own steps never overlap each other even while other projects run in parallel, and the relative order between different projects is undefined.
- R6 — Step-level interruption by owner messages stays per project: a message addressed to a project is taken up after the single step that project has in progress, that project's work is suspended while the message is handled and resumes from the step it reached; a message addressed to one project never suspends, interrupts or reorders another project's work.
- R7 — An agent's questions to the owner stay per project: while a project waits for an answer its own work is suspended and other projects continue, and an answer recorded for one project's question is never applied to a question of another project.
- R8 — Request interruption stays per project: interrupting an in-flight request stops that request in its own project and leaves other projects' work untouched, and the interrupted project serves later operations afterwards as before.
- AC5 — A project's steps never overlap with one another and stay in the order they have today, while another project's steps run alongside them; a single project's own sequence is the same whether or not other projects are being worked on.
- AC6 — An owner message addressed to one project is taken up after one step of that project, suspends only that project and lets it resume from the step it reached, while a project working at the same time is neither suspended nor reordered.
- AC7 — An answer given to one project's agent question is recorded for that project only and is never applied to another project's question, and a project waiting for an answer does not stop other projects.
- AC8 — Interrupting an in-flight request of one project ends only that request, delivers to its caller the part already produced exactly as today, and leaves other projects' work and results intact; the interrupted project serves later operations normally.

### 3. Configurable limit on projects worked on at once
- R9 — The number of projects worked on simultaneously is configurable by the owner, with a default that already works on more than one project at a time; a configured value of one works on one project at a time, and a value that cannot be used is refused with a clear message instead of being silently applied or replaced.
- R10 — When more projects hold work than the configured number, no more than that number is worked on at once, and a project that did not fit starts as soon as a place frees and is never held indefinitely while other projects are worked on repeatedly.
- AC9 — With more projects holding work than the configured number, at most that number is in progress at once, the remaining projects start as places free, and every one of them finishes its work.
- AC10 — The default setting works on more than one project at the same time, a configured value of one works on one project at a time, and an unusable value is refused with a clear message while the owner's configuration stays unchanged.

### 4. One synchronous daemon, isolated failures and preserved guarantees
- R11 — The change stays one daemon serving all projects: a second daemon never runs alongside the first, no daemon is started per project, the engine keeps its synchronous execution model, and the documented guarantees for the event stream, contract versioning, structured errors, interruption and preemption are preserved.
- R12 — A failure inside one project's work — an error raised by a step, a failed task or a crash in that project's work — is recorded against that project only, leaves the daemon serving all other projects and leaves other projects' work continuing.
- AC11 — While several projects are being worked on, exactly one daemon serves them, no second daemon runs for any project, and the engine keeps its synchronous execution model; the documented guarantees for the event stream, contract versioning, structured errors, interruption and preemption still hold.
- AC12 — A step that fails inside one project leaves the daemon serving, leaves other projects' work continuing to completion, and records the failure against the failing project only.

### 5. Proof in the repository checks and the real daemon
- R13 — The declared daemon end-to-end scenario whose behaviour this change touches keeps its previous outcome in the real daemon: the daemon works on a project's task, owner messages are taken up in order after the single step in progress and before the next, and the task then resumes from the step it reached to completion.
- R14 — The repository's own proofs of the new behaviour are deterministic and independent of the order in which they run, each starting from fully reset state, and they fail when parallel progress is missing, the limit is exceeded or ignored, a project's own steps overlap or lose their order, a message, question or interruption of one project reaches another project, or a failure in one project stops the daemon or another project.
- AC13 — The declared daemon end-to-end scenario this change touches passes in the real daemon with its previous outcome: the task is worked on, two owner messages are taken up in order after one step and before the next, both answers are distinct and neither is merged, and the task resumes from the step it reached to completion.
- AC14 — The repository's checks are green, and the new proofs fail when a long step in one project delays another project, when the configured limit is exceeded or ignored, when one project's steps overlap or lose their order, when an owner message, a question or an interruption of one project reaches another project, or when a failure in one project stops the daemon or another project.

## End-to-end Scope

—

## Scope Boundaries

- Working on each project independently inside the one daemon, so independent projects progress at the same time
- Preserving everything inside a project exactly as it is today: sequential steps, one task or operation at a time, strict ordering, step-level interruption by owner messages, agent questions and request interruption, each confined to its own project
- A configurable number of projects worked on simultaneously, with a sensible default, honoured and refused clearly when unusable
- Isolation of waits and failures: a project waiting on an answer, a human gate, a paused task, a stopped release or a blocked task, and a project whose step fails, never hold back or stop other projects or the daemon
- Staying one daemon serving all projects with an engine that keeps its synchronous execution model, without a daemon per project
- Proof by the repository's own tests of parallel progress, the concurrency limit, failure isolation and the preserved intra-project behaviour, plus the one declared daemon end-to-end scenario whose behaviour this change touches
- Sending client operations, owner messages and interruptions to the project they address, serving of global operations (project list, status, project selection, sessions) and attribution of the event stream to projects — owned by the supervisor task of this release
- Making concurrent project work safe on the shared durable store: the required minimum version of the store engine and its check at start and in the health check, the documented installation requirement, images with a pinned freshly built store engine, storage use that is never shared between projects, short transactions with a busy timeout, schema preparation before projects are worked on in parallel and a single owner of space reclamation — separate tasks of this release
- Updating the documented ordering and concurrency semantics of the daemon API contract, or any other documentation — a separate review-only task of this release
- New end-to-end scenarios proving that two projects work in parallel, and the release-level proof that the store engine version check works — the final task of this release
- Rewriting the engine onto an asynchronous execution model, or starting a separate daemon for each project
- Rewriting Forgel Code, the SDK, the Telegram bot or the web interface — separate future releases
- Changing any rule of a project beyond keeping it: task order, planning, review, QA, release rules, human gates, question semantics, preemption semantics

## Risks

- The documented ordering and concurrency semantics of the daemon API contract still describe one operation at a time in a single sequence; until the documentation task of this release lands, the implemented behaviour and the documented contract disagree.
- Parts of the daemon's behaviour today assume all background work happens in one single sequence — the owner-message checkpoint, the scope of a question, the identity of a running request, progress reporting of a running step, and the daemon's responsiveness to new requests between its own steps; if that assumption is not carried into per-project work, step-level interruption, questions, interruption or progress reporting can silently break.
- Concurrent project work writes to shared durable storage and shared control state; without the storage task of this release, concurrent projects put that storage at risk.
- Proofs of parallelism can become timing-dependent and flaky; a proof that waits or measures elapsed time would break the binding end-to-end rules and could pass while the product still blocks.
- One project's slow step no longer blocks others, but shared machine resources and any shared external service can still slow several projects down at once; the guarantee is about blocking, not about speed, and a high limit can overload the machine.
- Existing end-to-end gates of the repository drive the daemon's work cycle with one project; if the meaning of that cycle changes for parallel work, gates outside the one declared here can break.
- A project waiting on a human answer or on a paused task could occupy one of the configured places and starve others if waiting projects counted as active.
- Anything that relies on today's cross-project ordering — a client, a script or a caller expecting one project to wait for another — sees a change: the relative order between projects is no longer defined.

## Open Questions

- None.

## Assumptions

- The sensible default for projects worked on simultaneously is four; the owner may configure any positive whole number, and a value of one restores the one-project-at-a-time behaviour of today.
- A project occupies one of the configured places only while it has work actually in progress; a project that is waiting — for an owner answer, a human decision, a resumed task, a resumed release or an unblocked task — does not occupy a place.
- The waiting states meant here are the ones that exist per project today: a pending owner answer to an agent question, a human decision at a staging gate, a paused task, a release the owner stopped and a blocked task.
- Safe concurrent use of the shared durable store — storage use never shared between projects, schema preparation finished before projects are worked on in parallel, and a single owner of space reclamation — is delivered by another task of the same release and is assumed in place.
- Sending client operations, owner messages and interruptions to the project they address, serving global operations and attributing the event stream to projects belong to the supervisor task of the same release; this task keeps the per-project side of those guarantees and does not define that routing.
- The documented ordering and concurrency semantics of the daemon API contract are updated by a separate review-only task of the same release; until it lands, the documented text still describes the earlier one-operation-at-a-time behaviour.
- New end-to-end scenarios that prove two projects work in parallel belong to the final task of this release; this task proves parallel progress by the repository's own proofs and declares only the existing declared daemon scenario whose behaviour it changes.
- A project's work may resume on a different underlying worker after an idle period without changing the outcome the project records.
- The declared end-to-end scenario runs the real daemon with the project's offline deterministic stand-in for the external model service, so no network or external service is involved.

## Related Documents

- docs/daemon-api.md
- FORGEL.md
- AGENTS.md
- environment.yaml
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification for the per-project worker task of the parallel-projects release.
- 1.1.0 — requirements and acceptance grouped into five work packages of at most four acceptance criteria each; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — every work package carries its title.
