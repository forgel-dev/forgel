# Task Spec: Kompakte Arbeitszustands-Sektion im echten Terminal prüfen

## Document Information

| Field | Value |
|-------|-------|
| Feature | Kompakte Arbeitszustands-Sektion im echten Terminal prüfen |
| Project | — |
| Task | `20261205175634_kompakte-arbeitszustands-sektion-im-echt` |
| Plan | `20261205174242_rework-the-forgel-code-terminal-client-s` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-05T17:56:34+00:00 |
| Source | Plan `20261205174242_rework-the-forgel-code-terminal-client-s` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Forgel Code client has to open with a compact working-state section instead of dumping the whole completed-task history, but the client's real-terminal verification does not exercise or judge that section. Nothing in the product's own evidence shows that a real terminal run of the client presents the current project's in-progress task, its last completed task with a count and its next queued task with a count in at most two rows, or that it plainly says no project is selected when none is. Without that proof the owner's complaint can regress silently again, as the earlier terminal defects did.

**Outcome:** The client's real-terminal end-to-end verification runs the client as the owner runs it, in a real interactive terminal against the real engine and real local project state, and judges that the first screen carries a working-state area of at most two rows naming the task in progress, the last completed task with the number completed and the next queued task with the number still queued, for the selected project only; that the completed-task history is no longer shown as a continuous list; and that with no project selected the screen says so plainly and shows no task of any project. The same run still fails on a repeated status line, a vanishing selection and a delayed keystroke, and it is shown to fail against a client whose first screen still shows the history list, so the gate is not vacuous.

## Product Intent

Forgel Code is meant to open like a polished terminal application rather than a console that dumps engine output: the owner should immediately see where the work stands — the one task being worked on, the one just finished, the one coming next, with counts — inside the project they are in, and should never have to read a long uniform list to find that out. Because a client that looked right turned out to be unusable in a real terminal, the proof must come from a real terminal session of the client the owner actually runs.

## User Experience

The owner starts the client in a real terminal inside their project. The first screen shows a small working-state section of at most two rows: the task currently in progress, the last completed task together with how many tasks are completed, and the next queued task together with how many tasks are still queued — all of it belonging to the selected project, and a plain statement that no project is selected when none is. The owner no longer scrolls past, or picks the current task out of, the entire completed history. While the work moves, that section keeps showing the correct three tasks and counts without a new line per change. Typing, scrolling, selecting and copying behave as in a normal terminal application, and the client's real-terminal verification proves exactly this and stays red when any of it is lost.

## Roadmap

—

## Goals

- Prove in a real terminal session of the client the owner runs that the first screen shows a working-state area of at most two rows with the task in progress, the last completed task and its count, and the next queued task and its count
- Prove that the completed-task history is no longer shown as one continuous list
- Prove that only the selected project's tasks appear and that with no project selected the screen says so and shows no task of any project
- Keep the verification red on a repeated status line, a vanishing selection and a delayed keystroke
- Show the verification fails against a client whose first screen still shows the history list, so the gate is not vacuous

## Non-Goals

