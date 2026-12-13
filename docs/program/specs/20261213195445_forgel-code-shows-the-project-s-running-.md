# Task Spec: Forgel Code shows the project's running work as it moves

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code shows the project's running work as it moves |
| Project | — |
| Task | `20261213195445_forgel-code-shows-the-project-s-running-` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T21:25:01+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The client is meant to be the owner's live window on the engine's work, but its work area does not behave as one: while a project's work moves from one task to the next the area does not keep the running task, the just-finished task and the next queued task with their counts in place, a session started inside a repository attached to a project does not reliably show that project's work and only that work, a session started with no project does not show the daemon's work without inventing a project of its own, a selection over the area does not reliably survive movement of the work, and the session does not always end as a normal completion. The owner therefore cannot read the running work from the client or trust what it shows.

**Outcome:** The client's work area is a live, in-place view of the project's moving work: it names the task in progress, the task just finished and the next queued task with the completed and remaining counts, it changes in place as one task ends and the next begins without reprinting earlier output, it shows only the active project's work when the folder or a command names a project, it names no project and hides nothing when neither does, a selection over the area stays put and its text can be copied, and the interactive session ends as a normal completion instead of a reported terminal failure.

## Product Intent

The owner wants Forgel to be an operative tool while work runs: the engine sizes the owner's requests into a living roadmap of releases and works the first release, the chat agent answers about and acts on the running work in real time, and Forgel Code is the real interactive terminal client through which the owner sees and steers that work. This task delivers the client-side half of that intent: the work area must show the project's moving work truthfully and in place, leave the terminal behaviour the owner already relies on intact, and let the session finish normally.

## User Experience

The owner starts the client inside a repository attached to a project and sees that project named as active, with a two-row work area showing the task the engine is running, the task it has just finished and the next one queued, together with how many are finished and how many remain. When that task ends and the next begins while the client stays open, the same two rows change in place to the new running task, the task just finished and the next queued one with the new counts; nothing above is reprinted and the screen does not jump. The owner selects text over that area and it stays selected and copies as chosen. Started in a folder that belongs to no attached repository and without naming a project, the client names no active project and still shows the daemon's work without filtering it. When the owner leaves the session it closes normally, and the run is reported as a normal completion rather than as a terminal failure.

## Roadmap

—

## Goals

- The client's work area shows the active project's running, just-finished and next queued task with completed and remaining counts, in place, as the work moves.
- The work area stays limited to the active project's work, with that project named when the folder or a command sets it, and no project named when neither does.
- A session with no project shows the daemon's work without filtering and without being attributed to a project of the client's own.
- A selection over the work area survives the movement of work and copies the selected text.
- The interactive session ends as a normal completion, with no terminal failure reported and with the rest of the screen undisturbed.

## Non-Goals

- Sizing a request by volume into one release or a roadmap of several, recording later releases on the roadmap and planning only the first one — that is engine behaviour outside this client.
- Giving the chat agent live state about the roadmap, the release, the task and the flow of control, and letting it cancel a task, change requirements, replan, stop a release or update the roadmap — that is engine behaviour outside this client.
- Handling an owner message on the next iteration of the main loop — that is engine behaviour outside this client.
- Changing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour already delivered.
- Changing the release version or tag policy.
- Adding new screen regions, colours, borders or an identity block; the already delivered screen layout stays as it is.
- Starting a later roadmap release automatically once the first one is published.
- Letting an agent change the roadmap without an owner decision.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Startup must not print the whole history of completed tasks as one continuous list; instead a dedicated section of at most two rows shows the current task, the last completed task with a completed count, and the next task in the queue with a remaining-queued count. | User decision log D-028 and D-032 |
| — | The task section shows only the tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | User decision log D-029 and D-033 |
| — | The active project is determined automatically from the current folder: when the folder lies inside a repository attached to a project, that project is active at start. | User decision log D-037 |
| — | The client shows current progress on the task or release in real time, rather than sending the task to the engine and printing nothing further. | User decision log D-039 |
| — | Exactly two project modes: an explicitly set project (by command or from the folder) where only its messages are shown and everything is attributed to it, or no project where every daemon message is shown unfiltered. | User decision log D-047 |
| — | Inheriting the project from the engine's current project is removed, and when the project is set neither by the folder nor by a command the client shows every daemon message unfiltered. | User decision log D-048 and D-052 |
| — | The interactive client stays a thin UI over the engine's commands: it does not call the model, read project files or run checks itself. | User decision log D-002 |
| — | The reported terminal defects — a status message reprinted on almost any terminal action such as scrolling or selection, a selection that immediately disappears so text cannot be copied, and input lag — must be fixed rather than worked around. | User decision log D-018 |
| — | Verification must be a full real-terminal end-to-end run covering the main usage scenarios, and verification on stand-ins or simulated input does not count. | User decision log D-019, D-020 and D-051 |

