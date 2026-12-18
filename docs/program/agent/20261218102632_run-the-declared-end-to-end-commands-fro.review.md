# Task Review: Run the declared end-to-end commands from the acceptance repository

- Task: `20261218102632_run-the-declared-end-to-end-commands-fro`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T13:09:20+00:00

## Summary

The change reads the end-to-end launch declaration from the repository that owns the scenarios: environment.load_e2e_environment now resolves the separate acceptance repository, uses its declaration whenever it exists for any layout, fails loudly with a statement of what must be provided when control was extracted and the declaration is missing/unreadable (no fallback to the old location), keeps the project environment contract unchanged for projects whose acceptance repository carries no declaration or for newly created projects, and validates that the declaration runs in the acceptance repository and names an installed engine version. verify_installed_engine checks that the named installed engine metadata is present and matching, and that check plus the declaration read is applied in both the single-task QA path (task_qa) and the release-level run (release_train), with orchestrator.stage_qa and specs.py using the same declaration so a task specification carries the acceptance repository's commands. The declared real-run driver tests/e2e/run_control_e2e.py (added to environment.yaml e2e_scenarios as control_extraction,acceptance_e2e) exercises extraction, the acceptance repository as working location, and the engine-version check through the real engine, real git repositories and real command execution, with a scripted model (the external provider, the repository's established pattern) and a temporary distribution-metadata entry standing in for the installed engine because no command may touch the network; both the environment e2e and the task test command passed QA. No tests were removed, and no unrelated or generated files were committed.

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

- FR-1: The launch declaration is read from the acceptance repository for an extracted-control project and its entries resolve there.: pass — environment.load_e2e_environment resolves the acceptance repository via acceptance_repository/e2e_entry, parses its environment.yaml, enforces repo == acceptance repository and sets repo to the acceptance id, so workdir is the acceptance repository.
- FR-2: An acceptance-repository declaration is the source whenever it exists, regardless of layout; projects whose acceptance repository carries no declaration keep the project environment contract and still pass.: pass — declared when the file exists for any layout; otherwise declared_acceptance returns "" unless control was extracted and load_environment is used, so container/linked projects without a declaration and newly created projects keep the previous behaviour.
- FR-3: For an extracted-control project the missing or unreadable declaration fails and names what must be provided; nothing runs and the old location is not consulted.: pass — When acceptance_repository is non-empty, _control_extracted is true and the file is absent, load_e2e_environment raises EnvironmentError naming the file and the required contents; no path to the project contract remains. An unreadable file raises with the path and error.
- FR-4: The same declaration reading, working location and engine-version check applies to the single-task run and the release-level run.: pass — task_qa (per-check e2e_environment from load_e2e_environment, workdir from it) and release_train._run_program_e2e both call load_e2e_environment, declared_engine_version and verify_installed_engine; orchestrator.stage_qa does the same; specs.py uses load_e2e_environment so task specifications quote the acceptance declaration's commands.
- FR-5: Declared entries run against the installed engine version the declaration names; the run fails unless that version is installed.: pass — verify_installed_engine compares importlib.metadata installed forgel version against the forgel== version named in setup and raises otherwise; called in stage_qa, task QA and the release-level run. No engine-source fallback.
- FR-6: The engine keeps owning the verification stage and runs only entries the declaration states.: pass — Verification decisions remain in orchestrator/task_qa/release_train; e2e commands are taken only from the parsed declaration and filtered by declaration scenarios.
- FR-7: The change only consumes the declaration; nothing is written or moved in any project.: pass — The attributed diff reads and validates files only; the acceptance repository's declaration in the e2e driver is fixture setup of a synthetic temporary project, not product behaviour.
- FR-8 / AC-5: A declared real-run scenario proves the behaviour end to end, fails on wrong repository/location/engine version, is deterministic and resets state, and is registered in the declared scenario set.: pass — tests/e2e/run_control_e2e.py adds control_extraction and acceptance_e2e, registered in environment.yaml e2e_scenarios; it drives the real engine, real git repositories and a real subprocess whose cwd is asserted to be the acceptance repository, guards unknown scenario selection, and is run by the QA environment e2e command that passed. The installed-engine marker is a temporary distribution metadata entry, i.e. environment provisioning for the metadata check, because no command may touch the network; the model is scripted as an external provider.
- AC-1/AC-2/AC-3/AC-4: The acceptance criteria are demonstrable in the repository.: pass — Unit coverage in tests/test_e2e_layout.py exercises extraction, declaration loading, missing-declaration failure and installed-version checks; tests/test_e2e.py keeps the declared e2e scripts check green; both the task test command and the environment e2e passed QA.
- No test removals, no unrelated files, no documentation edits.: pass — No removals detected; the attributed files (environment.yaml, environment.py, orchestrator.py, release_train.py, specs.py, task_qa.py and the three test files) are all needed by the change.

## Blocking

- none

## Test Removals

- none


