# Task Spec: Resolve the client's active project automatically at startup

## Document Information

| Field | Value |
|-------|-------|
| Feature | Resolve the client's active project automatically at startup |
| Project | — |
| Task | `20261207111152_resolve-the-client-s-active-project-auto` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-07T12:52:31+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Today the Forgel Code client does not choose its active project from the place it is started in. It opens on whatever an earlier session left recorded, and the folder rule only holds for a place the owner already used the client in, so a folder inside a repository attached to a project that was never used through the client resolves to nothing; the project the engine is currently working on is not inherited either. The owner therefore has to select the project by hand in the common cases, and what the client shows is not necessarily the project the work belongs to.

**Outcome:** Starting the client resolves one active project by itself, in a fixed and stated order: the project owning the startup folder when that folder lies inside a repository attached to a project, then the project the engine is currently working on, and otherwise a plain statement that no project is active. The folder answer holds for any such folder, including one the client was never used in and one where a different project was selected before, because it is never derived from an earlier selection. The resolved project is shown at the top of the screen together with how it was determined, and every operation of the session that acts on a project acts on that same project, so state, task listing, planning, decisions and free text all speak about it without any manual step. An explicit switch overrides the resolved project for the rest of that session only and never decides the project a later session starts with.

## Product Intent

Forgel Code should feel like a normal session in the right project without any manual selection: the folder decides, and when the folder decides nothing the engine's own current project is used, while the owner still sees plainly which project is active, where it came from, and can take over explicitly when the automatic answer is not the one wanted.

## User Experience

The owner opens the client in a folder inside a repository that belongs to a project and the top of the screen already names that project as active, saying it was taken from the folder, with its task list and work state. The owner opens the client somewhere that belongs to no project and the screen names the project the engine is currently working on, saying it was inherited from the engine. The owner opens it in a place with neither and the screen says plainly that no project is active. Whatever the case, everything the owner then asks — the state, the tasks, one task, a plan, an acceptance, a free phrase — is about that one project. When the owner deliberately switches to another project, the screen follows immediately for the rest of that session, and the next session still starts from where it is opened.

## Roadmap

—

## Goals

- Remove manual project selection in the common cases: the folder decides, and the engine's current project is inherited when the folder decides nothing.
- Make the active project and how it was determined plainly visible on the session's screen.
- Keep one project per session for every operation that acts on a project.
- Keep the owner in control: an explicit switch overrides for that session only and never changes what a later session starts on.

## Non-Goals

- Changing the engine's own project selection rules or its notion of the project it is working on
- Having the client establish folder ownership by inspecting repository records or project files itself
- Making a selection survive as the startup project of a later session
- Mouse-driven editing beyond what already works
- Adding a second client, an alternative entry point or a web interface
- Showing live progress of a running task or release — delivered by a sibling task of the same release
- Up/Down navigation across the ends of long wrapped input lines — delivered by a sibling task of the same release

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The active project is determined automatically from the current folder: when the folder lies inside a repository that is attached to a project, that project is set active at start. | docs/program/decisions.md D-037 — owner's remark 1 of the new remarks |
| — | When the client runs outside a repository attached to a project, the project is inherited from the engine's current project and shown as active in the client as well. | docs/program/decisions.md D-038 — owner's remark 2 of the new remarks |
| — | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | docs/program/decisions.md D-041 — the conversation about the client screen, plus the owner's remarks |
| — | The client is a thin view over the engine's operations: it does not call the model, read project files or run checks itself. | docs/program/decisions.md D-002 — owner accepted the proposal, 2026-11-16 |
| — | Every operation the client shows is one the engine already offers, and the active project the owner is on is remembered on the engine's side for that session, shared with the other channels the owner uses. | docs/program/decisions.md D-007 — owner accepted the proposal, 2026-11-16 |

## Functional Requirements

