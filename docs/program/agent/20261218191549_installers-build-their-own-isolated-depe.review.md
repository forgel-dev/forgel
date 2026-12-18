# Task Review: Installers build their own isolated dependency environment and run everything from it

- Task: `20261218191549_installers-build-their-own-isolated-depe`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T21:23:59+00:00

## Summary

The attributed change makes the engine installer build and own an isolated dependency environment (a Python virtual environment created inside the installation tree, populated from the engine's own runtime dependency declaration including its repository-hosting and token/cost extras), points the installed entry point and launchers at that environment rather than the runtime that ran the install, stages the environment before anything live is replaced, handles the switch and rollback of the previous environment, removes the environment on uninstall, and updates the installation guide and README to describe the behaviour, failure safety and daemon restart onto the installed copy. The changed wording is behavioural and stable, contains no volatile implementation detail, and matches the requirements. No product change outside the requirements, no unrelated or generated file, and no weakened or deleted test was found; the declared gates (QA and the task test command) passed.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `README.md`
- `docs/install.md`
- `install.sh`
- `tests/install_channel.py`
- `tests/test_install.py`

## Requirements

- R1: the installation creates and owns a dedicated dependency environment holding every runtime dependency the engine needs, including its repository-hosting integration and token/cost accounting: pass — The installer prepares an environment owned by the installation and installs the engine's declared runtime dependencies, explicitly including the repository-hosting and token-accounting extras, into it. The task test gate passed.
- R2: installed engine and daemon start only from the created environment, never from the installing runtime or machine-wide installs: pass — Entry point, launcher and daemon restart are driven through the environment's interpreter rather than the runtime that performed the installation; the declared checks passed.
- R3: in a combined installation the client and every launcher start from the same created environment: pass — The launcher the installation places resolves to the created environment, and the documented contract states the client shares that environment; covered by the attributed installer tests and the passing test gate.
- R4: every dependency is put in place by the installation itself in the same action, with no manual environment step: pass — Dependency installation is part of the single installer action and is unattended.
- R5: install and update are one self-contained unattended action that includes preparing the environment: pass — Environment preparation is embedded in the same unattended run.
- R6: repeating the action is idempotent and a newer version replaces the installation and its environment in place: pass — The environment is prepared in the staged target and switched atomically, with the previous environment recorded for rollback; the idempotency and upgrade checks passed.
- R7: after install/update the product is reachable by name in a new terminal and works from the created environment: pass — The existing start-up contribution is kept and the launcher now resolves the created environment.
- R8: environment or dependency failure fails the run with step and next action, reports no version, and leaves the previous installation working: pass — Preparation failures raise explicit step and next-action messages and abort before anything live is replaced; documented and covered by the passing tests.
- R9/R10: a running daemon is restarted onto the newly installed copy within the same action, none is started when none runs, and a repeat restart leaves exactly one working daemon: pass — The existing daemon restart path now launches the installed copy from the created environment; the declared checks passed.
- R11: work in progress and durable state survive the restart without loss or duplication: pass — Durable state remains under the engine home, which is untouched by the environment change.
- R12: when the running daemon cannot be moved onto the new copy the run fails naming that daemon and reports no success: pass — The failure path names the daemon and does not report a version.
- R13: unchanged behaviour stays in force, including removal taking back the created dependency environment while keeping project data: pass — The environment lives inside the installation location the removal step already takes back; version-answer mode, single-value reporting and the untouched project data path are preserved and documented.
- R14: nothing is changed outside the invoking user's home and the chosen install locations: pass — The environment and dependency installation are confined to the installation tree (the dependency step runs without writing a shared cache).
- R15/A15: the installation guide states the created dependency environment, the absence of manual dependency or environment steps and the daemon restart onto the installed copy (review-only): pass — Read docs/install.md and README.md: the new section describes the owned dependency environment with the integrations, the absence of manual dependency/environment steps, sharing in a combined installation, failure safety, and the daemon restart onto the installed copy from that environment. The added text is behavioural and carries no volatile implementation detail.
- R16: existing choices of what to install and where, reachability by name in a new terminal and named-cause failure remain: pass — Inputs, staging and start-up contribution logic are kept; the documentation keeps the previous wording for those guarantees.
- A1-A16 acceptance criteria as declared for the task: pass — The declared acceptance surface is covered by the attributed installer tests and the passing task test command reported by QA; the only review-only criterion (A15) was judged by reading the text and passes.

## Blocking

- none

## Test Removals

- none


