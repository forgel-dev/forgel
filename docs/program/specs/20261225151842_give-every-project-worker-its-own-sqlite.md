# Task Spec: Give every project worker its own SQLite connection with short transactions and a single checkpointer

## Document Information

| Field | Value |
|-------|-------|
| Feature | Give every project worker its own SQLite connection with short transactions and a single checkpointer |
| Project | — |
| Task | `20261225151842_give-every-project-worker-its-own-sqlite` |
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

The engine keeps one long-lived database session for the project ledger and opens per-project conversation stores ad hoc, while all work runs in one loop. As soon as several projects are worked on from different worker threads inside one daemon, a storage session can be used by a thread that did not open it, writes can stay open across long-running steps and block other writers, store upgrades can race the start of work, housekeeping that consolidates a store's transient write log can run from several places against the same store at once, and the single-daemon claim can be touched from project threads. That concurrent write-and-consolidation pattern is exactly the path on which a write-ahead-log database can have its pages overwritten.

**Outcome:** Storage is safe to drive from several threads at once: every thread that works with a project's stored state has its own storage session and no session is ever used across threads; every write finishes before the thread starts anything long-running and waits a bounded time instead of failing at once when another writer is busy; a store created by an earlier version is upgraded once, before any worker starts work on it; consolidation of a store's write log is performed by one designated maintainer and never races another; the single-daemon claim stays with the supervising layer and is never contended by project work; and every previously existing storage guarantee and existing check keeps holding unchanged.

## Product Intent

Forgel must run several independent projects in parallel inside one daemon without any project's storage endangering another's: the same ledger and per-project stores remain the single durable record of work, but how sessions, writes, upgrades, write-log consolidation and the daemon claim are owned is what makes concurrent project work safe on the database library version the release requires.

## User Experience

An owner running several projects at once sees each project's history, stages, generations, decisions and sessions stay correct and readable while projects progress at the same moment; a second daemon still cannot take the same project home; a store written by an earlier version opens and is upgraded once without errors; and no project's history is damaged by another project's write or by storage housekeeping.

## Roadmap

—

## Goals

- Make project storage safe when several threads work on several projects in one daemon.
- Guarantee that no storage session crosses thread boundaries.
- Guarantee that writes never hold another writer longer than a short write and never fail on a transient lock.
- Guarantee that store upgrade completes before any worker thread starts.
- Guarantee that consolidation of a store's write log is done by one maintainer and never races another.
- Keep the single-daemon claim with the supervising layer.
- Preserve every existing storage guarantee and every existing check.

## Non-Goals

- Per-project worker threads and the supervisor that routes client operations, owner messages and interruptions to a project's thread.
- The database library version floor itself — the start-up and diagnostic version check, the pinned source build in the container images and the installation requirement text — delivered by the preceding task of this release.
- Documented ordering and concurrency semantics for clients; those belong to the API contract task of this release.
- Rewriting the engine into an asynchronous model.
- Starting a separate daemon per project.
- New end-to-end scenarios for parallel projects; those belong to the final task of this release.
- Any change to Forgel Code, the SDK, the Telegram bot or the web interface.
- New storage features, new query capabilities or changes to the meaning of stored records.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The engine may be changed where that is required to achieve the goal. | D-121 / D-141 (owner message allowing engine changes) |
| — | The daemon lock survives long calls: a failed heartbeat renewal is retried instead of stopping the heartbeat, and the stale window is twenty minutes. | D-127, FORGEL.md |

## Functional Requirements

