# Task Spec: Stream one interactive session's work from the engine as ordered events

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stream one interactive session's work from the engine as ordered events |
| Project | — |
| Task | `20261201123012_stream-one-interactive-session-s-work-fr` |
| Plan | `20261201121303_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T12:30:12+00:00 |
| Source | Plan `20261201121303_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine answers a request with one finished reply. Nothing exists for a terminal client to attach to: no work is visible while it runs, the steps the agent takes are invisible, a running request cannot be stopped, and a stopped request has no distinguished outcome. Without a long-lived session that streams one request's work in order, the client can only ever display a completed answer and can never become an interactive agent environment.

**Outcome:** The engine offers a long-lived interactive session bound to one project. A caller opens it, sends a message, and receives that request's work while it happens: assistant text arriving in pieces before the request ends, every step the agent takes with what it acted on and whether it succeeded, and exactly one terminal outcome — completed, failed or interrupted. A running request can be interrupted, and the caller gets an interrupted outcome with nothing completed or failed after it, keeps the work produced so far, and continues the same session afterwards. Behaviour scripts already rely on is unchanged.

## Product Intent

Forgel Code must become a real interactive agent environment over the Forgel engine at the Claude Code 20/80 level, not a console wrapper around one ask-answer flow (D-008, D-009). The client is a thin UI; model access, isolated execution, independent quality checks, review and release approval stay in the engine (D-002, D-012), and the engine may change in this release where the client cannot deliver the behaviour alone (D-017). This task is the engine half of that contract: a live session that streams one request's work, so the client can show dialogue, actions, diffs and interruption instead of a single finished reply.

## User Experience

The owner works inside one continuous session on a project. While the agent answers, the answer appears piece by piece and the owner reads, scrolls and keeps typing; the owner sees each step the agent takes — what it acted on and whether it worked — in the order it happened, and can stop a request that is going the wrong way. A stopped request is clearly a stopped request, not a finished one, and its partial answer stays on screen. Anything that goes wrong leaves the session open with an explanation and the next step, and the same conversation can be continued afterwards.

## Roadmap

—

## Goals

- Give the engine a long-lived interactive session for one project that a caller keeps open across requests.
- Deliver a running request's work as it happens: assistant text in pieces, every step with what it acted on and whether it succeeded, and one terminal outcome.
- Make a running request interruptible with an interrupted outcome that is unmistakably different from completed and failed.
- Keep the session usable and continuous after completion, failure or interruption, with earlier dialogue as context.
- Preserve the behaviour scripts already rely on.

## Non-Goals

- The terminal client's screen, keyboard editing, Markdown rendering, diff display and in-session confirmation — those belong to the client side and are not changed here.
- Extending or repairing the engine's old built-in chat mode; the separate client replaces it (D-003).
- Moving model access, isolated execution, independent quality checks, review or release approval out of the engine (D-002).
- Pixel-level imitation of another product's screen.
- Remote, multi-user or shared sessions, themes and plugin panes.
- Assigning, promising or writing any version or tag.
- Reintroducing the cancelled machine-readable-failures work or any requirement outside the owner's feature document (D-015).

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine; it does not call the model, read project content or run checks. Model access, isolated execution, independent quality checks, review and release approval stay in the engine. | D-002, user 2026-11-16 18:31 |
| — | The engine keeps its non-interactive command surface; the separate client replaces the interactive chat mode. | D-003, user 2026-11-16 18:31 |
| — | Every client-facing operation is a parameterized command with an optional single structured object on its output; free text enters through one dedicated engine entry point, and the active project is engine-side session state. | D-007, user 2026-11-16 18:34 |
| — | Forgel Code must be reworked into a full interactive agent environment like Claude Code; the existing one-stream console utility is explicitly rejected. | D-008, owner statement recorded in the feature document |
| — | The 20/80 requirement means a real slice of Claude Code functionality, not the roughly one percent delivered by earlier iterations. | D-009, owner statement recorded in the feature document |
| — | The client must provide non-linear I/O, keyboard handling such as arrows, no limit on input length, and Markdown highlighting in replies. | D-010, owner statement recorded in the feature document |
| — | The dialog must show tool calls and actions, diffs, Markdown-rendered replies and context history, and must not be a single-threaded input-output loop. | D-011, owner statement recorded in the feature document |
| — | Forgel Code is a thin UI client over the engine, and the chat mode is what gets replaced. | D-012, owner statement recorded in the feature document |
| — | The previously invented machine-readable-failures requirement is cancelled; the existing feature document is the source of truth. | D-015, owner statements recorded in the feature document |
| — | The blocked Forgel Code release must be replanned into ordered, independently verifiable tasks rather than left as one oversized task. | D-016, owner requests recorded in the feature document |
| — | The Forgel engine may be changed in this release where that is required to deliver the Claude Code-level environment. | D-017, owner statement recorded in the feature document |

