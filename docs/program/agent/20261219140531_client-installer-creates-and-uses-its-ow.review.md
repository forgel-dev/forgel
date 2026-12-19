# Task Review: Client installer creates and uses its own isolated dependency environment

- Task: `20261219140531_client-installer-creates-and-uses-its-ow`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-19T15:20:45+00:00

## Summary

The attributed change turns the Forgel Code installer into a self-contained installation that creates and owns its dependency environment: a client-only install builds its own environment under the client prefix, a combined install joins the engine's environment reached at `venv` under the engine install root, the placed launchers start the environment's own interpreter in isolated mode, and uninstall removes a client-owned environment while leaving the engine's environment and the owner's data alone. The engine-facing side is recorded as a stable contract in `docs/engine-contract.md` (section 2a), which matches the engine installer that now creates that environment; the stand-in engine used by the unit tests mirrors the same recorded behaviour rather than inventing a different one. Repeat installs, version replacement, failure safety, removal and the combined install with a running background worker each have dedicated tests against the real `install.sh`, and the README install guide states the created environment, the absence of any manual dependency or environment step, and that a running background service moves onto the installed copy. No tests were removed, no unrelated files were added, and the QA gate and declared task test command pass.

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

- FR-1: installation/update is one unattended action that creates and owns a dedicated dependency environment, places every runtime dependency in it, and makes the installed client command and every launcher run with that environment; combined with the engine and background service, publishing integration and usage accounting also live there.: pass — The installer creates an environment (own prefix for a client-only install, the engine's `venv` for a combined install), installs the client package into it, and writes a launcher that starts that environment's interpreter in isolated mode so outside runtimes and package collections cannot supply imports. The engine side's runtime extras (publishing integration and usage accounting) are recorded in docs/engine-contract.md 2a and present in the engine installer this repository installs from.
- FR-2: after the action the client is usable at once, including from a newly started terminal, with no manual dependency, environment, activation or configuration step, even when no runtime dependency was present beforehand.: pass — The installer prepares the environment itself, places the launcher and its PATH block, and verifies the launcher from a freshly started login shell before reporting success; the environment tests install from a bare temporary HOME and run the installed launcher from an unrelated directory.
- FR-3: repeating the installation for the installed version leaves one installation and one terminal start-up contribution; a newer version replaces the previous installation and its environment and leaves no older copy selected.: pass — The installer replaces the previous installation and its environment as one outcome and keeps a single marked profile block; the environment test module covers repeat and replacement, and the README states the same behaviour.
- FR-4: when the environment or a required dependency cannot be prepared, the run fails naming the failed step and next action, reports no installed version, keeps the previous installation working and selects no partial environment.: pass — The client package is built and checked in a private area and placed into the environment only afterwards, so a failed preparation leaves the previous installation and environment in place; the failure text names the step and next action and prints no version. Covered by the environment test scenarios and stated in the README.
- FR-5: removing the client takes back the installed client, its command name, its terminal start-up contribution and the created dependency environment while preserving owner project data and unrelated files.: pass — Uninstall removes the launcher, the marked profile blocks and a client-owned environment, and removes only the client from a shared engine environment, leaving the engine and its environment intact; it removes nothing the client installation did not create. Covered by the environment tests and described in the README.
- FR-6: with the engine and client installed together, the client and every launcher placed for either product run with the created environment, and a background service already running moves onto the newly installed copy.: pass — A combined install places the client in the engine's environment so both entry points and their launchers share it; the run ends a running worker and starts one from the installed copy on the installed version, including a client-only change that keeps the engine. Verified by the combined-installation and worker-replacement tests and recorded in the engine contract.
- FR-7 / AC-7: by review of the installation guide's text, it states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.: pass — The README install guide states all three: the installer creates and uses a dependency environment of its own, no dependency, environment, activation or configuration step is needed before or after installation, and a worker running at install or update time is ended and restarted from the newly installed copy so later work is served by it. The text describes behaviour and stable settings only, with no volatile internals.
- Constraints: no unrelated, temporary, debug or generated files; no weakened or deleted tests; documentation is text judged by reading.: pass — The change is confined to the installer, the stand-in engine installer, the installation tests and the installation documentation; the detected removal list is empty, and no test reads a documentation file.

## Blocking

- none

## Test Removals

- none