- **FR-1**: When the client starts in a folder that is the root of a repository attached to a project, or any folder below such a root, that project is shown as the active project without any manual step.
- **FR-2**: The folder rule holds for a repository attached to a project whether or not the client has ever been used in that place: the project of a folder is never inferred from a place the owner selected earlier, so a freshly encountered folder of an attached repository resolves the same way as one used before.
- **FR-3**: When the startup folder lies in no repository attached to a project, the project the engine is currently working on is shown as the active project.
- **FR-4**: When neither the folder nor the engine names a project, the client states plainly that no project is active rather than showing a project from another context.
- **FR-5**: A project selected in an earlier session never decides the project of a new session: a session started in a folder of an attached project shows that folder's project even when a different project was selected before.
- **FR-6**: The top of the screen names the active project when the session opens.
- **FR-7**: The same part of the screen makes plain how the active project was determined — taken from the startup folder, inherited from the engine, the owner's own selection, or none active — so the owner tells those cases apart.
- **FR-8**: Every operation of the session that acts on a project acts on the resolved active project, so asking for the state, listing tasks, opening one task, planning, accepting or sending a task back, and a free phrase all concern that one project without a manual selection step.
- **FR-9**: Operations of the session that act on the installation rather than on a project act on no project, so they are never answered about a project the owner did not mean.
- **FR-10**: An explicit project switch made during a session overrides the resolved project for the remainder of that session, and the top of the screen then shows the switched project as the owner's own selection.
- **FR-11**: An explicit switch made during a session does not become the startup project of a later session and does not change the project another session already shows.
- **FR-12**: When the startup folder cannot be read, the project the engine is currently working on is used and the client reports that the folder could not be consulted instead of presenting the result as folder-derived.
- **FR-13**: When it cannot be established which project the engine is currently working on, the client states that the project could not be determined instead of presenting a guessed project.

## User Stories

- As the owner, I want the client to open already on the project my folder belongs to so that I never select it by hand.
- As the owner, I want the client to fall back to the project the engine is working on when my folder belongs to none, so that I see what is actually running.
- As the owner, I want to see whether the active project came from my folder, from the engine, or from my own switch, so that I can trust what the session is about.
- As the owner, I want everything I ask in one session to concern the project the session opened on, so that I do not read or change another project by accident.
- As the owner, I want a project I deliberately switch to during a session to hold for the rest of that session, so that a considered decision of mine is not silently undone.
- As the owner, I want a new session to start from where I open it rather than from what I chose last time, so that opening the client in another project's folder puts me in that project.

## Acceptance Criteria

- **AC-1**: Starting the client in a folder at the root of a repository attached to a project shows that project as active with no manual step.
- **AC-2**: Starting the client in a folder nested below such a root shows the same project as active.
- **AC-3**: A repository attached to a project resolves from its folders although the client has never been used there and no earlier selection mentions that place.
- **AC-4**: Starting the client in a folder that lies in no attached repository shows the project the engine is currently working on as active.
- **AC-5**: Starting the client where neither the folder nor the engine names a project makes the client state plainly that no project is active.
- **AC-6**: With a different project selected by an earlier session, starting the client in a folder of an attached project shows the folder's project.
- **AC-7**: The top of the screen states the active project and whether it was taken from the folder or inherited from the engine.
- **AC-8**: Every operation the session issues that acts on a project acts on the active project, and an operation that acts on the installation acts on none.
- **AC-9**: An explicit switch during a session changes the project of that session's subsequent operations for the rest of the session, and the screen shows it as the owner's own selection.
- **AC-10**: An explicit switch during a session leaves the startup project of a later session decided by the folder, not by the switch.
- **AC-11**: When the folder cannot be read but the project the engine is working on is available, that project is active and the client reports that the folder could not be consulted.
- **AC-12**: When it cannot be established which project the engine is working on, the client states that the project could not be determined.

## Work Packages

### 1. The startup folder decides the active project
- When the client starts in a folder that is the root of a repository attached to a project, or any folder below such a root, that project is shown as the active project without any manual step.
- The folder rule holds for a repository attached to a project whether or not the client has ever been used in that place: the project of a folder is never inferred from a place the owner selected earlier, so a freshly encountered folder of an attached repository resolves the same way as one used before.
- A project selected in an earlier session never decides the project of a new session: a session started in a folder of an attached project shows that folder's project even when a different project was selected before.
- Starting the client in a folder at the root of a repository attached to a project shows that project as active with no manual step.
- Starting the client in a folder nested below such a root shows the same project as active.
- A repository attached to a project resolves from its folders although the client has never been used there and no earlier selection mentions that place.
- With a different project selected by an earlier session, starting the client in a folder of an attached project shows the folder's project.

### 2. Inheritance from the engine, and an honest 'no project'
- When the startup folder lies in no repository attached to a project, the project the engine is currently working on is shown as the active project.
- When neither the folder nor the engine names a project, the client states plainly that no project is active rather than showing a project from another context.
- Starting the client in a folder that lies in no attached repository shows the project the engine is currently working on as active.
- Starting the client where neither the folder nor the engine names a project makes the client state plainly that no project is active.

### 3. The active project and its origin on screen
- The top of the screen names the active project when the session opens.
- The same part of the screen makes plain how the active project was determined — taken from the startup folder, inherited from the engine, the owner's own selection, or none active — so the owner tells those cases apart.
- The top of the screen states the active project and whether it was taken from the folder or inherited from the engine.

