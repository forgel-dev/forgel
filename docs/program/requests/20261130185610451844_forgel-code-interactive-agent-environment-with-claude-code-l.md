# Feature: Forgel Code: interactive agent environment with Claude Code-level functionality

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code: interactive agent environment with Claude Code-level functionality |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-11-30T18:56:10+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Owner Statement

Продолжай

## Research

- None recorded.

## Overview

Rebuild the Forgel Code client from a single-prompt console wrapper into an interactive agent environment over the Forgel engine, comparable to Claude Code by the 20/80 principle: a live non-serial conversation where the answer streams while the owner keeps typing and can interrupt, a full terminal input layer with cursor movement, editing, history, multiline text and unlimited paste, an on-screen composition of dialog, current answer, work state and input, inline display of every tool call and action with its result, file changes shown as diffs confirmed inside the interface, markdown-rendered replies, and a saved dialog history continued in the same context. The engine stays as published; only the client is rebuilt.

## Product Intent

Forgel Code must be a real interactive agent environment on top of the Forgel engine, functionally comparable to Claude Code by the 20/80 principle — the key requirement that every previous iteration failed to meet by shipping a completely different product, a linear ask-answer console utility. The engine Forgel and the client stay one installed pair; only the client is rebuilt.

## User Experience

The owner runs the client in a repository and works in one continuous session: the agent's answer appears as it arrives while the owner keeps reading and starts typing the next message, and can interrupt and refine the answer without waiting for it to end. The dialog history, the current answer and the input line with the work state live on screen at once. The owner edits input like in a real terminal application — arrow keys, cursor movement, line and word editing, input history, multiline entry, pasting large blocks without loss or length limit. The owner sees which actions the agent performs, in which order and with what result, sees file changes as readable diffs and confirms or rejects them inside the interface, reads answers as marked-up text instead of raw characters, scrolls back through the saved dialog and continues in the same context. This replaces the current single-prompt console wrapper with one linear input-output flow.

## Roadmap

- Terminal input layer: a key-driven input surface with arrow keys, cursor movement inside the text, line and word editing, input history, multiline entry, large pastes and no limit on the length of a request.
- Screen composition: one continuously composed screen where the dialog history, the current answer area, the work state and the input line are separate regions that do not overwrite each other, with scrolling through the dialog.
- Live answer stream: the answer is displayed incrementally while it is produced, the owner keeps typing the next message meanwhile, and an answer in progress can be interrupted.
- Markdown rendering: headings, lists, emphasis, code spans, code blocks, tables and quotes in the agent's replies are displayed as marked-up text.
- Action display: every action the agent performs appears in the session with its target and its result, in the order it happened.
- Diffs and in-interface confirmation: file changes are shown as diffs with distinguishable added and removed content, and the owner confirms or rejects the change inside the session before it is applied.
- Context and history: the dialog is saved, visible when scrolled back, and continued later in the same context, including after a restart of the client.
- Final review of the whole client against the acceptance criteria: a fresh session must read as an interactive agent environment, not as a console wrapper with one ask-answer flow.

## Goals

- The client runs one continuous interactive session in which the agent's answer is displayed as it is produced, instead of appearing only after it is complete.
- While an answer is being produced, the owner can keep typing and submit the next message, scroll the dialog, and interrupt the answer.
- The input surface accepts several lines of text and imposes no limit on the length of a single request, including a pasted block of text.
- The input surface handles keyboard control: arrow keys move the cursor inside the text, the text is editable at the cursor, and previously sent requests are reachable through input history.
- The screen shows the dialog history, the current answer, the work state and the input line as separate regions that do not overwrite one another, and the owner can scroll through the dialog.
- Agent replies are displayed as marked-up text: headings, lists, emphasis, code spans, code blocks, tables and quotes are distinguishable from plain characters.
- Every action the agent performs during an answer is displayed in the session, in the order it happened, together with its target and its result.
- Changes the agent makes to files are displayed as diffs in which added and removed content are distinguishable.
- An action that changes files is confirmed or rejected by the owner inside the session before it is applied.
- The dialog is saved and can be scrolled back to and continued later in the same context, including after the client is restarted.
- When the engine is unreachable or refuses a request, the session stays open and states what happened and what to do next, instead of ending the input flow.
- The session keeps speaking the owner's language in its own wording while the owner's request reaches the engine unaltered.