- Rendering or restyling the client's own screen; the working-state section itself belongs to the client part of the same product and this task only proves it
- The startup logo with both versions and the distinct colours with a border around the input window — the second round of the same product work, carried by the following task with an extended version of this same gate
- Changing how the engine records, orders or counts tasks and projects
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond keeping them working alongside the new first screen
- Changing the client's scripted or non-interactive output
- Adding new commands or changing existing ones
- Removing, loosening, skipping or making conditional any existing real-terminal condition of the verification

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-028: startup must not print the entire history of completed tasks as one continuous list; instead a dedicated section of at most two rows shows the current task, the last completed task with a count of completed tasks when there are any, and the next task in the queue with a count of the remaining queued tasks when there are any. | Owner's message, remark 1; recorded as D-028 |
| — | D-029: the task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | Owner's message, remark 1; recorded as D-029 |
| — | D-030: on start the client shows an ASCII logo together with the engine version and the Forgel Code version. | Owner's message, remark 2; recorded as D-030 — carried by the following round of the same work, not verified by this task |
| — | D-031: the screen's regions — current project, task list, input window and current work — are made visibly distinct with different colours, and the input window has a border. | Owner's message, remark 3; recorded as D-031 — carried by the following round of the same work, not verified by this task |
| — | D-019: verification must be a full end-to-end run in a real terminal covering the main usage scenarios — typing text, entering commands, scrolling, selection and copying, and answer formats such as diffs and markdown. | Owner message, 2026-12-02 |
| — | D-020: verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | Owner message, 2026-12-02, recorded as explicit non-acceptance of stand-in verification |
| — | D-018: the reported real-terminal defects — status message reprinted on scroll or selection, selection vanishing so text cannot be copied, and typing lag — must be fixed rather than worked around. | Owner message, 2026-12-02; enforced here as failing conditions of the verification |
| — | D-027: the owner will not repair a misbehaving installation by hand; the delivered installation must work as shipped, including from a new terminal after install. | Owner: «Я НЕ БУДУ НИЧЕГО ДОПИСЫВАТЬ ЭТО НЕПРАВИЛЬНО СРАБОТАВШИЙ УСТАНОВЩИК — НУЖНО ЕГО ЧИНИТЬ» — hence the proof drives the client as the owner runs it |
| — | D-022 / D-026: changing the engine itself is permitted when required to reach the agreed terminal experience, and such changes must be justified in the task report. | Owner: «Да можешь менять движок в этом релизе если это требуется» |
| — | D-023: automated checks that read documentation text are forbidden; correctness of documentation is judged by reading it. | Owner: «надо дописать пункт про удаление теста на README…» |

## Functional Requirements

- **FR-1**: The proof comes from the client's own terminal interface as the owner uses it, driven through a real interactive terminal session against the real engine and real local project state; a stand-in screen, a replayed transcript, text rendered outside the terminal or input that the terminal never carries is never evidence.
- **FR-2**: The session used for the proof has a selected project whose work contains at least one task in progress, at least two completed tasks and at least one queued task, plus a second project that also has tasks, so that mixing projects and dumping history are detectable.
- **FR-3**: In that session the first screen shows a working-state area occupying no more than two terminal rows.
- **FR-4**: That area names the task currently in progress and the last completed task together with the number of completed tasks of the selected project.
- **FR-5**: That area names the next queued task together with the number of tasks still queued for the selected project; where nothing is completed or nothing is queued, the corresponding part is left out rather than shown as a zero.
- **FR-6**: The first screen does not present the completed-task history as a continuous list: apart from the in-progress task, the last completed task and the next queued task of the selected project, no task of that project appears on it.
- **FR-7**: No task of the other project appears anywhere in that area, and the area identifies which project its tasks belong to.
- **FR-8**: When the work moves within the same session — a task finishes and the next one is taken — the area shows the new task in progress, the newly last completed task with its updated completed count and the new next queued task with its updated queued count, without a row appended per change and without the history appearing.
- **FR-9**: The verification also drives a session in which no project is selected, and its first screen states plainly that no project is selected.
- **FR-10**: In that state the working-state area shows no task of any project.
- **FR-11**: Selecting a project within that same session makes the area show that project's in-progress task, last completed task with its count and next queued task with its count, without restarting the client and without the status message being printed again.
- **FR-12**: Each required behaviour above has its own failing condition in the verification, so that a first screen lacking the compact area, showing the completed history as a list, showing a task of another project, or omitting the plain no-project statement is reported as a failure and never accepted.
- **FR-13**: The same verification reports a failure when the client prints its status message again on scrolling, on mouse selection or on window resize.
- **FR-14**: The same verification reports a failure when a mouse selection disappears, so that the selected text cannot be copied.
- **FR-15**: The same verification reports a failure when typed characters appear with a visible delay between the key and the character, in the same real terminal session with the new first screen in place.
- **FR-16**: In the same real terminal session, typing into the input window, submitting a phrase or a command, and scrolling back through the dialog work with the new first screen present.
- **FR-17**: Answers containing a diff and answers containing formatted markdown are still drawn correctly in a real terminal session while the working-state area is present and updating, and those scenarios remain exercised rather than removed or weakened.

