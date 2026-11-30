# Task Spec: Compose the session as separate live areas instead of one linear stream

## Document Information

| Field | Value |
|-------|-------|
| Feature | Compose the session as separate live areas instead of one linear stream |
| Project | — |
| Task | `20261130222642_compose-the-session-as-separate-live-are` |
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

A conversation session in the client still behaves like a console wrapper: one linear stream where a request is followed by a response, and until that response is finished the owner cannot read anything else, scroll, type the next message, or stop the work. The conversation, the answer being produced, the work state and the input all compete for one flow, so the session reads as line-based request/response rather than as an agent environment. Without a composed screen of separate live areas, no further capability of the environment can be presented at all.

**Outcome:** A session started for conversation presents one continuously composed screen in which the conversation history, the answer that keeps growing while it arrives, the input line and the work state are separate regions that never overwrite one another. The owner can read earlier exchanges, scroll the history, keep typing and send the next message, and stop an answer that is still arriving — all without waiting for that answer to finish. A failed request leaves the session open, says what happened and what to do next, and the input stays usable.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle — the key requirement that every previous iteration failed to meet by shipping a different product, a linear ask-answer console utility. This task delivers the composition that makes an interactive environment possible: a live, non-serial session rather than one request followed by one response. The engine and the client stay one installed pair and only the client is rebuilt.

## User Experience

The owner opens the client in a project and works in one continuous session. While the agent's answer is still arriving they read it as it grows, scroll back through earlier exchanges, type the next message or a correction, send it without waiting, or stop the answer and continue. The conversation history, the current answer, the work state and the input line are visible at the same time and never paint over each other. When something goes wrong the session does not close: it states what happened, what can be done next, and keeps the input usable.

## Roadmap

—

## Goals

- Replace the single linear input-output flow with one composed screen of separate live regions.
- Let the owner read an answer as it is produced, scroll the conversation, type and send the next message, and stop the answer, all while that answer is still arriving.
- Give the session a work state that distinguishes ready, work in progress and failure and returns to ready on its own.
- Keep the session open and usable when a request fails, reporting the reason and the next step.
- Preserve the existing non-interactive behaviour and the thin-surface relationship to the engine.

## Non-Goals

