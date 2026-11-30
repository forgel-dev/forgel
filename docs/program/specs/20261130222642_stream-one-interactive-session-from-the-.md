# Task Spec: Stream one interactive session from the engine

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stream one interactive session from the engine |
| Project | — |
| Task | `20261130222642_stream-one-interactive-session-from-the-` |
| Plan | `20261130220006_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T22:26:42+00:00 |
| Source | Plan `20261130220006_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine answers a request only once the whole answer exists and treats each request as a one-off call. A terminal client therefore cannot behave like the reference interactive environment: show an answer while it is still being written, stop it, and carry one conversation over many turns. Without an engine that can be driven as one session whose answer becomes readable as it is produced, the client can only send single requests and print finished replies — the console-wrapper behaviour the owner rejected.

**Outcome:** Another program can open one session with the engine and deliver many user turns into it. Each turn's answer becomes readable in parts while it is still being produced, the end of the answer says whether it finished, was interrupted or failed, an answer in progress can be interrupted, and the same session keeps its dialogue and its context for the next turn — including after the driving program is restarted. Everything the engine already offered outside that session behaves exactly as before.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to the reference product the owner named, by the 20/80 principle. The engine stays the owner of the model, the sandbox, independent QA, review and release approval; the client is a thin view. For that view to be interactive, the engine itself must play a conversation out turn by turn and report an answer while it is happening, not only after it is whole.

## User Experience

The owner works in one continuous session: an answer starts appearing as it is written, so the owner reads it while the engine is still working, can stop it when it goes the wrong way, and continues the conversation in the same context. The dialogue survives interruptions, engine failures and restarts of the client, so the next message picks up where the last one stopped instead of starting over.

## Roadmap

—

## Goals

- Make one engine session driveable by another program across many turns with preserved context.
- Make each answer readable while it is still being produced.
- Make the end of an answer say clearly whether it finished, was interrupted or failed.
- Let the driving program interrupt an answer and continue the session.
- Keep the session open and usable when the model fails.
- Keep existing non-interactive engine behaviour unchanged.

## Non-Goals

- Terminal rendering, screen composition, keyboard and cursor handling, markdown display, diff display and in-interface confirmation of changes — these belong to the client.
- Turning individual agent actions and file changes into something a client displays; this task covers the answer of a turn only.
- Any change to the interactive terminal experience, and any release, version or publication step.
- Moving model access, the sandbox, independent QA, review or release approval out of the engine.
- Serving sessions over a network to several remote or unauthenticated users.
- Changing the observable behaviour of the engine's existing non-interactive operations.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin view over the engine; model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log, user 2026-11-16 18:31 |
| — | D-003: The base parameterized command surface stays in the engine and the separate client replaces the interactive chat mode. | User decision log, user 2026-11-16 18:31 |
| — | D-006: Work happens in order — the engine-side capability first, then the client and the console move, then removal of the replaced chat mode from the engine. | User decision log, user 2026-11-16 18:34 |
| — | D-007: The single free-text entry point into the engine is the engine's free-text operation; the active project is engine-side session state whose default identity is shared with the console. | User decision log, user 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: Another program can open one session with the engine and deliver several user turns into it, and every delivered turn is answered inside that same session rather than as an unrelated one-off request.
- **FR-2**: The answer to a later turn is produced in the context of the session's earlier turns and of the project the session has selected, without the driving program resending the earlier dialogue.
- **FR-3**: Every turn the session answered is recorded in the session's dialogue in the order it happened, and that dialogue can be read back afterwards.
- **FR-4**: A session outlives one run of the driving program: a later run that presents the same session identity reads the recorded dialogue and continues the conversation in it.
- **FR-5**: While a turn is being answered, the part of the answer already produced becomes readable to the driving program before the answer is complete, and each further part becomes readable as it is produced.
- **FR-6**: The parts read while one answer was being produced, taken in order and joined, equal the finished answer: no part already made readable is retracted, lost or repeated.
- **FR-7**: The end of an answer is observable to the driving program and states which of three things happened: the answer finished, the turn was interrupted, or the turn failed.
- **FR-8**: A turn in progress can be interrupted by the driving program; the interruption promptly stops further production, the recorded dialogue marks that turn as interrupted, and the session remains usable for the next turn.
- **FR-9**: When the model cannot be reached or returns an unusable answer, the turn ends with a failure the driving program can read, the session stays open, and the next turn is answered without the program starting a new session.
- **FR-10**: While one turn is in progress the session accepts no second user turn: a turn delivered meanwhile is refused with a stated reason, the answer in progress is unaffected, and the session accepts the next turn once that answer has ended.
- **FR-11**: A turn whose text spans many lines and several thousand characters is delivered to the agent exactly as the driving program sent it, with no truncation, rewriting or length limit.
- **FR-12**: Every operation the engine already offered outside the interactive session — submitting a free-text request, reading a task's state, recording a person's decision — keeps producing the same observable outcome.