### 4. One project per session across its operations
- Every operation of the session that acts on a project acts on the resolved active project, so asking for the state, listing tasks, opening one task, planning, accepting or sending a task back, and a free phrase all concern that one project without a manual selection step.
- Operations of the session that act on the installation rather than on a project act on no project, so they are never answered about a project the owner did not mean.
- Every operation the session issues that acts on a project acts on the active project, and an operation that acts on the installation acts on none.

### 5. An explicit switch overrides for its own session only
- An explicit project switch made during a session overrides the resolved project for the remainder of that session, and the top of the screen then shows the switched project as the owner's own selection.
- An explicit switch made during a session does not become the startup project of a later session and does not change the project another session already shows.
- An explicit switch during a session changes the project of that session's subsequent operations for the rest of the session, and the screen shows it as the owner's own selection.
- An explicit switch during a session leaves the startup project of a later session decided by the folder, not by the switch.

### 6. Reporting a source that cannot be consulted
- When the startup folder cannot be read, the project the engine is currently working on is used and the client reports that the folder could not be consulted instead of presenting the result as folder-derived.
- When it cannot be established which project the engine is currently working on, the client states that the project could not be determined instead of presenting a guessed project.
- When the folder cannot be read but the project the engine is working on is available, that project is active and the client reports that the folder could not be consulted.
- When it cannot be established which project the engine is working on, the client states that the project could not be determined.

## End-to-end Scope

—

## Scope Boundaries

- Resolving the session's active project at start from the project owning the startup folder
- Resolving the session's active project at start from the engine's current project when the folder owns none
- Resolving honestly to 'no project' when neither source names one
- Stating at the top of the screen which project is active and whether it came from the folder, from the engine, from the owner's own switch, or is absent
- Acting on the resolved project in every operation of the session that acts on a project, and on no project in operations that act on the installation
- Letting an explicit switch override the resolved project for the rest of that session
- Reporting a folder that cannot be consulted, and reporting a project that cannot be established, instead of guessing
- Changing the engine's own project selection rules or its notion of the project it is working on
- Having the client establish folder ownership by inspecting repository records or project files itself
- Making a selection survive as the startup project of a later session
- Mouse-driven editing beyond what already works
- Adding a second client, an alternative entry point or a web interface
- Showing live progress of a running task or release — delivered by a sibling task of the same release
- Up/Down navigation across the ends of long wrapped input lines — delivered by a sibling task of the same release

## Risks

- If which project owns a folder cannot be known independently of an earlier selection, the folder rule cannot be made true from the client alone; the client must then state that the project could not be determined rather than fall back to a remembered place, and the remaining gap belongs to the engine side.
- Folder-first precedence changes the project an existing session may show where a previous release relied on a remembered selection, so the same place may now open on a different project than before.
- Resolving from the folder takes the working place at face value, so a shared or unusual place can point the session at a project the owner did not intend; the explicit switch is the remedy and must stay visible and effective.
- Showing how the project was determined adds content beside the area that states the project's work, which can make that area larger than its allowed size and cost the owner the compact view.
- Reporting a folder that cannot be consulted while still using the engine's project can be mistaken for a folder-derived answer unless the report distinguishes the two.

## Open Questions

- None.

## Assumptions

- Which project owns a given folder is knowable independently of any earlier selection and independently of the project currently being worked on; the client asks for that answer rather than deriving it.
- 'The project the engine is currently working on' means the project holding the engine's active work as the engine itself reports it, not a project the client infers from its own state.
- Precedence at start is fixed: the folder's project first, the engine's current project second, none third; an explicit switch made during a session overrides the result for the remainder of that session only.
- How the four origins are worded is free, as long as the owner can tell a folder-derived project, an inherited project, the owner's own switch and no project apart on the screen.
- The operations that act on a project are the ones the product offers for acting on one project; everything else belongs to the installation.
- The client keeps the behaviour it already shows for its screen, colours and real-terminal use, and this change adds the project's origin to that screen without replacing it.

## Related Documents

- docs/engine-contract.md
- releases/0.6.0/plan.md

## Revision History

- 1.0.0 — initial specification of automatic active-project resolution together with live progress and long-line navigation from the owner's four remarks.
- 1.1.0 — narrowed to the active-project task; decided precedence explicitly (the startup folder decides at start, an explicit switch overrides only for the rest of its own session, a selection from an earlier session never decides a later start); removed the user story that told the coder an earlier selection must survive.
- 1.2.0 — restated the folder rule as an observable outcome that holds for any attached repository whether or not the client was used there, removed mechanism wording from requirements, acceptance, constraints and risks, and grouped requirements and acceptance into six titled work packages.
- 1.3.0 — gave every work package an explicit title and removed the remaining verification and measurement wording from constraints, risks and assumptions.
- 1.4.0 — reworded the risk about the work-state area so it states only the observable effect on the owner's view and carries no mechanism wording.
