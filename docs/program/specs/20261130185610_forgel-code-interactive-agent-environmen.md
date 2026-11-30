<!-- forgel:cancelled -->

> **Cancelled.** This task was cancelled. The runtime does not accept this requirements document for work.

# Task Spec: Forgel Code: interactive agent environment with Claude Code-level functionality

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code: interactive agent environment with Claude Code-level functionality |
| Project | — |
| Task | `20261130185610_forgel-code-interactive-agent-environmen` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T18:58:46+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Owner Statement

—

## Research

—

## Overview

The Forgel Code client is a single-prompt console wrapper: the owner asks one question, waits, reads one finished answer, and starts over. Every previous iteration reproduced that linear flow instead of an interactive agent environment, so the owner cannot watch an answer arrive, cannot keep working while it arrives, cannot interrupt or refine it, cannot edit input like a terminal application, cannot see which actions the agent performs, cannot review file changes as diffs, and cannot continue the dialog after a restart. This task is the whole client rebuild that turns the wrapper into one continuous, live agent session, comparable to Claude Code by the 20/80 principle, with the engine consumed as published.

**Outcome:** Starting the client in a project workspace opens one continuous interactive session. The answer appears progressively while it arrives, the owner can keep composing, submit the next message, move through the dialog and interrupt the running answer. Input is edited like a terminal application: caret movement, insertion and deletion at the caret, word and line editing, multiline text, recalled history, and pasted blocks of several thousand characters that arrive unchanged. The screen is one composition in which dialog history, current answer, work state and input line are separate and never overwrite each other. Replies are marked-up text. Every action of the agent appears in order with its target and result, file changes appear as diffs with distinguishable added and removed content and are applied only after the owner confirms inside the session. The dialog is saved, survives a restart and continues in the same context. An unreachable or refusing engine leaves the session open with an explanation and a next step. The non-interactive command surface keeps working as before, and the engine is unchanged.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle. The key requirement is that the owner works in one live, non-serial session with visible actions and in-session decisions, not in a linear ask-answer console utility. The engine and the client stay one installed pair; only the client is rebuilt.

## User Experience

The owner runs the client in a repository and works in one continuous session: the agent's answer appears as it arrives while the owner keeps reading and starts typing the next message, and can interrupt and refine the answer without waiting for it to end. The dialog history, the current answer and the input line with the work state live on screen at once. The owner edits input like in a real terminal application — arrow keys, cursor movement, line and word editing, input history, multiline entry, pasting large blocks without loss or length limit. The owner sees which actions the agent performs, in which order and with what result, sees file changes as readable diffs and confirms or rejects them inside the interface, reads answers as marked-up text instead of raw characters, scrolls back through the saved dialog and continues in the same context.

## Roadmap

—

## Goals

- Replace the single ask-answer flow with one continuous live session in which the answer is displayed while it is produced.
- Let the owner keep typing, submit the next message, move through the dialog and interrupt an answer while it is still being produced.
- Provide a terminal-grade input surface: multiline text, caret editing, word and line editing, input history, unlimited pasted text and no request-length cap.
- Compose dialog history, current answer, work state and input line as separate regions that never overwrite each other, with movement through the dialog.
- Render agent replies as marked-up text instead of raw characters.
- Show every agent action in order with its target and its result as it happens.
- Show file changes as diffs with distinguishable added and removed content, and apply them only after the owner decides inside the session.
- Save the dialog and continue the same conversation and context after a restart.
- Keep the session open with an explanation and a next step when the engine is unreachable or refuses a request.
- Keep the session's own wording in the owner's language while the request reaches the agent unaltered.
- Preserve the existing non-interactive command surface and the published engine behaviour.

## Non-Goals