- Changing the engine's behaviour, checks, reviews, releases or cost accounting, or re-releasing the engine for this task.
- A pixel-identical reproduction of another product's screen; similarity means the behaviour and the region separation described here.
- The other capabilities of the same milestone — navigation and editing gestures inside the input line beyond display, marked-up rendering of replies, presentation of individual actions and of file changes, and conversation history surviving a restart — which belong to sibling tasks of that milestone and are neither delivered nor blocked here.
- Changing the client's existing non-interactive command surface, its output or its documented behaviour.
- Installation, packaging and release mechanics of the client.
- Any automated check that reads a documentation file; documentation is judged by review only.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001: The interactive client moves to a separate public repository in the same organization as the engine. | User, 2026-11-16 21:14 |
| — | D-002: The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks itself, and model access, the sandbox, independent QA, review and release approval stay in the engine. | User, 2026-11-16 18:31 |
| — | D-003: The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | User, 2026-11-16 18:31 |
| — | D-004: The client's working name is Forgel Code; it is installed as its own command, follows a Pareto 20/80 scope and imports nothing from the engine. | User accepted the proposal, 2026-11-16 18:34 |
| — | D-005: The second repository is public and lives in the same organization as the first. | User, 2026-11-16 21:14 |
| — | D-006: The work happens in order — machine-readable engine commands first, then the client repository and the console move, then removal of the replaced chat mode from the engine. | User accepted the proposal, 2026-11-16 18:34 |
| — | D-007: The single free-text engine entry point is the engine's own free-text command; every client-facing operation is a parameterized command with machine-readable output, and the active project is an engine-side session. | User accepted the proposal, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: While a session for conversation is open, four regions are present and readable at the same time: the conversation history, the answer currently being produced, the input line, and the work state; none of them overwrites another and each stays readable while the others update.
- **FR-2**: The answer region grows as content is reported while the answer is produced, so content already shown stays visible and the newest content stays reachable, while the input line and the work state remain visible and unchanged in place.
- **FR-3**: The regions accept any content reported for an answer or an exchange — plain text, marked-up text, reported actions and reported file changes — without dropping it and without the regions merging into each other.
- **FR-4**: When the terminal window is resized during a session, the regions re-lay out without losing conversation content, without duplicating it and without making the input line or the work state unusable.
- **FR-5**: The owner can scroll the conversation history in both directions while an answer is being produced; the answer continues to be produced while the owner is scrolled back and newly produced content is not lost.
- **FR-6**: While the view is scrolled back the client indicates that newer content exists, and returning to the newest content takes one action and shows that newest content.
- **FR-7**: Scrolling never alters the text in the input line and never makes that line uneditable or unsendable, whether the owner is scrolled back or at the newest content.
- **FR-8**: The input line accepts typing while an answer is still being produced, and content arriving for that answer never loses, reorders or duplicates typed characters.
- **FR-9**: The input line displays text of several lines and text longer than its own width without hiding the other regions, and shows the position where the next character will be inserted.
- **FR-10**: The owner can send the next message while the current answer is still arriving; the sent message appears in the conversation history, the current answer remains in the history unaltered, and the sent message is handled in order after that answer.
- **FR-11**: A message is sent at most once per submission, the input line becomes empty exactly when a message is accepted for sending, and text typed after a submission is kept.
- **FR-12**: The owner can stop an answer that is still arriving; the stop takes effect promptly, the answer region stops growing, the session states that the answer was stopped, and the session becomes ready for a new message.
- **FR-13**: After a stop, the part of the answer already received stays in the conversation history and is recognisable there as a stopped answer.
- **FR-14**: Stopping does not end the session and does not discard text already typed in the input line.
- **FR-15**: Stopping while nothing is being produced changes nothing in the conversation and leaves the session ready for input.
- **FR-16**: The work state distinguishes at least ready for input, work in progress, and the last request failed; it changes as the session changes and never contradicts what the answer region shows.
- **FR-17**: While the engine is being awaited the work state shows work in progress, so a slow answer is distinguishable from a session with nothing to do.
- **FR-18**: When a request ends for any reason the work state returns to ready for input, or to failure when the request failed, without the owner having to act.
- **FR-19**: When the engine cannot be reached, refuses the request, or ends the exchange before the answer is complete, the session stays open, the failure is shown in the conversation with the reason reported by the engine where one is reported, and the client states what can be done next.
- **FR-20**: After such a failure the input line remains usable, the work state no longer shows work in progress, and the next message is handled as a normal request.
- **FR-21**: Content received before a failure stays visible in the conversation afterwards, or is recorded in the conversation as a failure of that request; it is never silently discarded.
- **FR-22**: A failure never closes the session and never requires restarting the client to continue.
- **FR-23**: The owner's message reaches the engine unaltered, while the session's own wording is in the owner's language and content supplied by the engine is shown as supplied.
- **FR-24**: Every owner message, answer, stop and failure appears exactly once in the conversation history, in the order it happened, without duplication or loss over a session of many messages.
- **FR-25**: When the client is used with an explicit non-interactive request, its previous behaviour and output are unchanged; the composed session is what appears when the client is started for conversation.
- **FR-26**: The client stays a thin surface: every answer, reported action, reported change and progress indication it presents comes from the engine, and it presents no work as done that the engine did not report.

## User Stories

- As the owner, I want the answer to appear while it is still being produced and keep the conversation, the work state and my input visible at the same time, so that the client feels like a working session rather than a request followed by a response.
- As the owner, I want to scroll back through earlier exchanges without losing what I am typing, so that I can compare my new message with what the agent said before.
- As the owner, I want to type and send the next message without waiting for the current answer to finish, so that I can correct course immediately.
- As the owner, I want to stop an answer that is no longer useful and keep what it already said, so that I do not wait for work I no longer need.
- As the owner, I want a failed request to leave the session open and tell me what to do next, so that one failure does not cost me the conversation.

## Acceptance Criteria