## User Stories

- As the owner, I want the first screen of the client in a real terminal to tell me the one task being worked on, the one just finished and the one coming next with their counts, so that I never again have to read a long uniform list to find out where the work stands
- As the owner, I want tasks of other projects never to appear in that section, so that what I see belongs to the project I am working in
- As the owner, I want to be told plainly when no project is selected, so that an empty or foreign task list cannot mislead me
- As the owner, I want the section to stay correct while the work moves, without a new line printed for every change, so that the screen stays still as I work
- As the owner, I want the client's real-terminal verification to fail whenever the compact section, the selection, the status line or the keystroke responsiveness regresses, so that the client can never again look right and be unusable in practice

## Acceptance Criteria

- **AC-1**: The product's own check suite passes, and the real terminal evidence shown for the task proves the client was run as the owner runs it, in a real interactive terminal against the real engine, with a selected project holding an in-progress task, several completed tasks and at least one queued task, alongside a second project with its own tasks; judged by the check outcome and by review of that evidence.
- **AC-2**: In that evidence the first screen shows a working-state area of no more than two rows naming the task in progress, the last completed task with the number completed and the next queued task with the number still queued; judged by review of the real terminal evidence.
- **AC-3**: In that evidence the first screen contains no continuous list of completed tasks beyond those three entries, and no task of the other project appears in the area, which identifies the project its tasks belong to; judged by review of the real terminal evidence.
- **AC-4**: In that evidence, after the work moves within the same session, the area shows the new in-progress task, the newly last completed task with its updated count and the new next queued task with its updated count, with no row appended per change; judged by review of the real terminal evidence.
- **AC-5**: In the evidence of a session with no project selected, the first screen states plainly that no project is selected and shows no task of any project; judged by review of the real terminal evidence.
- **AC-6**: In that same session, after a project is selected, the area shows that project's in-progress task, last completed task with its count and next queued task with its count, with no restart and no reprinted status message; judged by review of the real terminal evidence.
- **AC-7**: Driven against a client whose first screen still shows the completed-task history list, the verification ends in failure and its reported result names the missing or incorrect working-state behaviour, while the same verification succeeds against the current client; judged by both results.
- **AC-8**: The verification still ends in failure for a status message reprinted on scroll, selection or resize, for a selection that disappears and cannot be copied, and for a visibly delayed keystroke, all exercised in the same real terminal session; judged by the reported results and by review of the delivered verification.
- **AC-9**: The evidence shows typed characters echoed immediately, a submitted phrase or command answered, and earlier dialog content reachable by scrolling back, with the new first screen present; judged by review of the real terminal evidence.
- **AC-10**: The evidence shows an answer containing a diff and an answer containing formatted markdown drawn correctly while the working-state area is present, and those scenarios remain exercised rather than removed or weakened; judged by review of the real terminal evidence.

## Work Packages

