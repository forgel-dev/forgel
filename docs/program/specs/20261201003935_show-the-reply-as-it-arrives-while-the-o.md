# Task Spec: Show the reply as it arrives while the owner keeps typing

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show the reply as it arrives while the owner keeps typing |
| Project | — |
| Task | `20261201003935_show-the-reply-as-it-arrives-while-the-o` |
| Plan | `20261201001510_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:39:35+00:00 |
| Source | Plan `20261201001510_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The client currently behaves like a console wrapper around a line-based request/response flow: a reply appears only after it is complete, the input line is blocked during the run, and the surrounding session state is not kept visible while the agent works. The owner can neither read a reply as it arrives nor keep composing the next message, interrupt a long answer, or scroll the dialog. This task builds the live-answer capability of the new interactive session: replies that render as they arrive over the surrounding visible state, with the input surface remaining usable throughout the run.

**Outcome:** A session exists in which the agent's reply is displayed incrementally as it is produced, the dialog history, current answer, work state and input line stay visible together while the answer streams, the owner can keep typing and submit the next message without waiting, can scroll the dialog, and can interrupt an answer in progress; an interrupted answer is visibly marked as interrupted, a message typed during a run is accepted and processed right after the current answer ends, and the session stays open with an explanation when the engine is unreachable or refuses a request.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle — the key requirement every previous iteration failed to meet by shipping a linear ask-answer console utility instead. The client is a thin UI over the engine's parameterized commands: it does not call the model, read project files or run checks itself.

## User Experience

The owner runs the client in a repository and works in one continuous session: the agent's answer appears as it arrives while the owner keeps reading and starts typing the next message, and can interrupt and refine the answer without waiting for it to end. The dialog history, the current answer and the input line with the work state live on screen at once, so nothing the owner has already read is overwritten by incoming text. If the engine cannot be reached or refuses a request, the session stays open and says what happened and what to do next instead of dropping the owner out of the input flow.

## Roadmap

—

## Goals

- The client runs one continuous interactive session in which the agent's answer is displayed as it is produced, instead of appearing only after it is complete.
- While an answer is being produced, the owner can keep typing and submit the next message, scroll the dialog, and interrupt the answer.
- The screen shows the dialog history, the current answer, the work state and the input line as separate regions that do not overwrite one another.
- The session stays open when the engine is unreachable or refuses a request and states what happened and what to do next.

## Non-Goals

- Rebuilding the engine's behaviour; the client stays a thin UI over the engine's parameterized commands (this release may change the engine only where the live session stream requires it, and that work is a separate task)
- The key-driven input layer itself (arrow keys, cursor movement, editing, input history, multiline entry, unlimited paste) — a separate task in this milestone
- Markdown rendering of replies
- Display of tool calls and actions
- Diffs with in-interface confirmation of file changes
- Durable dialog persistence across restarts
- Changing the client's existing non-interactive command surface
- Importing engine internals from the client

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001: The interactive client moves to a separate public repository in the same organization as the engine. | User, 2026-11-16 21:14 |
| — | D-002: The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks itself. Model access, the sandbox, independent QA, review and release approval stay in the engine. | User, 2026-11-16 18:31 |
| — | D-003: The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | User, 2026-11-16 18:31 |
| — | D-004: The client's working name is Forgel Code; it is a Python client installed as an executable command, follows a Pareto 20/80 scope and imports nothing from the engine. | User accepted the proposal, 2026-11-16 18:34 |
| — | D-007: The single free-text engine entry point is the say command; every client-facing operation is a parameterized command with an optional single structured object on standard output; the active project is an engine-side session. | User accepted the proposal, 2026-11-16 18:34 |
| — | The owner permits changing the engine in this release where the Claude Code-level behaviour requires it. | Conversation, owner: "Да можешь менять движок в этом релизе если это требуется" |
| — | Forgel Code must be a client over the Forgel engine with Claude Code functionality by the Pareto 20/80 principle, explicitly not a single-stream input-output console utility. | Conversation, owner statement on 2026-11-30 |

## Functional Requirements

