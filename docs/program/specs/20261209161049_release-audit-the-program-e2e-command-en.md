# Task Spec: Release audit: the program e2e command 'env PYTHONPATH=src python tests/e2e/run_client_terminal

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: the program e2e command 'env PYTHONPATH=src python tests/e2e/run_client_terminal |
| Project | — |
| Task | `20261209161049_release-audit-the-program-e2e-command-en` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-09T16:48:15+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The real-terminal program check of the working client is red on two steps about the engine's own project: a session started in a folder that lies in no repository attached to a project does not show the project the engine is working on, and the screen does not say that the active project was inherited from the engine. The engine does not make its own current project known together with how that project was determined — in particular when what it is working on is a running release rather than a task — and a state it cannot report reaches the owner as an unknown state. A session started anywhere can therefore learn only about the folder or about an explicit choice, never about the work the engine is doing right now.

**Outcome:** The engine truthfully makes known the project it is itself working on — whether it is working on a task of that project or running a release of it — and says how that project was determined: by the owner's explicit choice, by the engine's own current work, or nothing at all. A session started in a folder that lies in no attached repository therefore shows the engine's project as active and states on screen that it was inherited from the engine, and a session where nothing yields a project says plainly that no project is active. Both real-terminal steps pass, and the steps that already passed keep passing.

## Product Intent

Forgel Code should feel like a normal session in the right project without any manual selection: the folder decides, and when the folder decides nothing the engine's own current project is used. While work runs the owner must see it progressing rather than a silent wait, and navigating input with the keyboard must behave like a normal text editor, including on long wrapped lines.

## User Experience

The owner opens the client in a folder that belongs to no attached repository and the header already shows the project the engine is working on as active, together with a plain statement that this project was inherited from the engine, so the owner knows why it is there. When the engine is working on nothing, the client says plainly that no project is active instead of showing a project from nowhere or an unreadable state. The owner never has to select the project by hand to work in the right one.

## Roadmap

—

## Goals

- Give the engine a truthful account of the project it is itself working on, and of how that project was determined.
- Let a session started in a folder that belongs to no attached repository show that project as active and say that it was inherited from the engine.
- Turn the inherited-project and absent-project steps of the real-terminal program check from red to green without losing the steps that already pass.

## Non-Goals

- Changing the rules by which a single request's project is chosen
- Changing how a project derived from the startup folder is shown, or how an explicit choice inside a session is shown
- The live progress display of running work while it happens
- Keyboard navigation across long wrapped input lines
- Introducing mouse-driven editing beyond what already works
- Adding a second client, a second entry point or a web interface

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized command surface; it does not call the model, read project files or run checks itself, and model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, D-012 (user decisions log) |
| — | Changing the engine itself is permitted in this line of work when it is required to reach the agreed experience, and such changes must be justified in the task report. | D-017, D-022, D-026 (user decisions log) |
| — | When the client runs outside a repository attached to a project, the project is inherited from the engine's current project and shown as active in the client as well. | D-038 (user decisions log) |
| — | The active project is determined automatically from the current folder, and how it was determined — from the folder or inherited from the engine — is understandable to the owner from the client's own screen. | D-037, D-041 (user decisions log) |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, and verification on stand-ins or simulated input does not count. | D-019, D-020 (user decisions log) |
| — | Status must never be reprinted on scrolling, selection or idle: the client keeps the terminal's own scrollback, selection and clipboard. | D-018, D-028, D-036 (user decisions log) |

## Functional Requirements

- **FR-1**: While the engine is working on a project — because it is working on a task of that project, or because it is running a release of that project — a client that asks the engine which project it is working on is given that project.
- **FR-2**: That answer also says how the project was determined: chosen explicitly by the owner, taken from the engine's own current work, or nothing at all; one statement never stands for two different sources, so an inherited project is always distinguishable from one the owner chose.
- **FR-3**: A running release is enough on its own: with a project's release running and no task of any project running, that project is the one the engine is working on.
- **FR-4**: When the engine is working on nothing, the answer is plainly that there is no current project; it names no project, and not the last project the engine worked on.
- **FR-5**: When the engine's work moves to another project, from that moment the answer names the new project and no longer presents the previous one as the one being worked on.
- **FR-6**: A request that names a project is still served for that project, and it neither changes nor is confused with the project the engine reports as its own current one.
- **FR-7**: A client that shows the active project needs nothing beyond that answer to show the inherited project and to state on screen that it was inherited from the engine.

## User Stories

- As the owner, I want a session started in a folder that belongs to no attached repository to show the project the engine is working on, so that I do not have to select it by hand.
- As the owner, I want the screen to tell me that the active project was inherited from the engine, so that I know why that project is active.
- As the owner, I want the engine to say plainly when it is working on no project, so that the client never shows a stale or unrelated project in its place.

## Acceptance Criteria

