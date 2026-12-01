# Task Spec: Stream a session reply as live events

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stream a session reply as live events |
| Project | — |
| Task | `20261201003935_stream-a-session-reply-as-live-events` |
| Plan | `20261201001510_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:39:35+00:00 |
| Source | Plan `20261201001510_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine hands a session reply to its caller only as one finished block: nothing of the answer exists for anyone until the whole answer exists. Every capability the owner asked for — an answer that appears while it is being written, reading along, interrupting a half-finished answer — is impossible on top of that, and that one-shot request/response shape is exactly what the owner rejected when he said the previous iterations delivered a completely different product. The client work that follows cannot begin until the engine makes a reply observable while it is being produced.

**Outcome:** A caller can ask for a session reply and receives it as an ordered series of updates while it is still being produced, ending in exactly one stated ending — finished, interrupted or failed — with nothing delivered after it. The text assembled from the updates is the same reply the engine produces for that request as one finished block. An interruption stops the reply while keeping what was already delivered and says so. A reply that cannot be produced ends in a stated failure rather than silence. A caller that walks away mid-reply leaves no work running and a recorded state that says where the run stopped. Callers that do not ask for the live form, and everything else the engine does with a request, keep working exactly as before.

## Product Intent

Forgel Code must be a real interactive agent environment on top of the Forgel engine, functionally comparable to the reference product the owner named by the 20/80 principle — the key requirement every previous iteration failed to meet by shipping a completely different product. This task is the engine-side foundation of that intent: the observable delivery of a reply becomes live, so a terminal client can show an answer as it is written instead of a console wrapper around one line-based request and response. Model access, the sandbox, independent QA, review and release approval stay in the engine; only how a reply becomes observable changes.

## User Experience

Indirectly, through the client: the owner starts a request and the agent's answer appears while it is still being written, the owner reads along and can interrupt it instead of waiting for one finished block, and an answer that stops early says whether it was interrupted or failed instead of simply not arriving. Nothing the owner already sees today disappears: the same request still yields the same answer, and a caller that does not ask for the live form still receives one finished reply.

## Roadmap

—

## Goals

- A caller can observe a session reply while the engine is still producing it, instead of only when it is finished.
- The updates of one reply arrive in order and reassemble into exactly the reply the engine produces today, for replies of any length.
- Every reply ends in exactly one stated ending — finished, interrupted or failed — with nothing after it.
- A reply in progress can be interrupted, and the interruption keeps what was already delivered and says so.
- A caller that walks away leaves no work running and a recorded state that says where the run stopped.
- The engine stays responsive to other requests while a reply is being delivered incrementally.
- Every existing caller and every existing behaviour keeps working exactly as before.

## Non-Goals

- Rendering replies as marked-up text — client work
- Showing the actions the agent performs, each with its target, order and result, as separate live updates — a following engine change in this release
- Showing file changes as diffs and confirming or rejecting them inside the session — a following engine change in this release
- The full-screen session composition, keyboard handling, unlimited input, large pastes and scrolling — client work
- Saved dialog history that survives a client restart — client work
- Changing where the model is reached, with which credentials, or what happens when that service does not hand its answer over progressively
- Work on the separate client product, its packaging, its installation or its release
- Changing the retry policy, the peak-hour policy, the sandbox, QA, independent review or acceptance
- Assigning, promising or publishing any version or release

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: the client is a thin UI over the engine; model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log, D-002 (user, 2026-11-16 18:31) |
| — | D-003: the parameterized command surface stays in the engine; the separate client replaces the interactive chat mode. | User decision log, D-003 (user, 2026-11-16 18:31) |
| — | D-007: a client-facing operation yields at most one finished answer, and the free-text entry point and the active project stay in the engine. | User decision log, D-007 (user accepted the proposal, 2026-11-16 18:34) |
| — | The engine may be changed in this release where that is required to reach the behaviour the owner asked for. | Owner, 2026-11-30: «Да можешь менять движок в этом релизе если это требуется» |