### 1. Real-terminal proof of the compact working-state section
- The proof comes from the client's own terminal interface as the owner uses it, driven through a real interactive terminal session against the real engine and real local project state; a stand-in screen, a replayed transcript, text rendered outside the terminal or input that the terminal never carries is never evidence.
- The session used for the proof has a selected project whose work contains at least one task in progress, at least two completed tasks and at least one queued task, plus a second project that also has tasks, so that mixing projects and dumping history are detectable.
- In that session the first screen shows a working-state area occupying no more than two terminal rows.
- That area names the task currently in progress and the last completed task together with the number of completed tasks of the selected project.
- That area names the next queued task together with the number of tasks still queued for the selected project; where nothing is completed or nothing is queued, the corresponding part is left out rather than shown as a zero.
- The first screen does not present the completed-task history as a continuous list: apart from the in-progress task, the last completed task and the next queued task of the selected project, no task of that project appears on it.
- No task of the other project appears anywhere in that area, and the area identifies which project its tasks belong to.
- The product's own check suite passes, and the real terminal evidence shown for the task proves the client was run as the owner runs it, in a real interactive terminal against the real engine, with a selected project holding an in-progress task, several completed tasks and at least one queued task, alongside a second project with its own tasks; judged by the check outcome and by review of that evidence.
- In that evidence the first screen shows a working-state area of no more than two rows naming the task in progress, the last completed task with the number completed and the next queued task with the number still queued; judged by review of the real terminal evidence.
- In that evidence the first screen contains no continuous list of completed tasks beyond those three entries, and no task of the other project appears in the area, which identifies the project its tasks belong to; judged by review of the real terminal evidence.

### 2. Working-state section stays correct while work moves
- When the work moves within the same session — a task finishes and the next one is taken — the area shows the new task in progress, the newly last completed task with its updated completed count and the new next queued task with its updated queued count, without a row appended per change and without the history appearing.
- In that evidence, after the work moves within the same session, the area shows the new in-progress task, the newly last completed task with its updated count and the new next queued task with its updated count, with no row appended per change; judged by review of the real terminal evidence.

### 3. No-project state is stated plainly and clears on selection
- The verification also drives a session in which no project is selected, and its first screen states plainly that no project is selected.
- In that state the working-state area shows no task of any project.
- Selecting a project within that same session makes the area show that project's in-progress task, last completed task with its count and next queued task with its count, without restarting the client and without the status message being printed again.
- In the evidence of a session with no project selected, the first screen states plainly that no project is selected and shows no task of any project; judged by review of the real terminal evidence.
- In that same session, after a project is selected, the area shows that project's in-progress task, last completed task with its count and next queued task with its count, with no restart and no reprinted status message; judged by review of the real terminal evidence.

### 4. The gate stays real and stays red on regressions
- Each required behaviour above has its own failing condition in the verification, so that a first screen lacking the compact area, showing the completed history as a list, showing a task of another project, or omitting the plain no-project statement is reported as a failure and never accepted.
- The same verification reports a failure when the client prints its status message again on scrolling, on mouse selection or on window resize.
- The same verification reports a failure when a mouse selection disappears, so that the selected text cannot be copied.
- The same verification reports a failure when typed characters appear with a visible delay between the key and the character, in the same real terminal session with the new first screen in place.
- Driven against a client whose first screen still shows the completed-task history list, the verification ends in failure and its reported result names the missing or incorrect working-state behaviour, while the same verification succeeds against the current client; judged by both results.
- The verification still ends in failure for a status message reprinted on scroll, selection or resize, for a selection that disappears and cannot be copied, and for a visibly delayed keystroke, all exercised in the same real terminal session; judged by the reported results and by review of the delivered verification.

### 5. The rest of the real session keeps working with the new first screen
- In the same real terminal session, typing into the input window, submitting a phrase or a command, and scrolling back through the dialog work with the new first screen present.
- Answers containing a diff and answers containing formatted markdown are still drawn correctly in a real terminal session while the working-state area is present and updating, and those scenarios remain exercised rather than removed or weakened.
- The evidence shows typed characters echoed immediately, a submitted phrase or command answered, and earlier dialog content reachable by scrolling back, with the new first screen present; judged by review of the real terminal evidence.
- The evidence shows an answer containing a diff and an answer containing formatted markdown drawn correctly while the working-state area is present, and those scenarios remain exercised rather than removed or weakened; judged by review of the real terminal evidence.

## Scope Boundaries

