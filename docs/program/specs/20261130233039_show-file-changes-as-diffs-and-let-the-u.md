# Task Spec: Show file changes as diffs and let the user confirm them in the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show file changes as diffs and let the user confirm them in the session |
| Project | — |
| Task | `20261130233039_show-file-changes-as-diffs-and-let-the-u` |
| Plan | `20261130230805_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T23:30:39+00:00 |
| Source | Plan `20261130230805_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The session shows the agent's answer as plain text. When the agent proposes a change to a file, the owner sees no diff, cannot tell what would be added or removed, and has no way to accept or reject the change inside the session. A change is therefore either invisible until it happens or decided outside the session, which breaks the promise that the client is an interactive agent environment comparable to the reference product rather than a console wrapper.

**Outcome:** In a live session an agent-proposed change to a file appears where it was proposed, as a diff whose added and removed content are distinguishable and whose affected file is named. While it waits for the owner, the session states that a decision is required and keeps the change reachable without losing typed text. The owner accepts or rejects it from the keyboard without leaving the session, the engine receives exactly that decision, and the change is afterwards shown with its outcome. A rejected change stays unapplied and is reported as rejected; a change nobody decided is never counted as accepted; a decision already made is still shown with its outcome after the session is restarted.

## Product Intent

Forgel Code must be a real interactive agent environment on top of the Forgel engine, functionally comparable to the reference product by the 20/80 principle. Seeing file changes as diffs and confirming them inside the session is one of the capabilities that make it that environment instead of a linear ask-answer console. The engine stays as published and the client stays a thin front end.

## User Experience

The owner is reading an answer in the session when the agent proposes an edit. The session shows the affected file and its change as a diff: removed content and added content are visibly different and unchanged context is present. The session states that a decision is required and the owner's half-typed next message is not lost. The owner presses the key for accept or for reject, stays in the same session, and immediately sees the outcome next to the change: accepted and applied, or rejected and not applied. If several changes were proposed, each carries its own outcome. If the engine cannot be reached while deciding, the session says what happened, keeps the change pending and never pretends it was applied.

## Roadmap

—

## Goals

- An agent-proposed file change is visible inside the session as a diff with the affected file named.
- Added, removed and unchanged content are distinguishable, including without colour.
- The owner accepts or rejects a pending change from the keyboard without leaving the session.
- The decision reaches the engine as a decision, and a rejected change is reported as rejected and left unapplied.
- Each change shows its own outcome, an undecided change is never counted as accepted, and decided outcomes survive a restart.
- Long changes and many changes in one answer do not break the composed screen or the input line.

## Non-Goals

- Giving the engine new behaviour or changing the engine's published capabilities
- The session inspecting project files, applying edits itself, calling a model or running checks
- A side-by-side diff editor, selective acceptance of parts of one change, or editing the proposed content before deciding
- Changing the session's other interaction surfaces
- A pixel-identical reproduction of another product's screen

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks. Model access, the sandbox, independent QA, review and release approval stay in the engine. | docs/program/decisions.md, D-002 |
| — | D-003: The engine keeps its own command line and the separate client replaces the interactive chat mode. | docs/program/decisions.md, D-003 |
| — | D-004: The client's working name is Forgel Code; it is a Python client installed under its own command name, follows a Pareto 20/80 scope and imports nothing from the engine. | docs/program/decisions.md, D-004 |
| — | D-007: The single free-text engine entry point is the engine's own sentence command; every client-facing operation is a parameterized operation with an optional single machine-readable answer, and the active project is an engine-side session. | docs/program/decisions.md, D-007 |

## Functional Requirements