- **FR-1**: Package 1 — Live answer:
R1. When the engine produces an answer, the session displays it incrementally as it arrives, not only once it is complete.
R2. While an answer is being produced, the session keeps the dialog history, the current answer area, the work state and the input line visible together as separate regions that do not overwrite one another; incoming text extends the current answer region instead of clobbering other regions.
R3. While an answer is being produced, the owner can compose and submit the next message without waiting for the answer to finish; the submitted message is accepted and processed immediately after the current answer ends, with nothing lost or duplicated.
R4. While an answer is being produced, the owner can scroll through the dialog, and the input line remains usable.
- **FR-2**: Package 2 — Interrupt and recovery:
R5. An answer in progress can be interrupted from the session; the session returns to a usable input state promptly, and the interrupted answer stays in the dialog visibly marked as interrupted.
R6. When the engine is unreachable or refuses a request, the session stays open and states in the owner's language what happened and what to do next, instead of ending the input flow.
R7. The session speaks in the owner's language in its own wording while the owner's request reaches the engine unaltered, including when a request is submitted during a running answer.

## User Stories

- As the owner, I want the agent's answer to appear as it is written so that I can start reading immediately instead of waiting for the whole reply.
- As the owner, I want to keep typing the next message while an answer is being produced so that I am not blocked waiting for the agent.
- As the owner, I want to interrupt an answer in progress so that I can redirect the agent without ending the session.
- As the owner, I want the dialog, current answer, work state and input line visible together so that I always see what is happening.
- As the owner, I want to scroll the dialog while the agent works so that I can re-read earlier context without losing the input.
- As the owner, I want the session to stay open and explain what happened when the engine cannot be reached so that I can recover without restarting.

## Acceptance Criteria

- **AC-1**: Package 1 — Live answer:
A1. Starting a request in a fresh session produces an answer that visibly appears while it is still being produced. (check: review)
A2. With an answer in progress, a message typed and submitted during the run is accepted and processed right after the current answer ends without waiting for it, with no loss or duplication. (check: review)
A3. During a running answer the dialog history, the current answer, the work state and the input line are all visible simultaneously as separate regions, and the incoming answer text does not overwrite the other regions. (check: review)
A4. While the agent is working, the dialog can be scrolled and the input line remains usable. (check: review)
- **AC-2**: Package 2 — Interrupt and recovery:
A5. An answer in progress can be interrupted from the session; the session becomes usable for input promptly and the interrupted answer remains in the dialog marked as interrupted. (check: review)
A6. With the engine unreachable or refusing a request, the session stays open and shows an explanation of what happened and what to do next, instead of ending the input flow. (check: review)
A7. From the owner's point of view a fresh session with a long-running answer reads as a live interactive session, not as one ask-answer flow. (check: review)
A8. When the engine is unavailable and the owner has typed a request in their own language, the request is not modified on its way to the engine, and the session's explanatory wording follows the owner's language. (check: review)

## Work Packages

### 1. All requirements
- Package 1 — Live answer:
R1. When the engine produces an answer, the session displays it incrementally as it arrives, not only once it is complete.
R2. While an answer is being produced, the session keeps the dialog history, the current answer area, the work state and the input line visible together as separate regions that do not overwrite one another; incoming text extends the current answer region instead of clobbering other regions.
R3. While an answer is being produced, the owner can compose and submit the next message without waiting for the answer to finish; the submitted message is accepted and processed immediately after the current answer ends, with nothing lost or duplicated.
R4. While an answer is being produced, the owner can scroll through the dialog, and the input line remains usable.
- Package 2 — Interrupt and recovery:
R5. An answer in progress can be interrupted from the session; the session returns to a usable input state promptly, and the interrupted answer stays in the dialog visibly marked as interrupted.
R6. When the engine is unreachable or refuses a request, the session stays open and states in the owner's language what happened and what to do next, instead of ending the input flow.
R7. The session speaks in the owner's language in its own wording while the owner's request reaches the engine unaltered, including when a request is submitted during a running answer.
- Package 1 — Live answer:
A1. Starting a request in a fresh session produces an answer that visibly appears while it is still being produced. (check: review)
A2. With an answer in progress, a message typed and submitted during the run is accepted and processed right after the current answer ends without waiting for it, with no loss or duplication. (check: review)
A3. During a running answer the dialog history, the current answer, the work state and the input line are all visible simultaneously as separate regions, and the incoming answer text does not overwrite the other regions. (check: review)
A4. While the agent is working, the dialog can be scrolled and the input line remains usable. (check: review)
- Package 2 — Interrupt and recovery:
A5. An answer in progress can be interrupted from the session; the session becomes usable for input promptly and the interrupted answer remains in the dialog marked as interrupted. (check: review)
A6. With the engine unreachable or refusing a request, the session stays open and shows an explanation of what happened and what to do next, instead of ending the input flow. (check: review)
A7. From the owner's point of view a fresh session with a long-running answer reads as a live interactive session, not as one ask-answer flow. (check: review)
A8. When the engine is unavailable and the owner has typed a request in their own language, the request is not modified on its way to the engine, and the session's explanatory wording follows the owner's language. (check: review)