- **AC-1**: In a fresh session started for a project, the conversation history, the answer region, the input line and the work state are all visible at once, both before a request and while one is being answered.
- **AC-2**: When a request is sent, answer text becomes visible in the answer region before that answer is complete, and content already shown remains readable while the answer continues to arrive.
- **AC-3**: Resizing the terminal during a session leaves the same conversation content visible once, with a usable input line and an unchanged conversation.
- **AC-4**: With an answer many screens long and a long conversation, the input line and the work state remain visible and the newest conversation content remains reachable.
- **AC-5**: During a request the owner scrolls up through earlier conversation and back down; the earlier content is readable and the answer keeps arriving during and after the scrolling.
- **AC-6**: While scrolled back the client indicates that newer content exists, and returning shows the newest content.
- **AC-7**: Text typed before scrolling is unchanged after scrolling up and back, and remains editable and sendable.
- **AC-8**: With an answer in progress the owner types a message and sends it, and the complete typed text appears in the conversation history.
- **AC-9**: A message of several lines and a single pasted block of several thousand characters are both displayed in the input line with the other regions still visible, and both appear whole in the conversation history.
- **AC-10**: The message sent during an answer is handled in order after that answer, and that answer remains in the history unaltered.
- **AC-11**: Repeated sending during an answer produces no duplicated message, and text typed after a submission stays in the input line.
- **AC-12**: Stopping a long answer during production stops it promptly, marks it as stopped in the conversation and lets the owner send a new message immediately.
- **AC-13**: The part of the stopped answer already received remains in the conversation history after the stop.
- **AC-14**: Text typed before the stop is still in the input line after the stop.
- **AC-15**: Stopping while nothing is being produced leaves the conversation unchanged and the session ready for input.
- **AC-16**: During a request the work state shows work in progress, and when the answer ends it shows ready for input.
- **AC-17**: When a request fails the work state shows failure and states that the session is still usable.
- **AC-18**: While an answer is in progress the work state is distinguishable from a session with nothing to do.
- **AC-19**: With the engine unreachable, the session stays open and states what happened and what can be done next.
- **AC-20**: After such a failure the owner sends another message and it is handled as a normal request.
- **AC-21**: Content received before a failure is still visible in the conversation afterwards, or the conversation records that request as failed.
- **AC-22**: After a failure the work state no longer shows work in progress.
- **AC-23**: A message with special characters, quotation marks and several paragraphs arrives at the engine unchanged, and the answer refers to the same text.
- **AC-24**: The session's own wording follows the owner's language while the owner's text is not translated.
- **AC-25**: After many messages of a session, each message, answer, stop and failure appears exactly once in the history and in the order it happened.
- **AC-26**: An explicit non-interactive request produces the same output as before this change.

## Work Packages

### 1. One screen of separate live regions
- While a session for conversation is open, four regions are present and readable at the same time: the conversation history, the answer currently being produced, the input line, and the work state; none of them overwrites another and each stays readable while the others update.
- The answer region grows as content is reported while the answer is produced, so content already shown stays visible and the newest content stays reachable, while the input line and the work state remain visible and unchanged in place.
- The regions accept any content reported for an answer or an exchange — plain text, marked-up text, reported actions and reported file changes — without dropping it and without the regions merging into each other.
- When the terminal window is resized during a session, the regions re-lay out without losing conversation content, without duplicating it and without making the input line or the work state unusable.
- In a fresh session started for a project, the conversation history, the answer region, the input line and the work state are all visible at once, both before a request and while one is being answered.
- When a request is sent, answer text becomes visible in the answer region before that answer is complete, and content already shown remains readable while the answer continues to arrive.
- Resizing the terminal during a session leaves the same conversation content visible once, with a usable input line and an unchanged conversation.
- With an answer many screens long and a long conversation, the input line and the work state remain visible and the newest conversation content remains reachable.

### 2. Conversation history that can be scrolled while work continues
- The owner can scroll the conversation history in both directions while an answer is being produced; the answer continues to be produced while the owner is scrolled back and newly produced content is not lost.
- While the view is scrolled back the client indicates that newer content exists, and returning to the newest content takes one action and shows that newest content.
- Scrolling never alters the text in the input line and never makes that line uneditable or unsendable, whether the owner is scrolled back or at the newest content.
- During a request the owner scrolls up through earlier conversation and back down; the earlier content is readable and the answer keeps arriving during and after the scrolling.
- While scrolled back the client indicates that newer content exists, and returning shows the newest content.
- Text typed before scrolling is unchanged after scrolling up and back, and remains editable and sendable.