- Any change to the engine's behaviour, and any new engine release.
- Model access, project file reading, sandbox work, checks, independent QA, review and release approval inside the client.
- A pixel-identical reproduction of another product's screen; similarity is defined by the behaviour described here.
- Changing, replacing or removing the client's existing non-interactive command surface.
- Asking the owner twice for a decision the engine already withholds application for.
- Reference-product capability groups that the request does not enumerate — for example shortcut command menus, file-mention completion, permission-rule editing, image input and pointer interaction — are outside this task.
- Compaction or summarisation of the saved dialog; only saving, showing and continuing it are required.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001: The interactive client moves to a separate public repository in the same organization as the engine. | User decision log, 2026-11-16 21:14 |
| — | D-002: The client is a thin UI over the engine's parameterized operations. It does not call the model, read project files or run checks itself. Model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log, 2026-11-16 18:31 |
| — | D-003: The base parameterized command surface stays in the engine; the separate client replaces the interactive chat mode. | User decision log, 2026-11-16 18:31 |
| — | D-004: The client's working name is Forgel Code; it is a single user-facing program, follows a Pareto 20/80 scope and imports nothing from the engine. | User decision log, 2026-11-16 18:34 |
| — | D-005: The second repository is public and lives in the same organization as the first (forgel-dev). | User decision log, 2026-11-16 21:14 |
| — | D-006: The work happens in order: machine-consumable engine operations first, then the client repository and the console move, then removal of the replaced chat mode from the engine. | User decision log, 2026-11-16 18:34 |
| — | D-007: The engine has a single free-text entry point; every client-facing operation is a parameterized operation whose result is an optional single structured object; the active project is an engine-side session with a default key. | User decision log, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: Session default: starting the client in a project workspace opens the interactive session as the default surface, and the session continues across many requests until the owner leaves it.
- **FR-2**: Live answer: the answer becomes visible progressively while the response is still arriving, so partial content is on screen before the answer is complete, instead of appearing only when the whole answer is finished.
- **FR-3**: Non-serial input: while an answer is still arriving the owner can compose and submit the next message; submitting does not require the previous answer to end, and the submitted message is accepted immediately.
- **FR-4**: Interruption: while an answer is still arriving the owner can interrupt it; the interruption takes effect without ending the session, the already displayed part of the answer stays visible and is marked as interrupted, and the owner can send the next message at once.
- **FR-5**: Concurrent navigation: while an answer is still arriving the owner can move through the dialog history, and the input line remains present and usable.
- **FR-6**: Multiline: the input surface accepts several lines in one message and submits them all as one request.
- **FR-7**: Length: the input surface imposes no cap on request length; a block of several thousand characters entered at once is accepted whole, without loss or truncation, and passed on exactly as entered.
- **FR-8**: Caret and editing: arrow keys move a caret inside the composed text; the owner can insert, delete and move at any position, including line start, line end and word boundaries.
- **FR-9**: Line and word editing: whole-word and whole-line editing operations are available so text can be corrected without retyping the message.
- **FR-10**: Input history: previously submitted messages are reachable through input history, can be recalled into the composed text, edited and submitted again.
- **FR-11**: Composition: the screen is one continuous composition with four separate regions — dialog history, the current answer, the work state and the input line; each region updates without overwriting another, and the input line stays reachable and legible while everything else updates.
- **FR-12**: Moving through dialog: the owner can move back and forward through the dialog history while the session continues, and returning to the live position shows the newest content.
- **FR-13**: Markup: agent replies are rendered as marked-up text — headings, unordered and ordered lists, emphasis, inline code spans, fenced code blocks with the language label shown when one is given, tables and blockquotes are visually distinguishable from plain characters.
- **FR-14**: Partial markup: a reply that is still arriving renders progressively without breaking the surrounding composition and without losing text as the markup becomes complete.
- **FR-15**: Action trail: every action the agent performs during an answer appears in the session, in the order it happened, as it happens, each with its target and its result.
- **FR-16**: Diff display: a change to a file is displayed as a diff in which added content and removed content are distinguishable from each other and from unchanged context.
- **FR-17**: In-session decision: before a file-changing action is applied, the session asks the owner inside the session; the change is applied only after the owner confirms, a rejected change is not applied, and the decision together with its outcome stays visible in the dialog.
- **FR-18**: Single decision: where the engine itself withholds application pending a decision, the session presents that decision to the owner instead of asking a second time.
- **FR-19**: Persistence: the dialog of the session is saved; after the client is restarted the earlier dialog is visible and a new message continues the same conversation with its accumulated context.
- **FR-20**: Failure stays open: when the engine is unreachable or refuses a request, the session stays open, states what happened and what the owner can do next, and keeps the input line usable for a new attempt instead of ending the input flow.
- **FR-21**: Language: the session's own wording — labels, region titles, states, prompts, decisions and failure messages — is in the owner's language, while the agent's content is shown as produced and the owner's request is passed on unaltered.
- **FR-22**: Thin client: all model access, sandbox work and checks stay with the engine; the client only presents, composes and forwards what the engine produces, and never calls the model itself, inspects project files on its own initiative or runs checks itself.
- **FR-23**: Existing surface preserved: the client's existing non-interactive command surface keeps working exactly as before.