## Functional Requirements

- **FR-1**: The engine begins delivering reply text to the caller before the reply is complete, so that at least one piece of reply text arrives while the reply is still being produced.
- **FR-2**: The pieces of one reply arrive in the order they are produced and, joined in that order, form the reply text exactly once: no piece repeated, missing or cut short, up to the longest reply the engine produces today.
- **FR-3**: The reply text a caller assembles from the live form is the same reply text that same request produces when asked for as one finished block.
- **FR-4**: Delivery keeps pace with production: a long reply continues arriving in more than one piece instead of being held back until the whole answer exists.
- **FR-5**: Every update a caller receives is distinguishable as either reply text or an ending, so no ending is taken for text and no text for an ending.
- **FR-6**: One reply ends with exactly one ending — finished, interrupted or failed — and after that ending nothing further is delivered for that reply.
- **FR-7**: The finished ending is delivered only after the last piece of that reply's text.
- **FR-8**: A reply that cannot be produced ends with a failed ending that states what went wrong, and that reply never receives a finished ending.
- **FR-9**: Interrupting a reply that is in progress stops further text for it, keeps the text already delivered, and ends it with an interrupted ending that says the reply was interrupted.
- **FR-10**: After a reply is interrupted the session continues in the same context: the interrupted reply stays visible as interrupted and a following request is answered normally.
- **FR-11**: When the caller stops receiving a reply that is in progress, the engine stops working on that reply and the recorded state of the run says where it stopped, so the work remains recoverable rather than lost.
- **FR-12**: While one reply is being delivered incrementally, the engine keeps answering the unrelated requests it answers today without waiting for that reply to end.
- **FR-13**: A caller that does not ask for the live form still receives exactly one finished reply and nothing else, and the same request receives the same work and the same recorded outcome in both forms.
- **FR-14**: The owner's request text reaches the engine unaltered in both forms, and the engine's own wording in the reply follows the owner's language.

## User Stories

- As the owner, I want the agent's answer to appear while it is still being written, so that I can read along and interrupt it instead of staring at nothing until one finished block lands.
- As the owner, I want a half-finished answer to stay on screen marked as interrupted, so that I can react to what the agent already said instead of losing it.
- As a program built on the engine, I want one reply to end in exactly one clearly stated ending, so that I can tell a finished answer from a failed or interrupted one without guessing.

## Acceptance Criteria

- **AC-1**: For a request whose reply takes more than one step, the caller already holds at least one piece of reply text while the reply is still incomplete, so it can be shown before the reply ends.
- **AC-2**: Joining the received text pieces in order reproduces the reply text exactly — nothing repeated, missing or cut short — for replies from a single sentence to many thousands of characters.
- **AC-3**: A long reply's text reaches the caller in more than one piece and never only after the reply is complete.
- **AC-4**: The reply text of a request asked for in the live form is identical to the reply text of the same request asked for as one finished block.
- **AC-5**: Every delivered update is identifiably text or an ending, and no ending is mistaken for text or the reverse.
- **AC-6**: Each reply ends with exactly one ending — finished, interrupted or failed — and nothing follows that ending for the same reply.
- **AC-7**: The finished ending arrives only after the last piece of that reply's text.
- **AC-8**: A reply that cannot be produced ends with a failed ending that states what went wrong, and no such reply ends as finished.
- **AC-9**: An interruption asked for while a reply is being produced stops further text, keeps the text already delivered, and ends the reply as interrupted with a statement that it was interrupted.
- **AC-10**: After an interruption the session carries on in the same context: the interrupted reply remains visible as interrupted and the next request is answered normally.
- **AC-11**: When the caller stops receiving a reply mid-way, no work continues for it and the recorded state of the run says where it stopped, so the work can be resumed.
- **AC-12**: While a reply is being delivered incrementally, an unrelated request is answered without waiting for that reply to end.
- **AC-13**: A caller that does not ask for the live form receives exactly one finished reply and nothing else, exactly as today.
- **AC-14**: The same request yields the same reply text and the same recorded outcome in both forms, and the owner's request reaches the engine unaltered in both.

