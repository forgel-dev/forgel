# Task Review: Client installer creates and uses its own isolated dependency environment

- Task: `20261219140531_client-installer-creates-and-uses-its-ow`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-19T17:56:13+00:00

## Summary

The change moves the Forgel Code installer onto an installation-owned dependency environment, and its documentation, engine-contract record, stand-in engine and tests are internally consistent. The installer (install.sh) now builds the client in a private area and places it in an environment it creates and owns (client-owned under the client prefix for a client-only run, the engine installation's `venv` under `FORGEL_INSTALL_ROOT` in a combined run, matching the recorded engine contract section 2a), launches the installed client through that environment's own interpreter in isolated mode, and handles repeat, replacement, failure safety, removal of a client-owned environment while preserving owner data and a shared engine environment, and restart of a running background worker onto the installed copy. README.md states all three facts AC-7 asks for — the created environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy — plus the repeat, replacement, failure and removal behaviour; docs/engine-contract.md records the engine-side guarantee the combined path relies on and `FORGEL_INSTALL_ROOT` is documented as a configuration input. The stand-in engine installer mirrors the recorded contract (environment at `venv` under the install root, engine command started from it in isolated mode), the attributed tests run the real installer and real launchers and add scenarios for each requirement, no tests were removed, and QA's gate passed. No unrelated, temporary or debug file is present in the attributed change; the two worktree files left uncommitted are correctly escalated and outside this task.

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

- FR-1: Installation/update is one self-contained unattended action that creates and owns a dedicated dependency environment, places every needed runtime dependency in it, makes every installed command and launcher run with it, and includes the engine's publishing integration and usage accounting in a combined installation.: pass — install.sh creates/owns the environment (client-owned under FORGEL_CODE_HOME when client-only, the engine installation's venv when combined) and the launcher starts the environment interpreter in isolated mode; docs/engine-contract.md section 2a records the engine-side environment and its runtime dependencies (repository-hosting integration, token and cost accounting), which the combined run relies on. Covered by tests/test_install_environment.py.
- FR-2: After the action the client is usable at once, including from a newly started terminal, with no manual dependency, environment or activation step, even with no runtime dependency present beforehand.: pass — README documents the at-once usability and the fresh-login-shell check; tests/test_install_environment.py and tests/test_install_fresh_shell_answer.py exercise the real installer and the started login shell.
- FR-3: Repeating the installation for the installed version succeeds and leaves one installation and one start-up contribution; a newer version replaces the installation and its environment and leaves no older copy selected.: pass — Documented in README (repeat is the update; one marked block; replacement of previous installation and environment) and covered by the environment scenarios; the marker-count helper from tests/test_install.py is reused.
- FR-4: When the environment or a required dependency cannot be prepared, the run ends unsuccessfully, names the failed step and the next action, reports no installed version, keeps the previous working installation at its previous version and selects no partial or competing environment.: pass — README states the failure contract; the installer header describes building the client in a private area and selecting the environment only after a successful check; the environment test module covers preparation failures while asserting the previous installation still reports its previous version.
- FR-5: Removing the client takes back the installed client, its name, its start-up contribution and the dependency environment it created, preserving owner project data and unrelated files; a shared engine environment keeps the engine.: pass — README's Uninstall section states exactly this, including the shared-environment case and that only files the client installation created are removed; implementation and tests are in install.sh and tests/test_install_environment.py.
- FR-6: In a combined installation the installed client and every launcher for either product run with the created environment, and a background service running at installation or update time moves onto the newly installed copy.: pass — Combined run places the client in the engine installation's environment, and the existing worker replacement now restarts the worker from the installed copy inside that environment; README documents it and tests/test_install_environment.py exercises the running-worker case against the real installer and the stand-in engine.
- FR-7 / AC-7 (review-only): The client installation guide states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.: pass — Reviewed README.md text: it states the installation creates and uses a dependency environment of its own and that the client and launchers start from it and never from a shared runtime or package collection; it states no dependency, environment, activation or configuration step is needed before or after, including from a terminal started afterwards; and it states the run ends the running worker and starts one from the installed copy so later work is served by that copy. No automated test reads the documentation.
- AC-1/AC-2 (behavioural core): The installed client command and launchers start with the created environment and keep working when shared package locations are unavailable; a fresh install with no runtime dependency present yields a working client usable from a newly started terminal.: pass — The launcher runs the environment interpreter in isolated mode, so shared site-packages cannot satisfy its imports; tests/test_install_environment.py includes a poisoned shared environment scenario and a fresh-terminal scenario. QA's gate passed.
- AC-3/AC-4/AC-5/AC-6: Repeat and replacement, failure safety, removal, and combined installation with the restarted background service matching the stated outcomes.: pass — Each outcome has a corresponding scenario in tests/test_install_environment.py and matching documentation in README.md; the task test command and the repository gate pass, and no test was removed or weakened.
- Scope and cleanliness: only files the change needs, no unrelated/temporary/debug/generated files, and changes stay inside combined installation and environment ownership rather than touching client functionality.: pass — Attributed files are install.sh, the engine-contract record, README.md, the stand-in engine installer and the install test modules; no client terminal/rendering/command code is touched. The two unrelated worktree files are escalated, not committed. The new engine-contract section records only the interface the combined installation relies on, which the task's own risks identify as needed.

## Blocking

- none

## Test Removals

- none


