# Task Spec: Show file changes as diffs and confirm them in the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show file changes as diffs and confirm them in the session |
| Project | — |
| Task | `20261130212016_show-file-changes-as-diffs-and-confirm-t` |
| Plan | `20261130205813_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T21:20:16+00:00 |
| Source | Plan `20261130205813_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The session shows a linear ask-answer conversation in which file changes made or proposed by the agent appear, at best, as plain text. The owner cannot see what will change in the files, cannot tell added from removed content, and has no way to confirm or decline a change without leaving the dialogue. The review step of the agent's workflow therefore has no interactive form inside the session.

**Outcome:** File-changing actions are presented inside the running session as diffs that name every affected file and make added, removed and unchanged content distinguishable, in the order the actions occurred. While such a change awaits the owner's decision it is not applied and the session says it is waiting. The owner confirms or declines from inside the session without leaving the dialogue, the session shows the decision and the result reported for it, the session stays usable and continues in the same context, and scrolling back shows the same diff and the same decision where they occurred.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle: a live non-serial session where the agent's answer streams while the owner keeps typing, every tool call and action is visible with its result, file changes are shown as diffs confirmed inside the interface, replies are rendered as marked-up text, and the dialog history is saved and continued. Only the client is rebuilt; the part that performs the work stays as published.

## User Experience

While working in one continuous session the owner sees the agent propose or make a file change and reads it as a diff: which file, what is removed, what is added, what stays as context. The change waits for the owner, who accepts or declines it right there, without leaving the dialogue and without typing a command, a path or a fragment of the diff. The session answers with the decision and with whatever result the work reports, the earlier conversation stays readable and scrollable, the input line keeps working, and scrolling back later shows the same diff and the same decision at the place they occurred.

## Roadmap

—

## Goals

- File changes made or proposed by the agent are shown inside the session as diffs that name the affected files and distinguish added, removed and unchanged content.
- A file-changing action waits for the owner's decision and is not applied while that decision is pending.
- The owner confirms or declines inside the session, without leaving the dialogue and without typing a command, a path or a diff fragment.
- The decision and the result reported for it are shown, and the session continues in the same context.
- Diffs and decisions appear among the rest of the session in the order the actions occurred and stay visible when scrolling back.
- A session that cannot display a change, or cannot obtain an answer about a pending decision, stays open and says what happened and what to do next.

## Non-Goals

- Editing the diff inside the client, accepting or rejecting individual lines or hunks, or splitting one change into several decisions.
- Deriving change content from the working files: the client never reads project files and never computes a diff itself.
- Applying, staging, committing or reverting file changes from the client on its own authority.
- Three-way merges, conflict resolution, or reviewing changes outside the session.
- Changing the policy or permission the work already applies to file changes.
- Re-releasing or changing the side that performs the work, and changing the client's existing non-interactive surface.
- Keyboard handling, screen composition, marked-up reply rendering and saved history as such, except where this task needs them to display a diff and take a decision.
- Automated checks that read documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001: The interactive client moves to a separate public repository in the same organization as the engine. | User, 2026-11-16 21:14 |
| — | D-002: The client is a thin UI over the engine's parameterized commands. It does not call the model, read project files or run checks itself. Model access, the sandbox, independent QA, review and release approval stay in the engine — therefore the client displays change content supplied to the session and never computes changes from files. | User, 2026-11-16 18:31 |
| — | D-004: The client's working name is Forgel Code. It follows a Pareto 20/80 scope and imports nothing from the engine. | User accepted the proposal, 2026-11-16 18:34 |
| — | D-005: The second repository is public and lives in the same organization as the first. | User, 2026-11-16 21:14 |

## Functional Requirements