### 3. Typing and sending while an answer is still arriving
- The input line accepts typing while an answer is still being produced, and content arriving for that answer never loses, reorders or duplicates typed characters.
- The input line displays text of several lines and text longer than its own width without hiding the other regions, and shows the position where the next character will be inserted.
- The owner can send the next message while the current answer is still arriving; the sent message appears in the conversation history, the current answer remains in the history unaltered, and the sent message is handled in order after that answer.
- A message is sent at most once per submission, the input line becomes empty exactly when a message is accepted for sending, and text typed after a submission is kept.
- With an answer in progress the owner types a message and sends it, and the complete typed text appears in the conversation history.
- A message of several lines and a single pasted block of several thousand characters are both displayed in the input line with the other regions still visible, and both appear whole in the conversation history.
- The message sent during an answer is handled in order after that answer, and that answer remains in the history unaltered.
- Repeated sending during an answer produces no duplicated message, and text typed after a submission stays in the input line.

### 4. Stopping an answer in progress
- The owner can stop an answer that is still arriving; the stop takes effect promptly, the answer region stops growing, the session states that the answer was stopped, and the session becomes ready for a new message.
- After a stop, the part of the answer already received stays in the conversation history and is recognisable there as a stopped answer.
- Stopping does not end the session and does not discard text already typed in the input line.
- Stopping while nothing is being produced changes nothing in the conversation and leaves the session ready for input.
- Stopping a long answer during production stops it promptly, marks it as stopped in the conversation and lets the owner send a new message immediately.
- The part of the stopped answer already received remains in the conversation history after the stop.
- Text typed before the stop is still in the input line after the stop.
- Stopping while nothing is being produced leaves the conversation unchanged and the session ready for input.

### 5. A work state that always says what is going on
- The work state distinguishes at least ready for input, work in progress, and the last request failed; it changes as the session changes and never contradicts what the answer region shows.
- While the engine is being awaited the work state shows work in progress, so a slow answer is distinguishable from a session with nothing to do.
- When a request ends for any reason the work state returns to ready for input, or to failure when the request failed, without the owner having to act.
- During a request the work state shows work in progress, and when the answer ends it shows ready for input.
- When a request fails the work state shows failure and states that the session is still usable.
- While an answer is in progress the work state is distinguishable from a session with nothing to do.

### 6. The session survives a failed request
- When the engine cannot be reached, refuses the request, or ends the exchange before the answer is complete, the session stays open, the failure is shown in the conversation with the reason reported by the engine where one is reported, and the client states what can be done next.
- After such a failure the input line remains usable, the work state no longer shows work in progress, and the next message is handled as a normal request.
- Content received before a failure stays visible in the conversation afterwards, or is recorded in the conversation as a failure of that request; it is never silently discarded.
- A failure never closes the session and never requires restarting the client to continue.
- With the engine unreachable, the session stays open and states what happened and what can be done next.
- After such a failure the owner sends another message and it is handled as a normal request.
- Content received before a failure is still visible in the conversation afterwards, or the conversation records that request as failed.
- After a failure the work state no longer shows work in progress.

### 7. Fidelity of the session and preservation of existing behaviour
- The owner's message reaches the engine unaltered, while the session's own wording is in the owner's language and content supplied by the engine is shown as supplied.
- Every owner message, answer, stop and failure appears exactly once in the conversation history, in the order it happened, without duplication or loss over a session of many messages.
- When the client is used with an explicit non-interactive request, its previous behaviour and output are unchanged; the composed session is what appears when the client is started for conversation.
- The client stays a thin surface: every answer, reported action, reported change and progress indication it presents comes from the engine, and it presents no work as done that the engine did not report.
- A message with special characters, quotation marks and several paragraphs arrives at the engine unchanged, and the answer refers to the same text.
- The session's own wording follows the owner's language while the owner's text is not translated.
- After many messages of a session, each message, answer, stop and failure appears exactly once in the history and in the order it happened.
- An explicit non-interactive request produces the same output as before this change.

## Scope Boundaries