## User Stories

- As the owner I want the answer to start appearing while it is still being written so that I am not staring at nothing while the engine works.
- As the owner I want to stop an answer that is going the wrong way and continue the conversation so that a bad answer costs me one answer, not the whole session.
- As the owner I want the session to remember what we already discussed so that I do not repeat myself on every message.
- As the driving program I want one session that survives many turns and reports its answer as it happens so that an interactive environment can be built on it instead of a wrapper around one-shot requests.

## Acceptance Criteria

- **AC-1**: In one session the driving program delivers a first turn and then a second, and the second answer reflects the first turn although the program never resent it.
- **AC-2**: The driving program is closed and a later run presents the same session identity; the earlier dialogue is readable and a new turn is answered in that same context.
- **AC-3**: After several turns the recorded dialogue of the session lists those turns in the order they happened, each with its own text.
- **AC-4**: For an answer longer than a screen, the beginning of the answer is readable before the answer is complete.
- **AC-5**: The parts read while the answer was being produced, joined, match the finished answer exactly, with no missing and no repeated text.
- **AC-6**: At the end of a turn the driving program can tell whether the answer finished, was interrupted or failed.
- **AC-7**: An answer in progress is interrupted, the answer stops growing, the turn is recorded as interrupted, and the following turn in the same session is answered.
- **AC-8**: With the model unreachable, the turn ends with a readable statement of what happened, the session stays open, and a later turn is answered once the model is reachable again without a new session.
- **AC-9**: A second turn delivered while the first answer is still being produced is refused with a stated reason, the first answer continues unchanged, and the second turn is answered when delivered again after the first has ended.
- **AC-10**: A request of several thousand characters across several lines reaches the agent unaltered: the answer quotes it back exactly and no part of it is lost.
- **AC-11**: Operations used outside the interactive session produce the same outcomes as before this change, and the change adds no interference with them.

## Work Packages

### 1. One session across many turns
- Another program can open one session with the engine and deliver several user turns into it, and every delivered turn is answered inside that same session rather than as an unrelated one-off request.
- The answer to a later turn is produced in the context of the session's earlier turns and of the project the session has selected, without the driving program resending the earlier dialogue.
- Every turn the session answered is recorded in the session's dialogue in the order it happened, and that dialogue can be read back afterwards.
- A session outlives one run of the driving program: a later run that presents the same session identity reads the recorded dialogue and continues the conversation in it.
- In one session the driving program delivers a first turn and then a second, and the second answer reflects the first turn although the program never resent it.
- The driving program is closed and a later run presents the same session identity; the earlier dialogue is readable and a new turn is answered in that same context.
- After several turns the recorded dialogue of the session lists those turns in the order they happened, each with its own text.

### 2. An answer readable while it is produced
- While a turn is being answered, the part of the answer already produced becomes readable to the driving program before the answer is complete, and each further part becomes readable as it is produced.
- The parts read while one answer was being produced, taken in order and joined, equal the finished answer: no part already made readable is retracted, lost or repeated.
- The end of an answer is observable to the driving program and states which of three things happened: the answer finished, the turn was interrupted, or the turn failed.
- For an answer longer than a screen, the beginning of the answer is readable before the answer is complete.
- The parts read while the answer was being produced, joined, match the finished answer exactly, with no missing and no repeated text.
- At the end of a turn the driving program can tell whether the answer finished, was interrupted or failed.

### 3. Interruption, failure and one turn at a time
- A turn in progress can be interrupted by the driving program; the interruption promptly stops further production, the recorded dialogue marks that turn as interrupted, and the session remains usable for the next turn.
- When the model cannot be reached or returns an unusable answer, the turn ends with a failure the driving program can read, the session stays open, and the next turn is answered without the program starting a new session.
- While one turn is in progress the session accepts no second user turn: a turn delivered meanwhile is refused with a stated reason, the answer in progress is unaffected, and the session accepts the next turn once that answer has ended.
- An answer in progress is interrupted, the answer stops growing, the turn is recorded as interrupted, and the following turn in the same session is answered.
- With the model unreachable, the turn ends with a readable statement of what happened, the session stays open, and a later turn is answered once the model is reachable again without a new session.
- A second turn delivered while the first answer is still being produced is refused with a stated reason, the first answer continues unchanged, and the second turn is answered when delivered again after the first has ended.

