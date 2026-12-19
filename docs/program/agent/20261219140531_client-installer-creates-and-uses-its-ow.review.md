# Task Review: Client installer creates and uses its own isolated dependency environment

- Task: `20261219140531_client-installer-creates-and-uses-its-ow`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-19T23:06:29+00:00

## Summary

The change turns the Forgel Code installer into a self-contained, unattended installation that creates and owns a dedicated dependency environment, installs the client into it, and points the `forgel-code` launcher at that environment's own interpreter in isolated mode so nothing from the machine's shared runtime or package locations can leak in. Repeat installation keeps one installation, one environment and one PATH block, a newer version replaces both the installation and its environment, a failed preparation leaves the previous working installation intact and reports no installed version, and uninstall removes the client, its launcher, its PATH contribution and the client-owned environment while preserving owner data. In a combined installation the client joins the engine's own environment and an already running background worker is moved onto the newly installed copy. The installation guide (README.md) states, in reviewable prose, that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy; docs/engine-contract.md records the engine-side environment contract the shared installation relies on. New tests cover the environment, fresh-terminal usability, failure safety and replacement; no tests were removed and no unrelated or generated files were committed. The QA verdict and the task test command both pass.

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

- FR-1: Installing or updating the client is one self-contained, unattended action that creates and owns a dedicated dependency environment, places every runtime dependency in it, and makes the installed client and every launcher run from it; a combined install with the engine and background service puts the capabilities they need (publishing integration, usage accounting) in that environment too.: pass — install.sh creates and owns the environment, installs the client into it and launches the environment's own interpreter in isolated mode; the combined path joins the engine-created environment documented in docs/engine-contract.md section 2a.
- FR-2: After the action the client is usable at once, including from a newly started terminal, with no manual dependency or environment step, even with no runtime dependency previously present.: pass — README states this explicitly and the installer keeps the fresh-login-shell check; tests/test_install_environment.py and tests/test_install_fresh_shell_answer.py exercise a zero-preinstalled-dependency install and fresh shell resolution.
- FR-3: Repeating the installation for the installed version succeeds and leaves one installation and one terminal start-up contribution; a newer version replaces the installation and its environment and leaves no older copy selected.: pass — The installer keeps a single marked PATH block and replaces the environment on a newer version; the README documents both behaviours and the attributed tests cover repeat and upgrade.
- FR-4: A preparation failure ends unsuccessfully, names the failed step and the next action, reports no installed version, keeps the previous working installation at its previous version, and selects no partial or competing environment.: pass — The client package is built in a private area and placed into the environment only after it is checked there, so a failed preparation leaves the prior installation and environment selected; README describes the failure reporting.
- FR-5: Removing the client takes back the installed client, its command name, its start-up contribution and the dependency environment it created, while preserving owner project data and unrelated files.: pass — The uninstall path removes the client-owned environment and marked PATH blocks and leaves a shared engine environment and unrelated files in place; README documents the ownership boundary.
- FR-6: With engine and client installed together, the installed client and every launcher placed for either product run with the created environment, and a background service already running moves onto the newly installed copy.: pass — docs/engine-contract.md section 2a fixes the shared environment contract the client installer relies on and the README plus installer handle restarting a running worker onto the new copy.
- FR-7 / AC-7: By review of the installation guide text, it states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.: pass — README.md states all three points directly: 'The installer creates and uses a dependency environment of its own', 'No dependency, environment, activation or configuration step is needed before or after the installation', and that a running worker is ended and restarted from the installed copy. No automated test reads the documentation.
- Change hygiene: one coherent change in the client repository, no unrelated, temporary, debug or generated files, and no deleted or weakened tests.: pass — The attributed change touches only the installer, the installation guide, the engine-contract document, the stub engine installer and the installer test suite; the two uncommitted harness files are explicitly escalated and outside this diff, and no tests were removed.

## Blocking

- none

## Test Removals

- none


