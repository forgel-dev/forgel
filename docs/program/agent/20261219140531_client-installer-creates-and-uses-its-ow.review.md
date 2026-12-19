# Task Review: Client installer creates and uses its own isolated dependency environment

- Task: `20261219140531_client-installer-creates-and-uses-its-ow`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-19T22:39:59+00:00

## Summary

This task changes the Forgel Code installer so that every installation owns and runs from a dedicated dependency environment: the client launcher and every launcher the installer places use that environment's interpreter in isolated mode, a combined installation joins the environment the engine installation creates (reached under the engine install root) while a client-only installation creates its own under the client prefix, the package is staged privately and placed into the environment only after it has been verified there so a failed preparation leaves a previous installation intact, and uninstall takes the client, launcher, PATH block and client-owned environment back without touching project data. The change is internally consistent across install.sh, the stand-in engine installer that mirrors the recorded engine contract, the new environment test suite and the existing installer tests that needed updating for the new installed layout; the README installation guide now states, accurately and in English, that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy. No test was removed, no test reads a documentation file, no unrelated, temporary or generated file appears in the attributed diff, the task's declared test command and QA pass, and the documentation criterion is verified by reading the text.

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

- FR-1/AC-1: installing or updating the client is one self-contained unattended action that creates and owns a dedicated dependency environment, places every runtime dependency of the installed products in it, and makes the installed client command and every launcher the installation places run with that environment and never with a runtime or package collection supplied elsewhere.: pass — install.sh creates the environment (own environment under the client prefix for a client-only run, the engine installation's environment for a combined run) and the placed launcher starts the environment's interpreter in isolated mode, so nothing outside the environment can change what it imports; the declared timeout/verdict and environment tests exercise exactly this, including a run with the machine's shared package locations poisoned.
- FR-1/AC-6 (first half): when the engine and the background service are installed together, the runtime capabilities they need — including publishing integration and usage accounting — live in that same created environment, and the installed commands and launchers of both products run with it.: pass — The engine installation reached at FORGEL_INSTALL_ROOT creates and owns the environment that carries the engine's runtime extras; the client joins that environment for a combined run. docs/engine-contract.md records the guarantee the client relies on (the interpreter under the engine install root's environment) and matches the engine side's documented installation guide, which now describes the same dedicated environment and extras.
- FR-2/AC-2: after the action the client is usable at once, including from a newly started terminal, with no dependency or environment step, even when no runtime dependency was present beforehand.: pass — The installation places the launcher and its PATH block itself and the fresh-login-shell check the installer performs is exercised by the attributed tests; the guide states the no-manual-step behaviour without contradiction.
- FR-3/AC-3: repeating the installation for the installed version succeeds and leaves one installation with one contribution to terminal start-up settings; a newer version replaces the previous installation and its environment with no older copy selected.: pass — The installer writes a single marked block guarded so sourcing it again yields one entry, and re-running reuses the one environment; the guide describes repeat and replacement in the same terms.
- FR-4/AC-4: when the environment or a required dependency cannot be prepared, the run ends unsuccessfully naming the failed step and next action, reports no installed version, and leaves a previously working installation working at its previous version with no partial or competing environment selected.: pass — The client package is built in a private area and placed into the environment only after it was checked there, so a failure never selects a partial environment; the failure paths print the failed step and the next action and withhold the success line. The guide states the same behaviour.
- FR-5/AC-5: removing the client takes back the installed client, the name it is reached by, its contribution to terminal start-up settings and the dependency environment created for it, while preserving the owner's project data and unrelated files.: pass — Uninstall removes the client, the launcher, the marked block from the candidate profiles and a client-owned environment, and for a shared engine environment removes only the client's own package; the guide documents this and the preservation of files the installer did not create.
- FR-6 (second half)/AC-6 (second half): a background service already running at installation or update time moves onto the newly installed copy so later work is served by it, running from the created environment.: pass — The run ends a running worker and starts one from the engine copy it installed (including a client-only change over a kept engine), reports that replacement together with the engine version, and leaves exactly one worker; the stand-in engine exposes the recorded daemon status/stop/ensure interface so the worker tests exercise the real installer path.
- FR-7/AC-7 (review-only): by review of the installation guide's text, it states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.: pass — README.md states all three: the installer creates and owns its own dependency environment that the installed client and launchers start from; no dependency, environment, activation or configuration step is needed before or after, including from a newly started terminal; and a running background service moves onto the newly installed copy. The surrounding text (combined vs client-only, uninstall, variables table) is consistent with it, and no automated test reads the guide.
- Process constraints: English artifacts, no documentation-reading tests, no removed tests, no unrelated/temporary/debug/generated files in the attributed change, coherent change that includes every file it needs.: pass — All attributed text is English; the attributed test files exercise the installer and the installed launcher, not documentation; no test removal was recorded; the attributed set (installer, the stand-in engine installer that mirrors the recorded contract, the environment suite, the installer/installed-copy tests and the two documents) is internally consistent, and the uncommitted main-repository test changes were correctly left out as escalated. QA and the task test command pass.

## Blocking

- none

## Test Removals

- none