### 4. Faithful input and unchanged existing behaviour
- A turn whose text spans many lines and several thousand characters is delivered to the agent exactly as the driving program sent it, with no truncation, rewriting or length limit.
- Every operation the engine already offered outside the interactive session — submitting a free-text request, reading a task's state, recording a person's decision — keeps producing the same observable outcome.
- A request of several thousand characters across several lines reaches the agent unaltered: the answer quotes it back exactly and no part of it is lost.
- Operations used outside the interactive session produce the same outcomes as before this change, and the change adds no interference with them.

## Scope Boundaries

- One session that another program opens and drives through many user turns, each turn answered inside that session.
- An answer that becomes readable in parts while it is still being produced, instead of only once complete.
- An observable end of an answer that distinguishes a normal finish, an interruption and a failure.
- Interrupting an answer that is in progress while keeping the session usable afterwards.
- A turn that fails because the model is unreachable or unusable ending with a stated failure while the session stays open.
- At most one turn in progress per session, with a stated answer to a turn delivered meanwhile.
- Delivering a multi-line, several-thousand-character request to the agent unaltered.
- The session's dialogue recorded turn by turn, readable afterwards, and continued by a later run of the driving program in the same session.
- Non-interactive engine operations keeping their existing observable behaviour.
- Terminal rendering, screen composition, keyboard and cursor handling, markdown display, diff display and in-interface confirmation of changes — these belong to the client.
- Turning individual agent actions and file changes into something a client displays; this task covers the answer of a turn only.
- Any change to the interactive terminal experience, and any release, version or publication step.
- Moving model access, the sandbox, independent QA, review or release approval out of the engine.
- Serving sessions over a network to several remote or unauthenticated users.
- Changing the observable behaviour of the engine's existing non-interactive operations.

## Risks

- The model service in use may hold the answer until it is complete, in which case progressive readability cannot be achieved whatever the engine does; this must be confirmed against the service the project uses before the work starts.
- An interrupted turn may be recorded only partially, leaving the dialogue inconsistent; the recorded dialogue must still read as one ordered conversation.
- A live turn may compete with the engine's unattended progress on the same project, so an open session must not stall unrelated work.
- An interruption may leave a model call producing output nobody reads, which could corrupt the next turn.
- The reference product's exact behaviour for an interrupted answer and for a message typed while it is working was not described by the owner; a wrong choice here would repeat the failure that produced a product the owner did not want.
- The terminal experience is not part of this task, so a successful result proves only that the engine can play out the session; it does not prove the owner sees an interactive environment until that experience is delivered against it.
- A slow or throttled model service could make the first readable part arrive almost at the end of the answer, satisfying the letter of the requirements but not the owner's goal of a live dialogue.

## Open Questions

- The owner named a reference product but did not describe how it behaves for an interrupted answer or for a message typed while it is working. This specification decides the engine side — an interrupted turn is marked as interrupted and kept, and a turn delivered meanwhile is refused and delivered again after the current answer ends. The reference behaviour should be confirmed by research or one owner clarification, because a different expectation would change this part of the specification.

## Assumptions

- A turn delivered while another is in progress is refused rather than held by the engine; the driving program keeps the owner's next message and delivers it once the current answer has ended, which is what makes the live dialogue possible.
- The default session identity is the one already shared with the engine's own console, so a project chosen in either place is the project the session answers for.
- Recording an interrupted turn keeps the part of the answer already made readable, so the next turn starts from what the owner actually saw.
- The conversation history, its size and its management remain the engine's own concern; the driving program does not decide how much of the past the agent sees.
- Similarity to the reference product means the described behaviour — progressive answer, interruption, continued context — not a reproduction of another product's screen or wording.
- Only the engine side of the interactive session is delivered here; the terminal experience is delivered against this behaviour afterwards, and the engine version is published by the normal release process rather than by this task.

## Related Documents

- docs/engine-behaviour.md
- docs/program/decisions.md
- docs/program/state.md
- PLAN.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification of the engine side of the interactive session: one session across many turns, an answer readable while it is produced, interruption, failure resilience and unchanged non-interactive behaviour.
- 1.0.1 — grouped requirements and acceptance into named work packages with integer indices.
- 1.0.2 — every work package carries a title, the reference product is referred to only as the product the owner named, and no provider, command, path or other technical detail remains in the requirement-bearing sections.
- 1.0.3 — removed the remaining implementation wording from the constraints, the non-goals and the risks; the engine side now stands on its own in behavioural terms only.
