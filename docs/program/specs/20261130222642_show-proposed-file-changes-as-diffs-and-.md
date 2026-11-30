# Task Spec: Show proposed file changes as diffs and confirm them in the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show proposed file changes as diffs and confirm them in the session |
| Project | — |
| Task | `20261130222642_show-proposed-file-changes-as-diffs-and-` |
| Plan | `20261130220006_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T22:26:42+00:00 |
| Source | Plan `20261130220006_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Forgel Code client must become an interactive agent environment comparable to Claude Code rather than a line-based console wrapper. Within that milestone, the part of the work the owner must be able to see and judge is currently missing: a change the agent proposes to a file has no readable presentation inside the session and no way for the owner to accept or refuse it where the work is happening. Without that, the owner cannot review the agent's edits inside the session, and the session is not yet an environment in which the work is reviewable and confirmable.

**Outcome:** Inside a running session, every file change the agent proposes is displayed as a readable diff of added and removed lines under the name of the file it touches, and the owner accepts or rejects that change from inside the same session without leaving the client. A rejected change is never applied, the owner's decision reaches the side that owns the change, the session states the outcome, and the dialogue keeps working afterwards.

## Product Intent

Forgel Code must be a real interactive agent environment on top of the engine that does the work, functionally comparable to Claude Code by the 20/80 principle — the key requirement every previous iteration failed to meet by shipping a linear ask-answer console utility. The engine and the client stay one installed pair; only the client is rebuilt, and the client stays a thin UI that never applies changes itself.

## User Experience

While the agent works, the owner sees the change it wants to make as a diff in the session: the file it touches, the lines it would remove and the lines it would add, with the surrounding lines that stay as they are. The session asks for a decision next to that diff. The owner answers inside the session and stays in the dialogue the whole time — nothing has to be retyped, no other window is opened, no separate operation is invoked by hand. An accepted change goes on under the control of the side that owns it and the session shows it took effect; a rejected change leaves the file as it was and the answer continues. The dialogue, the current answer, the work state and the place where the owner types stay where they were.

## Roadmap

—

## Goals

- Every file change the agent proposes is visible in the session as a diff of added and removed lines under its file name, in the order produced.
- The owner accepts or rejects each proposed change from inside the session, without leaving the dialogue.
- A rejected change is never applied, and the decision reaches the side that owns the change while the client stays a thin UI.
- The session says what is being decided, what each choice does and what happened after the decision, and stays usable throughout.

## Non-Goals

- Editing a proposed change before accepting it
- Carrying the dialogue, its changes and its decisions across a restart of the client
- Markdown rendering of replies, the key-driven input surface and the live answer stream, which are separate parts of the milestone
- Changing or adding behaviour on the side that owns the changes: model access, the sandbox, independent QA, review and release approval stay there
- Applying, reverting or otherwise writing files from the client
- Any change to the installation flow
- Changing the client's non-interactive command surface

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The interactive client lives in a separate public repository in the same organization as the engine. | D-001, D-005 — User, 2026-11-16 |
| — | The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks itself, and model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002 — User, 2026-11-16 18:31 |
| — | The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | D-003 — User, 2026-11-16 18:31 |
| — | The client's working name is Forgel Code; it is installed as its own programme, follows a Pareto 20/80 scope and imports nothing from the engine. | D-004 — User accepted the proposal, 2026-11-16 18:34 |
| — | The engine keeps one free-text entry point and every client-facing operation is a parameterized command with an optional single machine-readable answer; the active project is engine-side state. | D-007 — User accepted the proposal, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: [Proposed change shown as a diff] When the agent proposes a change to a file, the session displays that change as a diff that names the file it touches.
- **FR-2**: [Proposed change shown as a diff] In a displayed diff, a line the change adds and a line the change removes are distinguishable from each other and from an unchanged line by what the line itself carries, so the distinction survives a display that shows no colour.
- **FR-3**: [Proposed change shown as a diff] A displayed diff shows the unchanged lines around the change, enough for the owner to tell where in the file the change falls.
- **FR-4**: [Proposed change shown as a diff] A proposed change that arrives without line-level detail is still displayed as its added and removed lines rather than as two undifferentiated blocks of text.
- **FR-5**: [Order and reach of displayed changes] Every change an answer proposes is displayed one after another in the order produced, each under the name of the file it touches, including several changes to different files in one answer.
- **FR-6**: [Order and reach of displayed changes] A displayed change larger than the visible area can be read in full, and it never leaves the owner unable to type the next message.
- **FR-7**: [Decision request shown with its change] A change awaiting the owner's decision is not reported as applied before the owner answers, and the session shows the decision request together with the diff it is about.
- **FR-8**: [Decision request shown with its change] The decision request states what will be changed and what accepting and what rejecting each do.
- **FR-9**: [Accepting and rejecting inside the session] The owner accepts or rejects a proposed change from inside the session, without leaving the session and without invoking a separate operation by hand.
- **FR-10**: [Accepting and rejecting inside the session] The owner's decision for a change is handed to the side that owns that change; the client never writes or reverts the file itself.
- **FR-11**: [Accepting and rejecting inside the session] An accepted change is applied under the control of the side that owns it, the answer continues, and the session states that the change was applied.
- **FR-12**: [Accepting and rejecting inside the session] A rejected change leaves the file unchanged, the answer continues, and the session states that the change was rejected.
- **FR-13**: [Accepting and rejecting inside the session] When one answer awaits several decisions, each change is decided separately, each outcome is stated for its own change, and the answer continues once every pending change has an answer.
- **FR-14**: [Decisions while the answer runs and when a decision cannot be delivered] A decision can be given while the answer is still being produced, and the session stays usable and keeps showing the answer afterwards.
- **FR-15**: [Decisions while the answer runs and when a decision cannot be delivered] When the answer ends or the owner interrupts while a decision is pending, the change is not treated as accepted and the session states that nothing was applied.
- **FR-16**: [Decisions while the answer runs and when a decision cannot be delivered] When the side that owns the change cannot be reached or refuses the decision, the session stays open, the change stays unapplied, and the session states what happened and what to do next.
- **FR-17**: [Changes stay reviewable later in the session] Changes displayed during a session and the decision each received stay readable in the session, including when the owner looks back after later answers.