- **FR-1**: When a file-change report arrives in the session while the agent works, the session displays it as a diff inside the dialog, naming every affected file and making added content, removed content and unchanged context mutually distinguishable.
- **FR-2**: The diff presents removed content and added content as their own distinct parts, in the order they appear in the affected file, and never merges them into one undifferentiated block.
- **FR-3**: The diff appears within the composed session while the agent is still working: it does not replace the input line, it does not overwrite the current answer, and every part of it is reachable by scrolling when it is longer than the visible area.
- **FR-4**: The displayed diff is exactly what the session was given: no project file is read, no change is computed on the client's side, and an action that reports no file change produces no diff.
- **FR-5**: When a change report arrives incomplete or in a form the session cannot display, the session states plainly that the change could not be displayed, stays open with the next action named, and never presents a partial or invented diff as a complete one.
- **FR-6**: A file-changing action is not applied while the owner's decision is pending: the session presents the diff together with an explicit request for a decision and reports that it is waiting for the owner.
- **FR-7**: The owner confirms or declines the presented change from inside the session; both outcomes are available, and neither requires leaving the dialogue, typing a command, a path or a fragment of the diff, or restarting the session.
- **FR-8**: On confirmation the session shows that the change was accepted and displays the result reported for it; on declining the session shows that the change was declined, displays the result reported for it, and remains usable for the next message in the same context.
- **FR-9**: The owner's decision is returned as this side's answer to the presented action: no approval is granted by the client on its own, nothing is applied by the client itself, and no change is shown as applied that the work did not report as applied.
- **FR-10**: The presented diff and the recorded decision become part of the dialog at the position where they occurred, so scrolling back shows what was shown and what was decided.
- **FR-11**: File-change diffs and their decisions appear among the agent's text and its other actions in the order the actions occurred, each change as its own diff.
- **FR-12**: While a change awaits a decision the earlier dialog stays readable and scrollable, the current answer area is not overwritten, and the session's work state shows that it is waiting for the owner.
- **FR-13**: A pending or open decision never ends the session: when no decision is made, when the answer about the decision is unexpected, or when the work cannot be reached, the session stays open, states what happened and what to do next, and shows no change as applied.
- **FR-14**: Where the work already requires its own confirmation for a change, the session presents that decision once and inside the session, and never layers a second request for the same change on top of it.

## User Stories

- As the owner, I want a file change shown as a diff inside the session so that I can judge exactly what is added and what is removed before it lands.
- As the owner, I want to confirm or decline that change where the dialogue is so that reviewing work never means leaving the session or typing commands.
- As the owner, I want to scroll a long diff and the conversation while the agent keeps working so that a big change neither hides the answer nor stops my next message.
- As the owner, I want scrolling back to show the same diff and the decision I made so that the session reads as a faithful record of what happened.
- As the owner, I want the session to stay open and tell me what to do when a change cannot be displayed or the work cannot be reached so that a display problem never costs me the conversation.

## Acceptance Criteria

- **AC-1**: In a session where the agent changes a file, the change appears inside the dialog as a diff that names the affected file and makes added and removed content distinguishable.
- **AC-2**: A diff longer than the visible area is readable to its end by scrolling while the agent is still working, and the input line stays usable throughout.
- **AC-3**: A change report the session cannot display leaves the session open, states that the change could not be displayed together with the next action, and shows no diff content for it; a reported action that changes no file produces no diff at all.
- **AC-4**: Added content, removed content and unchanged context inside one diff are each recognisable as their own part, and the removed and added parts appear in the order they have in the affected file.
- **AC-5**: A file-changing action that arrives in the session is not shown as accepted and its result does not appear until the owner chooses.
- **AC-6**: The owner confirms a presented change from inside the session without leaving the dialogue; the session shows the confirmation and the reported result, and the next message continues in the same context.
- **AC-7**: The owner declines a presented change from inside the session; the session shows the decline and the reported result, no change is shown as applied, and the session stays usable for the next message.
- **AC-8**: Scrolling back after a decision shows the same diff and the recorded decision at the position where they occurred.
- **AC-9**: In one answer containing several actions, each file change appears as its own diff in the order it happened, interleaved correctly with the agent's text and with actions that change no file.
- **AC-10**: While a diff awaits a decision, the earlier dialog stays scrollable, the current answer is not overwritten, and the session shows that it is waiting for the owner.
- **AC-11**: When the work cannot be reached while a decision is pending, the session stays open, states what happened and the next action, and shows no change as applied.
- **AC-12**: Read in a fresh session in which the agent changes a file, the flow presents a reviewable diff and an in-session decision as part of one interactive conversation rather than a console wrapper printing text.

