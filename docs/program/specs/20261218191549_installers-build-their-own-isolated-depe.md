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