- **FR-1**: P1-R1: When the agent proposes a change to a file during an answer, the session shows the affected file and the changed content as a diff in which added content, removed content and unchanged context are distinguishable from one another.
- **FR-2**: P1-R2: The proposed change is shown at the point in the answer where the agent proposed it, in the order the actions happened, and it stays in the dialog after the decision.
- **FR-3**: P1-R3: A change larger than the visible area still states how much was added and how much was removed, and leaves the input line on screen and usable.
- **FR-4**: P1-R4: A proposal that touches several files is shown file by file, each part naming the file it affects.
- **FR-5**: P2-R5: While a change waits for a decision, the session states that a decision is required and the pending change stays reachable without discarding text the owner has already typed.
- **FR-6**: P2-R6: The owner accepts or rejects the pending change from the keyboard inside the session, and the session shows which of the two choices is about to be applied before it is applied.
- **FR-7**: P2-R7: After the decision the session shows the outcome of that change, accepted or rejected, next to the change, in the session's own wording.
- **FR-8**: P3-R8: The owner's decision reaches the engine as that decision and is never sent as a new free-text request.
- **FR-9**: P3-R9: A rejected change is reported to the engine as rejected and is not applied; a note the owner writes with the rejection reaches the engine together with the rejection.
- **FR-10**: P3-R10: The session reports a change as accepted only when the engine confirms it was applied; when the engine cannot be reached the session states what happened and what to do next, and the change stays pending instead of being shown as applied.
- **FR-11**: P4-R11: When one answer proposes several changes, each waits for its own decision and each shows its own outcome.
- **FR-12**: P4-R12: A change whose decision was never made is never counted as accepted and is shown as unresolved.
- **FR-13**: P4-R13: A decision already made survives the session being restarted: the dialog shows the change again with the outcome it had.
- **FR-14**: P5-R14: The session's own wording for a change, for the decision request and for the outcome is in the same language as the rest of the session, while the file's own content is shown exactly as proposed.
- **FR-15**: P5-R15: An answer that proposes many changes, or that is very long, keeps the input line and the work state usable.

## User Stories

- As the owner, I want a file change the agent proposes to be shown to me as a diff in the session, so that I can see exactly what would be added and removed before it happens.
- As the owner, I want to accept or reject that change from the keyboard without leaving the session, so that the dialog keeps flowing and I never have to switch tools to make a decision.
- As the owner, I want the pending change to stay visible while I decide, so that I do not confirm something I can no longer see and my half-typed message is not lost.
- As the owner, I want a change I rejected to be reported as rejected and left unapplied, so that my decision is respected and visible in the record.
- As the owner, I want each change in an answer to carry its own outcome, including after a restart, so that I can tell what was applied and what was refused.

## Acceptance Criteria

- **AC-1**: P1-A1: In a session, an agent-proposed change appears as a diff that names the affected file, and added and removed lines are distinguishable from each other and from unchanged context. (check: review)
- **AC-2**: P1-A2: A proposed change that exceeds the visible area still states how much was added and removed and leaves the input line usable. (check: review)
- **AC-3**: P1-A3: A proposal touching several files is shown as one diff per file, naming each file, in the order proposed. (check: review)
- **AC-4**: P2-A1: With a change pending, the session states that a decision is required, and the change is still reachable after the owner has typed further text. (check: review)
- **AC-5**: P2-A2: Accepting the pending change from the keyboard applies it and shows it as accepted without the owner leaving the session. (check: review)
- **AC-6**: P2-A3: Rejecting the pending change from the keyboard leaves the file unchanged and shows the change as rejected. (check: review)
- **AC-7**: P3-A1: An accepted decision is reflected by the engine as applied, and the session shows that confirmation with the change. (check: review)
- **AC-8**: P3-A2: A rejection reaches the engine as a rejection, a note written with it reaches the engine too, and the session shows the reply that follows. (check: review)
- **AC-9**: P3-A3: When the engine cannot be reached while a decision is being made, the session states what happened, keeps the change pending and shows nothing as accepted. (check: review)
- **AC-10**: P4-A1: In an answer proposing several changes, each change carries its own decision state and its own outcome. (check: review)
- **AC-11**: P4-A2: A change left undecided is not reported as accepted and appears as unresolved when its dialog is shown again. (check: review)
- **AC-12**: P4-A3: After the session is restarted, a previously accepted or rejected change is shown again with the outcome it had. (check: review)
- **AC-13**: P5-A1: In each language the session already speaks, the change, the decision request and the outcome are worded in that language while the file's content is shown unchanged. (check: review)
- **AC-14**: P5-A2: An answer proposing many changes still leaves the input line and the work state usable and every decision reachable. (check: review)
- **AC-15**: P5-A3: A whole session with a proposed change reads as an interactive agent environment: the change is visible as a diff, decided from the keyboard in place and shown with its outcome, without the owner leaving the session. (check: review)