## User Stories

- As the project owner I want the answer to appear while it is being produced so that I can start judging and refining it without waiting for it to end.
- As the project owner I want to keep typing and submit the next message, move through the dialog and interrupt an answer while it runs so that the session feels live rather than turn-taking.
- As the project owner I want a terminal-grade input surface so that I can write multiline requests, correct them at the caret, recall earlier messages and paste large blocks without loss.
- As the project owner I want the dialog, the current answer, the work state and my input on screen at once so that I always know what is happening and what I am typing.
- As the project owner I want replies rendered as marked-up text so that headings, lists, code blocks, tables and quotes are readable instead of raw characters.
- As the project owner I want to see every action the agent performs, in order, with its target and result, so that I can follow what the agent is doing.
- As the project owner I want file changes shown as diffs and decided by me inside the session so that nothing changes in my repository without my agreement.
- As the project owner I want the dialog saved and continued after a restart so that my work carries on in the same context.
- As the project owner I want the session to stay open and explain itself when the engine is unavailable or refuses so that one failure does not end my work.
- As the project owner I want the session to speak my language while my request reaches the agent exactly as written so that nothing is lost or altered in translation.
- As a developer of the client I want the client's side of the contract to be complete and demonstrable on its own so that the installed pair can be exercised afterwards with confidence.

## Acceptance Criteria

- **AC-1**: Live answer: in a fresh session the owner submits a request and the answer text is already partly visible and growing before the complete response has arrived, instead of appearing only at the end.
- **AC-2**: Non-serial input: with an answer in progress the owner composes and submits the next message without waiting for the answer to finish, and the message is accepted while the answer continues.
- **AC-3**: Interruption: an answer in progress can be stopped from the session, the already shown part stays visible and is marked interrupted, and the session accepts the next message without restarting.
- **AC-4**: Large request: a single request of several thousand characters entered at once is accepted whole and passed on unchanged, with nothing lost or truncated.
- **AC-5**: Input control: arrow keys move the caret inside the text, edit operations take effect at the caret, multiline text is accepted, and earlier messages are recallable from input history and stay editable.
- **AC-6**: Composition under work: while the agent is working the owner can move through the dialog history and back to the live position, the input line stays usable, and dialog, current answer, work state and input line do not overwrite each other.
- **AC-7**: Markup rendering: a reply containing a heading, a list, a fenced code block, a table, a blockquote, emphasis and an inline code span is displayed as marked-up text distinguishable from plain characters, and no content is dropped.
- **AC-8**: Action trail: while the agent works, each action it performs appears in the session as it happens, in the order performed, with its target and its result.
- **AC-9**: Diff and decision: a file-changing action is displayed as a diff with added and removed content distinguishable, is applied only after the owner confirms inside the session, is not applied when rejected, and the decision and its outcome remain visible.
- **AC-10**: Continuity: after the client is restarted the earlier dialog is visible and a new message continues in the same context as before the restart.
- **AC-11**: Whole-client review: a fresh session reads as an interactive agent environment — live non-serial dialog, visible action trail, diffs with in-session decisions, saved and resumed dialog — and not as a console wrapper with one ask-answer flow.

## Work Packages

### 1. Live non-serial session
- Session default: starting the client in a project workspace opens the interactive session as the default surface, and the session continues across many requests until the owner leaves it.
- Live answer: the answer becomes visible progressively while the response is still arriving, so partial content is on screen before the answer is complete, instead of appearing only when the whole answer is finished.
- Non-serial input: while an answer is still arriving the owner can compose and submit the next message; submitting does not require the previous answer to end, and the submitted message is accepted immediately.
- Interruption: while an answer is still arriving the owner can interrupt it; the interruption takes effect without ending the session, the already displayed part of the answer stays visible and is marked as interrupted, and the owner can send the next message at once.
- Concurrent navigation: while an answer is still arriving the owner can move through the dialog history, and the input line remains present and usable.
- Live answer: in a fresh session the owner submits a request and the answer text is already partly visible and growing before the complete response has arrived, instead of appearing only at the end.
- Non-serial input: with an answer in progress the owner composes and submits the next message without waiting for the answer to finish, and the message is accepted while the answer continues.
- Interruption: an answer in progress can be stopped from the session, the already shown part stays visible and is marked interrupted, and the session accepts the next message without restarting.