## User Stories

- As the owner, I want a change the agent proposes to a file shown as a readable diff in the session, so that I can judge the edit without opening another tool or window.
- As the owner, I want to accept or reject that change from inside the same session, so that reviewing the agent's work does not break my dialogue with it.
- As the owner, I want a rejected change to leave the file untouched and the answer to continue, so that the repository is never changed against my decision.
- As the owner, I want to see which of several changes in one answer were accepted and which were rejected, so that I can tell what actually happened to my files.

## Acceptance Criteria

- **AC-1**: [Proposed change shown as a diff] A change the agent proposes to a file is shown with the name of that file and with the added and removed lines of the change before the answer ends.
- **AC-2**: [Proposed change shown as a diff] In a displayed diff, added lines, removed lines and unchanged lines are distinguishable from one another on a display that shows no colour.
- **AC-3**: [Proposed change shown as a diff] A change that arrives without line-level detail is shown as its added and removed lines rather than as two undifferentiated blocks of text.
- **AC-4**: [Order and reach of displayed changes] An answer that proposes changes to several files shows each change under its own file name in the order produced.
- **AC-5**: [Order and reach of displayed changes] A change too large for the visible area can be read in full, and the session still accepts the owner's next message afterwards.
- **AC-6**: [Decision request shown with its change] While a decision is pending, the change is not reported as applied and the request is shown together with the diff it is about.
- **AC-7**: [Decision request shown with its change] The decision request states what will be changed and what accepting and what rejecting each do, in wording the owner can act on inside the session.
- **AC-8**: [Accepting and rejecting inside the session] A change accepted from inside the session is applied under the control of the side that owns it, the answer continues, and the session states that the change was applied.
- **AC-9**: [Accepting and rejecting inside the session] A change rejected from inside the session leaves the file unchanged, the answer continues, and the session states that the change was rejected.
- **AC-10**: [Accepting and rejecting inside the session] When one answer awaits several decisions, each is decided separately and each outcome is stated for its own change.
- **AC-11**: [Decisions while the answer runs and when a decision cannot be delivered] A decision given while the answer is still being produced is delivered, and the session keeps showing the answer and accepting the owner's messages afterwards.
- **AC-12**: [Decisions while the answer runs and when a decision cannot be delivered] An answer that ends or is interrupted with a decision pending leaves the change unapplied, and the session states that nothing was applied.
- **AC-13**: [Decisions while the answer runs and when a decision cannot be delivered] When the side that owns the change cannot be reached or refuses the decision, the session stays open, the change stays unapplied, and the session states what happened and what to do next.
- **AC-14**: [Changes stay reviewable later in the session] After several later answers, looking back in the session still shows each earlier change and the decision it received.

## Work Packages

