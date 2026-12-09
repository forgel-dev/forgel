# Task Spec: Release audit: Starting the client in a folder that lies in no repository attached to a project

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: Starting the client in a folder that lies in no repository attached to a project |
| Project | — |
| Task | `20261209161049_release-audit-starting-the-client-in-a-f` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-09T16:12:30+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release audit found that when a session starts in a folder that lies in no repository attached to a project, the project the engine is currently working on is not shown as the active project and nothing says the project came from the engine. The release cannot close while that behaviour is missing, because the real terminal verification the release requires never observes it.

**Outcome:** The engine makes its current project and how the active project came to be active available for a session, and the real terminal verification shows a session started outside every attached project displaying the engine's current project as active and labelled as coming from the engine, while a session with no project anywhere states plainly that no project is active. Every terminal behaviour already required still passes in the same run.

## Product Intent

The client should open in the right project without any manual selection: the folder decides, and when the folder decides nothing the project the engine is working on is used. The owner must be able to tell from the screen how the project became active, and must see a plain statement instead of another project's tasks when nothing is active.

## User Experience

The owner starts the session in a folder that belongs to no project-attached place and already sees the project the engine is working on as the active one, marked as coming from the engine, with that project's own task list and work state. When the engine is working on nothing, the session says plainly that no project is active and shows no foreign tasks. Everything the owner could already do in the terminal — typing, scrolling, selecting and copying, live progress, long wrapped lines, diffs and markup — keeps working.

## Roadmap

—

## Goals

- Remove manual project selection when the folder or the engine already determines the project
- Make the origin of the active project visible in the session, including when the owner chooses a project explicitly
- Keep other projects' tasks out of the screen when nothing is active
- Show the inherited-project and no-project behaviour in an actual terminal session rather than assuming it
- Keep every previously proven terminal behaviour working in the same session

## Non-Goals

- Changing the engine's own project selection rules
- Mouse-driven editing beyond what already works
- A second client, an alternative entry point or a web interface
- Restating the live-progress, folder-derived project and long wrapped line navigation work of the same release; here they are only behaviour that must keep passing
- Printing the task history as a list or widening the compact work-state section

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | When the client runs outside a repository attached to a project, the project is inherited from the engine's current project and shown as active in the client as well. | D-038, docs/program/decisions.md |
| — | The active project is determined automatically from the current folder: when the folder lies inside a repository attached to a project, that project is set active at start. | D-037, docs/program/decisions.md |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | D-033, docs/program/decisions.md |
| — | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | D-041, docs/program/decisions.md |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios; verification on stubs or simulated input does not count. | D-019 and D-020, docs/program/decisions.md |
| — | The released client was unusable in a real terminal (status reprinted on scrolling and selection, selection vanishing, input lag); those defects must stay fixed. | D-018, docs/program/decisions.md |

## Functional Requirements

- **FR-1**: Whenever a session runs, the engine makes the project it is currently working on available for that session, or states explicitly that it has none.
- **FR-2**: The engine distinguishes how the active project came to be active — resolved from the folder the session was started in, inherited from the engine's current project, or chosen explicitly by the owner — and makes that distinction available together with the project.
- **FR-3**: When the folder yields no attached project and the engine has no current project, the engine states that no project is active instead of a placeholder, a default name or another project's identity.
- **FR-4**: For the rest of a session the active project stays as first reported unless the owner chooses otherwise, and it is the project whose tasks and work state belong to that session; tasks of other projects are never reported.
- **FR-5**: An explicit selection made during a session replaces the folder-derived or inherited project for the rest of that session, is reported as an explicit choice, and from then on only that project's tasks and work state belong to the session.
- **FR-6**: The real terminal verification covers a session started in a folder that lies in no project-attached place while the engine is working on a project, and requires that project to appear as the active project with the session stating that it came from the engine.
- **FR-7**: That verification passes only when the project is shown as active and labelled as coming from the engine; it fails when no project is shown, another project is shown, or the origin is not stated.
- **FR-8**: The same verification covers a session where neither the folder nor the engine yields a project and requires the session to state plainly that no project is active while showing no tasks of other projects.
- **FR-9**: That verification drives the real interactive terminal program in an actual terminal session; a stand-in for the owner's input or for the screen is never accepted in its place.
- **FR-10**: Every terminal behaviour already required — identity at startup, visibly distinct regions, a compact project-scoped work state, a project derived from the folder, live progress, navigation of long wrapped input, typing, scrolling, selection and copying, answer formats, multi-line editing, interruption, resizing and continuing a session — still works, and none of it is removed, skipped or weakened.

