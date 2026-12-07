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
| Created | 2026-12-07T11:11:52+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Forgel Code terminal client does not know which project the owner is working in when it starts: the owner has to select a project by hand even when the startup folder already identifies one, or when the engine is already working on one, so the header, the work state and the task list can speak about a different project than the one the owner is actually in. There is also no plain, unmistakable outcome when neither the folder nor the engine identifies a project, so the screen can look as if a project were active when none is, and the owner has no way to tell a project taken from the folder from one inherited from the engine.

**Outcome:** Opening the client in a folder that lies inside a repository attached to a project shows that project as active with no manual step; opening it elsewhere shows the project the engine is currently working on; when neither source yields a project the client states plainly that no project is active and shows no other project's task list or work state. The screen makes clear whether the active project came from the startup folder or was inherited from the engine, and states plainly when the determination could not be made. The whole session stays on that one project, and an explicit switch made during the session keeps overriding it for the rest of the session. The delivered behaviour is described as text in the client's documentation and judged by reading it.

## Product Intent

Forgel Code should feel like a normal session in the right project without any manual selection: the folder decides, and when the folder decides nothing the engine's own current project is used.

## User Experience

The owner opens the client in a folder inside a repository that belongs to a project and the header already shows that project as active, with its task list and work state, without selecting anything. The owner opens the client elsewhere and the client shows the project the engine is working on, and the owner can tell that this project was inherited from the engine rather than derived from the folder. The owner opens the client where neither source identifies a project and reads a plain statement that no project is active, with no other project's tasks shown as if they were the owner's. If the owner switches project during the session, the client keeps that choice until the session ends.

## Roadmap

—

## Goals

- Remove the need to select the active project by hand in the common cases
- Keep the whole session on the one resolved project
- State plainly when no project is active instead of showing another project's work
- Let an explicit switch during the session win for the rest of the session
- Make the way the project was determined visible and described as text

## Non-Goals

- Changing the engine's own project selection rules
- Changing the engine's externally visible behaviour towards the client
- Showing the live progress of the running task or release while the engine works
- Changing keyboard Up/Down navigation across wrapped long input lines
- Proving any of these behaviours end-to-end in a real terminal session; that proof is owned by the single task that delivers it
- Introducing mouse-driven editing beyond what already works
- Adding a second client, an alternative entry point or a web interface
- Redoing the already delivered startup identity, screen regions, colours and input border
- Installer, packaging or release-version work

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The active project is determined automatically from the current folder: when the folder lies inside a repository that is attached to a project, that project is set active at start. | D-037, owner's remark 1, recorded in the project decision log |
| — | When the client runs outside a repository attached to a project, the project is inherited from the engine's current project and shown as active in the client as well. | D-038, owner's remark 2, recorded in the project decision log |
| — | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | D-041, recorded in the project decision log |
| — | The client is a thin interface over the engine and does not perform model work, inspect the owner's project content or run checks itself. | D-002, owner, recorded in the project decision log |
| — | The free-text entry point and the engine-side record of the active project stay unchanged by this task. | D-007, owner accepted the proposal, recorded in the project decision log |
| — | The work-state section shows at most two rows with the current task, the last completed task and the next queued task, restricted to the current project, and says so plainly when no project is selected. | D-032 and D-033, recorded in the project decision log |
| — | The client must be usable in a real terminal: no repeated status output on scrolling or selection, selection must survive so text can be copied, and typing must not lag. | D-018, owner message, recorded in the project decision log |
| — | Documentation is verified by review and never by an automated check that reads a documentation file. | D-023 and the project documentation-by-review rule, recorded in the project decision log and project instructions |
| — | Verification of the client in a real terminal is a full end-to-end run covering the main usage scenarios and is never replaced by stand-ins or simulated input. | D-019 and D-020, owner message 2026-12-02, recorded in the project decision log |

## Functional Requirements

- **FR-1**: When the client starts in a folder that lies inside a repository attached to a project, that project is shown as the active project without the owner performing any selection step.
- **FR-2**: The project taken from the startup folder is the active project of the session from the moment the client starts, and the header, the work-state section and the task list show it without any further action by the owner.
- **FR-3**: A project discovered from the startup folder takes precedence over a project inherited from the engine, so exactly one project is chosen deterministically rather than by whichever source answers first.
- **FR-4**: When the client starts in a folder that lies in no repository attached to a project, the project the engine is currently working on is shown as the active project.
- **FR-5**: When neither the folder nor the engine yields a project, the client states plainly that no project is active and shows no other project's task list or work state in its place.
- **FR-6**: The project shown as active is the single project of the session: the header, the work-state section and the task list show that project, and everything the session asks the engine about concerns that same project, so unrelated projects are never mixed in.
- **FR-7**: An explicit project switch made during the session replaces the automatically determined project for the rest of the session and is not overwritten afterwards by the folder or by the engine.
- **FR-8**: The client's screen makes understandable how the active project was determined, distinguishing a project taken from the startup folder from one inherited from the engine, so the owner can tell why that project is shown.
- **FR-9**: When the client cannot obtain the project the engine is currently working on, or cannot relate the startup folder to an attached repository, it says so plainly instead of guessing a project or leaving an empty area that looks like a project.
- **FR-10**: The client's documentation describes the automatic project resolution — the folder rule, the inherited project, the no-project case, the precedence and the explicit switch — as delivered behaviour.

