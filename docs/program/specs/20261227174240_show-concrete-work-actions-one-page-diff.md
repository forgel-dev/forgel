# Task Spec: Show concrete work actions, one-page diffs with a truncation marker and release history in the main area

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show concrete work actions, one-page diffs with a truncation marker and release history in the main area |
| Project | — |
| Task | `20261227174240_show-concrete-work-actions-one-page-diff` |
| Plan | `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-28T18:15:17+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the Forgel Code window the main area reports only the movement from one task to the next. The owner cannot see the concrete actions the agents and the runtime are performing, the code they change or the history of work on the release. An action that is running is not shown while it runs, and the window can go on showing an action as still running long after that action ended. The window therefore misreports what the work is doing, and one specification of the main area has to state a single unambiguous behaviour for a running action, for its settled entry and for the history already settled on the screen.

**Outcome:** The main area is a truthful live account of the work. Each concrete action — a model step, a tool or command call, a runtime operation — is visible while it runs, reading as running with its latest reported progress, and each new progress report updates that same entry; a running action never delays the entries reported after it, which appear as soon as the work reports them, in the order the work reported them. When an action finishes or fails, the owner sees one settled entry for it reading finished with its result or failed with its reason, and no row on the screen keeps reading as running for that action. A retried action is its own entry naming the earlier action in terms the owner has already seen. Release-stage and task-stage history entries name the release or the task they belong to and show the stage actually passed through. Code changes appear as diffs bounded to at most one visible page with a clear marker that part is not shown, the rest being reachable on request without the work being run again. History already shown above is never changed, so selection and copy keep working.

## Product Intent

The owner must be able to see what the agents and the runtime are actually doing and what is changing in the code, and follow a release from planning onward, inside the Forgel Code window, without asking and without the window showing work that is not true.

## User Experience

The owner works in Forgel Code in a real terminal. While the work runs, an action appears in the main area reading as running with the latest progress the work reported for it; the text of that entry changes as progress arrives instead of new rows piling up. The dialogue above stays readable and the entries reported after appear in the order the work reported them, even while a long-running action has not ended. When the action finishes, one settled entry reads finished with its result, or failed with its reason, and nothing on screen keeps reading as running for it. A retry appears as its own entry naming which earlier action and target it repeats, in words the owner has already seen. Release stage changes and task stage changes appear in order, each naming the release or the task it belongs to and the stage really passed through. When the owner joins work already under way, its recent history appears in order, taking no more than one page, with the current stage stated once as the current stage. Code changes appear as diffs with added lines, removed lines and distinguishable context; a diff larger than the main area is shown as at most one page with a clear marker that part is not shown, and asking for it shows the rest without running the work again. Everything already above keeps exactly the text it had, so selecting and copying it still works. When no project is set, every project's work appears unfiltered with each entry naming its project; when a project is set, only that project's work appears.

## Roadmap

—

## Goals

- Each concrete action of the work — model step, tool or command call, runtime operation — is visible in the main area while it runs, with its running state and its latest progress updated as progress arrives, and never delays the entries reported after it.
- When an action finishes or fails, one settled entry for it reads finished with its result or failed with its reason, and no row is left reading as running for it.
- A retried action is its own entry naming the earlier action in terms the owner has already seen, and an action whose work ended without a final report reads as not completed.
- Release-stage and task-stage entries appear in order, name the release or the task they belong to and show the stage actually passed through, bounded to one page when reported for work already under way.
- Code changes appear as diffs bounded to at most one visible page with a clear truncation marker, the rest being reachable on request without the work being run again.
- History already shown above is never changed, so selection and copy keep working, and the shown work is scoped to the project the owner is working in.

## Non-Goals

- The two-line block under the input window with the current project, release and task and their live stages; it belongs to another task of the same release.
- Keeping a sent message visible until the work output for it appears; another task of the same release.
- Taking a queued owner message between individual steps of every agent; another task of the same release.
- The chat agent's answers about the current state of the work; another task of the same release.
- Changing the stages, gates or release policy of the work; the window reports the stages, it does not define them.
- Defining what the engine reports — actions, progress, the retry relation, stages, history, diffs; the window shows what the engine reports.
- Re-opening the already delivered client behaviour: clean redraw on resize, selection and copy, typing latency, bounded startup history, region colours and the framed input window.
- A new repository, a new client surface or a new messaging channel.
- Checks that read documentation text; correctness of documentation is judged by review.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-160: the main area shows concrete actions (model steps, runtime operations), code diffs limited to at most one page with a truncation marker, and the history of work on the release, not only transitions between tasks. | Owner message, remark 4, recorded in the project user-decision log |
| — | D-066: the client shows real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, without the owner asking. | Owner message recorded in the project user-decision log |
| — | D-052: exactly two project modes — an explicitly set project (by command or from the folder) where only its messages are shown and everything is attributed to it, or no project where every daemon message is shown unfiltered; inheritance from the engine is removed. | Owner message recorded in the project user-decision log |
| — | D-071, D-019, D-020: real-terminal end-to-end verification is mandatory and does not accept stub, fake screen, recorded transcript or simulated input as evidence. | Owner messages recorded in the project user-decision log |
| — | D-122: every end-to-end scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Owner message recorded in the project user-decision log |
| — | D-123: automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Owner message recorded in the project user-decision log |
| — | D-162: changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | Owner message recorded in the project user-decision log |
| — | D-002, D-004, D-119: Forgel Code is a thin client in its own repository that imports nothing from the engine; model access, the sandbox, checks, review and release approval stay in the engine. | Owner messages recorded in the project user-decision log |

## Functional Requirements

- **FR-1**: The main area shows the concrete actions of the work as they happen — each model step, each tool or command call and each runtime operation — as an entry naming the action, its target and who or at which stage reported it, instead of only the change from one task to the next.
- **FR-2**: While an action is running, an entry for it is visible in the main area reading as running together with the latest progress reported for it; each new progress report for that action changes that same entry and adds no further entry for the same action.
- **FR-3**: A running action stays visibly present for as long as it runs — a long-running action is never dropped from the screen and never shown as already ended — and it never delays the entries reported after it: an entry reported after it appears as soon as the work reports it, in the order the work reported it.
- **FR-4**: When an action finishes or fails, the window shows one settled entry for that action reading as finished, carrying its result, or as failed, carrying its reason; after that no row on the screen keeps reading as running for that action.
- **FR-5**: An action the work reports as a retry of an earlier action appears as its own entry that names the earlier action by what the owner has already seen of it — its action and its target — and not by an opaque identifier.
- **FR-6**: An action whose work ends without ever reporting a final state is shown as not completed, with the reason the work gave when there is one, and never stays on the screen reading as running.
- **FR-7**: A report that repeats what the screen already shows, or that carries nothing to show, adds no new output and creates no entry.
- **FR-8**: Actions, stage history and diffs belong to the project the work reported them for: when a project is set, only that project's work is shown and the owner's own input is attributed to it; when no project is set, every project's work is shown unfiltered and each entry names the project it belongs to.
- **FR-9**: Every settled entry appears on the screen exactly once and in the order the work reported it, and reporting the same state again adds nothing.
- **FR-10**: The history already shown above the input window never changes — not when later work entries arrive, not while the owner types and not when the window is resized — so text the owner has already scrolled past keeps exactly the content it had.
- **FR-11**: The work entries appear in the main area alongside the owner's own messages and the agent's answers, which stay ordinary readable output in the order they happened and are not replaced or displaced by the work entries.
- **FR-12**: The main area shows the history of work on the release — its stage changes from planning onward through the stages it actually passes through up to audit and finalization — as entries in the order they happened, alongside the current tasks.
- **FR-13**: A release-stage entry names the release it belongs to and shows the stage the release actually passed through.
- **FR-14**: A task-stage entry names the task it belongs to as the owner has already seen it and shows the change from the stage or state the task was in to the one it entered.
- **FR-15**: When the session joins work already under way, the recent history reported for that work is shown in the order it happened and bounded to at most one visible page of the main area, keeping the most recent entries; the stage the work is at right now is stated once as the current stage and is never replayed as a history entry.
- **FR-16**: A stage change is shown once: reporting the same stage transition again adds no entry, and the stage the work is at when the session joins is not shown twice.
- **FR-17**: When the work changes code, the main area shows the change as a diff: each changed file is named, each added line is marked as added, each removed line is marked as removed, and unchanged context lines stay distinguishable where no colour is shown at all.
- **FR-18**: A diff shown in the main area never takes more than one visible page of the main area, whatever its real size and whatever the height of the window; when it is shortened, the entry clearly marks that part of the change is not shown.
- **FR-19**: The rest of a shortened diff is reachable at the owner's request without the work being run again, and asking once shows the whole change; asking again for the same change shows nothing twice.
- **FR-20**: A shortened diff stays reachable after later entries have appeared and after the answer that reported it has ended.

## User Stories

- As the owner, I want to see each action the agents and the runtime are performing while it runs and what it has reported so far, so that I know the work is moving and what it is doing.
- As the owner, I want a long-running action to stay visible and alive without blocking the entries after it, so that the window never looks frozen or out of order.
- As the owner, I want one finished or failed entry for an action once it ends, so that nothing on screen claims a finished action is still running.
- As the owner, I want a retry to name the earlier action and target I already saw, so that I understand what is being repeated.
- As the owner, I want release and task stage history with the release or task named and the stage really passed through, so that I can follow the release from planning to finalization.
- As the owner, I want code changes as diffs of at most one page with a clear marker and the rest available on request, so that I see what is changing without losing the change and without re-running the work.
- As the owner, I want text already scrolled past to stay unchanged and copyable, so that I can select and copy the history without it being changed under me.

## Acceptance Criteria

- **AC-1**: In a real terminal, while an action runs the main area shows an entry for it naming the action and its target and reading as running with the latest progress reported for it; a new progress report changes that same entry and no second entry for that action appears.
- **AC-2**: When that action finishes or fails, the window shows one settled entry for it reading finished with its result or failed with its reason, and no row on the screen reads as running for that action any more.
- **AC-3**: While a long-running action is still running, entries reported after it appear in the main area in the order they happened, and the running action stays visible throughout.
- **AC-4**: A retried action appears as its own entry naming the earlier action by the action and target the owner already saw, and an action whose work ended without a final state appears as not completed rather than running.
- **AC-5**: After further work entries arrive, after the owner types and after the window is resized, the entries already shown above keep exactly the text and the order they had.
- **AC-6**: A settled action entry appears once, and no second entry for it appears when the same state is reported again.
- **AC-7**: Text selected from the history already shown above copies as the text that stands there, and that history does not change after the owner has scrolled past it.
- **AC-8**: A release stage change reported while the session runs appears in the main area as an entry naming the release and the stage the release passed through, in the order it happened.
- **AC-9**: A task state or stage change appears as an entry naming the task as the owner saw it and showing the previous stage or state and the new one.
- **AC-10**: When the session joins work already under way, the reported recent history appears in order, takes no more than one visible page and keeps the most recent entries, and the current stage appears once as the current stage rather than as a history entry.
- **AC-11**: In a session with no project set a stage entry of another project names that project, and in a session with a project set another project's stage entries do not appear.
- **AC-12**: In a real terminal, a reported code change appears in the main area naming the changed file and showing its added, removed and context lines with marks that read where no colour is shown at all.
- **AC-13**: A change much larger than the window takes no more than one visible page in the main area, carries a clear marker that part of it is not shown, and the size of that page follows the height of the window.
- **AC-14**: Asking for the whole of a shortened change shows the rest of it in the main area without the work being run again, and a second request for the same change adds nothing.
- **AC-15**: A shortened change reported by the work is still reachable when asked for after later entries have appeared and after the answer that reported it has ended.

## Work Packages

### 1. Concrete actions while they happen
- The main area shows the concrete actions of the work as they happen — each model step, each tool or command call and each runtime operation — as an entry naming the action, its target and who or at which stage reported it, instead of only the change from one task to the next.
- While an action is running, an entry for it is visible in the main area reading as running together with the latest progress reported for it; each new progress report for that action changes that same entry and adds no further entry for the same action.
- A running action stays visibly present for as long as it runs — a long-running action is never dropped from the screen and never shown as already ended — and it never delays the entries reported after it: an entry reported after it appears as soon as the work reports it, in the order the work reported it.
- When an action finishes or fails, the window shows one settled entry for that action reading as finished, carrying its result, or as failed, carrying its reason; after that no row on the screen keeps reading as running for that action.
- An action the work reports as a retry of an earlier action appears as its own entry that names the earlier action by what the owner has already seen of it — its action and its target — and not by an opaque identifier.
- An action whose work ends without ever reporting a final state is shown as not completed, with the reason the work gave when there is one, and never stays on the screen reading as running.
- A report that repeats what the screen already shows, or that carries nothing to show, adds no new output and creates no entry.
- Actions, stage history and diffs belong to the project the work reported them for: when a project is set, only that project's work is shown and the owner's own input is attributed to it; when no project is set, every project's work is shown unfiltered and each entry names the project it belongs to.
- In a real terminal, while an action runs the main area shows an entry for it naming the action and its target and reading as running with the latest progress reported for it; a new progress report changes that same entry and no second entry for that action appears.
- When that action finishes or fails, the window shows one settled entry for it reading finished with its result or failed with its reason, and no row on the screen reads as running for that action any more.
- While a long-running action is still running, entries reported after it appear in the main area in the order they happened, and the running action stays visible throughout.
- A retried action appears as its own entry naming the earlier action by the action and target the owner already saw, and an action whose work ended without a final state appears as not completed rather than running.

### 2. Order and the history already shown above
- Every settled entry appears on the screen exactly once and in the order the work reported it, and reporting the same state again adds nothing.
- The history already shown above the input window never changes — not when later work entries arrive, not while the owner types and not when the window is resized — so text the owner has already scrolled past keeps exactly the content it had.
- The work entries appear in the main area alongside the owner's own messages and the agent's answers, which stay ordinary readable output in the order they happened and are not replaced or displaced by the work entries.
- After further work entries arrive, after the owner types and after the window is resized, the entries already shown above keep exactly the text and the order they had.
- A settled action entry appears once, and no second entry for it appears when the same state is reported again.
- Text selected from the history already shown above copies as the text that stands there, and that history does not change after the owner has scrolled past it.

### 3. Release and task stage history
- The main area shows the history of work on the release — its stage changes from planning onward through the stages it actually passes through up to audit and finalization — as entries in the order they happened, alongside the current tasks.
- A release-stage entry names the release it belongs to and shows the stage the release actually passed through.
- A task-stage entry names the task it belongs to as the owner has already seen it and shows the change from the stage or state the task was in to the one it entered.
- When the session joins work already under way, the recent history reported for that work is shown in the order it happened and bounded to at most one visible page of the main area, keeping the most recent entries; the stage the work is at right now is stated once as the current stage and is never replayed as a history entry.
- A stage change is shown once: reporting the same stage transition again adds no entry, and the stage the work is at when the session joins is not shown twice.
- A release stage change reported while the session runs appears in the main area as an entry naming the release and the stage the release passed through, in the order it happened.
- A task state or stage change appears as an entry naming the task as the owner saw it and showing the previous stage or state and the new one.
- When the session joins work already under way, the reported recent history appears in order, takes no more than one visible page and keeps the most recent entries, and the current stage appears once as the current stage rather than as a history entry.
- In a session with no project set a stage entry of another project names that project, and in a session with a project set another project's stage entries do not appear.

### 4. Code diffs bounded to one page
- When the work changes code, the main area shows the change as a diff: each changed file is named, each added line is marked as added, each removed line is marked as removed, and unchanged context lines stay distinguishable where no colour is shown at all.
- A diff shown in the main area never takes more than one visible page of the main area, whatever its real size and whatever the height of the window; when it is shortened, the entry clearly marks that part of the change is not shown.
- The rest of a shortened diff is reachable at the owner's request without the work being run again, and asking once shows the whole change; asking again for the same change shows nothing twice.
- A shortened diff stays reachable after later entries have appeared and after the answer that reported it has ended.
- In a real terminal, a reported code change appears in the main area naming the changed file and showing its added, removed and context lines with marks that read where no colour is shown at all.
- A change much larger than the window takes no more than one visible page in the main area, carries a clear marker that part of it is not shown, and the size of that page follows the height of the window.
- Asking for the whole of a shortened change shows the rest of it in the main area without the work being run again, and a second request for the same change adds nothing.
- A shortened change reported by the work is still reachable when asked for after later entries have appeared and after the answer that reported it has ended.

## End-to-end Scope

—

## Scope Boundaries

- The main area of the Forgel Code window: showing the concrete actions of the work while they run and after they settle, including progress updates on the running entry, retry naming and the state of an action whose work ends without a final report.
- Showing the history of work on the release and the stage changes of the release and of its tasks, in order, with the release or task named, bounded to one page when reported for work already under way.
- Showing code changes as diffs bounded to at most one visible page with a truncation marker and on-request access to the rest.
- Scoping the shown actions, history and diffs to the project the owner is working in, with the unfiltered presentation when no project is set.
- Keeping the history already shown above unchanged, with selection and copy intact.
- Rewriting the client's own checks that accepted the rejected behaviour — a running action absent from the screen and an action that goes on reading as running after it ended — so they assert the new observable outcome, without weakening any other check.
- The two-line block under the input window with the current project, release and task and their live stages; it belongs to another task of the same release.
- Keeping a sent message visible until the work output for it appears; another task of the same release.
- Taking a queued owner message between individual steps of every agent; another task of the same release.
- The chat agent's answers about the current state of the work; another task of the same release.
- Changing the stages, gates or release policy of the work; the window reports the stages, it does not define them.
- Defining what the engine reports — actions, progress, the retry relation, stages, history, diffs; the window shows what the engine reports.
- Re-opening the already delivered client behaviour: clean redraw on resize, selection and copy, typing latency, bounded startup history, region colours and the framed input window.
- A new repository, a new client surface or a new messaging channel.
- Checks that read documentation text; correctness of documentation is judged by review.

## Risks

- A report may not carry the retry relation, the progress text or the stage of a task and of a release; where the engine does not report it, the window cannot show it and the behaviour silently regresses.
- Showing a running action touches the same part of the screen the input window and the working state use; a careless change brings back the previously reported terminal defects: repeated status lines on scroll and selection, lost selection and input lag.
- The client's existing checks accepted the rejected behaviour; if they are merely adjusted without changing what the screen shows, the same blocking findings return.
- A wrong sense of the one-page bound either overflows the page or hides the change entirely when the height of the window changes.
- Documentation describing how the work is shown can drift from what the window does and is judged by review of its text only.
- A real-terminal scenario can become flaky; a non-deterministic scenario does not prove the behaviour and is itself a defect.

## Open Questions

- None.

## Assumptions

- The main area is the part of the window above the input window: it holds the dialogue and the history of the work.
- One page means one visible page of the main area at the current height of the window.
- The engine already reports actions, progress, the retry relation, release and task stages, recent history and code changes; where a report lacks one of these the window cannot show it.
- The words the owner sees for action names, task and release stages and outcomes are the window's ordinary wording; the exact wording is a presentation choice.
- An action declared started whose work ends without a final report is shown as not completed.
- A retry names the earlier action by the action and target already shown, since an opaque identifier means nothing to the owner.
- The two-line block under the input window, the sent message staying visible, message pickup between steps and the chat agent's answers are delivered by other tasks of the same release and are not re-specified here.

## Related Documents

- README.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — initial specification of concrete actions, one-page diffs with a truncation marker and release history in the main area.
- 2.0.0 — rewritten to remove the self-contradiction: one observable outcome is stated for a running action (visible on screen reading as running with the latest progress, updated as progress arrives, never delaying later entries), for its settled entry (one entry reading finished with its result or failed with its reason, no row left reading as running, an unsettled action reading as not completed), for retry naming in terms the owner already saw, for release-stage and task-stage entries naming the release or task and the stage actually passed through, and for the history already shown above never being changed.
- 2.1.0 — requirements and acceptance grouped into four work packages with integer indices; implementation detail removed; acceptance stated as observable outcomes only, with the declared real-terminal command kept in the end-to-end declaration.
- 2.2.0 — every work package carries an explicit title; indices remain JSON integers and every requirement and acceptance criterion appears in exactly one package.
- 2.3.0 — wording of the problem statement, outcome, requirements, acceptance, constraints, goals and risks restated in observable product terms only; the rejected behaviour is described without implementation vocabulary.
