# Agent Run: Installers build their own isolated dependency environment and run everything from it

- Task: `20261218191549_installers-build-their-own-isolated-depe`
- Status: `done`
- Repository: `main`
- Steps: 143
- Finished: 2026-12-18T21:16:35+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The installation's shared dependency environment lives at the `venv` entry inside FORGEL_INSTALL_ROOT, so a client installation placed alongside the engine can install itself into the same environment and point its launcher at it; the client repository's own installer change is outside this task per the specification.
- The client side of the combined installation is simulated in this repository's tests by installing a client distribution into the shared environment through its pip and placing its launcher in the same command directory.
- The runtime dependency set is read from the engine's declared runtime extras (`github`, `tokens`) plus unconditional dependencies; development extras are not installed.
- pip uses its normal package index configuration (including PIP_INDEX_URL and PIP_CONFIG_FILE from the invoking environment); tests point it at the local recorded distribution-channel stub.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 143
- Estimated input tokens (all calls): 22544846
- Provider input/output tokens: 31246142 / 134435
- Provider cache hit/miss tokens: 31046656 / 199486
- Estimated prompt at the end: 216546 tokens
- State: not needed

## Specification (`docs/program/specs/20261218191549_installers-build-their-own-isolated-depe.md`)

# Task Spec: Installers build their own isolated dependency environment and run everything from it

## Document Information

| Field | Value |
|-------|-------|
| Feature | Installers build their own isolated dependency environment and run everything from it |
| Project | — |
| Task | `20261218191549_installers-build-their-own-isolated-depe` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T20:46:56+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The installation of the engine currently runs the installed product with a runtime already present on the machine and relies on libraries installed elsewhere on that machine. The owner must never prepare a dependency environment, install packages or edit configuration by hand, and after an installation or update the installed engine, the daemon and, in a combined installation, the client must all run only from the dependency environment the installation itself creates.

**Outcome:** One installation or update action creates an isolated dependency environment owned by the installation, places every runtime dependency there — including the engine's repository-hosting integration and its token and cost accounting — and points every installed entry point and launcher, the daemon and the client in a combined installation at that environment, so nothing resolves to anything installed elsewhere on the machine. The result works immediately in a newly started terminal, a daemon running when the action completes is restarted onto the newly installed copy, removal takes back exactly what was added including the environment, and the installation guide describes this behaviour.

## Product Intent

The owner must be able to install and update Forgel and Forgel Code with one self-contained action and then use them without preparing dependency environments, installing packages or editing configuration by hand; the installed product must not rely on anything installed globally on the machine.

## User Experience

The owner performs the single install or update action, starts a new terminal and uses the installed product straight away. The engine and, in a combined installation, the client and the daemon all work with their full runtime capabilities, including the repository-hosting integration and token accounting, with no dependency environment visible to the owner. If a daemon was serving the project, the installation brings it onto the newly installed copy without a manual stop or start. Removing the installation takes back everything the installation added, including its dependency environment, and keeps the owner's own project data.

## Roadmap

—

## Goals

- Every installation and update creates its own isolated dependency environment and places all runtime dependencies, including the repository-hosting integration and token accounting, in it.
- All installed entry points and launchers — engine, daemon and, in a combined installation, client — use that environment and never anything installed globally on the machine.
- Installation and update are one self-contained action whose result works immediately in a newly started terminal with no manual steps.
- A daemon running when the action completes is restarted onto the newly installed copy within the same action, with exactly one working daemon and no lost state.
- Removal takes back everything the installation added, including the created environment, and the installation guide describes the behaviour.

## Non-Goals

- Delivering the matching change of the client repository itself; this task covers the engine repository's side of the installation contract and the combined installation it provides.
- Bundling or installing a runtime as part of the installation.
- Changing where the product is installed, the name it is reached by, the choices the installation reads, how it reports a result, or its unattended operation.
- Changing the release, planning, verification or review process.
- Adding a web interface or any further client surface.
- Introducing any dependency-management format for libraries or other scenarios.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-105: The engine and client installations must automatically install all dependencies into a separate isolated environment they create and switch every installed executable and launcher — engine, client and daemon — to it; nothing may rely on a globally installed runtime or globally installed packages; installation and update are one self-contained action with no manual dependency or environment steps and must work right after installation, including the dependencies the engine and client need such as the repository-hosting integration and token counting. | Owner request, requirement 3; recorded in the user decision log as D-105 |
| — | D-024: The owner will not hand-edit configuration or otherwise repair a misbehaving installation by hand; the delivered installation must work as shipped. | Owner message; recorded as D-024 |
| — | D-027: The owner will not hand-edit configuration or repair a misbehaving installation by hand; the delivered installation must work as shipped, including from a new terminal after installation. | Owner message; recorded as D-027 |
| — | D-023: Automated checks that read documentation text are forbidden by the project's process rules; correctness of documentation is judged by reading it. | Owner message; recorded as D-023 |

## Functional Requirements