## Work Packages

### 1. A proposed change is shown as a diff
- P1-R1: When the agent proposes a change to a file during an answer, the session shows the affected file and the changed content as a diff in which added content, removed content and unchanged context are distinguishable from one another.
- P1-R2: The proposed change is shown at the point in the answer where the agent proposed it, in the order the actions happened, and it stays in the dialog after the decision.
- P1-R3: A change larger than the visible area still states how much was added and how much was removed, and leaves the input line on screen and usable.
- P1-R4: A proposal that touches several files is shown file by file, each part naming the file it affects.
- P1-A1: In a session, an agent-proposed change appears as a diff that names the affected file, and added and removed lines are distinguishable from each other and from unchanged context. (check: review)
- P1-A2: A proposed change that exceeds the visible area still states how much was added and removed and leaves the input line usable. (check: review)
- P1-A3: A proposal touching several files is shown as one diff per file, naming each file, in the order proposed. (check: review)

### 2. The pending change waits for a decision made in the session
- P2-R5: While a change waits for a decision, the session states that a decision is required and the pending change stays reachable without discarding text the owner has already typed.
- P2-R6: The owner accepts or rejects the pending change from the keyboard inside the session, and the session shows which of the two choices is about to be applied before it is applied.
- P2-R7: After the decision the session shows the outcome of that change, accepted or rejected, next to the change, in the session's own wording.
- P2-A1: With a change pending, the session states that a decision is required, and the change is still reachable after the owner has typed further text. (check: review)
- P2-A2: Accepting the pending change from the keyboard applies it and shows it as accepted without the owner leaving the session. (check: review)
- P2-A3: Rejecting the pending change from the keyboard leaves the file unchanged and shows the change as rejected. (check: review)

### 3. The decision is conveyed truthfully
- P3-R8: The owner's decision reaches the engine as that decision and is never sent as a new free-text request.
- P3-R9: A rejected change is reported to the engine as rejected and is not applied; a note the owner writes with the rejection reaches the engine together with the rejection.
- P3-R10: The session reports a change as accepted only when the engine confirms it was applied; when the engine cannot be reached the session states what happened and what to do next, and the change stays pending instead of being shown as applied.
- P3-A1: An accepted decision is reflected by the engine as applied, and the session shows that confirmation with the change. (check: review)
- P3-A2: A rejection reaches the engine as a rejection, a note written with it reaches the engine too, and the session shows the reply that follows. (check: review)
- P3-A3: When the engine cannot be reached while a decision is being made, the session states what happened, keeps the change pending and shows nothing as accepted. (check: review)

### 4. Several changes, undecided changes and restarts
- P4-R11: When one answer proposes several changes, each waits for its own decision and each shows its own outcome.
- P4-R12: A change whose decision was never made is never counted as accepted and is shown as unresolved.
- P4-R13: A decision already made survives the session being restarted: the dialog shows the change again with the outcome it had.
- P4-A1: In an answer proposing several changes, each change carries its own decision state and its own outcome. (check: review)
- P4-A2: A change left undecided is not reported as accepted and appears as unresolved when its dialog is shown again. (check: review)
- P4-A3: After the session is restarted, a previously accepted or rejected change is shown again with the outcome it had. (check: review)