- **FR-1**: 0: Every thread that works with a project's stored state uses its own storage session, and a session opened by one thread is never used by another thread.
- **FR-2**: 1: Concurrent work from several threads succeeds against one project store and across several project stores opened at the same time: all reads and writes complete, and no thread fails because a session belongs to another thread.
- **FR-3**: 2: After concurrent activity from several threads, stored data is intact: every stored record is readable and each store remains internally consistent.
- **FR-4**: 3: Read-only reporting access stays read-only from any thread: it never writes and never creates files beside a clean store.
- **FR-5**: 4: Every write finishes — either kept or discarded in full — before the thread starts anything long-running such as a model call, a command or a wait, so no write stays open across such work.
- **FR-6**: 5: A writer that meets another thread's write waits up to a bounded limit and then succeeds instead of failing at once with a lock error.
- **FR-7**: 6: A write that cannot proceed within that limit is reported as a clear storage error, and no record is silently lost or partly written.
- **FR-8**: 7: Upgrade and one-time preparation of a project store complete before any worker thread begins work on that store; a worker never performs an upgrade.
- **FR-9**: 8: A store created by an earlier version is upgraded once, and two starts at the same time neither fail nor produce conflicting upgrades.
- **FR-10**: 9: After the upgrade no worker observes missing stored structure, and the upgraded state survives a restart.
- **FR-11**: 10: Consolidating a project store's write log is done by one designated maintainer; worker threads never do it themselves, so two consolidations never run at the same time for one store.
- **FR-12**: 11: Consolidating the write log neither fails concurrent writes from other threads nor damages the store.
- **FR-13**: 12: Consolidation happens while the store stays in use, so the write log does not grow without bound while sessions stay open.
- **FR-14**: 13: Taking, renewing and releasing the single-daemon claim is done by the supervising layer; a project worker never takes, renews or releases it and never contends for it.
- **FR-15**: 14: Existing single-daemon guarantees are unchanged: one live daemon per project home, renewal running from its own thread, a failed renewal retried instead of stopping renewal, release when the daemon stops, and the twenty-minute stale window.
- **FR-16**: 15: With several projects active inside one daemon there is still exactly one daemon claim, owned by the supervising layer, and work in one thread never extends, drops or steals it.
- **FR-17**: 16: All previously existing storage guarantees hold unchanged: appending the same event twice returns the original event, events stay scoped by project and generation, generation and checkpoint updates behave as before, task acceptance decisions are still recorded in the decision log, and the session-to-project mapping behaves as before.
- **FR-18**: 17: No existing check is removed, skipped or weakened.

## User Stories

- As the owner of several projects in one daemon I want each project's stored history to stay intact while projects progress at the same time, so that parallel work cannot damage or block another project's records.
- As the operator of the engine I want a store written by an earlier version to be upgraded once before any work starts, so that an upgrade never races real work.
- As the operator of the engine I want the single-daemon claim to stay with the supervising layer, so that several active projects never weaken the guarantee that only one daemon owns a project home.

## Acceptance Criteria

- **AC-1**: 0: Concurrent work by several threads on the same store never fails because a session belongs to another thread, and each thread's work uses only its own session.
- **AC-2**: 1: Concurrent writes and reads from several threads against one store, and against several stores opened at once, all complete, are all visible afterwards, and each store remains internally consistent.
- **AC-3**: 2: Reporting access from any thread returns the same data as before and leaves the stored files unchanged.
- **AC-4**: 3: While one thread is inside a long-running step, another thread's write to the same store completes promptly instead of waiting for that step to end.
- **AC-5**: 4: A write blocked by another thread's write completes once that write ends instead of failing with a lock error.
- **AC-6**: 5: A write that cannot proceed within the bounded wait surfaces a clear storage error and leaves stored state unchanged.
- **AC-7**: 6: The upgrade is observed finished before the first worker step runs, and a worker is observed never to perform an upgrade.
- **AC-8**: 7: A store from an earlier version is upgraded once, and two starts at the same time neither fail nor conflict.
- **AC-9**: 8: After the upgrade every pre-existing record remains readable and the upgraded state persists across a restart.
- **AC-10**: 9: Under concurrent writes from several threads at most one consolidation of a store's write log runs at a time, and workers are observed not to run any.
- **AC-11**: 10: Writes issued by other threads while a consolidation runs all complete and the store remains internally consistent afterwards.
- **AC-12**: 11: With threads writing steadily and sessions kept open, consolidations are observed to run and the write log is reduced instead of growing without bound.
- **AC-13**: 12: Project work never touches the single-daemon claim, which is taken, renewed and released only by the supervising layer.
- **AC-14**: 13: Existing single-daemon behaviour still holds: one live claim holds the slot, a dead process does not, renewal works from its own thread and retries on failure, stopping releases the claim, and the stale window is twenty minutes.
- **AC-15**: 14: With several project stores active, exactly one daemon owns the project home and a second daemon start is refused while it lives.
- **AC-16**: 15: The existing unit checks of the engine pass unchanged, including the existing storage, conversation and daemon-claim behaviour.
- **AC-17**: 16: Event idempotency, generation scoping, checkpoint state, decision recording and session mapping behave as before when exercised from several threads.