- **FR-1**: R1: The installation creates and owns a dedicated dependency environment for the installation and places there every runtime dependency the engine needs, including its repository-hosting integration and its token and cost accounting.
- **FR-2**: R2: The installed engine and the daemon start only from the runtime and dependency set of the environment created for that installation, never from the runtime that carried out the installation or from anything installed elsewhere on the machine, and keep working after those outside runtimes or libraries change or disappear.
- **FR-3**: R3: In a combined installation of engine and client, the installed client and every launcher placed for either of them also start from the environment created for the installation, so all installed entry points share one dependency set.
- **FR-4**: R4: Every dependency is put in place by the installation itself during the same action; the owner is never required to prepare, activate or extend a dependency environment before or after.
- **FR-5**: R5: Installing and updating are the same single self-contained action; preparing the dependency environment and its contents is part of that action, and the action stays unattended and asks no questions.
- **FR-6**: R6: Repeating the action is idempotent: for the already installed version it leaves one coherent installation working from its environment, and for a newer version it replaces the installation in place with a dependency environment matching the installed version and leaves no older copy selected.
- **FR-7**: R7: After a successful installation or update, the installed product is reachable by name in a newly started terminal and works at once from the created environment, with no manual change to terminal start-up settings.
- **FR-8**: R8: When the dependency environment cannot be prepared or a required dependency cannot be obtained, the run ends unsuccessfully, states the failed step and the next action, reports no version, and leaves a previously working installation working at its previous version with nothing partially replaced.
- **FR-9**: R9: When a daemon of the owner's installation is running at the moment an installation or update completes, the installation restarts that daemon as part of the same action, so afterwards the daemon serving the project is the newly installed copy running from the created environment, the earlier process no longer serves, only one daemon serves the project, and the owner stops, starts or reconfigures nothing by hand.
- **FR-10**: R10: An installation with no daemon running starts none, while repeating an installation of the already installed version with a daemon running restarts it on that version and leaves one working daemon.
- **FR-11**: R11: Work in progress when a daemon is restarted by an installation continues on the restarted daemon, and recorded work and durable state are kept without loss or duplication.
- **FR-12**: R12: When the running daemon cannot be brought onto the newly installed copy, the run ends unsuccessfully naming that daemon and never reports success while the previous copy keeps serving.
- **FR-13**: R13: Behaviour not replaced by this change stays in force: the version-answering mode changes nothing, a successful run reports exactly one value separately from its messages, and removal takes back exactly what the installation added — the installed product, the name it is reached by, its contribution to terminal start-up settings and the dependency environment it created — while keeping the owner's other settings and project data.
- **FR-14**: R14: Installation and update change nothing outside the invoking user's own home and the installation locations chosen for the product.
- **FR-15**: R15: The installation guide states that the installation creates and uses its own dependency environment holding all runtime dependencies, that no manual dependency or environment step is needed, and that a running daemon is restarted onto the installed copy; the text is judged by reading it.
- **FR-16**: R16: The installation keeps choosing what to install and where through the same choices as before, and keeps its guarantees that the installed product is reachable by name in a newly started terminal and that a failed run ends unsuccessfully with a named cause and next action.

## User Stories

- As the owner, I want one self-contained install or update action that brings all dependencies with it, so that I never prepare a dependency environment or install packages by hand.
- As the owner, I want the installed engine, daemon and client to use only the environment the installation created, so that anything installed globally on the machine cannot affect the installed product.
- As the owner, I want a running daemon to be restarted onto the newly installed copy as part of the installation, so that the new version takes effect without manual stopping or starting.
- As the owner, I want a newly started terminal to use the installed product immediately after installation, so that no start-up configuration has to be edited by hand.
- As the owner, I want removal to take back exactly what the installation added, including its dependency environment, without touching my project data.

## Acceptance Criteria

- **AC-1**: A1: After an installation, the installed engine and the daemon work from the runtime and dependency locations that belong to the environment made for that installation and to no shared location on the machine.
- **AC-2**: A2: With the machine's shared libraries unavailable, the installed engine and the daemon still start and the repository-hosting integration and token accounting still work.
- **AC-3**: A3: In a combined engine and client installation, the installed client and every launcher placed by the installation use the environment made for that installation rather than the runtime that carried out the installation.
- **AC-4**: A4: The owner performs one installation action and then uses the installed product in a newly started terminal with no dependency, environment or configuration step in between.
- **AC-5**: A5: One installation action on a machine that has none of the engine's runtime dependencies installed anywhere produces a working installation whose dependencies all live in the environment made for it.
- **AC-6**: A6: Running the action again for the installed version succeeds, leaves one installation and one contribution to terminal start-up settings, and the environment stays usable.
- **AC-7**: A7: Running the action for a newer version replaces the installation, leaves no older version selected, and the environment corresponds to the installed version.
- **AC-8**: A8: When preparation of the environment or of a dependency fails, the run ends unsuccessfully stating the failed step and the next action, reports no version, and a previously working installation still works at its previous version.
- **AC-9**: A9: With a daemon running before an installation or update, after a successful run the process serving the project uses the newly installed copy and the created environment, the earlier process no longer serves, and exactly one daemon serves the project.
- **AC-10**: A10: With no daemon running, an installation starts none; repeating an installation of the installed version while a daemon runs restarts it on that version and leaves one working daemon.
- **AC-11**: A11: Work in progress and durable state recorded before a restart caused by an installation are intact and not duplicated after the daemon serves the newly installed copy.
- **AC-12**: A12: When the running daemon cannot be brought onto the newly installed copy, the run ends unsuccessfully naming that daemon and reports no success.
- **AC-13**: A13: The version-answering mode leaves the machine untouched; a successful run reports exactly one value separately from its messages; removal removes the installed product, the name it is reached by, its contribution to terminal start-up settings and the created dependency environment, and keeps the owner's project data.
- **AC-14**: A14: No change is made outside the invoking user's own home and the installation locations chosen for the product.
- **AC-15**: A15: The installation guide's text describes the created dependency environment, the absence of manual dependency or environment steps and the daemon restart on installation, judged by review of the text.
- **AC-16**: A16: The installation still honours the existing choice of what to install and where, still makes the installed product reachable by name in a newly started terminal, and still ends unsuccessfully with a named cause and next action when a step fails.