- Extending the client's real-terminal end-to-end verification so it exercises the compact working-state section of the client as the owner runs it, in a real interactive terminal against the real engine and real project state
- Judging the at-most-two-row working-state area: task in progress, last completed task with its count, next queued task with its count
- Judging that the completed-task history is no longer shown as one continuous list
- Judging that only tasks of the selected project appear, and that with no project selected the screen plainly says so and shows no task of any project
- Judging that the section stays correct while work moves within one session, without a new row per change
- Keeping the existing red conditions — repeated status output on scroll, selection or resize, a vanishing selection, a delayed keystroke — in the same real-terminal run
- Showing the gate is not vacuous by running it against a client whose first screen still shows the completed-task history and observing failure
- Keeping the remaining real-terminal scenarios — typing, submitting, scrolling back, diffs, markdown — in the run with the new first screen in place
- Reporting honestly when the client-side behaviour is missing, so the gate fails instead of passing on a weaker proof
- Rendering or restyling the client's own screen; the working-state section itself belongs to the client part of the same product and this task only proves it
- The startup logo with both versions and the distinct colours with a border around the input window — the second round of the same product work, carried by the following task with an extended version of this same gate
- Changing how the engine records, orders or counts tasks and projects
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond keeping them working alongside the new first screen
- Changing the client's scripted or non-interactive output
- Adding new commands or changing existing ones
- Removing, loosening, skipping or making conditional any existing real-terminal condition of the verification

## Risks

- The client-side compact section may not land in time, which turns this gate red; that is the honest outcome and must be reported rather than softened.
- An area refreshed where it is drawn can bring back the earlier repeated status printing, so the new judgements and the existing red conditions can pull against each other.
- Showing and refreshing the working-state area while the owner scrolls or selects can steal or clear the selection.
- The counts and the next task depend on engine state that may be absent or stale; answers supplied by anything other than the real engine would prove a list that does not exist, so the run must use real engine state.
- The delayed-keystroke and selection judgements are timing-sensitive and can become flaky in a terminal session; a flaky result is never a pass.
- Driving the gate against an older client that still shows the history list on the same machine can produce a misleading failure or a false pass if the two clients are not kept clearly apart.
- The owner's request also binds a startup logo with both versions and distinct colours with a border around the input window; those decisions are not verifiable by this task and are deferred to the following round, which must extend this same gate — a real gap if that round is not carried out.
- The owner's history shows stand-in verification was accepted once while the product was unusable in a real terminal; any relaxation of the real-terminal requirement here repeats that failure.

## Open Questions

- None.

## Assumptions

- The compact working-state section is delivered by the client part of this work; this task's part is the proof, and if the section is missing the gate legitimately fails and that failure is reported honestly.
- A client release whose first screen still shows the completed-task history is available and serves as the control that the new gate rejects.
- The product already carries a real-terminal session facility used by its existing client verification; this task adds judgements and scenarios to it and needs no new external service.
- 'The last completed task' means the most recently finished task of the selected project and 'the next queued task' means the one that will be taken next in that project's order, as the engine reports them; the verification observes rather than recomputes the engine's ordering.
- The engine version and the visual separation of screen regions are not judged here; the following round extends this same gate for them.
- A visible keystroke delay is judged as the owner sees it (about half a second), not as an internal timing figure.
- The working-state area is expected to refresh where it is drawn rather than print a new line per change, consistent with the client's existing redrawing behaviour.
- The two rows are counted for the section itself, separate from the surrounding dialog and the input area.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification: real-terminal proof of the compact working-state section, the no-project state, the preserved red conditions and the non-vacuous control run; logo, versions and colour separation explicitly deferred to the following round.
- 1.1.0 — regrouped requirements and acceptance into five cohesive work packages with integer indices, each covering at most four acceptance criteria; removed implementation-level wording from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — added a title to every work package; removed remaining implementation-level wording from the proof requirement and trimmed the related-document list.