## Functional Requirements

- **FR-1**: While the engine works on a project, the client's work area names the task now in progress, the most recently completed task and the next queued task of that project, and states how many tasks are completed and how many remain queued whenever there are any.
- **FR-2**: The work area occupies no more than two rows of the screen and replaces what it shows in place as the work moves; it never appends a growing list of earlier tasks.
- **FR-3**: When a task finishes and the next one begins while the session stays open, the work area shows the newly running task, the just-finished task and the next queued task with the updated completed and remaining counts, at the same place on the screen.
- **FR-4**: A selection the owner makes over the work area stays in place while the work moves, and the selected text can be copied as selected.
- **FR-5**: The task information in the work area covers only the active project's work; a task of another project never appears there.
- **FR-6**: A session started inside a folder that belongs to a repository attached to a project names that project as active and shows that project's running work.
- **FR-7**: A session started where neither the folder nor a command names a project names no active project and hides nothing: everything the daemon sends is shown, and none of it is attributed to a project of the client's own.
- **FR-8**: Updates to the work area never reprint earlier output, never scroll the screen and never change text outside the area.
- **FR-9**: A session that ends closes as a normal completion, and the run is reported as a normal completion rather than as a terminal failure.

## User Stories

- As the owner, I want the client's work area to name the task the engine is running, the one it just finished and the next one queued with their counts, so that I can see where the project's work stands without reading a wall of history.
- As the owner, I want the work area to change in place when one task ends and the next begins, so that I can follow the movement of work inside an open session.
- As the owner, I want a session started inside an attached repository to show only that project's work, so that another project's tasks never masquerade as mine.
- As the owner, I want a session started outside any attached repository and without naming a project to show everything the daemon sends and name no project, so that no work is hidden from me.
- As the owner, I want to select and copy text from the work area while updates arrive, so that I can take the state of the work with me.
- As the owner, I want the session to end as a normal completion, so that a finished run is not reported as a terminal failure.

## Acceptance Criteria

- **AC-1**: When a task finishes and the next one starts while the session stays open, the work area names the new task in progress, the just-finished task and the next queued task, with the updated completed and remaining counts, at the same place on the screen.
- **AC-2**: In a real interactive terminal session, a selection made over the work area stays in place while the work moves, and the selected text is copied unchanged.
- **AC-3**: A session started inside a repository attached to a project names that project as active and shows only that project's running work.
- **AC-4**: A session started where neither the folder nor a command names a project names no active project and still shows the daemon's work.
- **AC-5**: The session ends as a normal completion, with no terminal failure reported and with no output reprinted outside the work area.

## Work Packages

### 1. The work area shows the project's work as it moves
- While the engine works on a project, the client's work area names the task now in progress, the most recently completed task and the next queued task of that project, and states how many tasks are completed and how many remain queued whenever there are any.
- The work area occupies no more than two rows of the screen and replaces what it shows in place as the work moves; it never appends a growing list of earlier tasks.
- When a task finishes and the next one begins while the session stays open, the work area shows the newly running task, the just-finished task and the next queued task with the updated completed and remaining counts, at the same place on the screen.
- When a task finishes and the next one starts while the session stays open, the work area names the new task in progress, the just-finished task and the next queued task, with the updated completed and remaining counts, at the same place on the screen.

### 2. A selection over the work area survives the movement of work
- A selection the owner makes over the work area stays in place while the work moves, and the selected text can be copied as selected.
- In a real interactive terminal session, a selection made over the work area stays in place while the work moves, and the selected text is copied unchanged.