## Work Packages

### 1. Isolated dependency environment used by every installed entry point
- R1: The installation creates and owns a dedicated dependency environment for the installation and places there every runtime dependency the engine needs, including its repository-hosting integration and its token and cost accounting.
- R2: The installed engine and the daemon start only from the runtime and dependency set of the environment created for that installation, never from the runtime that carried out the installation or from anything installed elsewhere on the machine, and keep working after those outside runtimes or libraries change or disappear.
- R3: In a combined installation of engine and client, the installed client and every launcher placed for either of them also start from the environment created for the installation, so all installed entry points share one dependency set.
- R4: Every dependency is put in place by the installation itself during the same action; the owner is never required to prepare, activate or extend a dependency environment before or after.
- A1: After an installation, the installed engine and the daemon work from the runtime and dependency locations that belong to the environment made for that installation and to no shared location on the machine.
- A2: With the machine's shared libraries unavailable, the installed engine and the daemon still start and the repository-hosting integration and token accounting still work.
- A3: In a combined engine and client installation, the installed client and every launcher placed by the installation use the environment made for that installation rather than the runtime that carried out the installation.
- A4: The owner performs one installation action and then uses the installed product in a newly started terminal with no dependency, environment or configuration step in between.

### 2. One self-contained action for installing and updating
- R5: Installing and updating are the same single self-contained action; preparing the dependency environment and its contents is part of that action, and the action stays unattended and asks no questions.
- R6: Repeating the action is idempotent: for the already installed version it leaves one coherent installation working from its environment, and for a newer version it replaces the installation in place with a dependency environment matching the installed version and leaves no older copy selected.
- R7: After a successful installation or update, the installed product is reachable by name in a newly started terminal and works at once from the created environment, with no manual change to terminal start-up settings.
- R8: When the dependency environment cannot be prepared or a required dependency cannot be obtained, the run ends unsuccessfully, states the failed step and the next action, reports no version, and leaves a previously working installation working at its previous version with nothing partially replaced.
- A5: One installation action on a machine that has none of the engine's runtime dependencies installed anywhere produces a working installation whose dependencies all live in the environment made for it.
- A6: Running the action again for the installed version succeeds, leaves one installation and one contribution to terminal start-up settings, and the environment stays usable.
- A7: Running the action for a newer version replaces the installation, leaves no older version selected, and the environment corresponds to the installed version.
- A8: When preparation of the environment or of a dependency fails, the run ends unsuccessfully stating the failed step and the next action, reports no version, and a previously working installation still works at its previous version.

### 3. Running daemon restarted onto the newly installed copy
- R9: When a daemon of the owner's installation is running at the moment an installation or update completes, the installation restarts that daemon as part of the same action, so afterwards the daemon serving the project is the newly installed copy running from the created environment, the earlier process no longer serves, only one daemon serves the project, and the owner stops, starts or reconfigures nothing by hand.
- R10: An installation with no daemon running starts none, while repeating an installation of the already installed version with a daemon running restarts it on that version and leaves one working daemon.
- R11: Work in progress when a daemon is restarted by an installation continues on the restarted daemon, and recorded work and durable state are kept without loss or duplication.
- R12: When the running daemon cannot be brought onto the newly installed copy, the run ends unsuccessfully naming that daemon and never reports success while the previous copy keeps serving.
- A9: With a daemon running before an installation or update, after a successful run the process serving the project uses the newly installed copy and the created environment, the earlier process no longer serves, and exactly one daemon serves the project.
- A10: With no daemon running, an installation starts none; repeating an installation of the installed version while a daemon runs restarts it on that version and leaves one working daemon.
- A11: Work in progress and durable state recorded before a restart caused by an installation are intact and not duplicated after the daemon serves the newly installed copy.
- A12: When the running daemon cannot be brought onto the newly installed copy, the run ends unsuccessfully naming that daemon and reports no success.

### 4. Installation behaviour that stays and the documented behaviour
- R13: Behaviour not replaced by this change stays in force: the version-answering mode changes nothing, a successful run reports exactly one value separately from its messages, and removal takes back exactly what the installation added — the installed product, the name it is reached by, its contribution to terminal start-up settings and the dependency environment it created — while keeping the owner's other settings and project data.
- R14: Installation and update change nothing outside the invoking user's own home and the installation locations chosen for the product.
- R15: The installation guide states that the installation creates and uses its own dependency environment holding all runtime dependencies, that no manual dependency or environment step is needed, and that a running daemon is restarted onto the installed copy; the text is judged by reading it.
- R16: The installation keeps choosing what to install and where through the same choices as before, and keeps its guarantees that the installed product is reachable by name in a newly started terminal and that a failed run ends unsuccessfully with a named cause and next action.
- A13: The version-answering mode leaves the machine untouched; a successful run reports exactly one value separately from its messages; removal removes the installed product, the name it is reached by, its contribution to terminal start-up settings and the created dependency environment, and keeps the owner's project data.
- A14: No change is made outside the invoking user's own home and the installation locations chosen for the product.
- A15: The installation guide's text describes the created dependency environment, the absence of manual dependency or environment steps and the daemon restart on installation, judged by review of the text.
- A16: The installation still honours the existing choice of what to install and where, still makes the installed product reachable by name in a newly started terminal, and still ends unsuccessfully with a named cause and next action when a step fails.

## End-to-end Scope

—

## Scope Boundaries

