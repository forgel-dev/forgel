# Task Spec: Kompakte Arbeitszustands-Sektion statt Aufgabenhistorie anzeigen

## Document Information

| Field | Value |
|-------|-------|
| Feature | Kompakte Arbeitszustands-Sektion statt Aufgabenhistorie anzeigen |
| Project | — |
| Task | `20261205175634_kompakte-arbeitszustands-sektion-statt-a` |
| Plan | `20261205174242_rework-the-forgel-code-terminal-client-s` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-05T17:56:34+00:00 |
| Source | Plan `20261205174242_rework-the-forgel-code-terminal-client-s` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When the client opens an interactive session it presents the selected project's whole task list, so the first screen is one undifferentiated list of finished work with no bounded place that answers what is being worked on now, what was finished last and what comes next; nothing states plainly that no project is chosen, so another project's work can be mistaken for the current one, and nothing keeps that answer current as the work moves.

**Outcome:** When the client opens an interactive session, its screen carries one dedicated working-state section that never exceeds two screen rows and, for the selected project only, names the task in progress, the last completed task with how many tasks are completed and the next queued task with how many tasks are still queued; when no project is selected the section says so plainly and names no task. The completed-task history is no longer printed as a continuous list. As the work moves while the session runs, the section's own at most two rows change in place so that they again name the current task, the newly last completed task with its count and the new next task with its count, with no line added and nothing else on the screen changing; a section that would repeat what it already says is not shown again, and typing, scrolling, selecting, copying, diffs and markdown behave as before.

## Product Intent

Forgel Code should read as a polished terminal application rather than a console that dumps output: on start the owner immediately sees where they are and what is being worked on, instead of scrolling a long uniform list. The client already behaves like Claude Code and must keep that behaviour; nothing added here may disturb typing, scrolling, selecting or copying.

## User Experience

The owner starts the client in a real terminal inside a project. The first screen carries a small section of at most two rows: the task in progress, the last completed task with the number completed and the next task with the number still queued, all for the selected project; if no project is selected it says so plainly and names no task from anywhere else. The owner no longer pages past a long list of finished work or picks the current task out of it. As the work moves, that same small section changes to the new current task, the newly last completed task and the new next task with their counts, remaining the same two rows, without new lines piling up and without anything else on the screen moving, so typing, the selection and copy stay as they were. Answers with diffs and formatted markdown still look as they did.

## Roadmap

—

## Goals

- The owner sees at a glance, on the first screen, the one task being worked on, the one just finished with its count and the one coming next with its count, for the selected project only
- The opening screen no longer carries the project's completed-task history as one continuous list
- The owner is told plainly when no project is selected and is never shown another project's tasks
- The section keeps itself current in place as work moves, without added lines, without repeating itself and without disturbing the rest of the screen
- Typing, scrolling, selecting, copying, diffs and markdown keep behaving as before

## Non-Goals

- The ASCII logo and the two versions on the opening screen — these form the following task of the same product request
- The colour separation of the screen's regions and the border around the input window — also the following task of the same request
- Changing how work state is recorded, ordered or counted
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond keeping them working
- Any change to the scripted or non-interactive output of the client
- Adding new commands or changing existing ones
- Proving the whole product in a real terminal across everything it contains — that proof belongs to the following task

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Startup must not print the entire history of completed tasks as one continuous list; instead there is a dedicated section of the screen of at most two rows showing the current task, the last completed task (with a count of completed tasks when there are any) and the next task in the queue (with a count of the remaining queued tasks when there are any). | D-028 — owner's message, remark 1 |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | D-029 — owner's message, remark 1 |
| — | The section keeps showing the correct current, last completed and next task as work moves, without printing a new line for every change. | Recorded requirement FR-7 of the product request behind D-028 |
| — | The reported terminal defects of the released client — the status message reappearing on almost any terminal action, a selection disappearing so text cannot be copied, and typing lag — must be fixed rather than worked around, and must not come back. | D-018 — owner message, 2026-12-02 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, including scrolling, selection and copying, and the different answer formats. | D-019 — owner message, 2026-12-02 |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | D-020 — owner message, 2026-12-02 |

