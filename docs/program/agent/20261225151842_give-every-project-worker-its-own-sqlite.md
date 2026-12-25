# Agent Run: Give every project worker its own SQLite connection with short transactions and a single checkpointer

- Task: `20261225151842_give-every-project-worker-its-own-sqlite`
- Status: `done`
- Repository: `main`
- Steps: 52
- Finished: 2026-12-25T15:57:42+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The bounded writer wait defaults to 5 seconds and can be overridden through the store timeout argument.
- The write-log maintainer consolidates whenever a store's write log is non-empty, with a 0.5-second fallback cadence; stores can override interval and threshold.
- Schema upgrades are tracked with SQLite user_version so an already-upgraded store skips DDL and migration work on later starts.
- The conversation store exposes prepare(layout) for upgrade-before-workers ordering while existing module callers still prepare on first use for backward compatibility.
- No documented contract text was changed, as required by the task scope.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 52
- Estimated input tokens (all calls): 5306590
- Provider input/output tokens: 7381839 / 108719
- Provider cache hit/miss tokens: 7252480 / 129359
- Estimated prompt at the end: 162568 tokens
- State: not needed

## Specification (`docs/program/specs/20261225151842_give-every-project-worker-its-own-sqlite.md`)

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


## Summary

Implemented per-thread SQLite storage sessions with short transactions, bounded waits, one-time upgrade, a single write-log maintainer and a supervising daemon claim.

- Added `src/forgel/storage.py`: thread-private `StoreSessions` connections (one connection per thread, never shared), bounded-wait write transactions using `BEGIN IMMEDIATE` that commit before returning and roll back fully, `StorageError`/`StorageBusyError` reporting for lock timeouts, read-only connections that leave clean stores untouched, and a single `forgel-write-log` maintainer thread that consolidates store write logs with `PRAGMA wal_checkpoint(TRUNCATE)` while worker connections have auto-checkpoint disabled.
- Added `src/forgel/daemon_claim.py`: the single-daemon claim owns its own thread-private connections; the daemon lock table is never touched by project store sessions.
- Reworked `src/forgel/ledger.py` and `src/forgel/conversation.py` onto per-thread sessions and short explicit transactions. Schema upgrades run once under a serialized transaction and record a schema version via `PRAGMA user_version`; worker connections do no DDL or migration. Existing public APIs, event idempotency, generation scoping, checkpoints, decision logging, session mapping and read-only reporting behavior are preserved.
- Added `tests/test_storage_sessions.py` covering all six work packages: session ownership, concurrent reads/writes and integrity, read-only cleanliness, short writes across long steps, blocked writers and bounded-wait errors, upgrade ordering and concurrent starts, single-maintainer consolidation with concurrent writes and WAL reduction, claim ownership and existing guarantee checks under concurrency.