## Functional Requirements

- **FR-1**: Opening a session binds it to exactly one project for its whole lifetime, and every request made in it works on that project.
- **FR-2**: A session stays open across requests, so several requests run in it one after another without opening it again.
- **FR-3**: A session's work reaches only the caller that opened it, and two sessions for different projects never mix their work.
- **FR-4**: The work of a running request is observable before it ends: assistant text and the steps the agent takes reach the caller while the request is still running, not only after it terminates.
- **FR-5**: Assistant text reaches the caller in pieces while the request runs, so part of the answer is visible before it ends.
- **FR-6**: A long answer is delivered progressively and in full; no fixed size limit truncates it.
- **FR-7**: Every step the agent takes during a request is reported as its own event while the request runs, naming what it acted on and whether it succeeded or failed.
- **FR-8**: The pieces of one request keep their production order, and the text assembled from them equals the answer the agent produced, with nothing duplicated or lost.
- **FR-9**: Assistant text and the agent's steps form one stream whose order matches the order in which the work really happened.
- **FR-10**: Every request ends with exactly one terminal outcome — completed, failed or interrupted — and that outcome is the last thing the request produces.
- **FR-11**: A step that fails is reported as failed with a reason, and when that failure ends the request the terminal outcome is failed and carries the reason.
- **FR-12**: A running request can be interrupted by its own caller, and interruption stops its further work instead of letting it run to completion.
- **FR-13**: An interrupted request produces exactly one interrupted outcome, distinguishable from completed and failed, and no completed or failed outcome follows it.
- **FR-14**: Work produced before an interruption remains available to the caller and is marked as belonging to an interrupted request.
- **FR-15**: Messages exchanged in a session are the context of later requests in the same session, including messages from before an interruption or a failure, and after an interruption the same session accepts the next message.
- **FR-16**: When the work cannot continue — no answer is produced, the answer is refused, it takes too long, or it cannot be used — the request ends as failed with what happened and the next step, and the session stays open.
- **FR-17**: A message sent while a request is running is accepted into the same session and starts as its own request after the running request's terminal outcome; it is never silently dropped or merged into the running one.
- **FR-18**: Behaviour that scripts already rely on keeps working: an operation that worked before this change behaves the same afterwards.
- **FR-19**: The engine's user-facing text states that a live interactive session exists and what a caller can expect from it: work visible while it runs, the agent's steps with what they acted on and whether they succeeded, a request that can be interrupted with its own outcome, and a session that can be continued.

## User Stories

- As the owner, I want the engine to hand out a request's work while it runs, so that my terminal session shows the agent acting instead of freezing until one finished answer appears.
- As the owner, I want to see every step the agent takes with what it acted on and whether it worked, so that I can follow and judge the work without examining the project myself.
- As the owner, I want to stop a request that is going the wrong way and see clearly that it was stopped, so that I can correct course and continue the same conversation.

## Acceptance Criteria

- **AC-1**: Requests made in a session work on that session's project, and no work of the session is attributed to a different project.
- **AC-2**: Two requests run one after another in the same session without opening it again, and each ends with its own terminal outcome.
- **AC-3**: Work of a session is delivered only to the caller that opened it; a second session never receives it.
- **AC-4**: During a request that produces visible work, the caller receives assistant text and at least one reported step before the request's terminal outcome.
- **AC-5**: For an answer long enough to be produced over time, the caller observes at least two separate pieces of assistant text before the terminal outcome.
- **AC-6**: An answer of several thousand characters arrives in full through incremental delivery, with nothing truncated.
- **AC-7**: Each step the agent performs during a request arrives as its own event naming the thing it acted on and whether it succeeded.
- **AC-8**: The pieces of one request, assembled in their arrival order, reproduce the agent's answer with the same content and order, and nothing is duplicated or missing.
- **AC-9**: The order in which assistant text and the agent's steps arrive equals the order in which the agent actually worked.
- **AC-10**: Every request produces exactly one terminal outcome, no work of that request arrives after it, and the outcome is one of completed, failed or interrupted.
- **AC-11**: A step that fails is reported as failed with a reason, and when the agent stops because of it the terminal outcome is failed and carries that reason.
- **AC-12**: Interrupting a request while it still produces work ends it without the remaining work finishing, and no further text or steps of that request arrive afterwards.
- **AC-13**: An interrupted request yields exactly one interrupted outcome, clearly different from completed and failed, and no completed or failed outcome follows it.
- **AC-14**: Work produced before the interruption remains available and is marked as belonging to the interrupted request.
- **AC-15**: After an interruption a new message in the same session is answered, and the earlier dialogue is used as its context.
- **AC-16**: A later request in the same session is answered with that session's earlier messages as context, including messages from before an interruption or a failure.
- **AC-17**: When the work cannot continue, the request ends as failed with what happened and the next step, and the session still accepts the next message.
- **AC-18**: A message sent while a request is running is accepted and answered as its own request after that request's terminal outcome.
- **AC-19**: An operation scripts relied on before the change behaves the same afterwards.
- **AC-20**: The user-facing text describes the live session, incremental replies, the agent's steps with what they acted on and whether they succeeded, interruption with its own outcome, and continuation of the same session; this is judged by reading the text.