- **AC-1**: With the engine working on a task of a project, the project reported as the one being worked on is that project, and its source is stated as the engine's own current work rather than a folder or the owner's choice — judged by the repository's own unit checks.
- **AC-2**: With a project's release running and no task of any project running, the project reported as the one being worked on is that project — judged by the repository's own unit checks.
- **AC-3**: A project the owner chose explicitly is reported as that explicit choice and never as inherited from the engine — judged by the repository's own unit checks.
- **AC-4**: With the engine working on nothing, the answer states that no project is current and names no project — judged by the repository's own unit checks.
- **AC-5**: After the engine's work moves to another project, the answer names the new project and no longer presents the previous one as the one being worked on — judged by the repository's own unit checks.
- **AC-6**: A request naming another project is still served for that project, and the project reported as the engine's own current one is unchanged by it — judged by the repository's own unit checks.
- **AC-7**: In a real interactive terminal with the installed working client, a session started in a folder that lies in no repository attached to a project shows the project the engine is working on as the active project, and the screen states that the active project was inherited from the engine — judged on what the terminal displays while the inherited-project step of the real-terminal program check runs.
- **AC-8**: In the same real interactive terminal session set, a session in which neither the folder nor the engine yields a project states plainly that no project is active — judged on what the terminal displays while the absent-project step of the real-terminal program check runs.

## Work Packages

### 1. The engine's own current project and how it was determined
- While the engine is working on a project — because it is working on a task of that project, or because it is running a release of that project — a client that asks the engine which project it is working on is given that project.
- That answer also says how the project was determined: chosen explicitly by the owner, taken from the engine's own current work, or nothing at all; one statement never stands for two different sources, so an inherited project is always distinguishable from one the owner chose.
- A running release is enough on its own: with a project's release running and no task of any project running, that project is the one the engine is working on.
- With the engine working on a task of a project, the project reported as the one being worked on is that project, and its source is stated as the engine's own current work rather than a folder or the owner's choice — judged by the repository's own unit checks.
- With a project's release running and no task of any project running, the project reported as the one being worked on is that project — judged by the repository's own unit checks.
- A project the owner chose explicitly is reported as that explicit choice and never as inherited from the engine — judged by the repository's own unit checks.

### 2. Truthful answer when nothing is worked on, when work moves, and when another project is requested
- When the engine is working on nothing, the answer is plainly that there is no current project; it names no project, and not the last project the engine worked on.
- When the engine's work moves to another project, from that moment the answer names the new project and no longer presents the previous one as the one being worked on.
- A request that names a project is still served for that project, and it neither changes nor is confused with the project the engine reports as its own current one.
- With the engine working on nothing, the answer states that no project is current and names no project — judged by the repository's own unit checks.
- After the engine's work moves to another project, the answer names the new project and no longer presents the previous one as the one being worked on — judged by the repository's own unit checks.
- A request naming another project is still served for that project, and the project reported as the engine's own current one is unchanged by it — judged by the repository's own unit checks.

### 3. Inherited and absent project shown in a real interactive terminal
- A client that shows the active project needs nothing beyond that answer to show the inherited project and to state on screen that it was inherited from the engine.
- In a real interactive terminal with the installed working client, a session started in a folder that lies in no repository attached to a project shows the project the engine is working on as the active project, and the screen states that the active project was inherited from the engine — judged on what the terminal displays while the inherited-project step of the real-terminal program check runs.
- In the same real interactive terminal session set, a session in which neither the folder nor the engine yields a project states plainly that no project is active — judged on what the terminal displays while the absent-project step of the real-terminal program check runs.

## End-to-end Scope

—

## Scope Boundaries

- What the engine makes known about the project it is itself working on, and how that project was determined
- Counting a project's running release, and not only its running task, as work the engine is doing
- Answering plainly that no project is current when the engine is working on nothing
- Keeping that answer truthful as work moves between projects and while requests naming other projects are served
- Making an inherited project and its source readable on the client's own screen
- Proving the inherited-project and absent-project behaviour in a real interactive terminal
- Changing the rules by which a single request's project is chosen
- Changing how a project derived from the startup folder is shown, or how an explicit choice inside a session is shown
- The live progress display of running work while it happens
- Keyboard navigation across long wrapped input lines
- Introducing mouse-driven editing beyond what already works
- Adding a second client, a second entry point or a web interface

## Risks

- If the engine's current project is taken from the project of its own working session alone, the case where only a release is running stays unserved and the inherited-project step stays red.
- If a client already receives the engine's project and merely fails to show it as inherited, an engine-side change alone cannot make that step pass, and the client side of the gap has to be owned separately.
- A project that is correct in substance but shown without saying where it came from leaves the owner unable to tell an inherited project from a chosen one, and keeps the step unmet.
- Naming the last worked-on project as current would make the project appear at the cost of turning the absent-project answer into something untrue.
- Making the project visible in a way that redraws while idle or on scroll would bring back the repeated status output the same real-terminal check already judges against.

## Open Questions

- None.

## Assumptions

- The two red steps are the inherited-project case and the stated source of the active project; the folder-derived case already shows a project together with where it came from, so what is missing is the engine's own project and how it was determined.
- 'The project the engine is working on' covers a project whose task is running and a project whose release is running while no task of it runs.
- The project the engine reports as its own and the project a single request names are different things; the second is chosen by the caller and does not move the first.
- The wording in which the client states the source is its own choice; what matters is that an inherited project is told apart from a folder-derived or explicitly chosen one and is readable on screen.
- When nothing is being worked on, saying that no project is current is the truthful answer rather than naming the last project worked on.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification for the audit gap on the engine-inherited active project in the real-terminal check
- 1.1.0 — regrouped into cohesive work packages, removed implementation detail from requirements, acceptance, constraints, goals, stories, risks and assumptions
- 1.2.0 — gave every work package a title