## Functional Requirements

- **FR-1**: P1. R1. When the client opens an interactive session it shows one dedicated working-state section whose height never exceeds two screen rows, whatever the number of tasks the selected project has.
- **FR-2**: P1. R2. The section names the task currently in progress in the selected project, identified by the name reported for it, so the owner can tell which task it is.
- **FR-3**: P1. R3. The section names the last completed task together with the number of completed tasks in the project, and the next task in the queue together with the number of tasks still queued.
- **FR-4**: P1. R4. A count appears only when there is something to count: with nothing completed or nothing queued the corresponding part is omitted rather than shown as a zero, and the part that does exist is still shown.
- **FR-5**: P2. R5. The section shows only tasks of the selected project and never mixes in a task of another project, even when other projects have current, completed or queued tasks.
- **FR-6**: P2. R6. When no project is selected the section states plainly that no project is selected and names no task of any project.
- **FR-7**: P2. R7. When the selected project has no current, completed or queued task, the section shows that state for the selected project and does not fall back to another project or invent an entry.
- **FR-8**: P3. R8. The opening screen no longer presents the project's completed-task history as one continuous list: at most the last completed task of that history appears, and the space the screen spends on task history does not grow with the size of the history.
- **FR-9**: P3. R9. When the work of the selected project moves while the session runs, the section's own at most two rows then name the task now in progress, the last completed task with its count and the next queued task with its count; no line is added, nothing else on the screen changes and the screen does not grow.
- **FR-10**: P3. R10. A section that would say exactly what it already says is not shown again: when the current, last-completed and next states are unchanged, the owner sees no new output and no visible change of the section.
- **FR-11**: P4. R11. Typed characters still appear without a visible delay while the section is present.
- **FR-12**: P4. R12. The status message is never shown again on scrolling, mouse selection or window resize, with the section present.
- **FR-13**: P4. R13. A mouse selection over the opening screen and over the section stays highlighted, and the selected text is what gets copied.
- **FR-14**: P4. R14. An answer containing a diff or formatted markdown is still shown as a diff and as formatted markdown with the section present.

## User Stories

- As the owner, I want the first screen to tell me the one task being worked on, the one just finished with its count and the one coming next with its count, so that I do not have to read a long uniform list to find out where the work stands
- As the owner, I want tasks of other projects never to be mixed into that section, so that what I see belongs to the project I am working in
- As the owner, I want to be told plainly when no project is selected, so that I am not misled by an empty or foreign task list
- As the owner, I want the section to keep itself current as the work moves, without new lines piling up on my screen
- As the owner, I want typing, scrolling, selecting and copying to keep behaving like a normal terminal application after this change

## Acceptance Criteria

- **AC-1**: P1. A1. Opening the client on a project that has a task in progress, completed tasks and queued tasks, the screen shows a single working-state section of at most two rows naming exactly one in-progress task, the last completed task with the number of completed tasks and the next queued task with the number still queued.
- **AC-2**: P1. A2. Opening the client on a project with a long completed-task history, the screen shows the same height as on a project with one completed task, and only the last completed task of that history appears.
- **AC-3**: P1. A3. Opening the client on a project with exactly one completed task and an empty queue, the section shows that completed entry with a count of one and no queued entry, and shows no zero.
- **AC-4**: P2. A4. Opening the client with no project selected, the section shows the plain statement that no project is selected and names no task.
- **AC-5**: P2. A5. Opening the client with two projects where the unselected one has current, completed and queued tasks, the section shows only tasks of the selected project.
- **AC-6**: P2. A6. Opening the client on a selected project that has no task at all, the section shows no task of another project and no invented entry.
- **AC-7**: P3. A7. In a running session where the work moves — a task completes and the next one starts — the section then names the new in-progress task, the newly last completed task and the new next task with their updated counts, still within the same at most two rows, with no added line and nothing else on the screen changed.
- **AC-8**: P3. A8. In a running session, a change that leaves the current, last-completed and next entries and their counts unchanged produces no new output and no visible change of the section, and a long stretch of typing leaves the rest of the screen as first shown.
- **AC-9**: P4. A9. With the opening screen and the section present, typed characters appear immediately.
- **AC-10**: P4. A10. With the opening screen and the section present, a mouse selection over them stays highlighted and the selected text is what gets copied.
- **AC-11**: P4. A11. With the opening screen and the section present, an answer with a diff and an answer with formatted markdown still appear as a diff and as formatted markdown.