## User Stories

- As the owner, I want the client to open with the right project already active so that I do not have to select it every time.
- As the owner, I want the client to show the engine's project when I open it outside any attached repository so that the same work context follows me.
- As the owner, I want the client to say plainly when no project is active so that I am not shown another project's tasks as if they were mine.
- As the owner, I want to see how the shown project was determined and to keep a project I selected myself so that the client does not change context behind my back.

## Acceptance Criteria

- **AC-1**: Starting the client inside a folder of an attached repository shows that project as active with no manual action, and the header, the work-state section and the task list all speak about it.
- **AC-2**: The project taken from the startup folder is already active when the screen first appears, before the owner issues any further command.
- **AC-3**: When the startup folder and the engine offer different projects, the folder's project is the one shown as active.
- **AC-4**: Starting the client outside every attached repository shows the engine's current project as active.
- **AC-5**: When neither source yields a project, the client states plainly that no project is active and no other project's tasks or work state appear anywhere on the client's screen.
- **AC-6**: After the project is resolved, everything the session asks the engine about and everything it displays concerns that one project, and tasks of another project never appear.
- **AC-7**: An explicit switch during the session replaces the automatically determined project for the rest of the session and is not overwritten by a later folder or engine result.
- **AC-8**: The client's screen states that the active project came from the startup folder, states that it was inherited from the engine when that is the case, and says so plainly whenever the engine's current project or the folder's attachment cannot be determined.
- **AC-9**: The client's documentation describes the folder rule, the inheritance, the no-project case, the precedence and the explicit switch as delivered behaviour, accepted by reading the documentation text.

## Work Packages

### 1. Project taken from the startup folder, with strict precedence
- When the client starts in a folder that lies inside a repository attached to a project, that project is shown as the active project without the owner performing any selection step.
- The project taken from the startup folder is the active project of the session from the moment the client starts, and the header, the work-state section and the task list show it without any further action by the owner.
- A project discovered from the startup folder takes precedence over a project inherited from the engine, so exactly one project is chosen deterministically rather than by whichever source answers first.
- Starting the client inside a folder of an attached repository shows that project as active with no manual action, and the header, the work-state section and the task list all speak about it.
- The project taken from the startup folder is already active when the screen first appears, before the owner issues any further command.
- When the startup folder and the engine offer different projects, the folder's project is the one shown as active.

### 2. Project inherited from the engine
- When the client starts in a folder that lies in no repository attached to a project, the project the engine is currently working on is shown as the active project.
- Starting the client outside every attached repository shows the engine's current project as active.

### 3. Plain statement when no project is active, and one project for the session
- When neither the folder nor the engine yields a project, the client states plainly that no project is active and shows no other project's task list or work state in its place.
- The project shown as active is the single project of the session: the header, the work-state section and the task list show that project, and everything the session asks the engine about concerns that same project, so unrelated projects are never mixed in.
- When neither source yields a project, the client states plainly that no project is active and no other project's tasks or work state appear anywhere on the client's screen.
- After the project is resolved, everything the session asks the engine about and everything it displays concerns that one project, and tasks of another project never appear.

### 4. Explicit switch for the session and a visible reason for the shown project
- An explicit project switch made during the session replaces the automatically determined project for the rest of the session and is not overwritten afterwards by the folder or by the engine.
- The client's screen makes understandable how the active project was determined, distinguishing a project taken from the startup folder from one inherited from the engine, so the owner can tell why that project is shown.
- When the client cannot obtain the project the engine is currently working on, or cannot relate the startup folder to an attached repository, it says so plainly instead of guessing a project or leaving an empty area that looks like a project.
- An explicit switch during the session replaces the automatically determined project for the rest of the session and is not overwritten by a later folder or engine result.
- The client's screen states that the active project came from the startup folder, states that it was inherited from the engine when that is the case, and says so plainly whenever the engine's current project or the folder's attachment cannot be determined.

### 5. Documented resolution behaviour
- The client's documentation describes the automatic project resolution — the folder rule, the inherited project, the no-project case, the precedence and the explicit switch — as delivered behaviour.
- The client's documentation describes the folder rule, the inheritance, the no-project case, the precedence and the explicit switch as delivered behaviour, accepted by reading the documentation text.