## Work Packages

### 1. A live session bound to one project
- Opening a session binds it to exactly one project for its whole lifetime, and every request made in it works on that project.
- A session stays open across requests, so several requests run in it one after another without opening it again.
- A session's work reaches only the caller that opened it, and two sessions for different projects never mix their work.
- Requests made in a session work on that session's project, and no work of the session is attributed to a different project.
- Two requests run one after another in the same session without opening it again, and each ends with its own terminal outcome.
- Work of a session is delivered only to the caller that opened it; a second session never receives it.

### 2. Work visible while the request runs
- The work of a running request is observable before it ends: assistant text and the steps the agent takes reach the caller while the request is still running, not only after it terminates.
- Assistant text reaches the caller in pieces while the request runs, so part of the answer is visible before it ends.
- A long answer is delivered progressively and in full; no fixed size limit truncates it.
- Every step the agent takes during a request is reported as its own event while the request runs, naming what it acted on and whether it succeeded or failed.
- During a request that produces visible work, the caller receives assistant text and at least one reported step before the request's terminal outcome.
- For an answer long enough to be produced over time, the caller observes at least two separate pieces of assistant text before the terminal outcome.
- An answer of several thousand characters arrives in full through incremental delivery, with nothing truncated.
- Each step the agent performs during a request arrives as its own event naming the thing it acted on and whether it succeeded.

### 3. Consistent order and one terminal outcome
- The pieces of one request keep their production order, and the text assembled from them equals the answer the agent produced, with nothing duplicated or lost.
- Assistant text and the agent's steps form one stream whose order matches the order in which the work really happened.
- Every request ends with exactly one terminal outcome — completed, failed or interrupted — and that outcome is the last thing the request produces.
- A step that fails is reported as failed with a reason, and when that failure ends the request the terminal outcome is failed and carries the reason.
- The pieces of one request, assembled in their arrival order, reproduce the agent's answer with the same content and order, and nothing is duplicated or missing.
- The order in which assistant text and the agent's steps arrive equals the order in which the agent actually worked.
- Every request produces exactly one terminal outcome, no work of that request arrives after it, and the outcome is one of completed, failed or interrupted.
- A step that fails is reported as failed with a reason, and when the agent stops because of it the terminal outcome is failed and carries that reason.

### 4. Interrupting a running request
- A running request can be interrupted by its own caller, and interruption stops its further work instead of letting it run to completion.
- An interrupted request produces exactly one interrupted outcome, distinguishable from completed and failed, and no completed or failed outcome follows it.
- Work produced before an interruption remains available to the caller and is marked as belonging to an interrupted request.
- Interrupting a request while it still produces work ends it without the remaining work finishing, and no further text or steps of that request arrive afterwards.
- An interrupted request yields exactly one interrupted outcome, clearly different from completed and failed, and no completed or failed outcome follows it.
- Work produced before the interruption remains available and is marked as belonging to the interrupted request.

### 5. A session that survives failure and interruption and carries its context
- Messages exchanged in a session are the context of later requests in the same session, including messages from before an interruption or a failure, and after an interruption the same session accepts the next message.
- When the work cannot continue — no answer is produced, the answer is refused, it takes too long, or it cannot be used — the request ends as failed with what happened and the next step, and the session stays open.
- A message sent while a request is running is accepted into the same session and starts as its own request after the running request's terminal outcome; it is never silently dropped or merged into the running one.
- After an interruption a new message in the same session is answered, and the earlier dialogue is used as its context.
- A later request in the same session is answered with that session's earlier messages as context, including messages from before an interruption or a failure.
- When the work cannot continue, the request ends as failed with what happened and the next step, and the session still accepts the next message.
- A message sent while a request is running is accepted and answered as its own request after that request's terminal outcome.