## User Stories

- As the owner, I want a session started outside every attached project to show the project the engine is working on so that I do not select it by hand.
- As the owner, I want the screen to say that the active project came from the engine so that I understand why it is active.
- As the owner, I want a plain statement when no project is active so that I never mistake another project's tasks for mine.
- As the owner, I want my own explicit choice of project to take over for the rest of the session so that an automatic guess never overrides me.
- As the owner, I want this shown in a real terminal session so that the released product behaves as described rather than only in tests.

## Acceptance Criteria

- **AC-1**: Starting in a folder inside an attached project reports that project as active with the origin 'from the folder', judged by the repository test gate.
- **AC-2**: Starting in a folder in no attached project while the engine is working on a project reports that project as active with the origin 'from the engine', judged by the repository test gate.
- **AC-3**: Starting where neither the folder nor the engine yields a project reports no active project, never a placeholder, a default name or another project, judged by the repository test gate.
- **AC-4**: An explicit choice during a session replaces the earlier project for the rest of that session, is reported as explicit, and leaves only that project's tasks and work state, judged by the repository test gate.
- **AC-5**: In the real terminal verification started outside every attached project, the project the engine is working on appears as active and is stated to come from the engine, judged by the repository test gate.
- **AC-6**: In the same verification run, a session with no project available from folder or engine states plainly that no project is active and shows no tasks of other projects, judged by the repository test gate.
- **AC-7**: The verification run reports the inherited-project situation as exercised and passing, and a run that leaves that situation unexercised does not satisfy this criterion, judged by the repository test gate.
- **AC-8**: Review confirms that the verification drove the real interactive terminal program in an actual terminal session, with no stand-in for the owner's input or for the screen, judged by review.
- **AC-9**: Every terminal behaviour already required still passes in the same verification run, judged by the repository test gate.

## Work Packages

### 1. Active project and its origin reported for a session
- Whenever a session runs, the engine makes the project it is currently working on available for that session, or states explicitly that it has none.
- The engine distinguishes how the active project came to be active — resolved from the folder the session was started in, inherited from the engine's current project, or chosen explicitly by the owner — and makes that distinction available together with the project.
- When the folder yields no attached project and the engine has no current project, the engine states that no project is active instead of a placeholder, a default name or another project's identity.
- For the rest of a session the active project stays as first reported unless the owner chooses otherwise, and it is the project whose tasks and work state belong to that session; tasks of other projects are never reported.
- An explicit selection made during a session replaces the folder-derived or inherited project for the rest of that session, is reported as an explicit choice, and from then on only that project's tasks and work state belong to the session.
- Starting in a folder inside an attached project reports that project as active with the origin 'from the folder', judged by the repository test gate.
- Starting in a folder in no attached project while the engine is working on a project reports that project as active with the origin 'from the engine', judged by the repository test gate.
- Starting where neither the folder nor the engine yields a project reports no active project, never a placeholder, a default name or another project, judged by the repository test gate.
- An explicit choice during a session replaces the earlier project for the rest of that session, is reported as explicit, and leaves only that project's tasks and work state, judged by the repository test gate.

### 2. Inherited project and no-project shown in a real terminal session
- The real terminal verification covers a session started in a folder that lies in no project-attached place while the engine is working on a project, and requires that project to appear as the active project with the session stating that it came from the engine.
- That verification passes only when the project is shown as active and labelled as coming from the engine; it fails when no project is shown, another project is shown, or the origin is not stated.
- The same verification covers a session where neither the folder nor the engine yields a project and requires the session to state plainly that no project is active while showing no tasks of other projects.
- That verification drives the real interactive terminal program in an actual terminal session; a stand-in for the owner's input or for the screen is never accepted in its place.
- In the real terminal verification started outside every attached project, the project the engine is working on appears as active and is stated to come from the engine, judged by the repository test gate.
- In the same verification run, a session with no project available from folder or engine states plainly that no project is active and shows no tasks of other projects, judged by the repository test gate.
- The verification run reports the inherited-project situation as exercised and passing, and a run that leaves that situation unexercised does not satisfy this criterion, judged by the repository test gate.
- Review confirms that the verification drove the real interactive terminal program in an actual terminal session, with no stand-in for the owner's input or for the screen, judged by review.