### 2. Terminal-grade input surface
- Multiline: the input surface accepts several lines in one message and submits them all as one request.
- Length: the input surface imposes no cap on request length; a block of several thousand characters entered at once is accepted whole, without loss or truncation, and passed on exactly as entered.
- Caret and editing: arrow keys move a caret inside the composed text; the owner can insert, delete and move at any position, including line start, line end and word boundaries.
- Line and word editing: whole-word and whole-line editing operations are available so text can be corrected without retyping the message.
- Input history: previously submitted messages are reachable through input history, can be recalled into the composed text, edited and submitted again.
- Large request: a single request of several thousand characters entered at once is accepted whole and passed on unchanged, with nothing lost or truncated.
- Input control: arrow keys move the caret inside the text, edit operations take effect at the caret, multiline text is accepted, and earlier messages are recallable from input history and stay editable.

### 3. Composed screen with dialog movement
- Composition: the screen is one continuous composition with four separate regions — dialog history, the current answer, the work state and the input line; each region updates without overwriting another, and the input line stays reachable and legible while everything else updates.
- Moving through dialog: the owner can move back and forward through the dialog history while the session continues, and returning to the live position shows the newest content.
- Composition under work: while the agent is working the owner can move through the dialog history and back to the live position, the input line stays usable, and dialog, current answer, work state and input line do not overwrite each other.

### 4. Marked-up replies
- Markup: agent replies are rendered as marked-up text — headings, unordered and ordered lists, emphasis, inline code spans, fenced code blocks with the language label shown when one is given, tables and blockquotes are visually distinguishable from plain characters.
- Partial markup: a reply that is still arriving renders progressively without breaking the surrounding composition and without losing text as the markup becomes complete.
- Markup rendering: a reply containing a heading, a list, a fenced code block, a table, a blockquote, emphasis and an inline code span is displayed as marked-up text distinguishable from plain characters, and no content is dropped.

### 5. Action trail, diffs and in-session decisions
- Action trail: every action the agent performs during an answer appears in the session, in the order it happened, as it happens, each with its target and its result.
- Diff display: a change to a file is displayed as a diff in which added content and removed content are distinguishable from each other and from unchanged context.
- In-session decision: before a file-changing action is applied, the session asks the owner inside the session; the change is applied only after the owner confirms, a rejected change is not applied, and the decision together with its outcome stays visible in the dialog.
- Single decision: where the engine itself withholds application pending a decision, the session presents that decision to the owner instead of asking a second time.
- Action trail: while the agent works, each action it performs appears in the session as it happens, in the order performed, with its target and its result.
- Diff and decision: a file-changing action is displayed as a diff with added and removed content distinguishable, is applied only after the owner confirms inside the session, is not applied when rejected, and the decision and its outcome remain visible.

### 6. Continuity, resilience and preserved behaviour
- Persistence: the dialog of the session is saved; after the client is restarted the earlier dialog is visible and a new message continues the same conversation with its accumulated context.
- Failure stays open: when the engine is unreachable or refuses a request, the session stays open, states what happened and what the owner can do next, and keeps the input line usable for a new attempt instead of ending the input flow.
- Language: the session's own wording — labels, region titles, states, prompts, decisions and failure messages — is in the owner's language, while the agent's content is shown as produced and the owner's request is passed on unaltered.
- Thin client: all model access, sandbox work and checks stay with the engine; the client only presents, composes and forwards what the engine produces, and never calls the model itself, inspects project files on its own initiative or runs checks itself.
- Existing surface preserved: the client's existing non-interactive command surface keeps working exactly as before.
- Continuity: after the client is restarted the earlier dialog is visible and a new message continues in the same context as before the restart.
- Whole-client review: a fresh session reads as an interactive agent environment — live non-serial dialog, visible action trail, diffs with in-session decisions, saved and resumed dialog — and not as a console wrapper with one ask-answer flow.

## Scope Boundaries