### 6. Scripts keep working and the behaviour is stated for the user
- Behaviour that scripts already rely on keeps working: an operation that worked before this change behaves the same afterwards.
- The engine's user-facing text states that a live interactive session exists and what a caller can expect from it: work visible while it runs, the agent's steps with what they acted on and whether they succeeded, a request that can be interrupted with its own outcome, and a session that can be continued.
- An operation scripts relied on before the change behaves the same afterwards.
- The user-facing text describes the live session, incremental replies, the agent's steps with what they acted on and whether they succeeded, interruption with its own outcome, and continuation of the same session; this is judged by reading the text.

## Scope Boundaries

- A long-lived interactive session in the engine, bound to one project, that a caller keeps open across several requests.
- Delivery of a running request's work while it runs: assistant text in pieces and each step as it occurs.
- A single terminal outcome per request: completed, failed or interrupted, each distinguishable.
- Interruption of a running request with a bounded stop of its work and an interrupted outcome.
- Continuation of the same session after completion, failure or interruption, with earlier messages as context.
- Failure reporting that keeps the session open and states what happened and what to do next.
- Preserving the behaviour scripts already rely on.
- User-facing text describing the live session, judged by reading it.
- The terminal client's screen, keyboard editing, Markdown rendering, diff display and in-session confirmation — those belong to the client side and are not changed here.
- Extending or repairing the engine's old built-in chat mode; the separate client replaces it (D-003).
- Moving model access, isolated execution, independent quality checks, review or release approval out of the engine (D-002).
- Pixel-level imitation of another product's screen.
- Remote, multi-user or shared sessions, themes and plugin panes.
- Assigning, promising or writing any version or tag.
- Reintroducing the cancelled machine-readable-failures work or any requirement outside the owner's feature document (D-015).

## Risks

- The central risk is a session that is live only in name: text arriving all at once, or steps appearing only after the request ends. Acceptance explicitly requires work to arrive before the terminal outcome.
- An answer source that holds its answer back until it is complete limits how finely text can be split; a long answer must still reach the caller in more than one piece before the outcome.
- Interruption may depend on work that ignores a polite stop; a weakly bounded stop would leave the request running or count a finished request as interrupted.
- Ordering can race when text and the agent's steps are produced at the same time, yielding a stream that does not match the real order of work.
- Very long answers, many steps and large messages can degrade the session until it becomes unusable.
- Changing how the engine carries out work can break behaviour scripts already rely on.
- Live behaviour is hard to judge from a large change; past judgements failed because the material was too big to examine, so the evidence must stay small and concrete.
- Work on the separate terminal client is outside this task; if the delivered session is unusable by that client, the milestone goal is still missed even when this task passes.

## Open Questions

- None.

## Assumptions

- A session is the unit of continuity: several requests share one session and its dialogue.
- A step is any action the agent performs while carrying out a request, each naming what it acted on and whether it succeeded.
- Following the owner's recorded behaviour, a message typed while the agent works is accepted and starts after the current request's terminal outcome rather than being refused.
- Following the owner's recorded behaviour, an interrupted answer stays in the session marked interrupted, and the session continues in the same context.
- A terminal outcome is delivered once and is the last thing a request produces.
- Interruption comes only from the session's own caller.
- Where an answer arrives complete rather than in pieces, text is still released in pieces as it becomes known, so a long answer reaches the caller in more than one piece before the outcome.
- Obtaining answers is behaviour the engine already performs and already retries and reports; this task adds no new outside interface to it, so no new outside dependency is introduced.
- Behaviour that scripts relied on before this change is valuable to them and is preserved even where the live session gains new behaviour beside it.

## Related Documents

- PLAN.md
- docs/engine-behaviour.md

## Revision History

- 1.0.0 — first specification of the engine-side live interactive session for the replanned Forgel Code release.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each, and removed implementation detail from every behavioural field.
- 1.2.0 — gave every work package an explicit title.
- 1.3.0 — corrected work package indices so that no requirement index falls outside the requirement list.
- 1.4.0 — assigned every requirement index to exactly one work package so that no index is repeated.
- 1.5.0 — restated project binding and step reporting in plain product wording so that no behavioural field carries implementation detail.
- 1.6.0 — removed the answer source from the external dependencies: obtaining answers is behaviour the engine already performs and the task adds no new outside interface to it, so no dependency with an unestablished contract is declared.
- 1.7.0 — restored the work package grouping so that every requirement and acceptance index appears in exactly one titled package of at most four acceptance criteria, stated the failure condition in plain product wording, and limited related documents to material this repository can be read against.
