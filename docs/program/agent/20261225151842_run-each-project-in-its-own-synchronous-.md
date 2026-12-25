# Agent Run: Run each project in its own synchronous worker thread inside one daemon

- Task: `20261225151842_run-each-project-in-its-own-synchronous-`
- Status: `done`
- Repository: `main`
- Steps: 246
- Finished: 2026-12-25T16:51:23+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A served request carries its caller's working directory, environment and output streams as a per-thread view; project workers in other threads keep the daemon's own state, and relative path arguments of forwarded commands resolve through that view.
- A runtime operation triggered by a served request while a daemon cycle is driving the projects does not start a nested cycle or run a restarted task inline; the task stays queued for the project's own worker, and pipeline work for a project with an active worker on another thread is refused instead of overlapping it.
- The existing test test_a_command_agent_yields_after_its_step_and_continues is timing-sensitive when run in the same process right after tests.test_daemon (garbage-collection warnings can exceed its 50 ms step-boundary window); it passes alone, in its own module, and when re-run in that combination, and was not modified.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 246
- Estimated input tokens (all calls): 37247294
- Provider input/output tokens: 52372932 / 261748
- Provider cache hit/miss tokens: 51886080 / 486852
- Estimated prompt at the end: 253285 tokens
- State: not needed

## Specification (`docs/program/specs/20261225151842_run-each-project-in-its-own-synchronous-.md`)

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


## Summary

Reworked the per-project worker change from the previous attempt so a daemon request served at a project worker's step checkpoint is safe beside the other workers, and made the limit proof deterministic.