### 3. The work area follows the active project or names none
- The task information in the work area covers only the active project's work; a task of another project never appears there.
- A session started inside a folder that belongs to a repository attached to a project names that project as active and shows that project's running work.
- A session started where neither the folder nor a command names a project names no active project and hides nothing: everything the daemon sends is shown, and none of it is attributed to a project of the client's own.
- A session started inside a repository attached to a project names that project as active and shows only that project's running work.
- A session started where neither the folder nor a command names a project names no active project and still shows the daemon's work.

### 4. The session stays intact and ends as a normal completion
- Updates to the work area never reprint earlier output, never scroll the screen and never change text outside the area.
- A session that ends closes as a normal completion, and the run is reported as a normal completion rather than as a terminal failure.
- The session ends as a normal completion, with no terminal failure reported and with no output reprinted outside the work area.

## End-to-end Scope

—

## Scope Boundaries

- The client's work area names, at the same place on screen, the task now in progress, the most recently completed task and the next queued task, with completed and remaining counts when such tasks exist.
- The work area replaces its content in place as the work moves and never appends a growing history of finished tasks.
- Movement of work while the session stays open is reflected in the work area with the new task names and counts at the same place on screen.
- The work area's task information is limited to the active project's work.
- A session started inside a folder that belongs to a repository attached to a project names that project as active and shows that project's work.
- A session started with no project from either the folder or a command names no active project and shows the daemon's work unfiltered.
- A selection made over the work area stays in place and its text can be copied.
- The interactive session ends as a normal completion, with no terminal failure reported and no output reprinted outside the work area.
- Sizing a request by volume into one release or a roadmap of several, recording later releases on the roadmap and planning only the first one — that is engine behaviour outside this client.
- Giving the chat agent live state about the roadmap, the release, the task and the flow of control, and letting it cancel a task, change requirements, replan, stop a release or update the roadmap — that is engine behaviour outside this client.
- Handling an owner message on the next iteration of the main loop — that is engine behaviour outside this client.
- Changing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour already delivered.
- Changing the release version or tag policy.
- Adding new screen regions, colours, borders or an identity block; the already delivered screen layout stays as it is.
- Starting a later roadmap release automatically once the first one is published.
- Letting an agent change the roadmap without an owner decision.

## Risks

- Live updates to the work area can reprint earlier output, scroll the screen or clear the owner's selection, which would bring back the terminal defects the owner already rejected even while the work area's content is correct.
- A work area built from a state older than the answer reports something untrue about the running work, which the owner cannot distinguish from real progress.
- Filtering by project can leak another project's task when the folder, the repository and the project are attached differently than the client assumes.
- Deciding what belongs to the active project too narrowly hides running work, and too broadly mixes two projects' tasks, contradicting the project-only rule.
- The two-row limit can crowd out the very names the owner needs on a narrow terminal, so what is shown must keep the running, just-finished and next tasks readable.
- A real interactive terminal session may not be able to hold a selection while updates arrive; that is a blocker to be reported, never a reason to verify with a stand-in screen or simulated input.
- The terminal failure at the end of a session may sit outside the client's own behaviour; it must still be reproduced in the real session and closed there rather than declared environmental.
- If the work area only updates when the owner acts in the session, movement that happens while the session is idle goes unseen and the acceptance for movement cannot be met.

## Open Questions

- None.

## Assumptions

- The completed and remaining counts appear only when there are completed tasks or queued tasks.
- The next queued task means the next task of the active project, never the next task of another project.
- The work area is the task section of the already delivered screen; this task changes what it shows and how it stays in place, not its colours, its border or the identity block.
- When no task is running, the work area shows the most recently completed task together with the completed count.
- Holding a selection means the visible text of the work area does not change under the selection while the selection exists; an update that arrives meanwhile becomes visible once the selection is released.
- A session ends when the owner leaves it, and leaving it counts as a normal completion.
- A project named by the folder is shown as active from the start of the session, even before any work for it has been observed.
- A session with no project shows the daemon's work exactly as it arrives, so the absence of a project is stated as the client's own state and is not a filter over the daemon's messages.

## Related Documents

- AGENTS.md
- FORGEL.md
- CHANGELOG.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — initial specification.
- 1.0.1 — grouped requirements and acceptance into four titled work packages with integer indices and at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.0.2 — reworded the risk about the two-row limit so that no implementation wording remains in the risks.