## Work Packages

### 1. Compact working-state section with counts
- P1. R1. When the client opens an interactive session it shows one dedicated working-state section whose height never exceeds two screen rows, whatever the number of tasks the selected project has.
- P1. R2. The section names the task currently in progress in the selected project, identified by the name reported for it, so the owner can tell which task it is.
- P1. R3. The section names the last completed task together with the number of completed tasks in the project, and the next task in the queue together with the number of tasks still queued.
- P1. R4. A count appears only when there is something to count: with nothing completed or nothing queued the corresponding part is omitted rather than shown as a zero, and the part that does exist is still shown.
- P1. A1. Opening the client on a project that has a task in progress, completed tasks and queued tasks, the screen shows a single working-state section of at most two rows naming exactly one in-progress task, the last completed task with the number of completed tasks and the next queued task with the number still queued.
- P1. A2. Opening the client on a project with a long completed-task history, the screen shows the same height as on a project with one completed task, and only the last completed task of that history appears.
- P1. A3. Opening the client on a project with exactly one completed task and an empty queue, the section shows that completed entry with a count of one and no queued entry, and shows no zero.

### 2. Selected project only, with a plain no-project state
- P2. R5. The section shows only tasks of the selected project and never mixes in a task of another project, even when other projects have current, completed or queued tasks.
- P2. R6. When no project is selected the section states plainly that no project is selected and names no task of any project.
- P2. R7. When the selected project has no current, completed or queued task, the section shows that state for the selected project and does not fall back to another project or invent an entry.
- P2. A4. Opening the client with no project selected, the section shows the plain statement that no project is selected and names no task.
- P2. A5. Opening the client with two projects where the unselected one has current, completed and queued tasks, the section shows only tasks of the selected project.
- P2. A6. Opening the client on a selected project that has no task at all, the section shows no task of another project and no invented entry.

### 3. No history dump, and a section that stays current in place
- P3. R8. The opening screen no longer presents the project's completed-task history as one continuous list: at most the last completed task of that history appears, and the space the screen spends on task history does not grow with the size of the history.
- P3. R9. When the work of the selected project moves while the session runs, the section's own at most two rows then name the task now in progress, the last completed task with its count and the next queued task with its count; no line is added, nothing else on the screen changes and the screen does not grow.
- P3. R10. A section that would say exactly what it already says is not shown again: when the current, last-completed and next states are unchanged, the owner sees no new output and no visible change of the section.
- P3. A7. In a running session where the work moves — a task completes and the next one starts — the section then names the new in-progress task, the newly last completed task and the new next task with their updated counts, still within the same at most two rows, with no added line and nothing else on the screen changed.
- P3. A8. In a running session, a change that leaves the current, last-completed and next entries and their counts unchanged produces no new output and no visible change of the section, and a long stretch of typing leaves the rest of the screen as first shown.

