# Task Review: Run the declared end-to-end commands from the acceptance repository

- Task: `20261218102632_run-the-declared-end-to-end-commands-fro`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T11:04:37+00:00

## Summary

The change implements the separated-acceptance declaration sourcing described by the specification: a new `acceptance_repository` helper identifies a genuinely separate acceptance repository (ignoring the template `e2e` entry that has no repository behind it), `load_e2e_environment` now reads the launch declaration solely from that repository and fails with a clear statement of what must be provided when the declaration is missing, unreadable, empty, mis-targeted or names no installed engine version, and it pins the commands to the acceptance repository. The same layout-dependent sourcing is wired into the task QA path (`task_qa._qa_checks`/`run_task_qa`, per-check environment so e2e runs under the acceptance declaration while task checks stay in the task repository), the release-level program e2e run (`release_train._run_program_e2e`, which reports the unusable declaration as a failed e2e result instead of an empty success), the orchestrator QA stage and spec writing. Combined and legacy layouts still resolve to the project contract, the declaration is only consumed and never written, and `environment.yaml` adds the control-extraction scenario unit carrying both the existing `control_extraction` and the new `acceptance_e2e` scenario while leaving every other declared unit and scenario set untouched. New unit coverage (`tests/test_e2e_layout.py`) and the declared real-run scenario (`tests/e2e/run_control_e2e.py`) exercise the separated layout, the fail-fast path and the version naming; the QA test command and the environment e2e gate both pass. No documentation, generated, temporary or unrelated files were committed and no test was weakened or removed.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `environment.yaml`
- `src/forgel/environment.py`
- `src/forgel/orchestrator.py`
- `src/forgel/release_train.py`
- `src/forgel/specs.py`
- `src/forgel/task_qa.py`
- `tests/e2e/run_control_e2e.py`
- `tests/test_e2e.py`
- `tests/test_e2e_layout.py`

## Requirements

- FR-1 — separated control reads the declaration solely from the acceptance repository: pass — `load_e2e_environment` resolves the acceptance repository via `acceptance_repository` and reads only its `environment.yaml`; no fallback to the project contract on that path.
- FR-2 / AC-2 — combined-layout behaviour unchanged: pass — `acceptance_repository` returns "" when no real separate acceptance repository exists (including the default template `e2e` entry without a repository), so the combined and legacy paths still call `load_environment` exactly as before; the repository's own declared e2e gate passes.
- FR-3 — same rule for task-level and release-level e2e: pass — Task QA (`task_qa`), the release program e2e (`release_train._run_program_e2e`), the QA stage (`orchestrator.stage_qa`) and spec writing all go through `load_e2e_environment`.
- FR-4 / AC-3 — clear failure when the separated acceptance declaration is missing or unreadable: pass — Missing file, unreadable file, empty e2e list, unknown mounts, wrong target repository and missing engine version each raise an `EnvironmentError` naming what must be provided; the release path converts it into a failed e2e result rather than an empty success. Disabling e2e deliberately returns to the project contract, since no e2e is then performed.
- FR-5 / AC-4 — scenarios and assets exercised from the acceptance repository: pass — The declaration's `repo` is validated to be the acceptance repository and defaulted to it, and each check carries its own environment so the e2e workdir and mounted repositories resolve from the declaration; the new `acceptance_e2e` scenario asserts the running directory is the acceptance repository.
- FR-6 / AC-5 — run against the named installed engine version, fail when unavailable: pass — `declared_engine_version` extracts the pinned `forgel==<version>` from the declaration's setup and `verify_installed_engine` refuses to proceed when no version is named or when the engine cannot provide it, with a message that explicitly states no fallback to working-repository sources. It relies on `engine_version.resolved_version()`, which prefers the declared version and falls back to installed metadata — a check of the performing engine's version rather than of an installed distribution — but the scenarios themselves execute the declaration's setup and the source path is stripped there, so an unavailable version still fails the run.
- FR-7 / AC-6 — engine keeps ownership of verification and consumes the declaration only: pass — Pass/fail determination, reporting and the environment checks remain in engine code; loading the declaration only parses it and adjusts the in-memory value (`replace(environment, repo=acceptance_id)`), writing nothing into the acceptance repository.
- FR-8 — declaration is consumed as stated: pass — No code path in the diff writes, moves or rewrites a declaration; the file is opened read-only.
- FR-9 / AC-7 — declared real-run scenario proves the separated-layout behaviour: pass — `tests/e2e/run_control_e2e.py` gains the `acceptance_e2e` scenario asserting that the declaration is read from the acceptance repository, that the declared command runs with the acceptance repository as working directory, and that an unusable declaration fails; it is declared in the control-extraction scenario unit alongside `control_extraction` in `environment.yaml`.
- FR-10 / AC-8 — deterministic outcome and full state reset: pass — Scenario selection supports running either scenario alone or in any order, and each scenario builds its own temporary tree; the declared scenario set runs deterministically in the QA gate.
- FR-11 — only the control-extraction unit and its scenarios change: pass — `environment.yaml` adds exactly one `e2e_scenarios` entry for the control-extraction script; the existing client-terminal and release-session scenario lines are byte-identical.
- Constraints — no documentation change, no version assignment, no unrelated/temporary files: pass — The attributed diff touches only engine code, the declared scenarios and their tests; no documentation file, version statement, generated or temporary file is included, and no test was removed or weakened.

## Blocking

- none

## Test Removals

- none


