# Task Review: Client installer creates and uses its own isolated dependency environment

- Task: `20261219140531_client-installer-creates-and-uses-its-ow`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-19T18:26:51+00:00

## Summary

The attributed change makes the Forgel Code installer create and own a dependency environment, run the client launcher from that environment's interpreter in isolated mode, and join the engine's own environment in a combined installation, with failure-safe staging, idempotent re-runs, replacement on a newer version and cleanup on uninstall. The installation guide (README) now states the new environment behaviour, the absence of any manual dependency/environment step, and that a running background worker moves onto the installed copy; the engine contract record documents the engine environment the client relies on. New deterministic tests (tests/test_install_environment.py and the adapted installer/audit/fresh-shell tests) exercise the real installer against the engine installer stand-in, covering environment isolation, immediate usability from a fresh terminal, repeat/replacement, failure safety, removal and combined installation with worker restart. The QA verdict and task test command are green, no tests were removed, and no unrelated, temporary or generated files are part of the diff.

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

- FR-1: Installation is one self-contained unattended action that creates and owns a dedicated dependency environment, puts every runtime dependency of the installed products in it, and makes the installed client command and every launcher run with it; combined installation also puts the engine's runtime capabilities (publishing integration, usage accounting) in that environment. (AC-1): pass — install.sh creates the environment, installs the client package into it only after checking it there, and writes the forgel-code launcher to start that environment's interpreter in isolated mode; the engine contract record documents that the engine installation creates its own environment and that a combined client joins it, and tests/test_install_environment.py exercises the launcher against poisoned machine-wide package locations.
- FR-2: After the action, the client is usable at once, including from a newly started terminal, with no manual dependency, environment, activation or configuration step, even with no runtime dependency present beforehand. (AC-2): pass — The installer writes the marked PATH block, runs the existing fresh-login-shell check (kept and exercised by tests/test_install_fresh_shell_answer.py), and tests/test_install_environment.py installs with no machine-supplied dependency and runs the launcher from a fresh shell.
- FR-3: Repeating the installation for the installed version leaves one installation and one PATH block; installing a newer version replaces the previous installation and its environment and leaves no older copy selected. (AC-3): pass — The installer stages the environment and swaps it as a single outcome, and the README documents the repeat/update behaviour; tests/test_install_environment.py covers repeat, replacement and marker counting.
- FR-4: A failure preparing the environment or a dependency ends the run unsuccessfully, names the failed step and the next action, reports no installed version, leaves the previous installation working and selects no partial or competing environment. (AC-4): pass — The environment is built in a private area and placed into the installation only once it checked successfully, with the previous environment restored on failure; the README states this behaviour and the new tests cover the failure path.
- FR-5: Removing the client takes back the installed client, the launcher, the PATH block contribution and the created dependency environment while keeping the owner's project data and unrelated files. (AC-5): pass — The uninstall path removes the client's own environment and only removes the shared engine environment when the client does not share it with the engine; README documents this and the environment tests cover removal with preserved owner data.
- FR-6: With the engine installed together, the client and every launcher placed for either product run with the created environment, and a background service running at installation time moves onto the newly installed copy. (AC-6): pass — The combined path places the client into the engine's environment and the launcher runs that interpreter; the existing worker handling (stop and restart on the installed copy) is kept and documented in README, and tests/test_install_environment.py asserts the worker moves onto the installed copy and runs from the created environment.
- FR-7 / AC-7 (review-only): By review of the installation guide's text, it states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.: pass — Read README.md: 'The installer creates and uses a dependency environment of its own for the installation...', 'No dependency, environment, activation or configuration step is needed before or after the installation', and the background-worker paragraph states the running service 'moves onto the newly installed copy, so later work is served by that copy' and runs from the created environment.
- No documentation test is added or required (D-106/D-123); documentation correctness is judged by reading the text.: pass — README.md and docs/engine-contract.md are changed as text only; the new tests exercise the installer and its launcher behaviour, not documentation files.

## Blocking

- none

## Test Removals

- none