### 5. Wording, scale and the session as a whole
- P5-R14: The session's own wording for a change, for the decision request and for the outcome is in the same language as the rest of the session, while the file's own content is shown exactly as proposed.
- P5-R15: An answer that proposes many changes, or that is very long, keeps the input line and the work state usable.
- P5-A1: In each language the session already speaks, the change, the decision request and the outcome are worded in that language while the file's content is shown unchanged. (check: review)
- P5-A2: An answer proposing many changes still leaves the input line and the work state usable and every decision reachable. (check: review)
- P5-A3: A whole session with a proposed change reads as an interactive agent environment: the change is visible as a diff, decided from the keyboard in place and shown with its outcome, without the owner leaving the session. (check: review)

## Scope Boundaries

- Showing an agent-proposed file change inside an answer as a diff that names the affected file
- Making added, removed and unchanged content distinguishable without relying on colour alone
- Stating that a decision is required and keeping the pending change reachable until the owner decides
- Accepting or rejecting the pending change from the keyboard without leaving the session
- Conveying the owner's decision, including a rejection and any note written with it, to the engine as a decision
- Showing the outcome of each decision next to its change and keeping it in the dialog
- Handling several proposed changes in one answer, changes larger than the screen, and proposals touching several files
- Keeping an undecided change unresolved and a decided outcome available after the session is restarted
- The session's own wording for changes and decisions in every language the session already speaks
- Giving the engine new behaviour or changing the engine's published capabilities
- The session inspecting project files, applying edits itself, calling a model or running checks
- A side-by-side diff editor, selective acceptance of parts of one change, or editing the proposed content before deciding
- Changing the session's other interaction surfaces
- A pixel-identical reproduction of another product's screen

## Risks

- The engine may not report a proposed file change or accept a decision about it, in which case a real diff and a real in-session decision cannot both hold while the session never inspects project files itself.
- If the owner's accept or reject cannot reach the engine, a rejected change may be applied anyway and the promise that rejection is respected fails.
- Distinguishing added and removed content by colour alone fails in terminals without colour and for colour-blind owners.
- A very long diff or many changes in one answer can make the input line and the work state disappear from the screen, undoing the composed screen the session already has.
- A decision made while the answer is still being produced can arrive twice or be lost, leaving a change neither applied nor visibly pending.
- The decision is driven from the keyboard, so a review that never exercises that path could pass while deciding in the session does not actually work.
- Keeping a decided outcome across restarts can drift from the engine's own record, so the session could show an outcome the engine no longer holds.

## Open Questions

- Does the published engine report a proposed file change and accept a decision about it? The recorded engine interface names no such report or decision. If it does not provide them, showing a real diff and reporting the decision cannot both satisfy the recorded decision that the client never reads project files, and the owner must say which side gains that capability.

## Assumptions

- The engine reports a proposed file change and the outcome of a decision about it, so the session can show a real diff and carry the decision without inspecting project files itself.
- Where the engine itself gates a change, the session's accept or reject is that same decision, not a second one layered on top of it.
- The pending change is reachable through the session's own navigation while the owner keeps typed text, rather than a fixed number of screen rows being reserved for it.
- Similarity to the reference product means the behaviour described here — a diff, a decision made in place, an outcome — not a pixel-identical screen.
- A change left undecided stays undecided for the engine, so the engine's own handling of an unanswered confirmation governs what happens to the file.
- The outcome of a decision belongs to the saved dialog, so a restart shows the same change with the same outcome.

## Related Documents

- docs/engine-contract.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification for showing agent-proposed file changes as diffs with a decision made in the session.
- 1.1.0 — 2026-11-30 — Split into cohesive work packages of at most four acceptance criteria, removed implementation detail from every section, and every criterion is judged by review only.
- 1.2.0 — 2026-11-30 — Named every work package with an explicit title.
- 1.3.0 — 2026-11-30 — Reworded the risk about long diffs so it states the observable outcome instead of an implementation verb.
