# Task Spec: Render the conversation live with markdown and code highlighting

## Document Information

| Field | Value |
|-------|-------|
| Feature | Render the conversation live with markdown and code highlighting |
| Project | — |
| Task | `20261130212016_render-the-conversation-live-with-markdo` |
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

In the current client nothing appears until an answer is finished, and then it arrives as one linear block of raw characters: the conversation, the answer being produced, the work state and the input line share a single flow. The owner can only read a completed text, cannot see an answer forming, cannot keep typing or look back through the conversation while the agent works, and reads structure and code as raw symbols. That gap is what makes the client read as a wrapper around ask-answer rather than as an interactive agent environment.

**Outcome:** A session runs as one continuously composed view: the conversation history, the answer currently arriving, the work state and the input line are separate areas visible at once; the answer is shown as it becomes available while the owner keeps typing, sends the next message and scrolls back; the agent's markup appears as formatted text with headings, lists, emphasis, inline code, code blocks, tables and quotes distinguishable from plain characters; code is set apart and its keywords, strings and comments are distinguishable; long answers, wide lines and a resized surface lose nothing and stay reachable by scrolling; an unreachable or refusing engine leaves the session open with its layout and the owner's typed text intact.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, comparable to Claude Code by the 20/80 principle, instead of a linear ask-answer console utility. The conversation is not serial: content is shown as it is produced while the owner keeps interacting, and the agent's replies read as marked-up text rather than raw characters. Only the client is rebuilt; the engine and the client stay one installed pair.

## User Experience

The owner works in one continuous session without leaving it. While the agent answers, the answer appears piece by piece at the end of the conversation; the owner reads it, scrolls back through earlier exchanges, and starts and sends the next message without waiting for the answer to end. A state line shows that work is in progress. When an answer finishes it settles into the conversation and the next answer begins above the input line. Replies show headings, lists, emphasis, inline and fenced code, tables and quotes as formatted text, with code set apart and its keywords, strings and comments visually distinct. If the engine is unavailable or refuses, the view stays as it is with what was typed, and the session says the answer could not be obtained.

## Roadmap

—

## Goals

- A session reads as one continuous interactive dialogue: the answer is shown as it is produced instead of only when it is finished.
- While an answer is in progress the owner keeps typing, sends the next message and scrolls the conversation, with the answer continuing undisturbed.
- The conversation history, the current answer, the work state and the input line coexist as separate areas and never overwrite one another.
- The agent's replies are read as formatted text, with headings, lists, emphasis, inline code, code blocks, tables and quotes distinguishable from plain characters.
- Code in replies is set apart and readable as code, with its keywords, strings and comments distinguishable.
- Long answers, wide lines and a changed surface size lose no content and keep everything reachable by scrolling.
- An unavailable or refusing engine leaves the session open with its view and the owner's typed text intact.

## Non-Goals

- Showing the agent's tool calls and actions with their targets and results — owned by a separate task of the same milestone.
- Showing file changes as diffs and confirming or rejecting them inside the session — owned by a separate task of the same milestone.
- Durable dialog context and history that survive a restart of the client — owned by a separate task of the same milestone.
- Building the key-driven input layer itself: cursor movement, line and word editing and input history belong to the preceding input work and are extended here only as far as keeping input usable during an answer needs.
- Producing, completing or inferring answer content on the client side, and any model, project-file or check access in the client.
- The engine's side of the work: making answer content available in successive parts is engine work, not work in this repository.
- Localization of session messages and the closing whole-session review against every acceptance criterion of the milestone.
- Installation, release engineering, and any deployment or provider concern.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002 — The client is a thin interface over the engine's parameterized operations. It does not call the model, read project files or run checks itself. Model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log, 2026-11-16 18:31 |
| — | D-004 — The client's working name is Forgel Code. It follows a Pareto 20/80 scope and imports nothing from the engine. | User decision log, accepted 2026-11-16 18:34 |
| — | D-005 — The client repository is public and lives in the same organization as the engine repository. | User decision log, 2026-11-16 21:14 |

## Functional Requirements