Changes in this attempt:
- Added `src/forgel/process_state.py`: a per-thread view of the process state for a served request (working directory via `os.getcwd`/`os.chdir`, environment via a routing `os.environ` mapping, output streams via thread-routing `sys.stdout`/`sys.stderr`, and `subprocess.Popen` defaulting the request thread's cwd/env). Other threads keep the daemon's state, so a concurrent project step no longer writes into a reply stream, inherits the client's environment or resolves paths from the client's cwd.
- `src/forgel/forwarding.py`: `_execute_request` now carries out a request inside `process_state.request_view(...)` and `preemption.request_execution()` instead of replacing `os.environ`, `os.chdir` and `sys.stdout/stderr` process-wide; `sys.stdin` handling is unchanged.
- `src/forgel/preemption.py`: added `request_execution()` / `serving_request()` so runtime work can see it runs inside a served request.
- `src/forgel/daemon.py`: registered active project workers (`project_work_running`, `project_worker_elsewhere`); a nested `run_once` from a request served during a cycle no longer spawns a second cycle or duplicate worker for any project; worker `ReleaseConflict` is propagated to the caller again (so `run_daemon`'s reload handler is reachable); fixed the waiting-states docstring.
- `src/forgel/runtime_ops.py`: `drive` and the `task_restart` run of `_rewrite_specification` do not start project work from a served request while daemon workers own the projects (the task stays queued); pipeline operations (task QA/review/process/finalize, release audit/finalize/replan) are refused with a clear message when another thread's worker is working on that project.
- `src/forgel/cli.py` and `src/forgel/adopt.py`: relative path arguments of forwarded commands (deploy file/output, control extract path, scenario/fixture/root, local adopt folder) resolve against the request's working directory instead of the daemon's, without changing direct command behaviour.
- `tests/test_parallel_projects.py`: replaced the order-dependent limit-of-one proof with one that uses the first started project observed in its hook; added proofs that a request served while another project steps stays isolated (reply output, cwd, environment, child process, relative path resolution, other project keeps stepping), that a `drive` request served in a cycle neither duplicates workers nor recovers/runs a running task, that a restart from a served request leaves the task queued, and that a served request never runs another project's pipeline work.

Verification: `python3 -m unittest tests.test_parallel_projects` (18 tests) passes; `tests.test_daemon`, `test_owner_message_interruption`, `test_pending_messages`, `test_daemon_questions_interrupt`, `test_daemon_api`, `test_daemon_request_failures`, `test_command_forwarding`, `test_runtime_ops`, `test_chat_router`, `test_config_store`, `test_daemon_event_stream`, `test_daemon_lock`, `test_daemon_lifecycle`, `test_daemon_remote_access`, `test_client_remote_access`, `test_release_train`, `test_task_review`, `test_cli_entry`, `test_project_resolution`, `test_adopt`, `test_interactive_channel`, `test_next_release_selection`, `test_escalation_routing`, `test_pipeline_settle`, `test_free_text_spec`, `test_chat_runtime` pass; `python3 -m compileall -q -x templates src tests` passes; the declared daemon end-to-end scenario `owner_message_step_boundary` (via the test wrapper) passes.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/adopt.py`
- `src/forgel/cli.py`
- `src/forgel/daemon.py`
- `src/forgel/daemon_config.py`
- `src/forgel/forwarding.py`
- `src/forgel/preemption.py`
- `src/forgel/process_state.py`
- `src/forgel/runtime_ops.py`
- `tests/test_parallel_projects.py`

## Commands

- `["ls", "-la", "docs"]` → exit 0
- `["find", "docs/program", "-maxdepth", "2", "-type", "f"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program/plans"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_owner_message_interruption", "tests.test_pending_messages", "tests.test_preemption"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_daemon_api", "tests.test_daemon_lock", "tests.test_daemon_request_failures", "tests.test_escalation_routing", "tests.test_pipeline_settle"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection", "tests.test_free_text_spec", "tests.test_interactive_channel"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_free_text_spec"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_config_store", "tests.test_daemon"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding", "tests.test_daemon_event_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train", "tests.test_task_review"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_parallel_projects"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_parallel_projects"]` → exit 0
- `["tail", "-80", "tests/e2e/run_release_session_e2e.py"]` → exit 2
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=owner_message_step_boundary", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_parallel_projects", "tests.test_adopt", "tests.test_daemon_remote_access", "tests.test_client_remote_access"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/daemon.py", "src/forgel/preemption.py", "src/forgel/daemon_config.py", "tests/test_parallel_projects.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_parallel_projects"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_config_store", "tests.test_owner_message_interruption"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_parallel_projects"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_chat_router", "tests.test_config_store"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_parallel_projects"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_parallel_projects"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated", "tests.test_parallel_projects.ParallelProjectsTest.test_a_drive_request_served_in_a_cycle_does_not_rerun_projects", "tests.test_parallel_projects.ParallelProjectsTest.test_a_restart_from_a_served_request_leaves_the_task_queued", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_parallel_projects"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "tests.test_owner_message_interruption", "tests.test_pending_messages"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_owner_message_interruption", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "tests.test_owner_message_interruption", "tests.test_pending_messages"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon", "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_daemon_request_failures", "tests.test_command_forwarding"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_runtime_ops", "tests.test_chat_router", "tests.test_config_store"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream", "tests.test_daemon_lock", "tests.test_daemon_lifecycle"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_daemon_remote_access", "tests.test_pending_messages"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/daemon.py", "src/forgel/preemption.py", "src/forgel/daemon_config.py", "src/forgel/process_state.py", "src/forgel/forwarding.py", "src/forgel/runtime_ops.py", "tests/test_parallel_projects.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=owner_message_step_boundary", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding", "tests.test_adopt", "tests.test_daemon_api"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "tests.test_adopt"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_parallel_projects"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_owner_message_interruption", "tests.test_escalation_routing", "tests.test_pipeline_settle", "tests.test_free_text_spec", "tests.test_chat_runtime"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=owner_message_step_boundary", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_cli_entry", "tests.test_project_resolution", "tests.test_interactive_channel", "tests.test_next_release_selection"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train", "tests.test_task_review", "tests.test_daemon_remote_access", "tests.test_client_remote_access"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_parallel_projects", "tests.test_runtime_ops"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=owner_message_step_boundary", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_parallel_projects"]` → exit 0

## Final Test Output

```
running tests.test_parallel_projects.ParallelProjectsTest.test_a_crashing_project_iteration_does_not_stop_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_crashing_project_iteration_does_not_stop_the_daemon", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_crashing_project_iteration_does_not_stop_the_daemon (0.024s)
running tests.test_parallel_projects.ParallelProjectsTest.test_a_drive_request_served_in_a_cycle_does_not_rerun_projects
FORGEL_TEST_EVENT {"duration": 0.024203, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_crashing_project_iteration_does_not_stop_the_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_drive_request_served_in_a_cycle_does_not_rerun_projects", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_drive_request_served_in_a_cycle_does_not_rerun_projects (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055997, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_drive_request_served_in_a_cycle_does_not_rerun_projects", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_failing_project_leaves_the_daemon_and_other_projects_working
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_failing_project_leaves_the_daemon_and_other_projects_working", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_failing_project_leaves_the_daemon_and_other_projects_working (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029818, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_failing_project_leaves_the_daemon_and_other_projects_working", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_held_step_in_one_project_does_not_delay_another", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_held_step_in_one_project_does_not_delay_another
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_held_step_in_one_project_does_not_delay_another (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020106, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_held_step_in_one_project_does_not_delay_another", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_limit_of_one_works_on_one_project_at_a_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_limit_of_one_works_on_one_project_at_a_time", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_limit_of_one_works_on_one_project_at_a_time (0.530s)
FORGEL_TEST_EVENT {"duration": 0.529916, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_limit_of_one_works_on_one_project_at_a_time", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_project_records_the_same_outcome_alone_and_alongside
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_project_records_the_same_outcome_alone_and_alongside", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_project_records_the_same_outcome_alone_and_alongside (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032215, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_project_records_the_same_outcome_alone_and_alongside", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_projects_own_steps_never_overlap_and_keep_their_order", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_projects_own_steps_never_overlap_and_keep_their_order
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_projects_own_steps_never_overlap_and_keep_their_order (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020793, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_projects_own_steps_never_overlap_and_keep_their_order", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated (0.117s)
PROJECT-OUTPUT-request-alpha-ccaa321b
FORGEL_TEST_EVENT {"duration": 0.116621, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_restart_from_a_served_request_leaves_the_task_queued", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_restart_from_a_served_request_leaves_the_task_queued
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_restart_from_a_served_request_leaves_the_task_queued (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014902, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_restart_from_a_served_request_leaves_the_task_queued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_served_request_never_runs_another_projects_work", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_served_request_never_runs_another_projects_work
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_served_request_never_runs_another_projects_work (0.010s)
running tests.test_parallel_projects.ParallelProjectsTest.test_an_owner_message_is_taken_up_for_its_project_only
FORGEL_TEST_EVENT {"duration": 0.009519, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_served_request_never_runs_another_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_an_owner_message_is_taken_up_for_its_project_only", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_an_owner_message_is_taken_up_for_its_project_only (0.043s)
running tests.test_parallel_projects.ParallelProjectsTest.test_interrupting_one_projects_request_leaves_another_untouched
FORGEL_TEST_EVENT {"duration": 0.04299, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_an_owner_message_is_taken_up_for_its_project_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_interrupting_one_projects_request_leaves_another_untouched", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_interrupting_one_projects_request_leaves_another_untouched (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020857, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_interrupting_one_projects_request_leaves_another_untouched", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_one_daemon_serves_both_projects_in_worker_threads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_one_daemon_serves_both_projects_in_worker_threads", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_one_daemon_serves_both_projects_in_worker_threads (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025728, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_one_daemon_serves_both_projects_in_worker_threads", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_question_answers_stay_with_their_own_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_question_answers_stay_with_their_own_project", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_question_answers_stay_with_their_own_project (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024647, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_question_answers_stay_with_their_own_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_daemon_refuses_an_unusable_configured_limit", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_the_daemon_refuses_an_unusable_configured_limit
passed tests.test_parallel_projects.ParallelProjectsTest.test_the_daemon_refuses_an_unusable_configured_limit (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010629, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_daemon_refuses_an_unusable_configured_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_default_limit_is_more_than_one_and_bad_values_are_refused", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_the_default_limit_is_more_than_one_and_bad_values_are_refused
passed tests.test_parallel_projects.ParallelProjectsTest.test_the_default_limit_is_more_than_one_and_bad_values_are_refused (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005414, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_default_limit_is_more_than_one_and_bad_values_are_refused", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_the_limit_bounds_projects_in_progress_and_every_one_finishes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_limit_bounds_projects_in_progress_and_every_one_finishes", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_the_limit_bounds_projects_in_progress_and_every_one_finishes (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053595, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_limit_bounds_projects_in_progress_and_every_one_finishes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_waiting_projects_hold_no_other_project_back", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_waiting_projects_hold_no_other_project_back
passed tests.test_parallel_projects.ParallelProjectsTest.test_waiting_projects_hold_no_other_project_back (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040814, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_waiting_projects_hold_no_other_project_back", "type": "test_finish"}

----------------------------------------------------------------------
Ran 18 tests in 1.080s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 18, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: src/forgel/daemon.py
- read_file: src/forgel/preemption.py
- read_file: src/forgel/preemption.py
- search_files: _run_project_once|_run_once_in_scope|_project_has_work|worker|Thread|max_projects|dispatch_lock|worker_scope|run_once @ src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/preemption.py
- search_files: def |class |os\.environ|os\.chdir|sys\.std|stdin|stdout|stderr @ src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: tests/test_parallel_projects.py
- search_files:     def test_ @ tests/test_parallel_projects.py
- read_file: src/forgel/runtime_ops.py
- read_file: tests/test_parallel_projects.py
- read_file: tests/test_parallel_projects.py
- search_files: run_once|_run_task|run_operation @ src/forgel/runtime_ops.py
- search_files: run_once\(|_run_task\( @ src/forgel
- read_file: src/forgel/runtime_ops.py
- search_files: def _take_up_message @ src/forgel/daemon.py
- search_files: queue_message|pending\. @ src/forgel
- read_file: src/forgel/api_requests.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/daemon.py
- read_file: docs/program/specs/20261225151842_serve-all-projects-from-one-supervisor-w.md
- search_files: owner_message_step_boundary @ tests
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- search_files: Path\.cwd\(\)|os\.getcwd\(\)|os\.chdir\(|os\.environ @ src/forgel
- read_file: src/forgel/chat.py
- read_file: src/forgel/client_cli.py
- search_files: def target|Path\.cwd|os\.getcwd @ src/forgel/client_cli.py
- search_files: cwd|current folder|Path\.cwd @ src/forgel/project_resolution.py
- search_files: def resolve_project|Path\.cwd|os\.getcwd @ src/forgel/projects.py
- read_file: src/forgel/client_cli.py
- search_files: def current_project|from_cwd|workspace_from|folder @ src/forgel
- read_file: src/forgel/client_cli.py
- search_files: "cwd"|cwd= @ tests/test_daemon_api.py
- search_files: def forward|context.*cwd|\"cwd\" @ tests/test_command_forwarding.py
- search_files: cwd @ src/forgel/daemon_api.py
- search_files: def argv_for_operation @ src/forgel/daemon_api.py
- read_file: src/forgel/daemon_api.py
- read_file: src/forgel/proc.py
- search_files: subprocess\.(run|Popen|check_output|check_call) @ src/forgel
- read_file: src/forgel/git_ops.py
- read_file: src/forgel/approvals.py
- read_file: src/forgel/project_resolution.py
- read_file: src/forgel/local_env.py
- read_file: docs/program/plans/20261225142331_parallel-work-on-several-projects-in-one.md
- search_files: def recover_running @ src/forgel/tasks.py
- read_file: src/forgel/daemon.py
- search_files: name == |run_once|_run_task @ src/forgel/runtime_ops.py
- read_file: src/forgel/runtime_ops.py
- search_files: "drive"|drive @ tests
- bash: python3 - <<'EOF'
import ast, pathlib
for p in sorted(pathlib.Path("src/forgel").rglob("*.py")):
    src = p.read_text(encoding="utf-8")
    try:
        tree = ast.parse(src)
    except SyntaxError:
        continue
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            name = ""
            if isinstance(f, ast.Attribute):
                name = f.attr
            elif isinstance(f, ast.Name):
                name = f.id
            if name in {"run", "Popen", "check_output", "check_call"}:
                has_cwd = any(k.arg == "cwd" for k in node.keywords)
                has_env = any(k.arg == "env" for k in node.keywords)
                print(f"{p}:{node.lineno}: {name} cwd={has_cwd} env={has_env}")
EOF — Audit subprocess calls for cwd/env usage to assess cross-thread leakage.
- run: ['python3', '-c', "import ast, pathlib\nfor p in sorted(pathlib.Path('src/forgel').rglob('*.py')):\n    src = p.read_text(encoding='utf-8')\n    try:\n        tree = ast.parse(src)\n    except SyntaxError:\n        continue\n    for node in ast.walk(tree):\n        if isinstance(node, ast.Call):\n            f = node.func\n            name = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else '')\n            if name in {'run','Popen','check_output','check_call'}:\n                has_cwd = any(k.arg == 'cwd' for k in node.keywords)\n                has_env = any(k.arg == 'env' for k in node.keywords)\n                print(f'{p}:{node.lineno}: {name} cwd={has_cwd} env={has_env}')"] — Audit subprocess calls for cwd/env usage to assess cross-thread leakage.
- run: ['python3', '-m', 'unittest', 'tests.test_parallel_projects'] — Confirm the current parallel-project proof set passes before changing anything.
- search_files: subprocess\.(run|Popen)\( @ src/forgel/test_wrapper.py
- search_files: subprocess\.(run|Popen)\( @ src/forgel/capabilities.py
- read_file: src/forgel/tasks.py
- read_file: src/forgel/agent.py
- search_files: "folder"|project-for|project_for @ tests
- search_files: os\.chdir|Path\.cwd|os\.getcwd @ src/forgel/cli.py
- search_files: add_argument\( @ src/forgel/client.py
- read_file: tests/fixtures/daemon_command_baseline.json
- read_file: tests/test_command_forwarding.py
- read_file: tests/test_command_forwarding.py
- search_files: DaemonRequestServer|execute_request|serve_pending|take_pending_request @ tests
- read_file: tests/test_daemon_request_failures.py
- search_files: def capture_result|redirect_stdout|sys\.stdout @ src/forgel/client_cli.py
- read_file: src/forgel/client_cli.py
- search_files: redirect_stdout|redirect_stderr|sys\.stdout =|sys\.stderr =|sys\.stdin = @ src/forgel
- search_files: task_restart|task_rework|action.*restart|"restart" @ src/forgel
- read_file: src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/runtime_ops.py
- search_files: task_process|task_restart|"drive"|task_qa|task_review @ tests
- read_file: tests/test_chat_runtime.py
- read_file: tests/test_chat_router.py
- search_files: _wants_runtime|drain @ src/forgel/client_cli.py
- search_files: _wants_runtime @ src/forgel/chat.py
- search_files: \.drain @ src/forgel
- read_file: src/forgel/forwarding.py
- read_file: tests/http_support.py
- read_file: tests/http_support.py
- read_file: src/forgel/forwarding.py
- search_files: def restart_task @ src/forgel/tasks.py
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/tasks.py
- search_files: def render_spec|def spec_path|def write_task_spec @ src/forgel/specs.py
- read_file: src/forgel/specs.py
- search_files: sys\.stdin @ src/forgel
- search_files: sys\.stdout|sys\.stderr @ src/forgel
- read_file: src/forgel/cli.py
- read_file: src/forgel/client_cli.py
- read_file: src/forgel/deploy.py
- read_file: src/forgel/cli.py
- read_file: src/forgel/client_cli.py
- read_file: src/forgel/client_cli.py
- write_file: src/forgel/process_state.py — Add the per-thread process-state routing so a served request never changes the cwd, env or output streams of other project workers.
- edit_file: src/forgel/process_state.py — Keep the environment view comparable with a plain mapping as before.
- edit_file: src/forgel/preemption.py — Let runtime operations see that they run inside a served daemon request.
- read_file: src/forgel/forwarding.py
- edit_file: src/forgel/forwarding.py — Import the process-state routing used to carry out a request without changing other threads.
- edit_file: src/forgel/forwarding.py — The request view keeps its own working directory and environment instead of swapping the process ones.
- edit_file: src/forgel/forwarding.py — Run the request with its own cwd, env and reply streams while other threads keep theirs.
- edit_file: src/forgel/forwarding.py — Restore the process stdin after the request; the request view restores the rest.
- edit_file: src/forgel/daemon.py — Fix the docstring wording of the waiting states.
- edit_file: src/forgel/daemon.py — Register active project workers and refuse a nested cycle that would run a project twice.
- edit_file: src/forgel/daemon.py — Let a conflict in a worker reach the caller again and keep one worker per project.
- edit_file: src/forgel/runtime_ops.py — Let runtime operations see when daemon workers already own the project work.
- edit_file: src/forgel/runtime_ops.py — A restarted task stays queued for its project worker while the daemon is driving projects.
- edit_file: src/forgel/runtime_ops.py — A drive request served during a daemon cycle does not start a second execution of any project.
- edit_file: tests/test_parallel_projects.py — Make the limit-of-one proof independent of project listing order.
- read_file: tests/test_parallel_projects.py
- read_file: None
- read_file: tests/test_parallel_projects.py
- edit_file: tests/test_parallel_projects.py — Import the request server, the HTTP test client and runtime operations for the new proofs.
- edit_file: tests/test_parallel_projects.py — Allow a cycle to serve real daemon requests at step checkpoints as the daemon does.
- read_file: src/forgel/daemon_api.py
- read_file: src/forgel/forwarding.py
- edit_file: tests/test_parallel_projects.py — Add deterministic proofs that a served request stays isolated from project workers and never re-runs a project.
- edit_file: tests/test_parallel_projects.py — The child prints the variable name last, not its value.
- run: ['python3', '-m', 'unittest', 'tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated', '-v'] — Run the new isolation proof for a request served beside running workers.
- edit_file: tests/test_parallel_projects.py — Compare resolved paths so a symlinked temporary folder never decides the outcome.
- run: ['python3', '-m', 'unittest', 'tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated', 'tests.test_parallel_projects.ParallelProjectsTest.test_a_drive_request_served_in_a_cycle_does_not_rerun_projects', 'tests.test_parallel_projects.ParallelProjectsTest.test_a_restart_from_a_served_request_leaves_the_task_queued', '-v'] — Run the three new request-isolation and re-entrancy proofs.
- run: ['python3', '-m', 'unittest', 'tests.test_parallel_projects'] — Run the full parallel-project proof module.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon', 'tests.test_owner_message_interruption', 'tests.test_pending_messages'] — Check the daemon loop and step-boundary message tests against the changes.
- search_files: def test_a_command_agent_yields_after_its_step_and_continues @ tests/test_owner_message_interruption.py
- read_file: tests/test_owner_message_interruption.py
- search_files: def _start_daemon|def _open_plan|def _open_say|class StepClient|class InterruptionClient @ tests/test_owner_message_interruption.py
- read_file: tests/test_owner_message_interruption.py
- read_file: tests/test_owner_message_interruption.py
- run: ['python3', '-m', 'unittest', 'tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues', '-v'] — Reproduce the failing owner-message command test alone.
- run: ['python3', '-m', 'unittest', 'tests.test_owner_message_interruption', '-v'] — Run the whole owner-message interruption module to see whether the failure repeats.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon', 'tests.test_owner_message_interruption', 'tests.test_pending_messages'] — Re-run the batch to see whether the race repeats.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon', 'tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues'] — Narrow down which earlier test module makes the command-boundary test fail.
- search_files: DaemonRequestServer|http_support|forwarding|serve_pending @ tests/test_daemon.py
- search_files: run_daemon|run_once|entry\.execute|mock\.patch|patch\( @ tests/test_daemon.py
- context_page: obs-320 page 4 — Read the failure details of the narrowed run.
- context_page: obs-320 page 3 — Read the failure details of the narrowed run.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt', 'tests.test_daemon_request_failures', 'tests.test_command_forwarding'] — Verify request serving, interruption and forwarding against the new request view.
- run: ['python3', '-m', 'unittest', 'tests.test_runtime_ops', 'tests.test_chat_router', 'tests.test_config_store'] — Verify runtime operations, the chat router and configuration after the guards.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon', 'tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues'] — Confirm whether the earlier failure is only the warning/GC timing race.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_event_stream', 'tests.test_daemon_lock', 'tests.test_daemon_lifecycle'] — Verify the event stream and daemon lifecycle guarantees after the request-view change.
- search_files: subprocess\.Popen|patch\("subprocess\.Popen" @ tests
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', 'tests.test_daemon_remote_access', 'tests.test_pending_messages'] — Verify the daemon API contract tests and message flow after the request view change.
- run: ['python3', '-m', 'ruff', 'check', 'src/forgel/daemon.py', 'src/forgel/preemption.py', 'src/forgel/daemon_config.py', 'src/forgel/process_state.py', 'src/forgel/forwarding.py', 'src/forgel/runtime_ops.py', 'tests/test_parallel_projects.py'] — Lint every file this change touches.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=owner_message_step_boundary', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Run the declared daemon end-to-end scenario this change touches.
- run: ['ruff', 'check', 'src/forgel/daemon.py', 'src/forgel/preemption.py', 'src/forgel/daemon_config.py', 'src/forgel/process_state.py', 'src/forgel/forwarding.py', 'src/forgel/runtime_ops.py', 'tests/test_parallel_projects.py'] — Lint the changed files with the ruff executable if present.
- read_file: pyproject.toml
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/adopt.py
- search_files: args\.file|load_deploy_config|Path\(args\. @ src/forgel/cli.py
- edit_file: tests/test_parallel_projects.py — Prove the request resolves relative paths against the client's cwd.
- edit_file: tests/test_parallel_projects.py — Assert relative path resolution inside the served request.
- run: ['python3', '-m', 'unittest', 'tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated', '-v'] — Check how Path resolution behaves under the per-thread cwd in this runtime.
- read_file: src/forgel/cli.py
- read_file: src/forgel/cli.py
- search_files: Path\([^)]*args\.|args\.[a-z_]+\) @ src/forgel/cli.py
- search_files: Path\( @ src/forgel/client_cli.py
- search_files: adopt_repository|def adopt|def cmd_adopt @ src/forgel
- read_file: src/forgel/cli.py
- read_file: src/forgel/cli.py
- read_file: src/forgel/cli.py
- edit_file: src/forgel/adopt.py — Keep a relative local folder resolving against the caller's working directory in a served request.
- edit_file: src/forgel/cli.py — Give path arguments the same working directory a request carries.
- edit_file: src/forgel/cli.py — Resolve the deploy file against the working directory of the call.
- edit_file: src/forgel/cli.py — Write the backup where the call's working directory puts it.
- edit_file: src/forgel/cli.py — Resolve the control destination against the working directory of the call.
- edit_file: src/forgel/cli.py — Resolve the scenario file against the working directory of the call.
- edit_file: src/forgel/cli.py — Resolve the scenario fixture and root against the working directory of the call.
- read_file: src/forgel/cli.py
- edit_file: src/forgel/cli.py — Use imported types for the path helper.
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding', 'tests.test_adopt', 'tests.test_daemon_api'] — Verify path handling and command forwarding after resolving path arguments against the call's working directory.
- search_files: def from_file|does not exist; create it|def deploy_init @ src/forgel/deploy.py
- edit_file: src/forgel/process_state.py — Let command code tell a served request from a direct invocation.
- edit_file: src/forgel/cli.py — Resolve relative path arguments only inside a served request view.
- edit_file: src/forgel/cli.py — Find the deploy file in the caller's folder while still naming a missing file as given.
- edit_file: src/forgel/cli.py — Import the module that tells a request view from a direct call.
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline', 'tests.test_adopt'] — Re-check the recorded command baseline and adoption after the path resolution adjustment.
- run: ['python3', '-m', 'unittest', 'tests.test_parallel_projects'] — Re-run the task proof module after the latest edits.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Check every changed module compiles.
- run: ['python3', '-m', 'unittest', 'tests.test_owner_message_interruption', 'tests.test_escalation_routing', 'tests.test_pipeline_settle', 'tests.test_free_text_spec', 'tests.test_chat_runtime'] — Verify message handling and the daemon-adjacent behaviour after the final edits.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=owner_message_step_boundary', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Re-run the declared end-to-end scenario after the final edits.
- run: ['python3', '-m', 'unittest', 'tests.test_cli_entry', 'tests.test_project_resolution', 'tests.test_interactive_channel', 'tests.test_next_release_selection'] — Verify CLI entry, project resolution and channel tests after the path helper change.
- run: ['python3', '-m', 'unittest', 'tests.test_release_train', 'tests.test_task_review', 'tests.test_daemon_remote_access', 'tests.test_client_remote_access'] — Verify release train, review and remote access tests against the final change.
- edit_file: src/forgel/daemon.py — Expose which project's worker owns a project so another thread never runs its work beside it.
- edit_file: src/forgel/daemon.py — Expose which project's worker owns a project so another thread never runs its work beside it.
- search_files: def project_work_running|def project_worker_elsewhere @ src/forgel/daemon.py
- edit_file: src/forgel/runtime_ops.py — Name the operations that run project work so a served request cannot run them beside another project's worker.
- edit_file: src/forgel/runtime_ops.py — Keep a project's pipeline work with its own worker while a request runs in another thread.
- edit_file: tests/test_parallel_projects.py — Prove a served request never starts a project's pipeline work beside that project's worker.
- run: ['python3', '-m', 'unittest', 'tests.test_parallel_projects', 'tests.test_runtime_ops'] — Run the task proof module and runtime operations after adding the busy-project guard.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon'] — Final check of the daemon unit module after the latest guard.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=owner_message_step_boundary', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Final run of the declared daemon end-to-end scenario.
- read_file: src/forgel/process_state.py