## Work Packages

### 1. A reply observable while it is produced
- The engine begins delivering reply text to the caller before the reply is complete, so that at least one piece of reply text arrives while the reply is still being produced.
- The pieces of one reply arrive in the order they are produced and, joined in that order, form the reply text exactly once: no piece repeated, missing or cut short, up to the longest reply the engine produces today.
- The reply text a caller assembles from the live form is the same reply text that same request produces when asked for as one finished block.
- Delivery keeps pace with production: a long reply continues arriving in more than one piece instead of being held back until the whole answer exists.
- For a request whose reply takes more than one step, the caller already holds at least one piece of reply text while the reply is still incomplete, so it can be shown before the reply ends.
- Joining the received text pieces in order reproduces the reply text exactly — nothing repeated, missing or cut short — for replies from a single sentence to many thousands of characters.
- A long reply's text reaches the caller in more than one piece and never only after the reply is complete.
- The reply text of a request asked for in the live form is identical to the reply text of the same request asked for as one finished block.

### 2. Exactly one stated ending per reply
- Every update a caller receives is distinguishable as either reply text or an ending, so no ending is taken for text and no text for an ending.
- One reply ends with exactly one ending — finished, interrupted or failed — and after that ending nothing further is delivered for that reply.
- The finished ending is delivered only after the last piece of that reply's text.
- A reply that cannot be produced ends with a failed ending that states what went wrong, and that reply never receives a finished ending.
- Every delivered update is identifiably text or an ending, and no ending is mistaken for text or the reverse.
- Each reply ends with exactly one ending — finished, interrupted or failed — and nothing follows that ending for the same reply.
- The finished ending arrives only after the last piece of that reply's text.
- A reply that cannot be produced ends with a failed ending that states what went wrong, and no such reply ends as finished.

### 3. Interruption and the caller walking away
- Interrupting a reply that is in progress stops further text for it, keeps the text already delivered, and ends it with an interrupted ending that says the reply was interrupted.
- After a reply is interrupted the session continues in the same context: the interrupted reply stays visible as interrupted and a following request is answered normally.
- When the caller stops receiving a reply that is in progress, the engine stops working on that reply and the recorded state of the run says where it stopped, so the work remains recoverable rather than lost.
- An interruption asked for while a reply is being produced stops further text, keeps the text already delivered, and ends the reply as interrupted with a statement that it was interrupted.
- After an interruption the session carries on in the same context: the interrupted reply remains visible as interrupted and the next request is answered normally.
- When the caller stops receiving a reply mid-way, no work continues for it and the recorded state of the run says where it stopped, so the work can be resumed.

### 4. Everything else keeps working
- While one reply is being delivered incrementally, the engine keeps answering the unrelated requests it answers today without waiting for that reply to end.
- A caller that does not ask for the live form still receives exactly one finished reply and nothing else, and the same request receives the same work and the same recorded outcome in both forms.
- The owner's request text reaches the engine unaltered in both forms, and the engine's own wording in the reply follows the owner's language.
- While a reply is being delivered incrementally, an unrelated request is answered without waiting for that reply to end.
- A caller that does not ask for the live form receives exactly one finished reply and nothing else, exactly as today.
- The same request yields the same reply text and the same recorded outcome in both forms, and the owner's request reaches the engine unaltered in both.

## Scope Boundaries