- **FR-1**: When an answer becomes available in successive parts, each part is displayed as soon as it becomes available, and no part already available is withheld until the answer is complete.
- **FR-2**: The current answer area grows while the answer arrives; text already displayed stays in place and is extended, never reordered, duplicated or cut off, and once the answer is complete the whole answer remains readable in the conversation.
- **FR-3**: An answer that becomes available all at once is displayed in full immediately and reads with the same composition as an answer received in parts.
- **FR-4**: While an answer is being displayed, the input area keeps accepting typed text and the owner can send the next message without the current answer having to finish first.
- **FR-5**: While an answer is being displayed, the conversation can be scrolled in both directions, and scrolling neither interrupts the answer nor changes or discards text already typed in the input area.
- **FR-6**: A work state showing that the agent is working is visible from the moment an answer is requested until it completes, and its appearance and disappearance never overwrite the conversation or the typed input text.
- **FR-7**: The conversation history, the current answer, the work state and the input line are visible at the same time as separate areas, and content written into one area never overwrites or erases another.
- **FR-8**: A completed answer takes its place at the end of the conversation history in the order it was produced, and the next answer begins in the current answer area without disturbing earlier history.
- **FR-9**: When the visible surface changes size, every area is laid out for the new size, no displayed content is lost, and all of it stays reachable by scrolling.
- **FR-10**: Headings, list items, emphasis, inline code, code blocks, tables and quotes in the agent's answer are displayed as distinguishable formatted text rather than as their raw marking characters, while every word of the answer is shown unchanged and none is dropped.
- **FR-11**: Text that carries characters also used for markup but does not form that structure is displayed exactly as delivered, and no part of the answer is silently reinterpreted, dropped or merged.
- **FR-12**: A code block is set apart from the surrounding prose and its keywords, strings and comments are distinguishable from the rest of the code; a block whose language is not declared is still set apart and displayed unaltered.
- **FR-13**: Answers longer than the screen and lines wider than the visible surface wrap without losing characters, remain entirely reachable by scrolling, and a character wider than a single cell is never split.
- **FR-14**: When the engine cannot be reached or refuses a request while the session is open, the session stays open, keeps its view and the text already typed, states that the answer could not be obtained, and leaves the input line usable for the next message.

## User Stories

- As the owner, I want the agent's answer to appear while it is still being produced so that I read in real time instead of waiting for one block of text.
- As the owner, I want to keep typing and send my next message while an answer is still arriving so that I am not blocked by the agent's work.
- As the owner, I want to scroll back through the conversation while the agent is working so that I can check earlier context without losing my place or my typed text.
- As the owner, I want the agent's replies shown as formatted text with headings, lists, code and tables so that I read structure instead of symbols.
- As the owner, I want code in replies set apart with readable highlighting so that I can judge a change without decoding plain characters.
- As the owner, I want long answers and a changed surface size to lose nothing so that I can still read the whole result.
- As the owner, I want the session to stay open and keep what I typed when the engine is unavailable so that I can carry on without restarting.

## Acceptance Criteria

- **AC-1**: With one answer becoming available in successive parts separated by pauses, the first part is readable on screen before the last part becomes available.
- **AC-2**: Within that answer the displayed text only grows, and the finished answer carries exactly the text that was delivered, with nothing missing, reordered or repeated.
- **AC-3**: An answer made available all at once is shown complete and composed the same way as an answer received in parts.
- **AC-4**: With an answer in progress, text typed into the input area and sent reaches the agent as the next message while the earlier answer continues.
- **AC-5**: Scrolling the conversation during an answer leaves the answer running and leaves the typed input text exactly as it was.
- **AC-6**: The work state is visible for the whole time an answer is being obtained and is gone afterwards, with the conversation and the typed input text unaffected.
- **AC-7**: During an answer all four areas are on screen at once, and an update to one area is never drawn over another.
- **AC-8**: After several answers in one session the conversation history shows them in the order produced, and the current answer area holds only the newest answer.
- **AC-9**: Narrowing and then widening the visible surface during an answer keeps every area laid out for the width in force and loses no content.
- **AC-10**: An answer containing a heading, a list, an emphasised phrase, inline code, a code block, a table and a quote shows each of these as distinguishable from plain text, with no raw marking characters appearing as text.
- **AC-11**: Markup-free text, and text carrying stray marking characters without forming a structure, is displayed exactly as delivered.
- **AC-12**: A code block is visibly set apart from prose with keywords, strings and comments distinct from the remaining code, and a block with no declared language is set apart and shown unaltered; judged by review of a rendered session.
- **AC-13**: An answer longer than the screen and a line wider than the visible surface wrap with no character lost, every part is reachable by scrolling, and a character wider than one cell is never split.
- **AC-14**: When the engine cannot be reached or refuses a request, the session stays open with its view and the typed text intact and states that the answer could not be obtained.

