# Release plan 20261225142259498236_parallel-work-on-several-projects-in-one-daemon-

- Project: `forgel-1d2bf685`
- Request: Parallel work on several projects in one daemon. Today the daemon is single-threaded: projects are processed one after another in one loop, so a long test run or a wait in one project blocks all the other independent projects.

1. One daemon with one synchronous worker thread per project. Inside a project everything stays as it is: sequential, one task or operation at a time, strict ordering, step-level interruption, owner questions and request interruption. Different projects run in parallel; a long command (unit or end-to-end tests) in one project never blocks the other projects.
2. Daemon as supervisor: one API and one event stream for all projects; client operations, owner messages and interruptions are routed to the thread of the addressed project; global operations (project list, status, project selection, sessions) are served separately. The number of simultaneously active projects is configurable, with a sensible default.
3. The engine is not rewritten to an asynchronous model (asyncio) and no separate daemon per project is started — synchronous threads inside one daemon remain.
4. API contract: update the documented ordering and concurrency semantics — operations of one project are serialized, operations of different projects may run simultaneously, and the relative order between projects is undefined; the existing guarantees for events, versions, errors, interruption and preemption are preserved.
5. SQLite and WAL: SQLite versions 3.7.0 through 3.51.2 have a WAL-reset bug that can corrupt a WAL database (overwriting pages, for example the file header) on concurrent writes or checkpoint from different connections in different threads or processes; it is fixed in 3.51.3 (backports 3.44.6 and 3.50.7), and it already happened in practice (python:3.12-slim shipped libsqlite3 3.46.1 and the database header was overwritten by an index page). Requirements:
   - require a minimum SQLite version of 3.51.3: check the version at engine start and in the doctor, and on an older version report a clear error with instructions; document the requirement in the installation requirements;
   - Docker images (Dockerfile and environment/Dockerfile) build and install libsqlite3 from sources (amalgamation) of a pinned fresh version, for example 3.55.0, in a separate build stage, and verify at build time that the version is not below 3.51.3 and matches the pinned one instead of relying on the version of the base image;
   - SQLite connections are never shared between threads: one connection per project worker thread, short transactions, busy timeout; schema migrations run before threads start; the daemon lock stays with the supervisor; concurrent write and checkpoint from different connections is minimized (for example a single checkpointer).
6. Prove with unit and end-to-end tests that two projects work in parallel (a long command in one does not block the other), that all previous invariants hold, that the SQLite version check works, and that the behaviour is documented.

Not in scope: rewriting Forgel Code, the SDK, the Telegram bot and the web interface — those are separate future releases.
- Class: minor
- Status: planned
- Created: 2026-12-25T15:18:43+00:00
- Plan: `20261225142331_parallel-work-on-several-projects-in-one`

## Release scope

The whole recorded request.

## Request

Parallel work on several projects in one daemon. Today the daemon is single-threaded: projects are processed one after another in one loop, so a long test run or a wait in one project blocks all the other independent projects.

1. One daemon with one synchronous worker thread per project. Inside a project everything stays as it is: sequential, one task or operation at a time, strict ordering, step-level interruption, owner questions and request interruption. Different projects run in parallel; a long command (unit or end-to-end tests) in one project never blocks the other projects.
2. Daemon as supervisor: one API and one event stream for all projects; client operations, owner messages and interruptions are routed to the thread of the addressed project; global operations (project list, status, project selection, sessions) are served separately. The number of simultaneously active projects is configurable, with a sensible default.
3. The engine is not rewritten to an asynchronous model (asyncio) and no separate daemon per project is started — synchronous threads inside one daemon remain.
4. API contract: update the documented ordering and concurrency semantics — operations of one project are serialized, operations of different projects may run simultaneously, and the relative order between projects is undefined; the existing guarantees for events, versions, errors, interruption and preemption are preserved.
5. SQLite and WAL: SQLite versions 3.7.0 through 3.51.2 have a WAL-reset bug that can corrupt a WAL database (overwriting pages, for example the file header) on concurrent writes or checkpoint from different connections in different threads or processes; it is fixed in 3.51.3 (backports 3.44.6 and 3.50.7), and it already happened in practice (python:3.12-slim shipped libsqlite3 3.46.1 and the database header was overwritten by an index page). Requirements:
   - require a minimum SQLite version of 3.51.3: check the version at engine start and in the doctor, and on an older version report a clear error with instructions; document the requirement in the installation requirements;
   - Docker images (Dockerfile and environment/Dockerfile) build and install libsqlite3 from sources (amalgamation) of a pinned fresh version, for example 3.55.0, in a separate build stage, and verify at build time that the version is not below 3.51.3 and matches the pinned one instead of relying on the version of the base image;
   - SQLite connections are never shared between threads: one connection per project worker thread, short transactions, busy timeout; schema migrations run before threads start; the daemon lock stays with the supervisor; concurrent write and checkpoint from different connections is minimized (for example a single checkpointer).
6. Prove with unit and end-to-end tests that two projects work in parallel (a long command in one does not block the other), that all previous invariants hold, that the SQLite version check works, and that the behaviour is documented.

Not in scope: rewriting Forgel Code, the SDK, the Telegram bot and the web interface — those are separate future releases.

## Repositories

- `main` — pending, preset python, base 0.19.0

## Tasks

- `20261225151842_build-and-pin-libsqlite3-from-sources-in` — Build and pin libsqlite3 from sources in the Docker images with a build-time version check (main, pending)
- `20261225151842_give-every-project-worker-its-own-sqlite` — Give every project worker its own SQLite connection with short transactions and a single checkpointer (main, pending)
- `20261225151842_prove-parallel-projects-preserved-invari` — Prove parallel projects, preserved invariants and the SQLite version check in a declared end-to-end run (main, pending)
- `20261225151842_require-a-minimum-sqlite-version-at-engi` — Require a minimum SQLite version at engine start and in the doctor (main, pending)
- `20261225151842_run-each-project-in-its-own-synchronous-` — Run each project in its own synchronous worker thread inside one daemon (main, pending)
- `20261225151842_serve-all-projects-from-one-supervisor-w` — Serve all projects from one supervisor with routed operations, messages and events (main, pending)
- `20261225151842_update-the-documented-daemon-api-orderin` — Update the documented daemon API ordering and concurrency semantics (main, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