- A composed screen with four separate regions: conversation history, current answer, input line, work state.
- An answer region that grows as content is reported, without overwriting other regions.
- Scrolling through the conversation history while work continues, with an indication that newer content exists and a way back to it.
- An input line that displays multi-line and very long text and stays editable while an answer is arriving.
- Sending a further message while an answer is still arriving, handled in order and without losing the current answer.
- Stopping an answer that is still arriving, keeping its received part and returning the session to ready.
- A work state that distinguishes ready, work in progress and failure, and returns to ready on its own.
- Request failures (engine unreachable, refused, or ended before the answer is complete) that keep the session open, report the reason and keep the input usable.
- Preserving the existing non-interactive behaviour of the client and its thin-surface relationship to the engine.
- Changing the engine's behaviour, checks, reviews, releases or cost accounting, or re-releasing the engine for this task.
- A pixel-identical reproduction of another product's screen; similarity means the behaviour and the region separation described here.
- The other capabilities of the same milestone — navigation and editing gestures inside the input line beyond display, marked-up rendering of replies, presentation of individual actions and of file changes, and conversation history surviving a restart — which belong to sibling tasks of that milestone and are neither delivered nor blocked here.
- Changing the client's existing non-interactive command surface, its output or its documented behaviour.
- Installation, packaging and release mechanics of the client.
- Any automated check that reads a documentation file; documentation is judged by review only.

## Risks

- The milestone orders the engine's ability to report its work while it happens before this client task; if that capability is missing or incomplete when this task runs, incremental display and mid-answer sending cannot be shown end to end and the outcome is only half observable.
- Stopping an answer needs the engine to accept the stop; if it does not, the client can only stop presenting the answer, which risks a session state that visibly contradicts what the engine is still doing.
- The judgement 'reads as an interactive agent environment, not as a console wrapper' is partly subjective; without a concrete reference screen a reviewer may accept a linear console that merely gained a status line.
- Terminal environments differ in size, colour support and character width; a composition that looks correct in one emulator may lose or duplicate content in another.
- Full recomposition of the screen on every arriving fragment can drop, duplicate or reorder content under high output volume, long answers or repeated resizing.
- Several sibling tasks of the same milestone touch the same regions; overlapping work can conflict, or the reviewer may judge this task by sibling acceptance criteria.
- Timing-dependent behaviour is hard to observe reliably, so a verification can come out inconclusive rather than pass or fail.
- Scope creep towards the whole interactive environment: attempting input editing gestures, marked-up rendering or file-change display here would make the task too large for one agent to finish and verify.

## Open Questions

- How closely the composed screen must resemble the target environment beyond the behaviour listed here is not defined; any further fidelity expectation needs one owner statement, and until then behaviour parity is what review judges.

## Assumptions

- The composed session is the surface that appears when the client is started for conversation; explicit non-interactive requests keep their current behaviour.
- Incremental display of an answer assumes the engine reports its work while it happens; this task guarantees the client's side of that behaviour and does not change the engine.
- A stop asks the engine to stop; if the engine does not confirm, the session stops presenting the answer, marks it as stopped and returns to ready, saying so plainly.
- Similarity to the target environment means the behaviour and region separation described here, not a pixel-identical screen.
- Navigation and editing gestures inside the input line, marked-up rendering of replies, presentation of individual actions and of file changes, and conversation history surviving a restart are delivered by sibling tasks of the same milestone; this task guarantees the regions that receive them and that they are not overwritten.
- The composed layout is reachable in a plain terminal of ordinary size, so the behaviour can be observed without special hardware or fonts.
- The conversation is kept for the running session; persistence across restarts belongs to a sibling task.

## Related Documents

- docs/engine-contract.md
- README.md
- CHANGELOG.md
- releases/0.3.0/plan.md

## Revision History

- 1.0.0 — Initial specification for the session composition slice, written after the interactive-environment milestone was replanned into ordered tasks.
- 1.1.0 — Respec after the requirements defect report: the single undifferentiated package was split into seven cohesive work packages with integer indices and implementation references were removed from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions.
- 1.2.0 — Respec after the defect report that a work package carried no title: every work package now has an explicit title.
- 1.3.0 — Respec after the defect report that a constraint carried an implementation reference to committing artifacts: the constraint now states only that project documents are written in English, and one acceptance criterion no longer names a repository. No behaviour was added or removed.