## Scope Boundaries

- Incremental rendering of the agent's reply as it arrives, rather than only after completion
- One continuously composed screen in which dialog history, current answer area, work state and input line are separate regions that do not overwrite one another
- Scrollable dialog while the agent is working, with the input line remaining usable
- Composing and submitting the next message while an answer is in progress
- Interrupting an answer in progress from the session
- Preserving the interrupted answer in the dialog, visibly marked as interrupted, and processing a message composed during the run immediately after the current answer ends
- Keeping the session open with a stated explanation and next step when the engine is unreachable or refuses a request
- Keeping the session's own wording in the owner's language while the owner's request reaches the engine unaltered
- Rebuilding the engine's behaviour; the client stays a thin UI over the engine's parameterized commands (this release may change the engine only where the live session stream requires it, and that work is a separate task)
- The key-driven input layer itself (arrow keys, cursor movement, editing, input history, multiline entry, unlimited paste) — a separate task in this milestone
- Markdown rendering of replies
- Display of tool calls and actions
- Diffs with in-interface confirmation of file changes
- Durable dialog persistence across restarts
- Changing the client's existing non-interactive command surface
- Importing engine internals from the client

## Risks

- The published engine may not yet emit answer content incrementally, so a client-only implementation could only fake liveliness; the milestone plan already orders the engine's incremental reply work first and this task must ride on it.
- The owner's stated reference product, Claude Code, was not described by the owner beyond behaviour the requirements already capture for this task; remaining Claude Code capabilities listed in the recorded request are carried by sibling tasks in this milestone, and dropping any of them would repeat the failure that produced a different product.
- The earlier attempt at this release was blocked because the recorded request demanded behaviour the published engine could not provide; the owner's later permission to change the engine in this release resolves that conflict, but only if the engine-side task lands before or together with this task.
- Scrolling while a stream is appended risks region corruption or cursor jitter in a terminal, which would break the 'regions do not overwrite each other' acceptance criterion.
- Keeping the input usable during a run can conflict with interrupt handling if the same keystrokes are interpreted as both composition and interruption; a clear separation is needed or the owner will trigger unintended interrupts.
- Very long answers or many events within one answer can starve input handling and make the input line appear blocked, failing the 'input line stays usable' criterion.
- An interrupted answer that is not visibly marked will read as a complete answer, misleading the owner about the outcome.
- All acceptance criteria for this task are review-judged; a reviewer short of an explicit observation standard could return an inconclusive verdict, which is the failure mode that previously stalled this release.

## Open Questions

- None.

## Assumptions

- The live answer capability is displayed incrementally from the engine's session output; the client may consume that output through the engine's parameterized command surface, and where the published engine cannot yet provide a live stream, the engine side of that stream is a separate task in this milestone that this task depends on.
- Similarity to Claude Code means the behaviour and layout described here, not a pixel-identical reproduction of another product's screen.
- The interrupted answer is preserved and marked rather than discarded, because the owner may want to keep reading it.
- A message typed while an answer runs is queued and processed once the current answer completes rather than being sent concurrently, so the engine never receives two overlapping requests from one session.
- Interruption ends the current answer's output and returns control to the input; it does not roll back any work the engine has already performed, which the engine reports through its own action stream.
- The client is the default surface when started in a repository; a mode decision for the existing non-interactive commands is out of this task's scope.
- When the engine already requires its own confirmation for a change, the session shows that decision rather than duplicating it (behaviour relevant to later tasks in this milestone).
- An answer that ends abruptly because of the engine's own failure is treated as a stated interruption rather than left as an apparently complete answer.

## Related Documents

- docs/engine-contract.md
- README.md
- CHANGELOG.md
- releases/0.4.0/plan.md
- docs/program/requests/20261130185610451844_forgel-code-interactive-agent-environment-with-claude-code-l.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification for the task 'Show the reply as it arrives while the owner keeps typing' in the client repository; derived from the recorded request 'Forgel Code: interactive agent environment with Claude Code-level functionality', scoped to the live answer stream, screen composition during a run, composition during a run, interrupt and recovery.