## Work Packages

### 1. One storage session per thread
- 0: Every thread that works with a project's stored state uses its own storage session, and a session opened by one thread is never used by another thread.
- 1: Concurrent work from several threads succeeds against one project store and across several project stores opened at the same time: all reads and writes complete, and no thread fails because a session belongs to another thread.
- 2: After concurrent activity from several threads, stored data is intact: every stored record is readable and each store remains internally consistent.
- 3: Read-only reporting access stays read-only from any thread: it never writes and never creates files beside a clean store.
- 0: Concurrent work by several threads on the same store never fails because a session belongs to another thread, and each thread's work uses only its own session.
- 1: Concurrent writes and reads from several threads against one store, and against several stores opened at once, all complete, are all visible afterwards, and each store remains internally consistent.
- 2: Reporting access from any thread returns the same data as before and leaves the stored files unchanged.

### 2. Short writes and a bounded wait
- 4: Every write finishes — either kept or discarded in full — before the thread starts anything long-running such as a model call, a command or a wait, so no write stays open across such work.
- 5: A writer that meets another thread's write waits up to a bounded limit and then succeeds instead of failing at once with a lock error.
- 6: A write that cannot proceed within that limit is reported as a clear storage error, and no record is silently lost or partly written.
- 3: While one thread is inside a long-running step, another thread's write to the same store completes promptly instead of waiting for that step to end.
- 4: A write blocked by another thread's write completes once that write ends instead of failing with a lock error.
- 5: A write that cannot proceed within the bounded wait surfaces a clear storage error and leaves stored state unchanged.

### 3. Upgrade before any worker starts
- 7: Upgrade and one-time preparation of a project store complete before any worker thread begins work on that store; a worker never performs an upgrade.
- 8: A store created by an earlier version is upgraded once, and two starts at the same time neither fail nor produce conflicting upgrades.
- 9: After the upgrade no worker observes missing stored structure, and the upgraded state survives a restart.
- 6: The upgrade is observed finished before the first worker step runs, and a worker is observed never to perform an upgrade.
- 7: A store from an earlier version is upgraded once, and two starts at the same time neither fail nor conflict.
- 8: After the upgrade every pre-existing record remains readable and the upgraded state persists across a restart.

### 4. One maintainer for the store's write log
- 10: Consolidating a project store's write log is done by one designated maintainer; worker threads never do it themselves, so two consolidations never run at the same time for one store.
- 11: Consolidating the write log neither fails concurrent writes from other threads nor damages the store.
- 12: Consolidation happens while the store stays in use, so the write log does not grow without bound while sessions stay open.
- 9: Under concurrent writes from several threads at most one consolidation of a store's write log runs at a time, and workers are observed not to run any.
- 10: Writes issued by other threads while a consolidation runs all complete and the store remains internally consistent afterwards.
- 11: With threads writing steadily and sessions kept open, consolidations are observed to run and the write log is reduced instead of growing without bound.

### 5. Single-daemon claim stays with the supervising layer
- 13: Taking, renewing and releasing the single-daemon claim is done by the supervising layer; a project worker never takes, renews or releases it and never contends for it.
- 14: Existing single-daemon guarantees are unchanged: one live daemon per project home, renewal running from its own thread, a failed renewal retried instead of stopping renewal, release when the daemon stops, and the twenty-minute stale window.
- 15: With several projects active inside one daemon there is still exactly one daemon claim, owned by the supervising layer, and work in one thread never extends, drops or steals it.
- 12: Project work never touches the single-daemon claim, which is taken, renewed and released only by the supervising layer.
- 13: Existing single-daemon behaviour still holds: one live claim holds the slot, a dead process does not, renewal works from its own thread and retries on failure, stopping releases the claim, and the stale window is twenty minutes.
- 14: With several project stores active, exactly one daemon owns the project home and a second daemon start is refused while it lives.

