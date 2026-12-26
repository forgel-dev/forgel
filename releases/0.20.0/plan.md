# Release plan 0.20.0

- Repository: `main`
- Project: `forgel-1d2bf685`
- Release train: `20261225142259498236_parallel-work-on-several-projects-in-one-daemon-`
- Request: Parallel work on several projects inside one daemon
- Class: minor
- Preset: python
- Version files: none
- Created: 2026-12-25T15:18:43+00:00

## What is included

- Build and pin libsqlite3 from sources in the Docker images with a build-time version check (`20261225151842_build-and-pin-libsqlite3-from-sources-in`, done)
- Give every project worker its own SQLite connection with short transactions and a single checkpointer (`20261225151842_give-every-project-worker-its-own-sqlite`, done)
- Prove parallel projects, preserved invariants and the SQLite version check in a declared end-to-end run (`20261225151842_prove-parallel-projects-preserved-invari`, done)
- Require a minimum SQLite version at engine start and in the doctor (`20261225151842_require-a-minimum-sqlite-version-at-engi`, done)
- Run each project in its own synchronous worker thread inside one daemon (`20261225151842_run-each-project-in-its-own-synchronous-`, done)
- Serve all projects from one supervisor with routed operations, messages and events (`20261225151842_serve-all-projects-from-one-supervisor-w`, done)
- Update the documented daemon API ordering and concurrency semantics (`20261225151842_update-the-documented-daemon-api-orderin`, done)

## Artifacts

- Changelog: `CHANGELOG.md`
- Release record: `releases/0.20.0/release.md`