## Work Packages

### 1. An answer shown as it becomes available
- When an answer becomes available in successive parts, each part is displayed as soon as it becomes available, and no part already available is withheld until the answer is complete.
- The current answer area grows while the answer arrives; text already displayed stays in place and is extended, never reordered, duplicated or cut off, and once the answer is complete the whole answer remains readable in the conversation.
- An answer that becomes available all at once is displayed in full immediately and reads with the same composition as an answer received in parts.
- With one answer becoming available in successive parts separated by pauses, the first part is readable on screen before the last part becomes available.
- Within that answer the displayed text only grows, and the finished answer carries exactly the text that was delivered, with nothing missing, reordered or repeated.
- An answer made available all at once is shown complete and composed the same way as an answer received in parts.

### 2. Working while the answer arrives
- While an answer is being displayed, the input area keeps accepting typed text and the owner can send the next message without the current answer having to finish first.
- While an answer is being displayed, the conversation can be scrolled in both directions, and scrolling neither interrupts the answer nor changes or discards text already typed in the input area.
- A work state showing that the agent is working is visible from the moment an answer is requested until it completes, and its appearance and disappearance never overwrite the conversation or the typed input text.
- With an answer in progress, text typed into the input area and sent reaches the agent as the next message while the earlier answer continues.
- Scrolling the conversation during an answer leaves the answer running and leaves the typed input text exactly as it was.
- The work state is visible for the whole time an answer is being obtained and is gone afterwards, with the conversation and the typed input text unaffected.

### 3. History, current answer, work state and input on screen together
- The conversation history, the current answer, the work state and the input line are visible at the same time as separate areas, and content written into one area never overwrites or erases another.
- A completed answer takes its place at the end of the conversation history in the order it was produced, and the next answer begins in the current answer area without disturbing earlier history.
- When the visible surface changes size, every area is laid out for the new size, no displayed content is lost, and all of it stays reachable by scrolling.
- During an answer all four areas are on screen at once, and an update to one area is never drawn over another.
- After several answers in one session the conversation history shows them in the order produced, and the current answer area holds only the newest answer.
- Narrowing and then widening the visible surface during an answer keeps every area laid out for the width in force and loses no content.

### 4. Replies read as formatted text and as code
- Headings, list items, emphasis, inline code, code blocks, tables and quotes in the agent's answer are displayed as distinguishable formatted text rather than as their raw marking characters, while every word of the answer is shown unchanged and none is dropped.
- Text that carries characters also used for markup but does not form that structure is displayed exactly as delivered, and no part of the answer is silently reinterpreted, dropped or merged.
- A code block is set apart from the surrounding prose and its keywords, strings and comments are distinguishable from the rest of the code; a block whose language is not declared is still set apart and displayed unaltered.
- An answer containing a heading, a list, an emphasised phrase, inline code, a code block, a table and a quote shows each of these as distinguishable from plain text, with no raw marking characters appearing as text.
- Markup-free text, and text carrying stray marking characters without forming a structure, is displayed exactly as delivered.
- A code block is visibly set apart from prose with keywords, strings and comments distinct from the remaining code, and a block with no declared language is set apart and shown unaltered; judged by review of a rendered session.

### 5. Long content and an unavailable engine on the live view
- Answers longer than the screen and lines wider than the visible surface wrap without losing characters, remain entirely reachable by scrolling, and a character wider than a single cell is never split.
- When the engine cannot be reached or refuses a request while the session is open, the session stays open, keeps its view and the text already typed, states that the answer could not be obtained, and leaves the input line usable for the next message.
- An answer longer than the screen and a line wider than the visible surface wrap with no character lost, every part is reachable by scrolling, and a character wider than one cell is never split.
- When the engine cannot be reached or refuses a request, the session stays open with its view and the typed text intact and states that the answer could not be obtained.

## Scope Boundaries