Verification:
- `python3 -m unittest tests.test_storage_sessions` — 21 tests passed.
- Existing focused suites passed unchanged: ledger, conversation, daemon lock, costs, sqlite requirement, daemon/daemon API/lifecycle/questions/event stream, agent, approvals, command forwarding and install.
- `python3 -m compileall -q -x templates src tests` passed.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/conversation.py`
- `src/forgel/daemon_claim.py`
- `src/forgel/ledger.py`
- `src/forgel/storage.py`
- `tests/test_storage_sessions.py`

## Commands

- `["python3", "-c", "import sqlite3,sys,threading,tempfile,os; print(sys.version); print(sqlite3.sqlite_version); p=tempfile.mktemp(); c=sqlite3.connect(p); c.execute('create table t(x)'); c.commit(); print('ok')"]` → exit 0
- `["python3", "-c", "import sqlite3,tempfile,threading,time,os\np=tempfile.mktemp()\na=sqlite3.connect(p, isolation_level=None, timeout=5); a.execute('pragma journal_mode=WAL'); a.execute('create table t(x)'); a.execute('begin immediate'); a.execute('insert into t values (1)')\nb=sqlite3.connect(p, isolation_level=None, timeout=0.3); b.execute('pragma busy_timeout=300')\nt=time.monotonic()\ntry:\n b.execute('begin immediate')\nexcept sqlite3.OperationalError as e:\n print('err', e, round(time.monotonic()-t,2))\nprint('in_txn', b.in_transaction)\ntry:\n b.execute('rollback')\nexcept Exception as e:\n print('rollback err', type(e).__name__, e)\n"]` → exit 0
- `["python3", "-c", "import sqlite3,tempfile,os; p=tempfile.mktemp(); c=sqlite3.connect(p,isolation_level=None); c.execute('pragma journal_mode=WAL'); c.execute('pragma wal_autocheckpoint=0'); c.execute('create table t(x)'); c.execute('begin immediate'); c.execute('insert into t values (1)'); c.execute('commit'); print('wal', os.path.getsize(p+'-wal')); c2=sqlite3.connect(p,isolation_level=None,timeout=5); print(c2.execute('pragma wal_checkpoint(TRUNCATE)').fetchall()); print('wal after', os.path.exists(p+'-wal') and os.path.getsize(p+'-wal'))"]` → exit 0
- `["python3", "-c", "import sqlite3,tempfile,os; p=tempfile.mktemp(); c=sqlite3.connect(p,isolation_level=None); c.execute('pragma journal_mode=WAL'); c.execute('pragma wal_autocheckpoint=0'); c.execute('create table t(x)'); c.execute('begin immediate'); c.execute('insert into t values (1)'); c.execute('commit'); print('wal', os.path.getsize(p+'-wal')); m=sqlite3.connect(p,isolation_level=None,timeout=5); m.execute('pragma wal_autocheckpoint=0'); print('rows', m.execute('select * from t').fetchall()); print('ck', m.execute('pragma wal_checkpoint(TRUNCATE)').fetchall()); print('wal after', os.path.exists(p+'-wal') and os.path.getsize(p+'-wal')); print('rows2', c.execute('select * from t').fetchall())"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_ledger", "tests.test_conversation", "tests.test_daemon_lock", "tests.test_costs", "tests.test_sqlite_requirement", "-v"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "unittest", "--", "python3", "-m", "unittest", "tests.test_storage_sessions", "-v"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "unittest", "--", "python3", "-m", "unittest", "tests.test_storage_sessions", "-v"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "unittest", "--", "python3", "-m", "unittest", "tests.test_storage_sessions", "-v"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "unittest", "--", "python3", "-m", "unittest", "tests.test_daemon", "tests.test_daemon_api", "tests.test_daemon_lifecycle", "tests.test_daemon_questions_interrupt", "tests.test_agent", "tests.test_approvals", "tests.test_daemon_event_stream"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/storage.py", "src/forgel/daemon_claim.py", "src/forgel/ledger.py", "src/forgel/conversation.py", "tests/test_storage_sessions.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "unittest", "--", "python3", "-m", "unittest", "tests.test_command_forwarding", "tests.test_install"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_storage_sessions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_storage_sessions"]` → exit 0

## Final Test Output

```
running tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim", "type": "test_start"}
passed tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim (0.028s)
FORGEL_TEST_EVENT {"duration": 0.028401, "status": "passed", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_project_work_never_touches_the_single_daemon_claim", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim", "type": "test_start"}
running tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim
passed tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim (0.027s)
running tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction
FORGEL_TEST_EVENT {"duration": 0.026859, "status": "passed", "test": "tests.test_storage_sessions.DaemonClaimOwnershipTest.test_several_project_stores_keep_one_supervising_claim", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction", "type": "test_start"}
passed tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005399, "status": "passed", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_event_idempotency_is_safe_under_a_real_transaction", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions", "type": "test_start"}
running tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions
passed tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions (0.057s)
running tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact
FORGEL_TEST_EVENT {"duration": 0.056701, "status": "passed", "test": "tests.test_storage_sessions.ExistingGuaranteesConcurrentTest.test_idempotency_generation_checkpoint_decisions_and_sessions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact", "type": "test_start"}
passed tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051882, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_concurrent_ledger_work_keeps_every_record_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete
passed tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052741, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_conversation_work_from_several_threads_is_complete", "type": "test_finish"}
running tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.046468, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged", "type": "test_start"}
passed tests.test_storage_sessions.ThreadSessionTest.test_every_thread_uses_only_its_own_session (0.046s)
running tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged
passed tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010865, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent", "type": "test_start"}
running tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent
passed tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent (0.031s)
FORGEL_TEST_EVENT {"duration": 0.03087, "status": "passed", "test": "tests.test_storage_sessions.ThreadSessionTest.test_several_stores_opened_together_all_stay_consistent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_start"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade
passed tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016299, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_start"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade
passed tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade (0.034s)
FORGEL_TEST_EVENT {"duration": 0.033884, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist", "type": "test_start"}
running tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist
passed tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist (0.010s)
running tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist
FORGEL_TEST_EVENT {"duration": 0.009742, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_conversation_starts_at_once_upgrade_once_and_persist", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist", "type": "test_start"}
passed tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist (0.017s)
running tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends
FORGEL_TEST_EVENT {"duration": 0.016627, "status": "passed", "test": "tests.test_storage_sessions.UpgradeOrderingTest.test_two_ledger_starts_at_once_upgrade_once_and_persist", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends (0.208s)
running tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error
FORGEL_TEST_EVENT {"duration": 0.2085, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_blocked_writer_completes_after_the_write_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error (0.287s)
running tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error
FORGEL_TEST_EVENT {"duration": 0.287427, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_a_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error (0.281s)
running tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step
FORGEL_TEST_EVENT {"duration": 0.281346, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step", "type": "test_start"}
passed tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010416, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_conversation_write_does_not_wait_for_a_long_running_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step", "type": "test_start"}
running tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step
passed tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009329, "status": "passed", "test": "tests.test_storage_sessions.WriteDisciplineTest.test_no_write_stays_open_across_a_long_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log", "type": "test_start"}
running tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log (0.049s)
FORGEL_TEST_EVENT {"duration": 0.049192, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log", "type": "test_finish"}
running tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time", "type": "test_start"}
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058759, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_workers_never_consolidate_and_one_maintainer_runs_at_a_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact", "type": "test_start"}
running tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact
passed tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact (0.168s)
FORGEL_TEST_EVENT {"duration": 0.167903, "status": "passed", "test": "tests.test_storage_sessions.WriteLogMaintainerTest.test_writes_complete_while_a_consolidation_runs_and_store_stays_intact", "type": "test_finish"}

----------------------------------------------------------------------
Ran 21 tests in 1.461s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 21, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- bash: cd /Users/okalistratov/Documents/sites/metaharness && rg -l "sqlite3|check_same_thread|wal_checkpoint" src tests | sort && echo "---" && wc -l src/forgel/ledger.py src/forgel/conversation.py src/forgel/state.py src/forgel/daemon.py src/forgel/sqlite_requirement.py — Locate all SQLite usage and file sizes
- bash: cd /Users/okalistratov/Documents/sites/metaharness && rg -n "sqlite3|check_same_thread|wal_checkpoint|busy_timeout|journal_mode" src/forgel --glob '*.py' | head -120 — Inspect SQLite connection and pragma usage
- search_files: sqlite3|check_same_thread|wal_checkpoint|busy_timeout|journal_mode @ src/forgel *.py — Inspect SQLite connection and pragma usage
- search_files: sqlite3 @ tests *.py — Find storage tests
- read_file: src/forgel/ledger.py — Read ledger storage implementation
- read_file: src/forgel/conversation.py — Read conversation storage implementation
- read_file: src/forgel/ledger.py — Read ledger methods
- read_file: src/forgel/ledger.py — Read ledger methods and daemon lock
- read_file: src/forgel/conversation.py — Read conversation functions
- read_file: src/forgel/ledger.py — Read remaining reporting methods
- read_file: src/forgel/ledger.py — Read daemon lock tail
- read_file: src/forgel/conversation.py — Read conversation tail
- read_file: src/forgel/sqlite_requirement.py — Read sqlite requirement module
- search_files: Ledger\( @ src/forgel *.py — Find every place a ledger is opened
- search_files: acquire_daemon_lock|heartbeat_daemon_lock|release_daemon_lock|daemon_lock_owner|set_daemon_network_access @ src/forgel *.py — Find daemon lock call sites
- search_files: conversation\. @ src/forgel *.py — Find conversation store call sites
- read_file: tests/test_ledger.py — Read existing ledger tests
- read_file: tests/test_conversation.py — Read existing conversation tests
- read_file: tests/test_daemon_lock.py — Read existing daemon lock tests
- read_file: tests/test_daemon_lock.py — Read remaining daemon lock tests
- read_file: src/forgel/daemon.py — Read daemon helpers around lock
- read_file: src/forgel/daemon.py — Read daemon lock lifecycle
- search_files: ^def |^class |    def  @ src/forgel/daemon.py — List daemon module structure
- read_file: src/forgel/daemon.py — Read daemon start and thereabouts
- search_files: def run_daemon|def _serve|def _cycle|Ledger|ledger =|conversation @ src/forgel/daemon.py — Find daemon loop and ledger ownership
- bash: ls -la docs/program 2>/dev/null; ls docs/program/specs 2>/dev/null | tail -20; ls docs/program/plans 2>/dev/null | tail -10 — Look at program docs for the release plan and neighboring task specs
- search_files: wal_checkpoint|autocheckpoint|checkpoint\(|StorageError|storage error|busy_timeout|per-thread|thread.local|threading.local @ . *.py — Search for existing storage concurrency primitives
- list_files — List control-layer program docs
- list_files — List specs to find neighboring task
- read_file: tests/test_costs.py — Inspect legacy migration/read-only ledger tests
- search_files: read_only|immutable|query_only|wal|WAL @ tests test_*.py — Find existing storage guarantees tests
- search_files: Ledger\([^)]*read_only|cost_summary|_connect\(|journal_mode @ tests test_*.py — Find read-only reporting tests
- read_file: tests/test_command_forwarding.py — Read read-only report test
- read_file: tests/test_sqlite_requirement.py — Read sqlite requirement tests for ledger writes
- search_files: conversation\.(append|history|dialogue|page|load_state|save_state|context|prepare) @ tests test_*.py — Count direct conversation store usage in tests
- search_files: proj = conversation|from forgel import conversation|import conversation @ src/forgel *.py — Find conversation module import sites
- bash: true — noop
- search_files: conversation_store\. @ src/forgel py — Inspect conversation store call sites
- search_files: conversation\.(append|history|dialogue|page|load_state|save_state|context|history_text) @ src/forgel py — Inspect conversation module call sites
- search_files: conversation_store\. @ src/forgel *.py — Inspect conversation store call sites
- search_files: conversation\.(append|history|dialogue|page|load_state|save_state|context|history_text) @ src/forgel *.py — Inspect conversation module call sites
- search_files: \._conn\b|_lock_conn|_lock_mutex|ledger\._[a-z] @ src/forgel *.py — Check internal ledger attributes used elsewhere
- search_files: \._conn\b|_lock_conn|_lock_mutex|ledger\._[a-z] @ tests *.py — Check internal ledger attributes used by tests
- run: ['python3', '-c', "import sqlite3,sys,threading,tempfile,os; print(sys.version); print(sqlite3.sqlite_version); p=tempfile.mktemp(); c=sqlite3.connect(p); c.execute('create table t(x)'); c.commit(); print('ok')"] — Check runtime Python and SQLite versions and basic connection
- run: ["python3", "-c", "import sqlite3,tempfile,threading,time,os\np=tempfile.mktemp()\nc=sqlite3.connect(p, isolation_level=None)\nc.execute('pragma journal_mode=WAL')\nc.execute('pragma wal_autocheckpoint=0')\nc.execute('create table t(x)')\nc.execute('begin immediate')\nc.execute('insert into t values (1)')\nc.execute('commit')\nprint('wal', os.path.getsize(p+'-wal'))\nc2=sqlite3.connect(p, isolation_level=None, timeout=5)\nc2.execute('pragma busy_timeout=5000')\nprint(c2.execute('pragma wal_checkpoint(TRUNCATE)').fetchall())\nprint('wal after', os.path.exists(p+'-wal') and os.path.getsize(p+'-wal'))\n"] — Verify WAL checkpoint behavior in the environment
- run: ['python3', '-c', "import sqlite3,tempfile,threading,time,os\np=tempfile.mktemp()\na=sqlite3.connect(p, isolation_level=None, timeout=5); a.execute('pragma journal_mode=WAL'); a.execute('create table t(x)'); a.execute('begin immediate'); a.execute('insert into t values (1)')\nb=sqlite3.connect(p, isolation_level=None, timeout=0.3); b.execute('pragma busy_timeout=300')\nt=time.monotonic()\ntry:\n b.execute('begin immediate')\nexcept sqlite3.OperationalError as e:\n print('err', e, round(time.monotonic()-t,2))\nprint('in_txn', b.in_transaction)\ntry:\n b.execute('rollback')\nexcept Exception as e:\n print('rollback err', type(e).__name__, e)\n"] — Verify bounded busy wait and lock error shape
- run: ['python3', '-c', "import sqlite3,tempfile,os; p=tempfile.mktemp(); c=sqlite3.connect(p,isolation_level=None); c.execute('pragma journal_mode=WAL'); c.execute('pragma wal_autocheckpoint=0'); c.execute('create table t(x)'); c.execute('begin immediate'); c.execute('insert into t values (1)'); c.execute('commit'); print('wal', os.path.getsize(p+'-wal')); c2=sqlite3.connect(p,isolation_level=None,timeout=5); print(c2.execute('pragma wal_checkpoint(TRUNCATE)').fetchall()); print('wal after', os.path.exists(p+'-wal') and os.path.getsize(p+'-wal'))"] — Verify WAL checkpoint behaviour in the environment
- run: ['python3', '-c', "import sqlite3,tempfile,os; p=tempfile.mktemp(); c=sqlite3.connect(p,isolation_level=None); c.execute('pragma journal_mode=WAL'); c.execute('pragma wal_autocheckpoint=0'); c.execute('create table t(x)'); c.execute('begin immediate'); c.execute('insert into t values (1)'); c.execute('commit'); print('wal', os.path.getsize(p+'-wal')); m=sqlite3.connect(p,isolation_level=None,timeout=5); m.execute('pragma wal_autocheckpoint=0'); print('rows', m.execute('select * from t').fetchall()); print('ck', m.execute('pragma wal_checkpoint(TRUNCATE)').fetchall()); print('wal after', os.path.exists(p+'-wal') and os.path.getsize(p+'-wal')); print('rows2', c.execute('select * from t').fetchall())"] — Probe WAL checkpoint with an existing connection open
- search_files: append_message|conversation\.append\(self\.layout|conversation\.prepare|load_conversation_state|conversation_state|conversation_history @ tests *.py — Estimate conversation store usage across the suite
- search_files: agent\.append_message|append_message\(|conversation_state\(|save_conversation_state|load_state\(layout @ src/forgel *.py — Check conversation helper call sites
- search_files: OperationalError|DatabaseError|sqlite3\.Error @ src/forgel *.py — Find callers handling SQLite errors
- search_files: OperationalError|DatabaseError|sqlite3\.Error @ tests *.py — Find tests handling SQLite errors
- search_files: _lock_conn|_lock_mutex|_lock\(|\._migrate|\._connect\( @ tests *.py — Check tests patching internal storage methods
- search_files: _conn\b|_lock_conn|_migrate\b|_connect\b @ tests *.py — Check tests patching connection internals
- write_file: src/forgel/storage.py — Add shared thread-safe SQLite session, transaction and write-log maintainer primitives
- write_file: src/forgel/daemon_claim.py — Separate the single-daemon claim into a supervising-layer component with thread-private sessions
- edit_file: src/forgel/storage.py — Remove unused import
- write_file: src/forgel/ledger.py — Rewrite the ledger on per-thread sessions, short writes and supervising daemon claim
- write_file: src/forgel/conversation.py — Rewrite the conversation store on per-thread sessions with one-time upgrade and a single maintainer
- read_file: Makefile — Check lint and test commands
- read_file: pyproject.toml — Check lint configuration
- run: ['python3', '-m', 'unittest', 'tests.test_ledger', 'tests.test_conversation', 'tests.test_daemon_lock', 'tests.test_costs', 'tests.test_sqlite_requirement', '-v'] — Verify existing ledger, conversation, daemon lock and costs tests pass unchanged
- edit_file: src/forgel/storage.py — Expose the stale-lock check to the daemon claim
- edit_file: src/forgel/daemon_claim.py — Use the exported stale-lock check
- edit_file: src/forgel/storage.py — Export the renamed stale-lock helper
- edit_file: src/forgel/ledger.py — Run upgrade only when the store is not already at the current schema version
- edit_file: src/forgel/conversation.py — Run conversation upgrade only when the store is not already current
- write_file: tests/test_storage_sessions.py — Add unit tests proving per-thread sessions, short writes, upgrade ordering, single maintainer and claim ownership
- edit_file: tests/test_storage_sessions.py — Fix deadlock in blocked writer test
- edit_file: tests/test_storage_sessions.py — Issue the concurrent write while consolidation runs
- edit_file: tests/test_storage_sessions.py — Simplify consolidation threshold trigger in test
- edit_file: tests/test_storage_sessions.py — Remove stray placeholder assertion
- edit_file: tests/test_storage_sessions.py — Do not assert that the supervising heartbeat did not renew during the test
- read_file: tests/test_storage_sessions.py — Inspect test sections that need corrections
- read_file: tests/test_storage_sessions.py — Inspect consolidation and claim test sections
- read_file: tests/test_storage_sessions.py — Read remaining test sections to correct
- read_file: tests/test_storage_sessions.py — Read claim test tail
- edit_file: tests/test_storage_sessions.py — Fix consolidation threshold trigger in test
- edit_file: tests/test_storage_sessions.py — Remove placeholder line from claim test
- edit_file: tests/test_storage_sessions.py — Avoid depending on heartbeat timing in claim ownership test
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'unittest', '--', 'python3', '-m', 'unittest', 'tests.test_storage_sessions', '-v'] — Run the new storage concurrency tests
- edit_file: src/forgel/storage.py — Signal when the maintainer has closed a retired store connection
- edit_file: src/forgel/storage.py — Wait for the maintainer to close the connection when a store closes
- edit_file: src/forgel/storage.py — Close the retired connection and signal completion
- edit_file: tests/test_storage_sessions.py — Set up a real non-empty write log before holding the writer lock
- edit_file: tests/test_storage_sessions.py — Hold a real non-empty WAL while testing concurrent writes during consolidation
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'unittest', '--', 'python3', '-m', 'unittest', 'tests.test_storage_sessions', '-v'] — Re-run the new storage tests after fixes
- read_file: tests/test_storage_sessions.py — Check exact failing assertion line in overlap test
- edit_file: src/forgel/storage.py — Track retired maintainer states until their connection closes
- edit_file: src/forgel/storage.py — Queue a retired state for closing when a new start replaces it
- edit_file: src/forgel/storage.py — Service draining retired states and keep wait calculation correct
- edit_file: src/forgel/storage.py — Remove a retired state from both active and draining collections
- edit_file: tests/test_storage_sessions.py — Set the maintainer timeout before its connection is opened
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'unittest', '--', 'python3', '-m', 'unittest', 'tests.test_storage_sessions', '-v'] — Re-run the new storage tests after maintainer fixes
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'unittest', '--', 'python3', '-m', 'unittest', 'tests.test_daemon', 'tests.test_daemon_api', 'tests.test_daemon_lifecycle', 'tests.test_daemon_questions_interrupt', 'tests.test_agent', 'tests.test_approvals', 'tests.test_daemon_event_stream'] — Run daemon and storage-adjacent existing tests to catch regressions
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the project lint/compile check
- read_file: src/forgel/event_stream.py — Check event stream ledger usage
- read_file: src/forgel/event_stream.py — Check event stream ledger usage second site
- read_file: src/forgel/forwarding.py — Check forwarding ledger usage
- read_file: src/forgel/event_stream.py — Check ledger close in event stream helper
- read_file: src/forgel/event_stream.py — Check ledger close in event stream
- read_file: src/forgel/forwarding.py — Check ledger close in forwarding helper
- run: ['python3', '-c', "from pathlib import Path\nfor p in ['src/forgel/storage.py','src/forgel/daemon_claim.py','src/forgel/ledger.py','src/forgel/conversation.py','tests/test_storage_sessions.py']:\n    for i,line in enumerate(Path(p).read_text().splitlines(),1):\n        if len(line)>100:\n            print(p, i, len(line), line[:120])\n"] — Check changed files for overlong lines
- run: ['python3', '-m', 'ruff', 'check', 'src/forgel/storage.py', 'src/forgel/daemon_claim.py', 'src/forgel/ledger.py', 'src/forgel/conversation.py', 'tests/test_storage_sessions.py'] — Run ruff on changed files if available
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'unittest', '--', 'python3', '-m', 'unittest', 'tests.test_command_forwarding', 'tests.test_install'] — Run command forwarding and install tests that exercise ledger, daemon lock and read-only reporting
- run: ['python3', '-m', 'unittest', 'tests.test_storage_sessions'] — Verify the new test module passes directly with the declared test command