- Handing one session reply to its caller as an ordered series of updates while the reply is still being produced
- Ending a reply with exactly one stated ending — finished, interrupted or failed — after which nothing further arrives for that reply
- Interrupting a reply in progress, keeping the text already delivered and marking the reply as interrupted
- Ending a reply that cannot be produced with a stated failure instead of silence
- Stopping the work and keeping a recorded state that says where it stopped when the caller goes away mid-reply
- Answering unrelated requests while a reply is being delivered incrementally
- Keeping the one-finished-reply form and the existing work behind a reply unchanged
- Keeping the owner's request text unaltered and the engine's own wording in the owner's language in both forms
- Rendering replies as marked-up text — client work
- Showing the actions the agent performs, each with its target, order and result, as separate live updates — a following engine change in this release
- Showing file changes as diffs and confirming or rejecting them inside the session — a following engine change in this release
- The full-screen session composition, keyboard handling, unlimited input, large pastes and scrolling — client work
- Saved dialog history that survives a client restart — client work
- Changing where the model is reached, with which credentials, or what happens when that service does not hand its answer over progressively
- Work on the separate client product, its packaging, its installation or its release
- Changing the retry policy, the peak-hour policy, the sandbox, QA, independent review or acceptance
- Assigning, promising or publishing any version or release

## Risks

- A recorded product decision gives a caller a single finished answer for a request; if the live form is delivered as several answers on that same path it contradicts the decision and breaks existing callers, so the live form has to sit beside the existing one.
- If the model service returns one finished answer and the engine hands it on in a few coarse pieces, the judgement that 'the answer appears while it is still being produced' may read as unmet even though the engine technically delivers live; how finely the text is handed over is the weakest point of this task.
- Holding a long reply back until it is complete — the easiest way to keep the text identical — would satisfy the equality requirement and fail the liveness one; both must hold together.
- A caller that disappears may not be detectable on every way the engine is reached today, which makes 'stop the work and record where it stopped' hard to observe and easy to fake.
- The client work that follows depends on this task; if the shape of the delivered updates changes afterwards, the client's live display, interruption and history work is reworked.
- The reference product the owner named is described only in his own words and no accessible specification of its behaviour was consulted while writing this task. The engine's share here is limited to making a reply observable, so this task alone does not satisfy the milestone: the live-dialog judgement also needs the concurrent input, display and rendering work that follows.
- If the recorded run state cannot express 'interrupted' distinctly from 'failed', a client and a person reading the state cannot tell the two apart and an interrupted answer is reported as an error.
- This release was blocked once by the contradiction between a frozen engine and the behaviour the owner asked for; this task assumes the owner's permission to change the engine in this release and that no later task re-freezes it.

## Open Questions

- None.

## Assumptions

- A session reply is the answer the engine produces for one free-text request within a session.
- Asking for the live form is a choice a caller makes; a caller that does not ask keeps the one finished reply it gets today.
- An interruption is accepted while the reply is in progress, from the same session that is receiving it.
- How finely the reply text is broken into pieces is left to the developer; 'live' means at least one piece of text before the reply is complete, at a pace that keeps a caller's display alive, not a fixed size or interval.
- Ordering is guaranteed within one reply; nothing is guaranteed about the relative order of two replies produced at the same time.
- An answer that cannot be produced is retried under the policy already in force; giving up ends the reply as a stated failure with the recorded state still saying where the run stopped.
- An interrupted reply keeps the text already delivered and stays marked as interrupted; nothing that arrives after the ending belongs to that reply.
- The unrelated requests answered while a reply is in progress are the requests the engine already answers today, not new operations invented for this task.
- The reference product is understood as the behaviour the owner described — a live, non-serial dialog that can be interrupted — not as a reproduction of another product's screen.

## Related Documents

- PLAN.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- CHANGELOG.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification of the engine-side live session reply.
- 1.0.1 — requirements and acceptance regrouped into four cohesive work packages of at most four acceptance criteria each; implementation-flavoured wording removed from requirements, acceptance, constraints, goals, risks, assumptions and stories.
- 1.0.2 — every work package carries its title; remaining implementation-flavoured wording removed from the non-goals.