### 6. Existing storage guarantees preserved
- 16: All previously existing storage guarantees hold unchanged: appending the same event twice returns the original event, events stay scoped by project and generation, generation and checkpoint updates behave as before, task acceptance decisions are still recorded in the decision log, and the session-to-project mapping behaves as before.
- 17: No existing check is removed, skipped or weakened.
- 15: The existing unit checks of the engine pass unchanged, including the existing storage, conversation and daemon-claim behaviour.
- 16: Event idempotency, generation scoping, checkpoint state, decision recording and session mapping behave as before when exercised from several threads.

## End-to-end Scope

—

## Scope Boundaries

- Per-thread ownership of storage sessions, so concurrent work on several projects cannot share one session.
- Writes that finish quickly and a bounded wait instead of an immediate failure when another writer is busy.
- Upgrade and one-time preparation of a project store completed before any worker thread begins work on it.
- One designated maintainer for consolidating a store's write log, never racing another consolidation.
- The single-daemon claim kept with the supervising layer and untouched by project work.
- Preserving every existing storage guarantee and every existing check unchanged.
- Proof of session ownership, write discipline, upgrade ordering, single maintainer and claim ownership at the unit level.
- Per-project worker threads and the supervisor that routes client operations, owner messages and interruptions to a project's thread.
- The database library version floor itself — the start-up and diagnostic version check, the pinned source build in the container images and the installation requirement text — delivered by the preceding task of this release.
- Documented ordering and concurrency semantics for clients; those belong to the API contract task of this release.
- Rewriting the engine into an asynchronous model.
- Starting a separate daemon per project.
- New end-to-end scenarios for parallel projects; those belong to the final task of this release.
- Any change to Forgel Code, the SDK, the Telegram bot or the web interface.
- New storage features, new query capabilities or changes to the meaning of stored records.

## Risks

- If this storage discipline lands without the database library version floor, more concurrent sessions and consolidations increase exposure to the write-ahead-log defect the floor exists to prevent.
- One session per thread multiplies open sessions on the same store; too many at once with consolidation can increase lock contention.
- A session that keeps a read open can prevent consolidation of the write log, defeating the single maintainer.
- Splitting multi-step writes into shorter ones can silently change semantics such as event idempotency or generation updates if a step is moved out of its write wrongly.
- Moving ownership of the daemon claim to the supervising layer can break existing behaviour that exercises that claim directly.
- Performing the upgrade inside worker threads instead of before them reintroduces exactly the race this task removes.
- Thread-based checks can be flaky if they rely on sleeps instead of explicit synchronisation; a flaky check is itself a defect to fix.

## Open Questions

- None.

## Assumptions

- The database library version floor — a minimum version verified when the engine starts and by the diagnostic check, and a pinned source build in the container images — is delivered by the preceding task of this release; this task builds on it and does not repeat it.
- Project worker threads and the supervisor routing work to them are later tasks of this release; this task establishes the storage rules they rely on and exercises them with threads created in checks.
- The stores in question are the engine's shared project ledger and each project's conversation store, both already write-ahead-log databases.
- One designated maintainer means one component owns consolidation of a store's write log, on a cadence or threshold it owns; the exact cadence and the bounded wait value are reversible details left to the work.
- A write finishing before long-running work means no write stays open across a model call, a command or a wait.
- Documented storage concurrency belongs to the API contract task of this release, so this task changes no documented contract text.
- This task adds no end-to-end scenario: the behaviour it changes is internal, existing declared scenarios keep their current behaviour, and parallel-project scenarios belong to the final task of this release.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/daemon-api.md

## Revision History

- 1.0.0 — initial specification of per-thread storage sessions, short writes with a bounded wait, upgrade ordering, a single write-log maintainer and the supervising layer owning the daemon claim.
- 1.1.0 — regrouped into cohesive work packages of at most four acceptance criteria; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — gave every work package an explicit title.
- 1.3.0 — removed transactional wording from requirements and the repository reference from constraints.
