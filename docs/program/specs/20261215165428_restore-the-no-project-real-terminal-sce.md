# Task Spec: Restore the no-project real-terminal scenarios in the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Restore the no-project real-terminal scenarios in the client |
| Project | — |
| Task | `20261215165428_restore-the-no-project-real-terminal-sce` |
| Plan | `20261215162516_fix-immediate-forgel-code-and-release-au` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-15T16:54:28+00:00 |
| Source | Plan `20261215162516_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In Forgel Code's no-project mode — no project set from the startup folder and none set by the owner during the session — the session does not present the state the owner requires: it does not state plainly that no project is set, can show a project of its own or the engine's active project, and does not keep every project's own state visible and current when another project's work changes. Three real-terminal scenarios of that behaviour failed in the audit of release 20261214184720470682.

**Outcome:** When no project is set from the startup folder or by the owner, the client states plainly that no project is set, names no project as its own, inherits none from the engine, shows every project's own state unfiltered and keeps that state current as work in any project changes; the three owner-named no-project scenarios pass again in the real-terminal run of the client.

## Product Intent

Forgel Code keeps exactly two project modes: an explicitly set project (from the startup folder or set by the owner) where only that project's messages are shown and everything is attributed to it, or no project at all where every engine message is shown unfiltered; the no-project mode must read correctly and stay live, and must be proven in a real terminal rather than by stand-in checks.

## User Experience

Starting Forgel Code outside any project-attached folder and without setting a project, the owner sees the session say plainly that no project is set, sees no project presented as its own, and sees every project's own state unfiltered and kept current as work in any project changes. The three named no-project scenarios of the real-terminal run pass again, and setting a project explicitly still filters to it.

## Roadmap

—

## Goals

- The no-project session states plainly that no project is set and names no project of its own.
- No project is inherited from the engine in that mode.
- Every project's own state appears unfiltered and stays current as work in any project changes.
- The three owner-named no-project real-terminal scenarios pass again without being weakened.
- The explicit-project mode and the rest of the client's behaviour are unchanged.

## Non-Goals

- Changing the two project modes, the owner's command input behaviour, sending on Enter, clean redrawing after a window resize, bounded startup history, task list views, question rendering, live progress or any other Forgel Code behaviour beyond the no-project mode.
- Reintroducing inheritance of the engine's active project.
- Weakening, skipping or deleting the failing scenarios instead of fixing what they check.
- Changing engine behaviour or the engine's message stream; the client stays a thin client.
- Adding product functionality beyond what the no-project mode needs to behave as decided.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The three named no-project terminal end-to-end scenarios that failed in the audit of release 20261214184720470682 must be fixed. | D-075, owner's message 'Новые замечания в работу', item 3 |
| — | Exactly two project modes: an explicitly set project (by folder or by the owner) where only its messages are shown and everything is attributed to it, or no project where every engine message is shown unfiltered. | D-047, owner's message item 4 |
| — | Inheriting the project from the engine's current project is removed. | D-048, owner's message item 4 |
| — | When the project is set neither by the folder nor explicitly, Forgel Code shows every engine message unfiltered; project inheritance from the engine is dropped. This supersedes the earlier inheritance rule. | D-052, owner's option 1 message |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | D-029 and D-033, owner's screen remarks |
| — | The client must show current progress in real time without the owner asking. | D-039 and D-066 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051, also D-019 and D-020 |
| — | Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | D-071 |
| — | The client is a thin interface over the engine: it does not call the model, read project files or run checks itself. | D-002 |

## Functional Requirements

- **FR-1**: When the client starts outside any repository attached to a project and no project is set by the owner during the session, the session states plainly that no project is set.
- **FR-2**: In that mode the client names no project as its own — no placeholder, default or derived label — wherever it shows the current project, and it does not present the engine's active project as the client's project.
- **FR-3**: An incoming message or work update does not attach a project to the session, and the plainly stated no-project condition stays in force.
- **FR-4**: In that mode the client shows every project's own state unfiltered: state and messages from all projects reach the session and none is hidden or dropped by filtering.
- **FR-5**: When work in one project changes, that project's own change appears in place and the other project's displayed state stays as it was.
- **FR-6**: When work in the other project changes, that project's own change appears as well, so no project's message or state is hidden or dropped.
- **FR-7**: While no project is set, the displayed state of every project stays current as work moves — task status changes, activity and stage transitions appear without the owner asking.
- **FR-8**: With a project set explicitly, from the startup folder or by the owner in the session, the client keeps showing only that project's messages and attributes everything sent to it; with no project set it applies no filtering and attributes nothing to a project the session does not have.
- **FR-9**: The no-project behaviour is exercised in a real interactive terminal session of the client with real input, and the three owner-named no-project scenarios pass there; stand-in, simulated or recorded verification is never evidence.

## User Stories

- As the owner, I want Forgel Code started outside any project to say plainly that no project is set, so I know the session is not attached to a project.
- As the owner, I want the no-project session never to present some project as its own or the engine's, so I am not misled about what I am looking at.
- As the owner, I want every project's own state shown unfiltered and kept current, so I can see all work and not miss a project's change.
- As the owner, I want the three no-project real-terminal scenarios to pass again against the real client, so the unfiltered mode is proven in a real terminal.
- As the owner, I want the explicit-project mode unchanged, so setting a project explicitly still filters to it.

## Acceptance Criteria

- **AC-1**: In a real interactive terminal session started outside any project-attached folder with no project set, the client states plainly that no project is set.
- **AC-2**: In the same session the current-project area names no project as the client's own and does not present the engine's active project as the client's project.
- **AC-3**: No placeholder or default project label appears as the current project in that session.
- **AC-4**: Incoming work updates do not turn the stated no-project condition into a named project.
- **AC-5**: In that session every project's own state is shown unfiltered and no project's message is hidden or dropped.
- **AC-6**: A change of one project's work appears for that project and leaves the other project's displayed state in place.
- **AC-7**: The other project's own change also appears, so no project's message is hidden or dropped.
- **AC-8**: While no project is set, the displayed state of each project updates as work moves, without a new request from the owner.
- **AC-9**: With a project set explicitly, only that project's messages are shown and everything sent is attributed to it.
- **AC-10**: No message or update in the no-project session is attributed to a project the session does not have.
- **AC-11**: The three owner-named no-project scenarios pass again in the real-terminal run of the client, exercised in a real interactive terminal with real input.
- **AC-12**: The named scenarios' checks are not skipped, weakened or removed, and the client's behaviour outside the no-project mode is unchanged.

## Work Packages

### 1. The no-project session states plainly that no project is set and names none
- When the client starts outside any repository attached to a project and no project is set by the owner during the session, the session states plainly that no project is set.
- In that mode the client names no project as its own — no placeholder, default or derived label — wherever it shows the current project, and it does not present the engine's active project as the client's project.
- An incoming message or work update does not attach a project to the session, and the plainly stated no-project condition stays in force.
- In a real interactive terminal session started outside any project-attached folder with no project set, the client states plainly that no project is set.
- In the same session the current-project area names no project as the client's own and does not present the engine's active project as the client's project.
- No placeholder or default project label appears as the current project in that session.
- Incoming work updates do not turn the stated no-project condition into a named project.

### 2. Every project's own state is shown unfiltered and kept current
- In that mode the client shows every project's own state unfiltered: state and messages from all projects reach the session and none is hidden or dropped by filtering.
- When work in one project changes, that project's own change appears in place and the other project's displayed state stays as it was.
- When work in the other project changes, that project's own change appears as well, so no project's message or state is hidden or dropped.
- While no project is set, the displayed state of every project stays current as work moves — task status changes, activity and stage transitions appear without the owner asking.
- In that session every project's own state is shown unfiltered and no project's message is hidden or dropped.
- A change of one project's work appears for that project and leaves the other project's displayed state in place.
- The other project's own change also appears, so no project's message is hidden or dropped.
- While no project is set, the displayed state of each project updates as work moves, without a new request from the owner.

### 3. Mode boundaries hold and the real-terminal no-project scenarios pass again
- With a project set explicitly, from the startup folder or by the owner in the session, the client keeps showing only that project's messages and attributes everything sent to it; with no project set it applies no filtering and attributes nothing to a project the session does not have.
- The no-project behaviour is exercised in a real interactive terminal session of the client with real input, and the three owner-named no-project scenarios pass there; stand-in, simulated or recorded verification is never evidence.
- With a project set explicitly, only that project's messages are shown and everything sent is attributed to it.
- No message or update in the no-project session is attributed to a project the session does not have.
- The three owner-named no-project scenarios pass again in the real-terminal run of the client, exercised in a real interactive terminal with real input.
- The named scenarios' checks are not skipped, weakened or removed, and the client's behaviour outside the no-project mode is unchanged.

## End-to-end Scope

—

## Scope Boundaries

- How the no-project session states that no project is set.
- How the no-project session names or does not name a project, and its refusal to present the engine's active project as its own.
- How the no-project session presents every project's state and keeps it current as work changes in any project.
- The three owner-named no-project scenarios of the client's real-terminal run passing again.
- Keeping the explicit-project mode and the removal of engine-inherited project intact.
- Changing the two project modes, the owner's command input behaviour, sending on Enter, clean redrawing after a window resize, bounded startup history, task list views, question rendering, live progress or any other Forgel Code behaviour beyond the no-project mode.
- Reintroducing inheritance of the engine's active project.
- Weakening, skipping or deleting the failing scenarios instead of fixing what they check.
- Changing engine behaviour or the engine's message stream; the client stays a thin client.
- Adding product functionality beyond what the no-project mode needs to behave as decided.

## Risks

- A fix for the no-project statement could accidentally reintroduce inheritance of the engine's active project or attribute messages to a default project.
- Making the view unfiltered could leak other projects' messages into the explicit-project mode; the two modes must stay separate.
- The real-terminal scenarios may expose a broader client rendering or streaming defect than the three named symptoms; the fix must address the underlying behaviour rather than tailoring the display to the scenarios.
- The real-terminal verification drives the installed client from the engine side; if it cannot exercise this task's client build, the behaviour risks being reported without a real run, so the full set must be run once during the release audit.
- Client and engine are versioned independently; the client exercised by the real-terminal run must be the one produced by this change.

## Open Questions

- None.

## Assumptions

- The three owner-named scenarios are the no-project, work-movement and other-project scenarios of the client's real-terminal run; the no-inheritance scenario belongs to the same behaviour because the same change governs the client's refusal to show the engine's active project.
- The failures are treated as a genuine client-side defect or a wrong premise in the client's own handling, never as a reason to weaken the scenarios.
- No-project means neither the startup folder lies inside a repository attached to a project nor the owner set one during the session.
- Every project's own state means the state each project has on its own as reported by the engine, shown side by side without filtering, with each project's work clearly belonging to that project.
- The client obtains project state only through the engine's parameterized interface and the engine's message stream.
- The real-terminal verification drives the installed client from the engine side as an integral part of the product; this task's client must therefore behave correctly when so driven.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — 2026-12-15 — Initial specification for restoring the no-project real-terminal scenarios in the client.
- 1.1.0 — 2026-12-15 — Grouped requirements and acceptance into three work packages of at most four acceptance criteria each, and stated behaviour only.
- 1.2.0 — 2026-12-15 — Added titles to the work packages.