## Non-Goals

- None stated.

## User Decisions

| — | No explicit user decisions were recorded in this conversation. | — |

## Functional Requirements

- **FR-1**: The client runs one continuous interactive session in which the agent's answer is displayed as it is produced, instead of appearing only after it is complete.
- **FR-2**: While an answer is being produced, the owner can keep typing and submit the next message, scroll the dialog, and interrupt the answer.
- **FR-3**: The input surface accepts several lines of text and imposes no limit on the length of a single request, including a pasted block of text.
- **FR-4**: The input surface handles keyboard control: arrow keys move the cursor inside the text, the text is editable at the cursor, and previously sent requests are reachable through input history.
- **FR-5**: The screen shows the dialog history, the current answer, the work state and the input line as separate regions that do not overwrite one another, and the owner can scroll through the dialog.
- **FR-6**: Agent replies are displayed as marked-up text: headings, lists, emphasis, code spans, code blocks, tables and quotes are distinguishable from plain characters.
- **FR-7**: Every action the agent performs during an answer is displayed in the session, in the order it happened, together with its target and its result.
- **FR-8**: Changes the agent makes to files are displayed as diffs in which added and removed content are distinguishable.
- **FR-9**: An action that changes files is confirmed or rejected by the owner inside the session before it is applied.
- **FR-10**: The dialog is saved and can be scrolled back to and continued later in the same context, including after the client is restarted.
- **FR-11**: When the engine is unreachable or refuses a request, the session stays open and states what happened and what to do next, instead of ending the input flow.
- **FR-12**: The session keeps speaking the owner's language in its own wording while the owner's request reaches the engine unaltered.

## User Stories

- None stated.

## Acceptance Criteria

- **AC-1**: In a fresh session the owner starts a request and the answer visibly appears while it is still being produced.
- **AC-2**: With an answer in progress the owner types and submits the next message without waiting for the answer to finish.
- **AC-3**: An answer in progress can be interrupted from the session.
- **AC-4**: A request of several thousand characters pasted at once reaches the agent unchanged.
- **AC-5**: Arrow keys, cursor movement inside the text and input history behave as described.
- **AC-6**: The dialog can be scrolled while the agent is working, and the input line stays usable.
- **AC-7**: An answer containing a heading, a list, a fenced code block, a table and inline markup is displayed as marked-up text rather than as raw characters.
- **AC-8**: While the agent works, each action it performs is shown with its target and result, in order.
- **AC-9**: A file-changing action appears as a diff with distinguishable added and removed content and is confirmed or rejected inside the session.
- **AC-10**: After restarting the client, the earlier dialog is visible and a new message continues in the same context.
- **AC-11**: The session reads as an interactive agent environment with a live, non-serial dialog, not as a console wrapper with one ask-answer flow.

## Work Packages

—

## Scope Boundaries

- Only the client is rebuilt; the engine's behaviour stays as published and the engine is not re-released without need.
- The client's existing non-interactive command surface keeps working as before.
- The session works in ordinary terminal emulators on Linux and macOS without administrator rights.
- The session remains usable when an answer is very long or when many actions happen within one answer.

## Risks

- None stated.

## Open Questions

- None.

## Assumptions

- The interactive session stays the default surface of the client when it is started in a repository, and the existing non-interactive commands keep their current behaviour.
- Similarity to Claude Code means the behaviour and layout described in the requirements, not a pixel-identical reproduction of another product's screen.
- Markdown rendering covers the markup the agent commonly produces: headings, lists, emphasis, code spans, code blocks, tables and quotes.
- Where the engine already requires its own confirmation for a change, the session shows that decision rather than duplicating it.
- The dialog history is stored by the client so a restart can show and continue the same conversation.
- The rework ships as a new version of the client only; the engine version stays as published.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-11-30 — Initial request recorded.