- The installation creates and owns an isolated dependency environment for every installation and update.
- All runtime dependencies the engine needs, including its repository-hosting integration and its token and cost accounting, are placed in that environment by the installation itself.
- The installed engine, the daemon and every launcher the installation places run from that environment rather than from any shared location on the machine, including the client in a combined installation.
- Installation and update stay one self-contained, unattended action whose result is usable at once in a newly started terminal.
- A daemon running when an installation or update completes is restarted as part of the same action and afterwards serves the newly installed copy.
- Removal takes back exactly what the installation added, including the dependency environment it created.
- The installation guide describes the self-contained dependency environment behaviour.
- Delivering the matching change of the client repository itself; this task covers the engine repository's side of the installation contract and the combined installation it provides.
- Bundling or installing a runtime as part of the installation.
- Changing where the product is installed, the name it is reached by, the choices the installation reads, how it reports a result, or its unattended operation.
- Changing the release, planning, verification or review process.
- Adding a web interface or any further client surface.
- Introducing any dependency-management format for libraries or other scenarios.

## Risks

- The installation needs network access to obtain dependencies; an unreachable channel must fail clearly rather than leave a half-built environment.
- Only a basic runtime is guaranteed on the machine before installation; a machine or version for which a required dependency cannot be obtained must fail explicitly and non-destructively.
- Coordination with the client's own installation: if its expectations about the shared environment and the launchers differ from the contract delivered here, a combined installation could leave the client using a different runtime.
- Restarting a running daemon during installation may interrupt work in progress; durable state and continuing work must not be lost or duplicated.
- Installations made before this change must be upgradable by the same action without leaving the old dependence on an outside runtime behind.
- The installation guide cannot be enforced by automated checks by project rule, so its accuracy depends on review.

## Open Questions

- None.

## Assumptions

- A runtime already present on the machine at installation time may be used to build the environment, but after installation every entry point and launcher resolves its runtime and dependencies from the environment the installation created, even if that outside runtime later changes or disappears.
- In a combined installation the client and any launcher placed for it share the dependency environment the installation creates.
- The client repository's own installation change delivers its side of the contract; this task guarantees the environment, launcher and combined-installation behaviour that side relies on.
- The installation guide of the engine repository is the documentation updated by this task and is verified by reading it.
- The existing choices of what to install and where, the way a run reports its result, and the unattended mode stay unchanged.

## Related Documents

- docs/install.md
- FORGEL.md
- AGENTS.md
- PLAN.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial task specification: the engine-side installation creates an isolated dependency environment, switches every installed entry point and launcher to it, makes installation and update one self-contained action usable in a newly started terminal, restarts a running daemon onto the installed copy, and documents the behaviour.
- 1.1.0 — Requirements and acceptance grouped into four cohesive work packages of at most four acceptance criteria each; implementation wording removed from requirements, acceptance, constraints, goals, user stories and risks; documentation judged by review only.
- 1.2.0 — Every work package given a title and integer indices; remaining technical wording replaced with observable behaviour.


## Summary

The engine installer now creates and owns an isolated dependency environment for every installation and update, installs into it every runtime dependency the engine declares (including the `github` and `tokens` extras that carry repository-hosting integration and token/cost accounting), and runs the installed engine, its launcher and the restarted daemon from that environment's own runtime instead of the interpreter that performed the installation.