### 1. Proposed change shown as a diff
- [Proposed change shown as a diff] When the agent proposes a change to a file, the session displays that change as a diff that names the file it touches.
- [Proposed change shown as a diff] In a displayed diff, a line the change adds and a line the change removes are distinguishable from each other and from an unchanged line by what the line itself carries, so the distinction survives a display that shows no colour.
- [Proposed change shown as a diff] A displayed diff shows the unchanged lines around the change, enough for the owner to tell where in the file the change falls.
- [Proposed change shown as a diff] A proposed change that arrives without line-level detail is still displayed as its added and removed lines rather than as two undifferentiated blocks of text.
- [Proposed change shown as a diff] A change the agent proposes to a file is shown with the name of that file and with the added and removed lines of the change before the answer ends.
- [Proposed change shown as a diff] In a displayed diff, added lines, removed lines and unchanged lines are distinguishable from one another on a display that shows no colour.
- [Proposed change shown as a diff] A change that arrives without line-level detail is shown as its added and removed lines rather than as two undifferentiated blocks of text.

### 2. Order and reach of displayed changes
- [Order and reach of displayed changes] Every change an answer proposes is displayed one after another in the order produced, each under the name of the file it touches, including several changes to different files in one answer.
- [Order and reach of displayed changes] A displayed change larger than the visible area can be read in full, and it never leaves the owner unable to type the next message.
- [Order and reach of displayed changes] An answer that proposes changes to several files shows each change under its own file name in the order produced.
- [Order and reach of displayed changes] A change too large for the visible area can be read in full, and the session still accepts the owner's next message afterwards.

### 3. Decision request shown with its change
- [Decision request shown with its change] A change awaiting the owner's decision is not reported as applied before the owner answers, and the session shows the decision request together with the diff it is about.
- [Decision request shown with its change] The decision request states what will be changed and what accepting and what rejecting each do.
- [Decision request shown with its change] While a decision is pending, the change is not reported as applied and the request is shown together with the diff it is about.
- [Decision request shown with its change] The decision request states what will be changed and what accepting and what rejecting each do, in wording the owner can act on inside the session.

### 4. Accepting and rejecting inside the session
- [Accepting and rejecting inside the session] The owner accepts or rejects a proposed change from inside the session, without leaving the session and without invoking a separate operation by hand.
- [Accepting and rejecting inside the session] The owner's decision for a change is handed to the side that owns that change; the client never writes or reverts the file itself.
- [Accepting and rejecting inside the session] An accepted change is applied under the control of the side that owns it, the answer continues, and the session states that the change was applied.
- [Accepting and rejecting inside the session] A rejected change leaves the file unchanged, the answer continues, and the session states that the change was rejected.
- [Accepting and rejecting inside the session] When one answer awaits several decisions, each change is decided separately, each outcome is stated for its own change, and the answer continues once every pending change has an answer.
- [Accepting and rejecting inside the session] A change accepted from inside the session is applied under the control of the side that owns it, the answer continues, and the session states that the change was applied.
- [Accepting and rejecting inside the session] A change rejected from inside the session leaves the file unchanged, the answer continues, and the session states that the change was rejected.
- [Accepting and rejecting inside the session] When one answer awaits several decisions, each is decided separately and each outcome is stated for its own change.

### 5. Decisions while the answer runs and when a decision cannot be delivered
- [Decisions while the answer runs and when a decision cannot be delivered] A decision can be given while the answer is still being produced, and the session stays usable and keeps showing the answer afterwards.
- [Decisions while the answer runs and when a decision cannot be delivered] When the answer ends or the owner interrupts while a decision is pending, the change is not treated as accepted and the session states that nothing was applied.
- [Decisions while the answer runs and when a decision cannot be delivered] When the side that owns the change cannot be reached or refuses the decision, the session stays open, the change stays unapplied, and the session states what happened and what to do next.
- [Decisions while the answer runs and when a decision cannot be delivered] A decision given while the answer is still being produced is delivered, and the session keeps showing the answer and accepting the owner's messages afterwards.
- [Decisions while the answer runs and when a decision cannot be delivered] An answer that ends or is interrupted with a decision pending leaves the change unapplied, and the session states that nothing was applied.
- [Decisions while the answer runs and when a decision cannot be delivered] When the side that owns the change cannot be reached or refuses the decision, the session stays open, the change stays unapplied, and the session states what happened and what to do next.

