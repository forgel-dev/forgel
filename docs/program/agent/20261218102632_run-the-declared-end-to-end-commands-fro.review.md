# Task Review: Run the declared end-to-end commands from the acceptance repository

- Task: `20261218102632_run-the-declared-end-to-end-commands-fro`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-18T12:34:13+00:00

## Summary

The change moves the end-to-end launch declaration to the acceptance repository for linked (control-extracted) layouts, wires it into task QA, the orchestrator QA stage, the release-level run and the spec writer, and adds a declared real-run scenario plus unit tests; QA's deterministic checks pass. However, the declaration rules of the specification are not applied to every control-separated layout: `declared_acceptance()` in `src/forgel/environment.py` returns an empty string for container projects, so a container project whose control is separated and whose acceptance repository carries no readable declaration silently falls back to the control repository's project contract instead of failing, and its declared installed engine version is never verified. In addition, `verify_installed_engine()` decides availability from `engine_version.resolved_version()`, which prefers the working repository's `pyproject.toml`, so the required failure when the named installed engine version is unavailable does not occur in a source checkout.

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

- R1/AC1 — For a control-separated project, task-level and release-level verification take the declaration solely from the acceptance repository.: fail — Implemented for linked (extracted) layouts through `acceptance_repository`/`load_e2e_environment`, but `declared_acceptance()` returns "" for container layouts, which are control-separated from their repositories (`layout.is_combined` is false). In that layout a missing acceptance declaration falls back to `load_environment`, i.e. the control repository's contract, so the sourcing is not solely from the acceptance repository.
- R2/AC2 — A project whose control is combined with its code repository keeps reading the declaration from the scenario-owning repository, unchanged.: pass — For combined layouts `acceptance_repository` returns "" when the e2e entry resolves inside the project root without its own git repository, and the project contract is used as before. Forgel's own declared e2e still passes in QA.
- R4/AC3 — A control-separated project whose acceptance repository has no readable declaration fails and states what must be provided, without falling back to a declaration outside it.: fail — `load_e2e_environment` raises only when `declared_acceptance(layout)` is non-empty, and that is only true for linked projects. A container project with a real acceptance repository and no declaration returns `load_environment(layout)` — the control repository's contract — instead of failing, which is exactly the fallback the requirement forbids.
- R5/AC4 — Declared e2e scenarios are exercised from the acceptance repository with their assets resolved there.: pass — The acceptance environment's workdir resolves to the acceptance repository, and task QA pins e2e checks to that environment, so the declared commands run there. The new scenario's script asserts the working directory is the acceptance repository.
- R6/AC5 — Scenarios run against the installed engine version named by the declaration and verification fails when that installed version is unavailable, never falling back to working-repository sources.: fail — `verify_installed_engine` compares the declared version with `engine_version.resolved_version()`, which reads the working repository's `pyproject.toml` before the installed distribution metadata. In a source checkout this passes whenever the two version strings match, even though no installed distribution of that version exists and the verification itself runs from working-repository sources. For container layouts the check is skipped entirely.
- R7/AC6 — The engine keeps owning the verification stage and reporting; the declaration is consumed only and left unchanged.: pass — Pass/fail determination and reporting stay in the engine (`task_qa`, `release_train`, `orchestrator`); the declaration is parsed and read, never written by this change.
- R8 — The change consumes the declaration as stated and neither places, moves, rewrites nor removes it.: pass — The diff contains no writing of the acceptance declaration; the companion writer in `e2e_layout` is untouched.
- R9/AC7 — A declared real-run scenario proves the separated-layout behaviour and fails on regression.: pass — `tests/e2e/run_control_e2e.py` gains the `acceptance_e2e` scenario and the declaration unit now runs, together with `control_extraction`, in the declared scenario set; QA reports the environment e2e passing. The installed-engine part of the proof rests on the weak version check noted under R6.
- R10/AC8 — Deterministic outcome and full state reset between scenarios.: pass — Each scenario selection runs with fresh temporary state and the run fails on any unmet assertion; the declaration carries no order dependence.
- R11 — The control-extraction e2e unit carries the new scenario with the existing one; other declared units and scenario sets are unchanged.: pass — `environment.yaml` adds only the `run_control_e2e.py :: control_extraction,acceptance_e2e` scenario entry; the other e2e commands and scenario sets are untouched.

## Blocking

- src/forgel/environment.py — `declared_acceptance()` returns an empty string for container layouts, so a control-separated container project whose acceptance repository has no readable declaration falls back to the control repository's `environment.yaml` (via `load_e2e_environment` returning `load_environment`) instead of failing and stating what must be provided, and its declared engine version is never verified (R1, R4, R6, AC1, AC3, AC5).
- src/forgel/environment.py — `verify_installed_engine()` decides availability from `engine_version.resolved_version()`, which prefers the working repository's `pyproject.toml`; in a source checkout the check passes with no installed distribution of the declared version present, so verification does not fail when the named installed engine version is unavailable (R6, AC5).

## Test Removals

- none