### 3. Previously required terminal behaviour keeps passing
- Every terminal behaviour already required — identity at startup, visibly distinct regions, a compact project-scoped work state, a project derived from the folder, live progress, navigation of long wrapped input, typing, scrolling, selection and copying, answer formats, multi-line editing, interruption, resizing and continuing a session — still works, and none of it is removed, skipped or weakened.
- Every terminal behaviour already required still passes in the same verification run, judged by the repository test gate.

## End-to-end Scope

—

## Scope Boundaries

- The engine makes the project it is working on available for a session, or states that it has none
- The engine distinguishes an active project resolved from the folder, inherited from the engine's current project, or chosen explicitly by the owner
- The active project reported for a session governs that session's work state and task list, and no other project's tasks appear
- The real terminal verification exercises a session started outside every attached project while the engine has a current project, and requires the inherited project to be shown as active and labelled as coming from the engine
- The real terminal verification exercises a session with no project available and requires a plain no-project statement
- Every terminal behaviour already required keeps passing in the same verification run
- Changing the engine's own project selection rules
- Mouse-driven editing beyond what already works
- A second client, an alternative entry point or a web interface
- Restating the live-progress, folder-derived project and long wrapped line navigation work of the same release; here they are only behaviour that must keep passing
- Printing the task history as a list or widening the compact work-state section

## Risks

- The inherited label has to be displayed by the interactive surface; if that display is not delivered alongside, the real terminal session fails and the release stays open until the owner decides.
- The situation where the engine is already working on a project may not be reproducible during a real terminal session; if it cannot be produced, the inherited-project behaviour remains unproven and the criterion fails instead of passing silently.
- Reporting 'no project' as a default project name would look satisfied while showing a wrong project, which the criteria forbid.
- Adding output to a live session can reintroduce the already fixed terminal defects: status reprinted on scrolling or selection, a selection that disappears, a delayed keystroke.
- Running in a folder outside every attached project may leave the session in a different state than the other situations expect, so each situation must be established deliberately rather than inherited from leftovers.
- The audit wording read literally says the behaviour must be absent; a reviewer applying that literal reading would reject a correct change, so the reading above is stated explicitly.

## Open Questions

- None.

## Assumptions

- The audit finding states the missing behaviour in the negative while its acceptance names the presence of it; the deliverable is read as 'the behaviour is present and proven in a real terminal session', and the specification is written that way.
- Showing the inherited project on screen needs both the engine reporting the project and its origin and the interactive surface displaying it; only the reporting side and the real terminal proof are added here, with the displaying side delivered alongside in the same release.
- A project derived from the folder takes precedence over the project inherited from the engine, and an explicit selection during the session overrides both for the rest of the session.
- Reaching the states 'the engine is working on a project' and 'the engine is working on nothing' is part of verification setup, not a new product feature.
- 'States that it came from the engine' means a short, always-visible label in the region that shows the active project; exact wording is not fixed.
- The real terminal verification is extended, not replaced: existing situations stay in force and the inherited-project and no-project situations join the same run.
- The other remarks of the release are specified by their own work; here they appear only as behaviour that must keep passing.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.3.0 — placed every acceptance criterion in exactly one work package, folding the explicit-choice criterion into the package that reports the active project, and kept commands, environments, files and identifiers out of the behavioural sections.
- 1.2.0 — gave every work package a title, kept requirement and acceptance indices whole, and kept implementation details out of the behavioural sections.
- 1.1.0 — grouped requirements and acceptance criteria into work packages, removed implementation details from the behavioural sections, and kept the binding resolution of the audit wording.
- 1.0.0 — initial specification for the release-audit gap: the engine's current project must be shown as active and labelled as coming from the engine when a session starts outside every attached project, with a plain no-project statement when neither the folder nor the engine yields one, proven in a real terminal session while every previously required terminal behaviour keeps passing.