### 6. Changes stay reviewable later in the session
- [Changes stay reviewable later in the session] Changes displayed during a session and the decision each received stay readable in the session, including when the owner looks back after later answers.
- [Changes stay reviewable later in the session] After several later answers, looking back in the session still shows each earlier change and the decision it received.

## Scope Boundaries

- Presenting a change the agent proposes to a file as a diff in the session, named by the file it touches
- Marking added, removed and unchanged lines so the three are distinguishable from the line itself rather than from colour
- Showing the unchanged lines around a change so the owner can tell where in the file it falls
- Displaying a change that arrives without line-level detail as its added and removed lines
- Displaying every proposed change of one answer, in the order produced, including several files
- Displaying a change larger than the visible area so all of it can be read without breaking the session
- Showing the decision request together with the diff it is about, stating what each choice does
- Accepting or rejecting a proposed change inside the session
- Handing the owner's decision for that change to the side that owns it
- Continuing the answer after a decision, including a rejection, leaving a rejected file unchanged
- Deciding several pending changes of one answer separately and stating each outcome
- Deciding while the answer is still being produced
- Reporting that nothing was applied when an answer ends or is interrupted with a decision pending
- Keeping the session open with an explanation when the decision cannot be delivered
- Keeping displayed changes and their decisions readable in the session after later answers
- Editing a proposed change before accepting it
- Carrying the dialogue, its changes and its decisions across a restart of the client
- Markdown rendering of replies, the key-driven input surface and the live answer stream, which are separate parts of the milestone
- Changing or adding behaviour on the side that owns the changes: model access, the sandbox, independent QA, review and release approval stay there
- Applying, reverting or otherwise writing files from the client
- Any change to the installation flow
- Changing the client's non-interactive command surface

## Risks

- The published contract of the side that does the work describes only a single closing answer and says nothing about change reports or decision points; if changes are applied without ever awaiting a decision, no confirmation can be offered and the session can only show changes after the fact, which would miss the milestone's intent.
- The form of a pending change is not pinned down by the published contract, so the client may recognise a change it cannot attribute to a file and display a diff without a name.
- A display that shows no colour or is narrow can make a diff unreadable if the marking or the layout depends on those capabilities.
- A side that waits indefinitely for a decision while the owner has moved on could stall the session; the session must stay usable and state that nothing was applied.
- Treating a pending decision as accepted when the answer ends or is interrupted would apply a change the owner never approved.
- Rendering long diffs can break the separate regions of the session and leave the owner unable to type, which would fail the milestone's 'not a console wrapper' criterion elsewhere.
- The reference product's own presentation of diffs and confirmations could not be consulted from an authoritative source while this specification was written; the owner's description is the binding reference, and a narrower or larger behaviour than the reference expects would go unnoticed.

## Open Questions

- How the reference product presents a proposed change and its confirmation was not reachable from an authoritative source while this specification was written; the owner's description of diffs with in-session confirmation is the binding reference and the remaining gap is a research item for review, not a decision to wait on.
- The published contract of the side that does the work does not describe a pending change or the return of a decision; whether a change is withheld until it is answered, and in what reported form, is unresolved from the available sources and is the main research gap for review.

## Assumptions

- The side that owns a change reports a change awaiting a decision and waits for the owner's answer, so the client only relays that answer and never means the client applying anything itself.
- Similarity to the reference product means the behaviour described here — the change shown as a diff and decided in place — not a pixel-identical reproduction of another product's screen.
- A change that is applied without asking is still shown as a diff when it is reported, without offering a decision that no longer exists.
- Added, removed and unchanged lines are marked by a character at the start of the line, so readability does not depend on colour.
- A diff wider than the display is left readable in full rather than cut off at the visible edge.
- The decision request and the diff it is about are shown together, so the owner never decides without seeing the change.
- Where the side that owns the change refuses it on its own terms, the session reports that refusal instead of offering a decision it cannot honour.
- Changes displayed in the session are kept for the life of the session; carrying the dialogue across a restart belongs to the history part of the milestone.

## Related Documents

- docs/engine-contract.md
- AGENTS.md
- FORGEL.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.2.0 — 2026-11-30 — Titled every work package so each package carries a name, and kept the six cohesive packages with at most four acceptance criteria each; requirements and acceptance remain free of commands, automated checks and implementation detail.
- 1.1.0 — 2026-11-30 — Split the requirements and acceptance into six cohesive work packages of at most four acceptance criteria each; removed every test command, automated check and implementation detail from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions.
- 1.0.0 — 2026-11-30 — Initial specification of the diff-display and in-session confirmation package for the Forgel Code interactive client replan.