### 4. Terminal behaviour preserved
- P4. R11. Typed characters still appear without a visible delay while the section is present.
- P4. R12. The status message is never shown again on scrolling, mouse selection or window resize, with the section present.
- P4. R13. A mouse selection over the opening screen and over the section stays highlighted, and the selected text is what gets copied.
- P4. R14. An answer containing a diff or formatted markdown is still shown as a diff and as formatted markdown with the section present.
- P4. A9. With the opening screen and the section present, typed characters appear immediately.
- P4. A10. With the opening screen and the section present, a mouse selection over them stays highlighted and the selected text is what gets copied.
- P4. A11. With the opening screen and the section present, an answer with a diff and an answer with formatted markdown still appear as a diff and as formatted markdown.

## Scope Boundaries

- A dedicated working-state section on the client's screen, at most two rows tall, for the selected project
- The section naming the in-progress task, the last completed task with the number of completed tasks and the next queued task with the number of still-queued tasks
- Limiting the section to the selected project and stating plainly that no project is selected when none is
- Replacing the opening presentation of the whole completed-task history with the bounded section
- The section's own at most two rows changing in place as the work moves, without an added line, without changing anything else on the screen and without repeating itself
- The ASCII logo and the two versions on the opening screen — these form the following task of the same product request
- The colour separation of the screen's regions and the border around the input window — also the following task of the same request
- Changing how work state is recorded, ordered or counted
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond keeping them working
- Any change to the scripted or non-interactive output of the client
- Adding new commands or changing existing ones
- Proving the whole product in a real terminal across everything it contains — that proof belongs to the following task

## Risks

- Changing the section as work moves while nothing else on the screen may change is the hard part: doing so by disturbing the wider screen can make scrolling, selection and copy regress, which is exactly what this change must not do.
- Showing the section again on every change can bring back the earlier repeated status output or clear a selection.
- Fitting three entries and two counts into two rows can become unreadable for long task names and tempt a third row; the two-row bound is the binding rule and shortening is the intended remedy.
- The counts and the next task depend on work-state information that may be absent or out of date, so a wrong or foreign list can mislead the owner.
- Removing the history from the opening screen can leave the owner with no way to look back at finished work if the section is the only place that mentions it.
- Showing more at start can make typing feel slow again, reintroducing the delay this task must keep away.
- A section that is correct only at the moment of opening and stale afterwards fails the recorded expectation that it stays correct as work moves.

## Open Questions

- None.

## Assumptions

- The product request is delivered in two rounds; this task is the first round — the working-state section and its changing as work moves — while the logo with both versions and the coloured, bordered regions form the second round and are recorded as non-goals rather than dropped.
- The section keeps its place above the dialog area and the input window, so changing it in place means the same at most two rows change there while everything else stays as shown.
- Answers, diffs and markdown continue to appear in the dialog area as they do today; the section only reports which task is current, which was last completed and which comes next, with the two counts.
- The selected project, its tasks and their states are already available to the client, so the whole section can be produced from them.
- Counts are cumulative for the selected project and are shown only when non-zero.
- Entries are identified by the names reported for them and shortened to fit two rows if necessary, rather than by using a third row.
- The full real-terminal proof of the whole product belongs to the following task and is not a precondition here.

## Related Documents

- docs/engine-contract.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification of the compact working-state section replacing the completed-task history, with project scoping, the no-project statement, the still-screen rule and the real-terminal proof.
- 1.1.0 — Requirements and acceptance grouped into work packages; wording reduced to observable behaviour only.
- 1.2.0 — Each work package carries an explicit title.
- 1.3.0 — Rewritten for the respec issue: the section changes its own at most two rows in place as work moves, adds no line, changes nothing else and is not shown again when it would repeat itself; the real-terminal proof owned by the following task was removed from requirements, acceptance, scope, assumptions and risks.
- 1.4.0 — Requirements and acceptance grouped into cohesive work packages of at most four acceptance criteria each, with every index appearing exactly once.
- 1.5.0 — The preserved-terminal-behaviour package now also carries the immediate-typing criterion it had left out, so every acceptance index appears exactly once across the packages; remaining wording about how the screen is produced, checked or replayed removed from every field.
