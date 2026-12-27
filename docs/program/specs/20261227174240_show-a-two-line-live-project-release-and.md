# Task Spec: Show a two-line live project, release and task block below the input window

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show a two-line live project, release and task block below the input window |
| Project | — |
| Task | `20261227174240_show-a-two-line-live-project-release-and` |
| Plan | `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-27T20:46:34+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the Forgel Code terminal client the owner has no compact, trustworthy place to see where the work actually stands at a given moment. There is no dedicated block directly below the input window that names the current project, the release under way with the stage it has reached and how many of its tasks are finished out of the total, and the task being worked on with the concrete stage it is at, following that work live. The owner has to ask or scroll to learn what is running now, and whatever is shown must never mix in the release, task, stage or counts of a project that is not selected.

**Outcome:** The client draws a dedicated block of exactly two lines directly below the input window: one line naming the current project, the current release with the stage it has reached and the number of its finished tasks out of the total, and one line naming the current task with the concrete stage it is at among the stages the work passes through. Both lines follow the work by themselves as the release, the task, their stages and the counts move; they never show a release, task or stage that is no longer under way; they show only the selected project's work; and when no project is selected they say so plainly without naming another project's work. The block is proven in a real terminal session of the real client over the engine, and the real-terminal scenarios whose current expectations forbid anything being drawn below the input frame are excluded from this task's declared end-to-end set with their justification recorded, so nothing is dropped silently and the remaining declared scenarios pass.

## Product Intent

Forgel Code is the owner's live window into the work: a message the owner sends never vanishes, work is picked up between individual steps, and the screen always shows where the work really stands. This task delivers the always-visible part of that window — the two-line block with the current project, release and task with their real stages and task counts — so the owner knows at a glance what is happening at every moment without asking.

## User Experience

The owner works in the Forgel Code terminal. Directly under the framed input window a two-line block stays on screen: the upper line reads the current project, the release, the stage that release has reached and how many of the release's tasks are finished out of the total; the lower line reads the task currently being worked on and the concrete stage it is at, such as writing the requirements, coding, checking quality or review. As the work moves the block changes by itself, without the owner typing anything: the release moves through its stages from planning to audit and finalization, the task moves through its stages, and the finished count grows. When no project is selected the block says plainly that no project is set and names no release, task, stage or count from any project; when a project is selected, no other project's work ever appears in it. A window resize redraws the block cleanly together with the rest of the screen, leaving no duplicate or leftover rows, and the previously delivered terminal behaviour — clean input window, selection and copying, no repeated status output, responsive typing — is unchanged.

## Roadmap

—

## Goals

- The owner sees at a glance, directly below the input window, the current project, the current release with its stage and finished and total task counts, and the current task with its concrete stage.
- The block follows the work by itself, with no owner action, and never shows a release, task, stage or count that is no longer under way.
- With no project selected the block says so plainly; with a project selected no other project's work appears in it.
- The real-terminal scenarios whose expectations remain valid pass with the block present, and the scenarios that cannot hold with the block are excluded with their justification recorded and handed to the release's own real-terminal verification task.

## Non-Goals

- The other parts of this release: keeping a sent message visible, picking owner messages up between individual steps, showing concrete actions, code diffs and release history in the main area, and the chat agent's answers about the running work — each is the subject of its own task.
- Changing the stages, owners, gates or release policy of the work itself; the block reports them, it does not change them.
- Bringing the real-terminal scenarios whose current expectations forbid anything being drawn below the input frame into line with the block: that work belongs to the release's own real-terminal verification task, not to this task.
- Any change of the already delivered terminal behaviour: clean redraw on resize, selection and copying, no repeated status output, input latency within the delivered bound.
- Adding a new repository, a new client surface or a new way of reaching the engine: the client stays a thin terminal UI over the engine.
- Documentation changes beyond keeping the client's description of its screen truthful.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-158: The current project, current release and current task are shown in a separate block of two lines directly below the input window, updating in real time as work on the task and release progresses. | User decision log, owner message item 3 (D-158) |
| — | D-159: The task line shows the task's concrete stage — every role and stage it passes through, such as coding and review — updated in real time, not only a coarse state; the release line shows every stage from planning through audit and finalization together with the total and finished task counts. | User decision log, owner message item 3 (D-159) |
| — | D-162: Changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | User decision log, owner message opening paragraph (D-162); also D-017, D-022, D-026, D-121, D-141 |
| — | D-047 and D-052: exactly two project modes — an explicitly set project (by command or from the folder), where only its messages are shown and everything is attributed to it, or no project, where every daemon message is shown unfiltered; inheriting the project from the engine is removed, and with no project set the client says so instead of showing other projects' work. | User decision log (D-047, D-052); also D-029 and D-033 on the project-scoped task section |
| — | D-031 and D-035: the screen's regions — current project, task list, input window, current work — are made visually distinct, and the input window has a border; the block under the input window joins those regions. | User decision log (D-031, D-035) |
| — | D-066 and D-070: the client shows real-time progress of the release and task work as it happens, without the owner asking, and never looks frozen. | User decision log (D-066, D-070) |
| — | D-019, D-020, D-051 and D-071: real-terminal end-to-end verification in a real terminal is mandatory, accepts no stub, fake screen, recorded transcript or simulated input, and must fail on a regression. | User decision log (D-019, D-020, D-051, D-071) |
| — | D-122 and D-142: every end-to-end scenario has a deterministic, reliably verifiable outcome — otherwise the criterion is changed or the scenario is removed from the declared set with its justification recorded, so nothing is dropped silently — and state is fully reset between scenarios. | User decision log (D-122, D-142); project and repository end-to-end verification rules |
| — | D-002 and D-004: the client is a thin UI over the engine's commands, does not call the model, read project files or run checks itself, and stays independent of the engine's internals. | User decision log (D-002, D-004); also D-012, D-014, D-119, D-128 |
| — | D-123 and D-143: automated tests that read documentation files are forbidden; documentation correctness is established by review of its text. | User decision log (D-123, D-143); project and repository documentation rules |

## Functional Requirements

- **FR-1**: R0 — The client shows a dedicated block of exactly two lines whose position is directly below the input window, and no dialogue text, answer, command output or other content is drawn between the input window and that block while the session is active.
- **FR-2**: R1 — The upper line of the block names the current project, the current release, the stage that release has reached from planning through every stage of the work up to audit and finalization, and how many tasks of that release are finished out of the total number of its tasks; every value shown is a value reported for the work at that moment, a part reported as nothing is stated plainly as nothing being under way instead of an invented value, and a release, stage or count that is no longer under way is never kept on the screen.
- **FR-3**: R2 — The lower line of the block names the task being worked on at that moment and the concrete stage that task is at among the stages it passes through — such as writing the requirements, coding, quality verification and review — rather than only a coarse state, and the stage shown is the one the task is at, never a stage it has already left and never a task that has finished or is still waiting.
- **FR-4**: R3 — The block changes by itself while the session is open: as the current project, the current release, the release's stage, the current task, the task's stage or the finished and total task counts change, both lines follow the reported values with no action or request by the owner; and after a window resize the block is drawn cleanly as the same two lines directly below the input window, with no duplicated, leftover or misplaced rows and without disturbing the already delivered clean redraw of the input window.
- **FR-5**: R4 — When no project is selected, both lines state plainly that no project is set, and neither line names a release, task, stage or count belonging to any project.
- **FR-6**: R5 — When a project is selected, the block shows only that project's release, task, stage and counts; another project's release, task, stage or counts never appear in it, whatever work other projects have under way.
- **FR-7**: R6 — The stage named for the release and the stage named for the task read as ordinary words that tell the owner what the work is doing now, rather than internal stage identifiers or codes.
- **FR-8**: R7 — The behaviour of the block is proven on the real client in a real terminal session over the real engine, never on a stub, a fake screen, a recorded transcript or simulated input.

## User Stories

- As the owner, I want the current project, release and task with their real stages directly under the input window so that I see at a glance where the work stands without asking.
- As the owner, I want the block to change by itself as the release and the task move so that the screen is a live account of the work and never shows something that has already ended.
- As the owner, I want the block to say plainly that no project is set when I have selected none, so that I never confuse another project's release, task or counts with my own.
- As the owner, I want the block to survive a window resize cleanly, so that the screen stays readable and I can still select and copy text.

## Acceptance Criteria

- **AC-1**: A0 — With a project selected and a release under way, exactly two lines directly below the input window name the project, the release and the stage it has reached with the finished and total task counts, and the current task with the concrete stage it is at; a release, task or stage no longer under way is never shown as current. Judged by the client repository's own checks.
- **AC-2**: A1 — When the reported work moves — the release and its stage, the current task, the task's stage, or a task becoming finished — the block changes by itself with no action by the owner, and after a window resize the block is still exactly two lines directly below the input window with no leftover or duplicated rows and the delivered clean redraw of the input window still holds. Judged by the client repository's own checks.
- **AC-3**: A2 — With no project selected both lines state plainly that no project is set and name no release, task, stage or count of any project; with a project selected, another project's release, task, stage or counts never appear. Judged by the client repository's own checks.
- **AC-4**: A3 — The stage named for the release and the stage named for the task read as ordinary words describing what the work is doing now, not as internal identifiers or codes. Judged by review of the change.
- **AC-5**: A4 — The real-terminal scenarios named in this task's declared end-to-end entry pass in a real terminal session of the real client over the real engine with the two-line block present directly below the input window. Judged by the declared real-terminal end-to-end run.
- **AC-6**: A5 — The real-terminal scenarios whose current expectations require that nothing be drawn below the input frame are excluded from this task's declared end-to-end set with their justification recorded in this specification, and the release's own real-terminal verification task brings those expectations into line with the block and runs them, so nothing is dropped silently. Judged by review of the declared end-to-end set and of the release plan.

## Work Packages

### 1. The two-line block and what it shows
- R0 — The client shows a dedicated block of exactly two lines whose position is directly below the input window, and no dialogue text, answer, command output or other content is drawn between the input window and that block while the session is active.
- R1 — The upper line of the block names the current project, the current release, the stage that release has reached from planning through every stage of the work up to audit and finalization, and how many tasks of that release are finished out of the total number of its tasks; every value shown is a value reported for the work at that moment, a part reported as nothing is stated plainly as nothing being under way instead of an invented value, and a release, stage or count that is no longer under way is never kept on the screen.
- R2 — The lower line of the block names the task being worked on at that moment and the concrete stage that task is at among the stages it passes through — such as writing the requirements, coding, quality verification and review — rather than only a coarse state, and the stage shown is the one the task is at, never a stage it has already left and never a task that has finished or is still waiting.
- R6 — The stage named for the release and the stage named for the task read as ordinary words that tell the owner what the work is doing now, rather than internal stage identifiers or codes.
- A0 — With a project selected and a release under way, exactly two lines directly below the input window name the project, the release and the stage it has reached with the finished and total task counts, and the current task with the concrete stage it is at; a release, task or stage no longer under way is never shown as current. Judged by the client repository's own checks.
- A3 — The stage named for the release and the stage named for the task read as ordinary words describing what the work is doing now, not as internal identifiers or codes. Judged by review of the change.

### 2. Live updates and a clean redraw of the block
- R3 — The block changes by itself while the session is open: as the current project, the current release, the release's stage, the current task, the task's stage or the finished and total task counts change, both lines follow the reported values with no action or request by the owner; and after a window resize the block is drawn cleanly as the same two lines directly below the input window, with no duplicated, leftover or misplaced rows and without disturbing the already delivered clean redraw of the input window.
- A1 — When the reported work moves — the release and its stage, the current task, the task's stage, or a task becoming finished — the block changes by itself with no action by the owner, and after a window resize the block is still exactly two lines directly below the input window with no leftover or duplicated rows and the delivered clean redraw of the input window still holds. Judged by the client repository's own checks.

### 3. Project scoping and the no-project state
- R4 — When no project is selected, both lines state plainly that no project is set, and neither line names a release, task, stage or count belonging to any project.
- R5 — When a project is selected, the block shows only that project's release, task, stage and counts; another project's release, task, stage or counts never appear in it, whatever work other projects have under way.
- A2 — With no project selected both lines state plainly that no project is set and name no release, task, stage or count of any project; with a project selected, another project's release, task, stage or counts never appear. Judged by the client repository's own checks.

### 4. Real-terminal proof and the declared end-to-end scope
- R7 — The behaviour of the block is proven on the real client in a real terminal session over the real engine, never on a stub, a fake screen, a recorded transcript or simulated input.
- A4 — The real-terminal scenarios named in this task's declared end-to-end entry pass in a real terminal session of the real client over the real engine with the two-line block present directly below the input window. Judged by the declared real-terminal end-to-end run.
- A5 — The real-terminal scenarios whose current expectations require that nothing be drawn below the input frame are excluded from this task's declared end-to-end set with their justification recorded in this specification, and the release's own real-terminal verification task brings those expectations into line with the block and runs them, so nothing is dropped silently. Judged by review of the declared end-to-end set and of the release plan.

## End-to-end Scope

—

## Scope Boundaries

- The two-line block directly below the input window in the Forgel Code client: its placement, its content, its live updates, its behaviour when no project is selected and its isolation to the selected project.
- Narrowing this task's declared real-terminal end-to-end set to the scenarios whose expectations remain valid with the block present, with the excluded scenarios recorded and justified.
- The client's own checks of the block's content, updates, project scoping and clean redraw.
- The other parts of this release: keeping a sent message visible, picking owner messages up between individual steps, showing concrete actions, code diffs and release history in the main area, and the chat agent's answers about the running work — each is the subject of its own task.
- Changing the stages, owners, gates or release policy of the work itself; the block reports them, it does not change them.
- Bringing the real-terminal scenarios whose current expectations forbid anything being drawn below the input frame into line with the block: that work belongs to the release's own real-terminal verification task, not to this task.
- Any change of the already delivered terminal behaviour: clean redraw on resize, selection and copying, no repeated status output, input latency within the delivered bound.
- Adding a new repository, a new client surface or a new way of reaching the engine: the client stays a thin terminal UI over the engine.
- Documentation changes beyond keeping the client's description of its screen truthful.

## Risks

- Live accuracy of the block is bounded by what is reported for the work: where the release stage or the task's concrete stage is not reported at a given moment, the block can only state that nothing is under way. That reporting is delivered by the sibling task of the same release, so the block reaches full accuracy once both parts are in place.
- A reserved two-line block directly below the input window can conflict with the previously delivered terminal requirements — clean redraw on resize, selection and copying, no repeated status output, responsive typing; an update path that redraws more of the screen than it must would regress them.
- The real-terminal scenarios of the client's declared set that check a screen with nothing below the input frame cannot pass with the block; they are excluded from this task's declared set with justification and updated by the release's own real-terminal verification task, so the real-terminal proof carried by this task rests on the scenarios declared here.
- The honesty and readability of the block — no stale release, task or stage, no other project's work, ordinary words for stages — are reviewable properties that can drift back in later changes.

## Open Questions

- None.

## Assumptions

- The block is part of the client's terminal screen alongside the already distinct regions, and its two lines sit directly below the input window's frame, as the owner stated.
- The block shows only the values reported for the work at that moment — the project, the current release, the release's stage, the current task, the task's concrete stage, and the finished and total counts. Where nothing is reported for a part, the block states plainly that nothing is under way rather than inventing or keeping a value; the reporting of the release stage and of the task's concrete stage is supplied by the sibling task of this release.
- The wording used for a stage is a presentation choice of the work: ordinary words derived from the stage the work is at, in the language of the session.
- Recorded exclusion, as the end-to-end rules require: three real-terminal scenarios — the startup-history scenario, the live-resize scenario and the resize-cleanup scenario — are excluded from this task's declared end-to-end set. Justification: their current expectations require that nothing be drawn below the input frame — one collects every non-empty row below the frame's bottom edge as a failure, and the live-resize scenario waits out its timeouts on rows it finds there — which contradicts the two-line block directly below the input window that this task must deliver, so a correct implementation can never pass them. Those scenarios are brought into line with the block, so that nothing may no longer be required to be absent below the input frame, and are run by the release's own real-terminal verification task. The client's own checks of the bounded startup history and of the clean resize redraw stay in force in this repository.
- The scenarios kept in this task's declared set are those whose expectations remain valid with the block present and which exercise the real client in a real terminal with the block on screen.

## Related Documents

- README.md

## Revision History

- 1.0.0 — initial specification of the two-line live project, release and task block below the input window in the client repository.
- 1.1.0 — rewritten after the rejected version: the declared end-to-end set was narrowed to the real-terminal scenarios whose expectations remain valid with the block below the input window, the exclusion of the three contradictory scenarios was recorded with its justification and handed to the release's own real-terminal verification task, and the acceptance of a guaranteed-failing declared run was removed from scope, assumptions and risks.
- 1.2.0 — requirements and acceptance criteria grouped into four cohesive work packages with integer indices, each covering at most two acceptance criteria; implementation-looking identifiers removed from the prose of requirements, acceptance, constraints, goals, user stories, risks and assumptions, with scenario names kept only in the declared end-to-end entry and described in plain words elsewhere.
- 1.3.0 — work packages given their titles; the requirements and acceptance criteria about the two-line block unchanged.
