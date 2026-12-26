# Release 0.20.0

- Tag: `v0.20.0`
- Date: 2026-12-26
- Project: `forgel-1d2bf685`
- Release train: `20261225142259498236_parallel-work-on-several-projects-in-one-daemon-`
- Preset: python
- Version files: none
- GitHub release: https://github.com/forgel-dev/forgel/releases/tag/v0.20.0

## Tasks

- Build and pin libsqlite3 from sources in the Docker images with a build-time version check (`20261225151842_build-and-pin-libsqlite3-from-sources-in`)
- Give every project worker its own SQLite connection with short transactions and a single checkpointer (`20261225151842_give-every-project-worker-its-own-sqlite`)
- Prove parallel projects, preserved invariants and the SQLite version check in a declared end-to-end run (`20261225151842_prove-parallel-projects-preserved-invari`)
- Require a minimum SQLite version at engine start and in the doctor (`20261225151842_require-a-minimum-sqlite-version-at-engi`)
- Run each project in its own synchronous worker thread inside one daemon (`20261225151842_run-each-project-in-its-own-synchronous-`)
- Serve all projects from one supervisor with routed operations, messages and events (`20261225151842_serve-all-projects-from-one-supervisor-w`)
- Update the documented daemon API ordering and concurrency semantics (`20261225151842_update-the-documented-daemon-api-orderin`)