## Work Packages

### 1. Diffs shown inside the running session
- When a file-change report arrives in the session while the agent works, the session displays it as a diff inside the dialog, naming every affected file and making added content, removed content and unchanged context mutually distinguishable.
- The diff presents removed content and added content as their own distinct parts, in the order they appear in the affected file, and never merges them into one undifferentiated block.
- The diff appears within the composed session while the agent is still working: it does not replace the input line, it does not overwrite the current answer, and every part of it is reachable by scrolling when it is longer than the visible area.
- The displayed diff is exactly what the session was given: no project file is read, no change is computed on the client's side, and an action that reports no file change produces no diff.
- When a change report arrives incomplete or in a form the session cannot display, the session states plainly that the change could not be displayed, stays open with the next action named, and never presents a partial or invented diff as a complete one.
- In a session where the agent changes a file, the change appears inside the dialog as a diff that names the affected file and makes added and removed content distinguishable.
- A diff longer than the visible area is readable to its end by scrolling while the agent is still working, and the input line stays usable throughout.
- A change report the session cannot display leaves the session open, states that the change could not be displayed together with the next action, and shows no diff content for it; a reported action that changes no file produces no diff at all.
- Added content, removed content and unchanged context inside one diff are each recognisable as their own part, and the removed and added parts appear in the order they have in the affected file.

### 2. Confirming or declining a change inside the dialogue
- A file-changing action is not applied while the owner's decision is pending: the session presents the diff together with an explicit request for a decision and reports that it is waiting for the owner.
- The owner confirms or declines the presented change from inside the session; both outcomes are available, and neither requires leaving the dialogue, typing a command, a path or a fragment of the diff, or restarting the session.
- On confirmation the session shows that the change was accepted and displays the result reported for it; on declining the session shows that the change was declined, displays the result reported for it, and remains usable for the next message in the same context.
- The owner's decision is returned as this side's answer to the presented action: no approval is granted by the client on its own, nothing is applied by the client itself, and no change is shown as applied that the work did not report as applied.
- The presented diff and the recorded decision become part of the dialog at the position where they occurred, so scrolling back shows what was shown and what was decided.
- A file-changing action that arrives in the session is not shown as accepted and its result does not appear until the owner chooses.
- The owner confirms a presented change from inside the session without leaving the dialogue; the session shows the confirmation and the reported result, and the next message continues in the same context.
- The owner declines a presented change from inside the session; the session shows the decline and the reported result, no change is shown as applied, and the session stays usable for the next message.
- Scrolling back after a decision shows the same diff and the recorded decision at the position where they occurred.

### 3. Order, waiting state and a session that stays open on a pending decision
- File-change diffs and their decisions appear among the agent's text and its other actions in the order the actions occurred, each change as its own diff.
- While a change awaits a decision the earlier dialog stays readable and scrollable, the current answer area is not overwritten, and the session's work state shows that it is waiting for the owner.
- A pending or open decision never ends the session: when no decision is made, when the answer about the decision is unexpected, or when the work cannot be reached, the session stays open, states what happened and what to do next, and shows no change as applied.
- Where the work already requires its own confirmation for a change, the session presents that decision once and inside the session, and never layers a second request for the same change on top of it.
- In one answer containing several actions, each file change appears as its own diff in the order it happened, interleaved correctly with the agent's text and with actions that change no file.
- While a diff awaits a decision, the earlier dialog stays scrollable, the current answer is not overwritten, and the session shows that it is waiting for the owner.
- When the work cannot be reached while a decision is pending, the session stays open, states what happened and the next action, and shows no change as applied.
- Read in a fresh session in which the agent changes a file, the flow presents a reviewable diff and an in-session decision as part of one interactive conversation rather than a console wrapper printing text.