- Showing an answer as it becomes available, part by part, instead of only when it is complete.
- One composed view in which the conversation history, the current answer, the work state and the input line coexist as separate areas that never overwrite one another.
- Typing, sending the next message and scrolling the conversation while an answer is still arriving.
- Showing the agent's markup as formatted text: headings, lists, emphasis, inline code, code blocks, tables and quotes.
- Setting code blocks apart from prose and making their keywords, strings and comments distinguishable.
- Wrapping, re-layout when the visible surface changes size, and reachability by scrolling for long answers and wide lines.
- Keeping the session open, with its view and the typed text intact, when the engine cannot be reached or refuses a request.
- Showing the agent's tool calls and actions with their targets and results — owned by a separate task of the same milestone.
- Showing file changes as diffs and confirming or rejecting them inside the session — owned by a separate task of the same milestone.
- Durable dialog context and history that survive a restart of the client — owned by a separate task of the same milestone.
- Building the key-driven input layer itself: cursor movement, line and word editing and input history belong to the preceding input work and are extended here only as far as keeping input usable during an answer needs.
- Producing, completing or inferring answer content on the client side, and any model, project-file or check access in the client.
- The engine's side of the work: making answer content available in successive parts is engine work, not work in this repository.
- Localization of session messages and the closing whole-session review against every acceptance criterion of the milestone.
- Installation, release engineering, and any deployment or provider concern.

## Risks

- The engine's published record relied on here describes only complete answers; the form in which an answer can arrive in successive parts is not established. If that form differs from what this specification assumes, the live-display behaviour must be re-derived from the engine's authoritative published description before acceptance — a gap for research or one owner clarification, never a silent substitution.
- Without any additional runtime dependency, a weak renderer can satisfy the structure criteria and still read poorly, so rendering must be judged on a rendered session as well as by outcome.
- If structure is distinguished by colour alone, the criteria fail when the session is shown without colour and for readers who do not perceive colour.
- Characters wider than one cell, combining marks and right-to-left text can break the accounting used for wrapping, scrolling and re-layout.
- Scrolling and typing while content arrives is where a live view can corrupt itself; a tolerant implementation may look right in short sessions and lose or overwrite content in long ones.
- Recorded milestone requirements not owned by this task — visible tool calls and actions, diffs with in-session confirmation, durable context and history across a restart, the owner's language in session messages, and the closing whole-session review — are handled by sibling tasks of the same milestone. If any of them is dropped, the milestone goal is not met even though this task passes.
- A regression that spans the client and the engine may escape the checks on this side alone.
- Any check introduced later that reads documentation files would violate the project rule and must not be added; correctness of documented behaviour is judged by review.

## Open Questions

- The way an answer can arrive in successive parts is not described by the source this specification relies on; it must be established from the engine's own authoritative published description before the live-display behaviour is accepted.

## Assumptions

- Similarity to Claude Code means the behaviour and layout described here, not a pixel-identical reproduction of another product's screen.
- Markup support targets the structure the agent commonly produces: headings, lists, emphasis, inline code, code blocks, tables and quotes; anything else falls back to plain text rather than being dropped.
- For headings, lists, emphasis and inline code the marking characters are not shown as literal text; for code blocks, tables and quotes the content is shown unchanged inside its structured presentation.
- A table is shown as an aligned grid with a distinguishable header row, and a quote carries a distinguishable left indication.
- Code highlighting follows the language declared on the block when one is declared; when none is declared the block is set apart and its content is shown unaltered.
- Distinguishability is judged on structure and layout, not on a specific palette.
- The current answer area holds the answer currently arriving and, once that answer settles, only the newest answer; earlier answers live in the conversation history and are reached by scrolling.
- Scrolling follows the owner's input only; the view moves by itself only to keep the newest content in sight when the owner is already at the end.
- Making answer content available in successive parts is the engine's responsibility; this task covers how the session shows content received in parts.
- Guaranteeing the session stays open on an engine failure is narrowed here to what the live view must do; fuller reporting of engine failures may be shared with other work.
- Where the engine already requires its own confirmation for a change, the session shows that decision rather than repeating it.
- The change ships as a new version of the client only.

## Related Documents

- README.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — initial specification for the live conversation rendering task: showing an answer as it becomes available, working while it arrives, coexisting areas, markup and code rendering, long content, and an open session when the engine is unavailable.
- 1.1.0 — reorganised requirements and acceptance into five cohesive work packages of at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions; acceptance now states observable outcomes judged by the outcome itself or by review, with no command or automated check.
- 1.2.0 — every work package now carries a title; requirement and acceptance content unchanged.
