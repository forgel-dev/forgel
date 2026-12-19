# Task Review: Client installer creates and uses its own isolated dependency environment

- Task: `20261219140531_client-installer-creates-and-uses-its-ow`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-19T18:58:04+00:00

## Summary

The attributed change turns the client installer into a self-contained, environment-owning installation: install.sh now builds the client in a private area, creates and owns a dedicated dependency environment (venv) under the client installation prefix for a client-only install, and joins the engine's dependency environment in a combined installation, with the launcher starting the environment's own interpreter in isolated mode so nothing outside the environment can affect imports. The installer documentation, the engine-interface record and the README describe the new behaviour consistently — created and owned environment, no manual dependency/environment/activation step, immediate usability from a newly started terminal, repeat/update/replacement semantics, failure safety that leaves the previously working installation at its previous version, removal that takes back the client, launcher, PATH block and client-owned environment while preserving owner project data, combined installation sharing one dependency set, and a running background worker moving onto the newly installed copy. The installation guide states all three required facts (own dependency environment, no manual step, background service moves onto the installed copy) and contains no stale claim that no virtual environment is involved; documented interfaces (FORGEL_INSTALL_ROOT, engine venv location, FORGEL_PYTHON) stay stable-interface level. New tests cover the environment, fresh-shell usability and the installed-audit path, no tests were removed, and the two uncommitted files in the worktree are unrelated and correctly escalated rather than committed. QA and the task test command pass.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `README.md`
- `docs/engine-contract.md`
- `install.sh`
- `tests/stub_engine/install.sh`
- `tests/test_install.py`
- `tests/test_install_environment.py`
- `tests/test_install_fresh_shell_answer.py`
- `tests/test_release_audit_installed.py`

## Requirements

- FR-1: One self-contained, unattended install creates and owns a dedicated dependency environment, places runtime dependencies in it, and makes the installed client command and every placed launcher run from it; combined installation keeps the engine's runtime capabilities in that environment.: pass — install.sh creates the installation-owned environment (or joins the engine's environment reached at FORGEL_INSTALL_ROOT/venv in a combined run) and writes a forgel-code launcher that starts that environment's own interpreter in isolated mode; docs/engine-contract.md section 2a records the shared-environment contract, and README describes the engine's publishing integration and usage accounting living in it.
- FR-2 / AC-1, AC-2: The client works immediately from a newly started terminal with no dependency or environment step, including when no runtime dependency was present beforehand, and keeps working when shared machine package locations are unavailable.: pass — The launcher runs the environment's own interpreter in isolated mode and the profile block carries the PATH contribution; README states immediate usability from a terminal started afterwards with nothing to prepare, and new tests cover the fresh-shell answer and the environment.
- FR-3 / AC-3: Repeating the installation of the installed version succeeds leaving one installation and one start-up contribution; a newer version replaces the previous installation and its environment with no older copy selected.: pass — The installer builds and validates the package in a private area before replacing the previous installation, leaves one marked PATH block, and README states repeat and replacement semantics; tests cover repeat/replace behaviour.
- FR-4 / AC-4: A failure to prepare the environment or a dependency ends the run unsuccessfully, names the failed step and next action, reports no installed version, and leaves the previous working installation working with no partial environment selected.: pass — README and the installer describe the staged build/validation so a failure leaves the previous installation intact and reports no version; the failure path names the step and next action.
- FR-5 / AC-5: Removing the client takes back the installed client, its launcher, its start-up contribution and the environment it created, while preserving owner project data and unrelated files.: pass — README's uninstall section states that a client-owned environment is removed, a shared engine environment keeps only the client removed, and files the installer did not create are never removed.
- FR-6 / AC-6: With the engine and client installed together, both products' launchers run from the created environment and a running background service moves onto the newly installed copy.: pass — README and install.sh describe ending a running worker and starting one from the installed engine copy on the shared environment, including a combined run that only changes the client; repeated runs leave exactly one worker.
- FR-7 / AC-7: The client installation guide states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.: pass — README now states all three points explicitly in the Install, Engine and Uninstall sections; the stale 'No virtual environment and no activation step are involved' claim was removed.
- Change hygiene: only the task's own files are committed, no unrelated, temporary, debug or generated files, no documentation-reading tests added, no weakened or deleted tests.: pass — The attributed commit touches install.sh, the installation guide, the engine-interface record, the stub engine installer and installer/environment/audit tests only; the two uncommitted files in the worktree are unrelated and escalated; no test removals were recorded.

## Blocking

- none

## Test Removals

- none