## Scope Boundaries

- Presentation of file-changing actions as diffs inside the running session, with each affected file named and added, removed and unchanged content distinguishable.
- Presentation of the diff while the agent is still working, without replacing the input line and without overwriting the current answer.
- Scrolling through diffs and through the surrounding dialog while the agent works.
- A required in-session decision for a file-changing action before it is applied, with both outcomes available from inside the session.
- Showing the owner's decision and the result reported for it, and keeping the session usable and in the same context afterwards.
- Ordering of diffs and decisions among the agent's text and other actions, as the actions occurred.
- Retaining the shown diff and the recorded decision as part of the dialog so scrolling back shows them in place.
- Stating plainly, with the session still open and the next action named, when a reported change cannot be displayed or when no answer about a pending decision can be obtained.
- Editing the diff inside the client, accepting or rejecting individual lines or hunks, or splitting one change into several decisions.
- Deriving change content from the working files: the client never reads project files and never computes a diff itself.
- Applying, staging, committing or reverting file changes from the client on its own authority.
- Three-way merges, conflict resolution, or reviewing changes outside the session.
- Changing the policy or permission the work already applies to file changes.
- Re-releasing or changing the side that performs the work, and changing the client's existing non-interactive surface.
- Keyboard handling, screen composition, marked-up reply rendering and saved history as such, except where this task needs them to display a diff and take a decision.
- Automated checks that read documentation text.

## Risks

- The session's reports may not carry readable diff content for file changes — only file names or nothing at all. In that case this task's behaviour cannot be delivered, and the thin-client decision forbids the client from computing diffs from the working files.
- If a change is reported only after it has already been applied by the work, the in-session decision degrades into an after-the-fact notice and the stated acceptance cannot hold.
- Very large diffs, many changes in one answer, or a narrow terminal can make the session unreadable or unresponsive if the whole diff is redrawn on every change.
- Presenting a second confirmation on top of a confirmation the work already performs would ask the owner to approve the same change twice and would contradict the single-decision requirement.
- Treating a decline as an ordinary next message instead of the answer to the pending action can leave the session waiting for a decision that never comes.
- Rendering diff content that the client guesses or reconstructs would violate the thin-client decision and could show the owner a change other than the one being applied.

## Open Questions

- No record available to this side describes a file-change report that carries readable diff content. Whether such a report will be emitted is undecidable from the material available, and without it in-session review of file changes cannot be delivered, since the client may not derive diffs itself.

## Assumptions

- The readable content of a file change is supplied to the session by the work itself; the client renders what it is given and never reconstructs it from files, which follows from the thin-client decision.
- One presented file-changing action receives one decision: when a change touches several files they are shown together, each file named, and the decision covers the change as presented.
- Declining a presented change is expressed to the work as the answer for that action, so the work can continue and report the outcome and the session continues in the same context.
- The parts of a diff that name the file and distinguish added from removed content remain even when an optional embellishment cannot be rendered.
- A diff shown before a decision is the same content shown after it; the recorded decision is added to the dialog without altering the diff.
- The interactive session remains the default surface when the client is started in a project directory.

## Related Documents

- docs/engine-contract.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification: file changes shown as diffs and confirmed inside the session.
- 1.1.0 — 2026-11-30 — Split into three cohesive work packages with integer indices; removed implementation mechanics and automated documentation checks; acceptance stated as observable outcomes.
- 1.2.0 — 2026-11-30 — Every work package now carries a title; content unchanged.