## End-to-end Scope

—

## Scope Boundaries

- Active project resolved from the startup folder when that folder lies inside a repository attached to a project
- Active project inherited from the project the engine is currently working on when the startup folder lies in no attached repository
- A plain statement that no project is active when neither source yields one, with no other project's task list or work state shown in its place
- Precedence between the folder-derived project and the inherited project
- The resolved project being the single project of the session: header, work-state section, task list and everything the session asks the engine about
- An explicit project switch during the session overriding the resolved project for the rest of the session
- The owner being able to tell from the client's screen how the active project was determined, including when the determination could not be made
- Documentation of the delivered behaviour as text, judged by reading it
- Changing the engine's own project selection rules
- Changing the engine's externally visible behaviour towards the client
- Showing the live progress of the running task or release while the engine works
- Changing keyboard Up/Down navigation across wrapped long input lines
- Proving any of these behaviours end-to-end in a real terminal session; that proof is owned by the single task that delivers it
- Introducing mouse-driven editing beyond what already works
- Adding a second client, an alternative entry point or a web interface
- Redoing the already delivered startup identity, screen regions, colours and input border
- Installer, packaging or release-version work

## Risks

- Inheriting the engine's project can conflict with a folder-derived project if the precedence is not strict and visible, so the owner could see one project in the header and another in the task list.
- If the engine cannot answer which project it is currently working on, the inheritance rule cannot be satisfied inside this change set; that gap must be recorded honestly rather than filled by guessing or by changing the engine.
- A startup folder may lie inside nested repositories or be reachable through several equivalent locations, so the attachment can resolve to the wrong repository or to none.
- Keeping one project for the whole session can regress if some operations still fall back to whatever project the engine considers active, which would silently mix projects.
- An explicit switch can be silently undone if automatic resolution runs again later in the session, for example after a refresh or after a long-running operation.
- The no-project case can be undermined by a stale or partial answer from the engine, in which case the client must say so plainly instead of presenting the stale project as active.
- This task does not itself prove its behaviour as the owner would experience it; until the verification task exercises the folder case, the inherited case and the no-project case and they pass, the delivered behaviour rests on the client's own checks alone.

## Open Questions

- None.

## Assumptions

- The startup folder means the directory the client is opened in, and any of its enclosing directories may be the repository that carries the project attachment.
- When the startup folder lies inside nested attached repositories, the closest enclosing one decides, and the owner can tell from the screen which project was chosen.
- The project taken from the folder wins over the project inherited from the engine, and an explicit switch wins over both for the rest of the session.
- The engine already answers which project it is currently working on, so no engine-side change is required here; any gap in that answer is recorded as a risk rather than closed by changing the engine.
- An explicit switch is remembered for the rest of the session and is not undone by a later automatic resolution.
- When the client cannot obtain the engine's current project, or cannot classify the startup folder, it says so plainly instead of guessing a project.
- The already delivered startup identity, screen regions, colours and input border stay as they are.
- Proof of these behaviours as the owner would experience them belongs to the separate verification task and is intentionally not claimed here; this change is proven by the client's own checks, and the resolution is only confirmed for the owner once that verification exercises the folder case, the inherited case and the no-project case and passes.

## Related Documents

- FORGEL.md
- AGENTS.md
- CHANGELOG.md
- docs/engine-contract.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification covering automatic active-project resolution, live work progress, long-wrapped-line keyboard navigation and the client's real-terminal verification.
- 1.1.0 — regrouped requirements and acceptance into cohesive work packages and removed implementation detail.
- 1.2.0 — gave every work package an explicit title and kept indices as integers; documentation remains judged by reading it only.
- 1.3.0 — reworded the scrolling-log risk so it states only observable product consequences.
- 1.4.0 — narrowed to automatic active-project resolution only and removed every statement about live progress, wrapped-line keyboard navigation and this task's own real-terminal verification, which belong to other tasks.
- 1.5.0 — split requirements and acceptance into cohesive work packages of at most four acceptance criteria each; removed remaining technical wording from risks and assumptions.
- 1.6.0 — rewritten with the work packages carried in the document itself, at most four acceptance criteria per package, every index used once, and no implementation, tool or provider detail in requirements, acceptance, constraints, goals, user stories, risks or assumptions.
- 1.7.0 — closed both coverage gaps: the no-project outcome now has its own requirement and its own acceptance criterion judging the plain statement and the absence of any other project's work, and the requirement and acceptance about how the project was determined now cover both the project taken from the startup folder and the project inherited from the engine as two distinguishable statements on the client's screen.
- 1.8.0 — every work package now carries an explicit title, indices remain JSON integers each used exactly once across requirements and acceptance, and the remaining wording that described how the behaviour is exercised was replaced by observable outcomes; documentation stays judged by reading its text.