- One continuous interactive session as the client's surface when it is started in a project workspace, covering many requests until the owner leaves.
- Progressive display of the answer while it is still being produced, with the ability to compose and submit the next message, move through the dialog and interrupt the answer meanwhile.
- A terminal-grade input surface: multiline text, caret movement and editing at the caret, word and line editing, input history, unlimited pasted text and no cap on request length.
- One composed screen with dialog history, current answer, work state and input line as separate regions that do not overwrite each other, with movement through the dialog.
- Marked-up rendering of agent replies: headings, lists, emphasis, code spans, fenced code blocks, tables and quotes.
- An in-order action trail with each action's target and its result, shown as actions happen.
- File changes shown as diffs with distinguishable added and removed content, and confirmed or rejected inside the session before they are applied.
- A saved dialog that is shown after a restart and continues the same conversation and context.
- Staying open and explaining what happened and what to do next when the engine is unreachable or refuses a request.
- Session wording in the owner's language while the owner's request is passed on unaltered.
- Any change to the engine's behaviour, and any new engine release.
- Model access, project file reading, sandbox work, checks, independent QA, review and release approval inside the client.
- A pixel-identical reproduction of another product's screen; similarity is defined by the behaviour described here.
- Changing, replacing or removing the client's existing non-interactive command surface.
- Asking the owner twice for a decision the engine already withholds application for.
- Reference-product capability groups that the request does not enumerate — for example shortcut command menus, file-mention completion, permission-rule editing, image input and pointer interaction — are outside this task.
- Compaction or summarisation of the saved dialog; only saving, showing and continuing it are required.

## Risks

- The whole client rebuild is one change: live answer display, input surface, composition, markup, action trail, diffs, in-session decisions, persistence and resilience must all land together, and partial delivery reproduces exactly the wrapper failure this milestone names.
- The reference product is named but its capabilities are not described; no authoritative description of it was available when this specification was written, so the enumerated list was taken as the 20/80 scope. If the intended 20/80 set is broader, this scope under-delivers.
- The engine pair lives in a sibling project that is not reachable during this task; only the client's side of the contract can be guaranteed and judged here, and the installed pair is exercised later.
- Live display, interruption and in-session confirmation depend on the published engine behaviour exposing incremental output and deferrable application of file changes; if it does not, the client can only approximate the described behaviour and the gap must be raised rather than faked.
- True non-serial conversation needs the engine to accept a message while another answer runs; if the engine accepts only one request at a time, the owner can still compose, submit and interrupt, but the second message runs only after the first, which weakens the non-serial promise.
- In a plain terminal, live answer growth, region redrawing, diffs and movement through the dialog compete for the same screen; a careless full redraw can corrupt the composition or lose text — the highest visible-quality risk in this task.
- Presenting actions and diffs depends on the engine reporting targets, results and changed content in a form the client can display; missing detail would force the client to invent it, which the thin-client rule forbids.
- Terminals differ in how they encode special keys and pasted text, so caret and history behaviour may diverge between ordinary terminal sessions and weaken the input criterion.
- An unbounded saved dialog can make a restart slow or the history unwieldy, and no compaction is specified, which risks failing the continuity criterion on very long sessions.
- Mixed-language chrome: if part of the session wording comes from fixed external strings rather than the client's own wording, the language criterion may only partially hold.
- The recorded decision that the client is a thin UI limits how much of the diff, decision and context behaviour the client may compute itself; crossing it would contradict a binding decision.

## Open Questions

- Which concrete reference-product capabilities beyond the enumerated list make up the intended 20/80 scope: the reference product is named but its capabilities are not described in the request, and no authoritative description was available when this specification was written. The enumerated list is used as the scope until this gap is closed by research.

## Assumptions

- Similarity to Claude Code means the behaviour and layout described here, not a pixel-identical reproduction of another product's screen; the enumerated capability list defines the 20/80 scope.
- Where the engine already withholds application of a change pending its own decision, the session shows that decision to the owner rather than asking again.
- The dialog history is stored by the client, which is what lets a restart show and continue the same conversation.
- The rework ships as a new client version only, with the engine version unchanged.
- One session is scoped to one project workspace; switching projects inside a running session is out of scope.
- Moving through the dialog is driven from the keyboard — line and page movement plus returning to the live tail; pointer-driven scrolling is a convenience, not a requirement.
- The engine documentation kept in this repository is the authoritative description of what the client may rely on, including incremental output and deferrable application of changes.
- Reference-product capability groups not enumerated in the request are not part of this task's 20/80 scope.
- A window size change is handled as an ordinary redraw of the regions and must not corrupt the composition.

## Related Documents

- docs/engine-contract.md
- README.md
- CHANGELOG.md

## Revision History

- 1.0.0 — first formal specification for the interactive agent environment task.
- 1.1.0 — split requirements and acceptance into six cohesive work packages with at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions; replaced command and automated checks with observable review-judged outcomes.
- 1.2.0 — gave every work package an explicit title so each package is identifiable by name.