Changes:
- `install.sh`: after staging and publishing the version tree, creates a copied-interpreter virtual environment inside it, reads the runtime dependency set from the staged `pyproject.toml` (source installs) or from the distribution's core `METADATA` `Requires-Dist`/`Provides-Extra` for the runtime extras (distribution-channel wheel installs), and installs those dependencies with pip in non-interactive mode. Every preparation step fails with a named step and next action, reports no version and leaves the previous installation untouched (staging happens before any live state changes, and the published tree, dependency-environment link and launcher are rolled back on any later failure). An atomic `$INSTALL_ROOT/venv` link points at the installed version's environment, the `forgel` launcher execs that environment's runtime, and the engine's existing session check now proves the prepared engine starts from the created environment. Updates replace the environment with one matching the installed version and delete the old version tree with its environment; removal deletes the installation root including the environment; `--resolve` still changes nothing. Existing daemon-restart behaviour now runs the new daemon from the created environment.
- `docs/install.md` and `README.md`: state that the installation creates and uses its own dependency environment holding all runtime dependencies, that no manual dependency or environment step is needed, that the installed engine/daemon/client launchers use it exclusively, that updates replace it, that removal takes it back and that a running daemon is restarted onto the installed copy from that environment.
- `tests/install_channel.py`: the recorded local PEP 503 distribution-channel stub used by the installer tests.
- `tests/test_install.py`: existing tests now serve runtime dependencies from the local stub channel; added tests covering creation and exclusive use of the environment (including `cryptography` signing and token accounting via the engine's own code), survival after the outside runtime and its libraries disappear, the installed daemon running from the installed copy/environment after upgrade and repeat, dependency/environment preparation failures on fresh and existing installations, idempotent repeat, upgrade replacing the environment, uninstall removing the environment, channel installs from wheel metadata (excluding non-runtime extras), and a simulated combined engine+client installation sharing the created environment.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `docs/install.md`
- `install.sh`
- `tests/install_channel.py`
- `tests/test_install.py`

## Commands

- `["git", "log", "--oneline", "-20"]` → exit 0
- `["ls", "-la"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["ls", "docs/program/plans"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["ls", "docs/program/releases"]` → exit 0
- `["ls", "docs/program/releases/20261218141445506607_both-installers-create-their-own-isolated-virtua"]` → exit 0
- `["ls", "docs/program/repos"]` → exit 0
- `["git", "log", "--oneline", "--", "install.sh"]` → exit 0
- `["git", "log", "-S", "forgel-code", "--oneline", "--", "install.sh"]` → exit 0
- `["ls", "-la", "tmp"]` → exit 0
- `["ls", "-la", ".forgel"]` → exit 0
- `["ls", "-la", ".."]` → exit 0
- `["ls", "docs/program/requests"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["ls", "-la", "docs/program/requests/taken"]` → exit 0
- `["python3", "-V"]` → exit 0
- `["python3", "-c", "import sys, sysconfig; print(sys.executable); print(sys.base_prefix); print(sysconfig.get_config_var('Py_ENABLE_SHARED'))"]` → exit 0
- `["python3", "-m", "pip", "--version"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "probe_install_env.py", "-v"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.probe_install_env", "-v"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 2
- `["python3", "-m", "unittest", "tests.probe_install_env", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.probe_install_env", "-v"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 2
- `["bash", "-n", "install.sh"]` → exit 2
- `["python3", "-m", "unittest", "tests.probe_install_env", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.probe_install_env", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.probe_install_env", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.probe_install_env", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.probe_install_env", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.probe_install_env", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.probe_install_env", "-v"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_installation_creates_and_uses_its_own_dependency_environment", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_installed_engine_and_daemon_survive_the_outside_runtime", "tests.test_install.InstallerTest.test_a_dependency_failure_leaves_the_previous_installation_working", "tests.test_install.InstallerTest.test_a_dependency_failure_on_a_fresh_install_selects_nothing", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_installed_engine_and_daemon_survive_the_outside_runtime", "tests.test_install.InstallerTest.test_a_restarted_daemon_runs_from_the_created_environment", "tests.test_install.InstallerTest.test_repeating_the_installation_restarts_the_daemon_in_the_environment", "-v"]` → exit 1
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_a_restarted_daemon_runs_from_the_created_environment", "tests.test_install.InstallerTest.test_repeating_the_installation_restarts_the_daemon_in_the_environment", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_a_broken_environment_preparation_fails_with_the_step", "tests.test_install.InstallerTest.test_repeating_the_installation_keeps_one_environment_working", "tests.test_install.InstallerTest.test_upgrade_replaces_the_environment_of_the_older_version", "tests.test_install.InstallerTest.test_uninstall_takes_back_the_created_dependency_environment", "tests.test_install.InstallerTest.test_combined_installation_shares_the_created_environment", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.probe_install_env", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.probe_install_env", "-v"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_channel_installation_installs_the_declared_dependencies", "-v"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_channel_installation_installs_the_declared_dependencies", "tests.test_install.InstallerTest.test_combined_installation_shares_the_created_environment", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install"]` → exit 0

## Final Test Output

```
........................................
----------------------------------------------------------------------
Ran 40 tests in 410.422s

OK

```

## Actions

- search_files: install.sh @ . — Find installer-related files
- list_files — Look at docs list
- read_file: install.sh — Read installer header and structure
- read_file: docs/install.md — Read installation guide
- read_file: install.sh — Read installer helper parse/install logic
- read_file: install.sh — Continue reading installer helper
- read_file: install.sh — Read the remaining shell portion of installer
- read_file: tests/test_install.py — Read existing installer tests
- read_file: tests/test_install.py — Read the rest of installer tests
- read_file: pyproject.toml — Read engine dependencies
- search_files: tiktoken|cryptography @ src — Find optional dependency usage in engine
- bash: git log --oneline -20 — Review recent history for related work in this release
- run: ['git', 'log', '--oneline', '-20'] — Review recent history for related work in this release
- read_file: src/forgel/tokens.py — Understand token accounting dependency
- search_files: forgel-code|FORGEL_CLIENT|client_root|client installer @ install.sh — See whether engine installer places the client
- search_files: FORGEL_CLIENT|forgel-code|FORGEL_CODE|client @ tests/test_install.py — Look for client in installer tests
- run: ['ls', '-la'] — List repo root to see any client install script
- search_files: combined|forgel-code|FORGEL_CODE @ docs *.md — Search docs for combined installation contract
- search_files: FORGEL_BIN_DIR|FORGEL_INSTALL_ROOT|FORGEL_PYTHON|FORGEL_SOURCE|FORGEL_REF @ . — Find all references to installer inputs
- search_files: install @ README.md — Read README install section
- search_files: FORGEL_INSTALLER|installer @ src — Find engine-side installer contract code
- read_file: CHANGELOG.md — Read recent changelog for this release's installer work
- search_files: installer|install\.sh|venv|environment @ docs/program/specs *.md — List sibling specs in this release for installer contract
- run: ['ls', 'docs/program/specs'] — List sibling task specs in the current release
- run: ['ls', 'docs/program'] — List program artifacts
- run: ['ls', 'docs/program/plans'] — List plans
- read_files: 3 file(s) — Read prior related specs to understand existing contract
- read_file: docs/program/plans/20261218141512_both-installers-create-their-own-isolate.md — Read the plan for this release
- run: ['ls', 'docs/program/tasks'] — List task records
- run: ['ls', 'docs/program/releases'] — List release records
- run: ['ls', 'docs/program/releases/20261218141445506607_both-installers-create-their-own-isolated-virtua'] — List files in current release
- run: ["cat", "docs/program/tasks/20261218191549_installers-build-their-own-isolated-depe.json"] — Read current task record
- read_file: docs/program/releases/20261218141445506607_both-installers-create-their-own-isolated-virtua/plan.md — Read current release plan for task split
- read_file: docs/program/tasks/20261218191549_installers-build-their-own-isolated-depe.json — Read task record state
- search_files: venv|virtual env|PIP_INDEX_URL|pip install @ tests — Find existing tests using venv or pip stubs
- search_files: venv|environment created|dependency environment @ docs/program/releases/20261218141445506607_both-installers-create-their-own-isolated-virtua — Read audit findings for this release
- read_file: docs/program/releases/20261218141445506607_both-installers-create-their-own-isolated-virtua/audit.md — Read latest release audit findings
- run: ['ls', 'docs/program/repos'] — List repository records
- search_files: forgel-code|client installer|combined @ docs/program — Find recorded contract about client installer
- read_files: 3 file(s) — Read repository responsibilities and product description
- read_file: tests/e2e/run_release_session_e2e.py — Read e2e combined installation handling
- search_files: _daemon_surface_client_root|_daemon_surface_environment @ tests/e2e/run_release_session_e2e.py — Find e2e client stub helper
- read_file: tests/e2e/run_release_session_e2e.py — Read e2e environment and client stub
- search_files: FORGEL_CODE_SOURCE|FORGEL_ENGINE_SOURCE|forgel-code-launcher|client_root @ . — Find client installer contract references in this repo
- search_files: FORGEL_CODE|forgel_code @ src — Check engine-side client references
- run: ['git', 'log', '--oneline', '--', 'install.sh'] — Check install.sh history
- run: ['git', 'log', '-S', 'forgel-code', '--oneline', '--', 'install.sh'] — Check whether install.sh ever referenced the client
- search_files: install_client\(|forgel-code|forgel_code @ tests/e2e/run_release_session_e2e.py — See e2e expectations of client installation layout
- read_file: tests/e2e/run_release_session_e2e.py — Read combined installation scenario expectations
- run: ['ls', '-la', 'tmp'] — Inspect tmp folder for client repo copy
- run: ['ls', '-la', '.forgel'] — Inspect .forgel folder
- run: ['ls', '-la', '..'] — Check repository siblings only to see if code repo is present in workspace
- run: ["ls", "docs/program/requests"] — List product request records
- run: ["ls", "-la", "docs/program/agent"] — Find task transcript/state files
- run: ['ls', 'docs/program/requests'] — List product request records
- run: ['ls', 'docs/program/agent'] — List agent artifact files
- search_files: environment|installer|venv|client @ docs/program/requests/20261218123838957852_handle-user-messages-and-commands-inside-the-daemon-main-loo.md — Read owner's installer request text
- search_files: isolated|globally installed|venv|virtual environment @ docs/program/requests — Locate owner request behind the installer work
- run: ["ls", "-la", "docs/program/requests/pending"] — List pending requests
- run: ['ls', '-la', 'docs/program/requests/taken'] — List taken requests
- read_files: 2 file(s) — Read the owner request that produced this release
- read_file: docs/program/requests/taken/20261218193342707028-677e80bf.json — Read owner request about installers
- search_files: forgel-launcher|Installed by the Forgel installer|sh-launcher|PYTHON_LAUNCHER @ tests — Find tests asserting launcher contents
- search_files: forgel-launcher|sys\.executable|--home|daemon @ src/forgel/daemon.py — See how the daemon is spawned and identified
- read_file: src/forgel/daemon.py — Read daemon spawn logic
- run: ['python3', '-V'] — Check available runtime for installer tests
- run: ['python3', '-c', "import sys, sysconfig; print(sys.executable); print(sys.base_prefix); print(sysconfig.get_config_var('Py_ENABLE_SHARED'))"] — Check interpreter layout
- run: ['python3', '-c', "import subprocess, sys, tempfile, pathlib, os, shutil; d = pathlib.Path('tmp/probe-venv'); shutil.rmtree(d, ignore_errors=True); r = subprocess.run([sys.executable, '-m', 'venv', '--copies', str(d)], capture_output=True, text=True); print(r.returncode, r.stderr[:500]); p = d/'bin'/'python'; print(p.exists(), p.is_symlink()); r = subprocess.run([str(p), '-c', 'import sys; print(sys.executable); print(sys.prefix); print(sys.base_prefix)'], capture_output=True, text=True); print(r.returncode, r.stdout, r.stderr[:300])"] — Probe venv creation with --copies and prefix resolution
- run: ['python3', '-m', 'pip', '--version'] — Check pip version available for venv ensurepip
- write_file: tests/probe_install_env.py — Probe venv and pip behavior in this environment
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'probe_install_env.py', '-v'] — Run probe test
- read_file: src/forgel/providers/github_auth.py — Read GitHub App signing code that imports cryptography
- search_files: registry|jurisdiction @ src/forgel paths.py — Find how engine locates data directories
- search_files: data/registry|data/jurisdiction|REGISTRY|JURISDICTION @ src/forgel — Find data path resolution in engine
- read_file: src/forgel/config.py — Read default registry/jurisdiction path resolution
- write_file: tests/probe_install_env.py — Probe pip marker evaluation and local wheel/stub index behavior
- run: ['ls', 'tests'] — Inspect test directory layout
- search_files: ^from |^import  @ tests/test_install.py — See test imports style
- write_file: tests/install_channel.py — Add the recorded distribution-channel stub for installer tests
- write_file: tests/probe_install_env.py — Probe pip against the stub index and marker behavior
- run: ['python3', '-m', 'unittest', 'tests.probe_install_env', '-v'] — Run probe against stub channel
- search_files: tokenizer_name|count_tokens @ src/forgel — Find observable token accounting surface
- search_files: def main|subcommand|add_parser|tasks|projects|doctor|version @ src/forgel/entry.py — Inspect engine CLI surface for testing installed engine
- read_file: src/forgel/cli.py — Find CLI command that reports tokenizer
- search_files: def command_doctor|def doctor|github @ src/forgel/cli.py — Check doctor command options and github reporting
- read_file: src/forgel/providers/github_auth.py — Inspect GithubAuth status method
- search_files: cmd_doctor|"doctor"|doctor.*add_argument|--json @ src/forgel/cli.py — Check doctor command JSON output support
- read_file: src/forgel/cli.py — Read doctor report format
- read_file: src/forgel/providers/github_auth.py — Check GithubAuth constructor and secret names
- read_file: tests/test_daemon_command_surface_gate.py — Check gate test expectations about install.sh
- edit_file: install.sh — Import the standard email parser for reading wheel metadata
- edit_file: install.sh — Add installer constants for the dependency environment
- edit_file: install.sh — Add dependency environment creation and dependency installation
- edit_file: install.sh — Verify the prepared engine starts from the created dependency environment
- edit_file: install.sh — Expose the dependency environment step to install.sh
- edit_file: install.sh — Verify the prepared engine starts from the created dependency environment
- edit_file: install.sh — Expose the dependency environment step to install.sh
- search_files: ^DAEMON_STOPPED=|^cleanup\(\)|^rollback\(\)|^do_install\(\)|^do_uninstall\(\) @ install.sh — Locate shell sections to edit
- read_file: install.sh — Read shell state variables
- read_file: install.sh — Read install flow to edit
- read_file: install.sh — Read cleanup function
- read_file: install.sh — Read end of install and uninstall flow
- edit_file: install.sh — Add installer state for the dependency environment and rollback
- edit_file: install.sh — Roll back a failed install and clean staging artifacts
- edit_file: install.sh — Restore the previous launcher, dependency environment link and start-up block on failure
- edit_file: install.sh — Build the dependency environment before going live and point the launcher at it
- edit_file: install.sh — Mark a completed installation committed before cleanup of old copies
- edit_file: install.sh — Leave no partial install location after a failed first installation
- run: ['sh', '-n', 'install.sh'] — Check installer shell syntax
- read_file: install.sh — Find syntax error location
- search_files: ^PYTHON$|^HELPER= @ install.sh — Check heredoc delimiters
- read_file: install.sh — Inspect edited install flow for quoting errors
- write_file: tests/probe_install_env.py — Locate unmatched shell quotation
- run: ['python3', '-m', 'unittest', 'tests.probe_install_env', '-v'] — Find unmatched quote in shell portion
- write_file: tests/probe_install_env.py — Diagnose shell syntax error
- run: ['python3', '-m', 'unittest', 'tests.probe_install_env', '-v'] — Diagnose shell syntax error
- run: ['sh', '-n', 'install.sh'] — Re-check installer syntax
- run: ['bash', '-n', 'install.sh'] — Check installer syntax under bash
- write_file: tests/probe_install_env.py — Inspect heredoc ending and direct sh syntax check
- run: ['python3', '-m', 'unittest', 'tests.probe_install_env', '-v'] — Inspect heredoc ending and syntax check result
- write_file: tests/probe_install_env.py — Isolate the quoting failure by truncation
- run: ['python3', '-m', 'unittest', 'tests.probe_install_env', '-v'] — Isolate the quoting failure
- write_file: tests/probe_install_env.py — Find which helper line breaks shell parsing
- run: ['python3', '-m', 'unittest', 'tests.probe_install_env', '-v'] — Find helper line breaking shell parse
- write_file: tests/probe_install_env.py — Bisect the helper prefix that breaks shell parsing
- run: ['python3', '-m', 'unittest', 'tests.probe_install_env', '-v'] — Bisect failing helper prefix
- write_file: tests/probe_install_env.py — Compare original and minimal snippets for shell parsing
- run: ['python3', '-m', 'unittest', 'tests.probe_install_env', '-v'] — Compare shell parsing of heredoc snippets
- write_file: tests/probe_install_env.py — Check whether shells skip heredoc content inside command substitution
- run: ['python3', '-m', 'unittest', 'tests.probe_install_env', '-v'] — Check shell heredoc skipping behavior
- write_file: tests/probe_install_env.py — Verify shell heredoc parsing behavior from a file
- run: ["python3", "-m", "unittest", "tests.probe_install_env", "-v"] — Verify heredoc parsing from a file
- run: ['python3', '-m', 'unittest', 'tests.probe_install_env', '-v'] — Verify heredoc parsing from a file
- edit_file: install.sh — Keep the helper lexically balanced for the shell heredoc
- run: ['sh', '-n', 'install.sh'] — Re-check installer shell syntax
- search_files: ^from tests\.|^from \.|^import fixtures|sys\.path\.insert @ tests — See how tests import helper modules under discover
- read_file: src/forgel/cli.py — Read end of doctor command to know its exit code
- read_file: src/forgel/entry.py — Read engine entry to understand command forwarding
- search_files: github\.app_id|FORGEL_GITHUB_APP_ID @ src/forgel — Find secret env names for GitHub App
- read_file: src/forgel/secrets.py — Read secret environment names
- edit_file: tests/test_install.py — Add the local package index and runtime dependency wheels to the installer tests
- edit_file: tests/test_install.py — Serve runtime dependencies from the local index in every installer test
- edit_file: tests/test_install.py — Add helpers to inspect the installed dependency environment
- edit_file: tests/test_install.py — Add tests for the isolated dependency environment, upgrades, failures, daemon restart and combined installation
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_installation_creates_and_uses_its_own_dependency_environment', '-v'] — Run the new dependency environment install test
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_installed_engine_and_daemon_survive_the_outside_runtime', 'tests.test_install.InstallerTest.test_a_dependency_failure_leaves_the_previous_installation_working', 'tests.test_install.InstallerTest.test_a_dependency_failure_on_a_fresh_install_selects_nothing', '-v'] — Run survival and dependency-failure installer tests
- search_files: _worker_engine|"engine"|def daemon_status @ src/forgel/client_cli.py — Find how daemon status reports engine copy
- read_file: src/forgel/client_cli.py — Read daemon status engine reporting
- edit_file: tests/test_install.py — Assert the daemon runs the installed launcher after the outside runtime disappeared
- search_files: def envelope|def write\( @ src/forgel/client_cli.py — Check JSON envelope shape for daemon status
- read_file: src/forgel/client_cli.py — Read envelope format
- edit_file: tests/test_install.py — Add a daemon status helper reporting its engine copy and version
- edit_file: tests/test_install.py — Verify the daemon reports the installed engine after the outside runtime disappeared
- edit_file: tests/test_install.py — Assert the restarted daemon serves the newly installed copy from the created environment
- edit_file: tests/test_install.py — Use a readable assertion for the launcher runtime path
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_installed_engine_and_daemon_survive_the_outside_runtime', 'tests.test_install.InstallerTest.test_a_restarted_daemon_runs_from_the_created_environment', 'tests.test_install.InstallerTest.test_repeating_the_installation_restarts_the_daemon_in_the_environment', '-v'] — Run daemon restart and survival tests
- edit_file: install.sh — Replace the environment symlink atomically instead of moving onto a followed link
- edit_file: install.sh — Expose the environment link step to install.sh
- edit_file: install.sh — Switch the active dependency environment through the atomic helper
- edit_file: install.sh — Restore the previous environment link through the atomic helper
- edit_file: install.sh — Drop the stale temporary link cleanup
- run: ['sh', '-n', 'install.sh'] — Check syntax after link helper changes
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_a_restarted_daemon_runs_from_the_created_environment', 'tests.test_install.InstallerTest.test_repeating_the_installation_restarts_the_daemon_in_the_environment', '-v'] — Re-run daemon environment tests after the atomic link fix
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_a_broken_environment_preparation_fails_with_the_step', 'tests.test_install.InstallerTest.test_repeating_the_installation_keeps_one_environment_working', 'tests.test_install.InstallerTest.test_upgrade_replaces_the_environment_of_the_older_version', 'tests.test_install.InstallerTest.test_uninstall_takes_back_the_created_dependency_environment', 'tests.test_install.InstallerTest.test_combined_installation_shares_the_created_environment', '-v'] — Run environment failure, repeat, upgrade, uninstall and combined tests
- run: ['python3', '-m', 'unittest', 'tests.test_install', '-v'] — Run the whole installer test module
- read_file: README.md — Read README install section to align the documentation
- edit_file: docs/install.md — State that installation prepares its own dependency environment with no manual step
- edit_file: docs/install.md — Document the isolated dependency environment behavior
- edit_file: docs/install.md — Document that removal takes back the created dependency environment
- edit_file: docs/install.md — Describe the runtime use and the installation's own environment
- edit_file: docs/install.md — Document idempotent repeat and upgrade of the dependency environment
- edit_file: docs/install.md — State the restarted daemon runs from the created environment
- edit_file: README.md — Align the README install summary with the installation guide
- edit_file: README.md — State that removal takes back the created dependency environment
- read_file: tests/test_coding_agent.py — Check installer shell checks in coding agent test
- search_files: install\.sh|forgel_installer_startup|venv @ tests/test_presets.py — Check other tests touching install.sh
- write_file: tests/probe_install_env.py — Probe a real installation against the real package index
- write_file: tests/probe_install_env.py — Probe a real installation against the real package index
- run: ['python3', '-m', 'unittest', 'tests.probe_install_env', '-v'] — Verify a real network installation works on this machine
- read_file: Makefile — Read project make targets for lint/format checks
- write_file: tests/probe_install_env.py — Probe a channel (wheel) installation against the real index
- run: ['python3', '-m', 'unittest', 'tests.probe_install_env', '-v'] — Verify wheel/channel installation resolves and installs dependencies
- read_file: src/forgel/engine_version.py — Check how version command computes version
- read_file: src/forgel/__init__.py — Check package version declaration
- edit_file: install.sh — Keep wheel metadata markers valid after removing extra conditions
- edit_file: tests/test_install.py — Let engine probes work for both source-tree and wheel installations
- edit_file: tests/test_install.py — Import hashlib for the channel wheel checksum
- edit_file: tests/test_install.py — Test wheel installation installs its declared runtime dependencies from metadata
- run: ['sh', '-n', 'install.sh'] — Check installer syntax
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_channel_installation_installs_the_declared_dependencies', '-v'] — Run the wheel/channel installation test
- delete_file: tests/probe_install_env.py — Remove the temporary probe test
- read_file: docs/install.md — Review the updated installation guide
- read_file: install.sh — Review the new helper functions
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Compile-check the changed Python files
- edit_file: docs/install.md — Clarify that the chosen interpreter builds the installation environment
- run: ['sh', '-n', 'install.sh'] — Final syntax check of the installer
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_channel_installation_installs_the_declared_dependencies', 'tests.test_install.InstallerTest.test_combined_installation_shares_the_created_environment', '-v'] — Final check of channel and combined installation tests
