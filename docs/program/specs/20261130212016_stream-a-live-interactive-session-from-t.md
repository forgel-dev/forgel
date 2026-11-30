# Task Spec: Stream a live interactive session from the engine

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stream a live interactive session from the engine |
| Project | — |
| Task | `20261130212016_stream-a-live-interactive-session-from-t` |
| Plan | `20261130205813_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T21:20:16+00:00 |
| Source | Plan `20261130205813_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine can only answer a request with one final reply: everything the agent does while working — the answer being written, the actions it performs, the files it changes, the task and release state it moves — is invisible until the whole run has finished. A terminal client that should behave like an interactive agent environment cannot be built on that contract, because there is nothing to display while the agent works, nothing to interrupt, and no way to show actions and file changes in the session. The engine must publish the progress of a live session as it happens.

**Outcome:** The engine can serve one live session with the agent in which a separate program observes, as they happen, the pieces of the answer while it is being written, every action the agent performs with the arguments supplied and the result received, every file change with what was added and removed, and every task and release state transition the session causes; the session is ordered, attributable, terminable by exactly one terminal outcome, interruptible, reports its own failures instead of closing silently, and does not change what the agent does or what answer it reaches.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, comparable to the reference interactive agent client named in the milestone goal, rather than a linear ask-answer console utility. A live session report from the engine is the precondition: without it the client can show only a final answer and no agent work, no actions, no diffs and no interruption. Only the client's product is being rebuilt, but the engine must first publish the live session progress the client renders.

## User Experience

Indirectly, through the client: the owner asks something, sees the answer appear while it is still being written, sees each action the agent performs and each file it changes with the added and removed content, sees task and release state move, can scroll and keep typing while the answer is in progress, can interrupt it, and keeps the session open with an explained reason when the model or an action fails — instead of waiting at a prompt for a single reply to land.

## Roadmap

—

## Goals

- Make the engine able to serve a live agent session whose progress a separate program observes while the work happens.
- Deliver the answer incrementally, with the assembled text equal to the final answer.
- Expose every action the agent performs with the capability used, its arguments and its result, in order, including failing actions.
- Expose every file change with added and removed content distinguishable.
- Expose task and release state transitions caused by the session.
- Guarantee ordering, attribution, a single terminal outcome, interruptibility and in-session failure reporting.
- Preserve the engine's existing behaviour, output and agent work exactly.

## Non-Goals

- Building the terminal client itself — its keyboard input layer, screen composition, marked-up reply rendering, diff presentation and session history — which belongs to the client repository and is not part of this task
- Changing what the agent decides, which actions it chooses, its prompts, its isolation, independent QA, review or acceptance policy
- Changing which completion service is used, how work is routed to it, cost accounting, budgets or limits policy
- Removing, replacing or modifying the engine's existing interactive modes or any other existing entry point
- Adding new agent capabilities, capabilities the agent can invoke, endpoints or user-facing operations
- Changing task, release or deploy policy, version assignment, tagging or publication
- Turning live progress into a user-facing feature of the engine's own interactive interfaces; only the progress a separate program observes is in scope
- Adding any automated check that reads a documentation file

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The interactive client lives in a separate public repository in the same organization as the engine; model access, isolation, independent QA, review and release approval stay in the engine, and the client only calls the engine's parameterized operations. | D-001, D-002 — user decisions log, 2026-11-16 |
| — | The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode, which is removed only later, in order: engine-side machine-readable operations first, then the client, then removal. | D-003, D-006 — user decisions log, 2026-11-16 |
| — | There is one free-text engine entry point and every client-facing operation is a parameterized command; this task precedes the client and must not change that surface beyond adding the live session capability. | D-007 — user decisions log, 2026-11-16 |
| — | The engine is not re-released without need; only the client is rebuilt for the interactive experience. | Recorded request: Forgel Code: interactive agent environment with Claude Code-level functionality (scope boundaries) |

## Functional Requirements

- **FR-1**: The engine can serve one live session in which the agent works on a request, and a program running separately from the engine observes that work while it happens — from before the first action until after the last — instead of receiving only a final reply once the work is over.
- **FR-2**: The answer the agent writes becomes observable in pieces while it is still being written; the pieces received for one answer, joined in arrival order, equal the final answer recorded for that request, with nothing missing, duplicated or reordered.
- **FR-3**: A piece of the answer becomes observable as soon as the agent produces it, without waiting for the next piece or for the end of the answer.
- **FR-4**: The session reports the completion of the answer as a distinct moment, distinguishable from the report that the session itself has ended.
- **FR-5**: Every action the agent performs during the session is reported with the capability used, the arguments supplied and the result received, in the order the actions were performed.
- **FR-6**: An action that fails is reported with its failure, and the session keeps reporting the progress the agent makes afterwards.
- **FR-7**: Every change the agent makes to a file during the session is reported with the file's identity and with the content added and the content removed shown so that the two are distinguishable.
- **FR-8**: Every task state transition the session causes — a task created, advanced, reaching review, accepted, reworked or failed — is reported as it happens, and a transition that did not happen is never reported.
- **FR-9**: Every release state transition the session causes is reported as it happens; a session that causes none reports none.
- **FR-10**: Reports of one session arrive in the order the underlying activity happened, a consumer can establish that the order carries no omission and no repetition, every report is attributable to the session that produced it, and reports of two sessions running at the same time are never mixed into each other.
- **FR-11**: Each live session ends with exactly one terminal report stating one of finished, failed or interrupted, and no report of that session arrives after it.
- **FR-12**: A running live session can be interrupted by the consumer while the agent is still working; afterwards the agent performs no further work for that session, the session ends with the interrupted outcome, and no further report of it arrives.
- **FR-13**: A failure inside the session — the model cannot be reached, the model reply cannot be used, an action failure ends the session, or the engine refuses the work — is reported within the session with its reason, and the session ends with the failed outcome rather than closing silently, leaving the consumer waiting, or losing the reason.
- **FR-14**: The engine's operations that are not live sessions keep their current behaviour and their current output, including the single final answer, so an existing consumer is unaffected by the added live session.
- **FR-15**: For the same request the agent performs the same actions and reaches the same final answer as before live sessions existed, and that final answer remains obtainable.
- **FR-16**: A session whose answer is very long and whose run contains many actions completes with the whole answer text and with every action, file change and state transition reported, with no truncation of answer text, action arguments, action results or file change content.

## User Stories

- As the owner of Forgel Code, I want the engine to report the agent's answer while it is still being written, so that the client can show a live conversation instead of a prompt that blocks until one reply lands.
- As the owner of Forgel Code, I want the engine to report each action the agent performs and each file it changes with added and removed content, so that I can see what the agent is doing and confirm file changes inside the session.
- As the owner of Forgel Code, I want the engine to report task and release state transitions and to end every session with exactly one outcome, so that the client can show progress and a clear end state instead of guessing.
- As the owner, I want to interrupt a running session and to be told why a session failed, so that a failure in the model or in an action does not leave me waiting at an open prompt.
- As a maintainer of the engine, I want the live session to leave existing behaviour and the agent's own work unchanged, so that the current interfaces and their results are not put at risk.

## Acceptance Criteria

- **AC-1**: In a live session started for a request, the first piece of the answer is observable while the answer is still being produced, before any final reply exists.
- **AC-2**: The pieces observed for one answer, joined in arrival order, equal the final answer recorded for that request, with nothing missing, duplicated or reordered.
- **AC-3**: The completion of the answer is observed as a distinct moment before the report that the session has ended.
- **AC-4**: In a session in which the agent performs several actions, each action is observed with the capability used, its arguments and its result, in the order the actions were performed.
- **AC-5**: An action that fails is observed with its failure, and the session still reports the progress the agent makes afterwards.
- **AC-6**: A file the agent writes or edits is observed with the file's identity and with added and removed content that can be told apart.
- **AC-7**: A session that creates, advances, reviews, accepts, reworks or fails a task is observed reporting exactly those transitions, each as it happens, and no transition that did not happen.
- **AC-8**: A session that causes a release state transition is observed reporting it; a session that causes none is observed reporting no release transition.
- **AC-9**: Reports of one session are observed in the order the activity happened with no omission and no repetition, each attributable to its session, and two sessions running at the same time are observed without their reports being mixed.
- **AC-10**: Every session is observed ending with exactly one terminal report naming one of the three outcomes, and nothing of that session is observed after it.
- **AC-11**: A session interrupted while the agent is working is observed ending with the interrupted outcome, and the agent is observed performing no further work for that session afterwards.
- **AC-12**: A session in which the model cannot be reached is observed ending with the failed outcome carrying the reason, within the session, without the consumer waiting indefinitely and without the session closing silently.
- **AC-13**: The engine's non-live operations return the same results as before the change, and the checks that existed before it still pass unchanged.
- **AC-14**: For the same request the session reports the same sequence of actions as the behaviour before the change and the same final answer, and that final answer is still obtainable.
- **AC-15**: A session with a very long answer and many actions completes with the whole answer and with every action, file change and state transition reported, none truncated.

## Work Packages

### 1. Live session with an incremental answer
- The engine can serve one live session in which the agent works on a request, and a program running separately from the engine observes that work while it happens — from before the first action until after the last — instead of receiving only a final reply once the work is over.
- The answer the agent writes becomes observable in pieces while it is still being written; the pieces received for one answer, joined in arrival order, equal the final answer recorded for that request, with nothing missing, duplicated or reordered.
- A piece of the answer becomes observable as soon as the agent produces it, without waiting for the next piece or for the end of the answer.
- The session reports the completion of the answer as a distinct moment, distinguishable from the report that the session itself has ended.
- In a live session started for a request, the first piece of the answer is observable while the answer is still being produced, before any final reply exists.
- The pieces observed for one answer, joined in arrival order, equal the final answer recorded for that request, with nothing missing, duplicated or reordered.
- The completion of the answer is observed as a distinct moment before the report that the session has ended.

### 2. Visible agent actions and their results
- Every action the agent performs during the session is reported with the capability used, the arguments supplied and the result received, in the order the actions were performed.
- An action that fails is reported with its failure, and the session keeps reporting the progress the agent makes afterwards.
- In a session in which the agent performs several actions, each action is observed with the capability used, its arguments and its result, in the order the actions were performed.
- An action that fails is observed with its failure, and the session still reports the progress the agent makes afterwards.

### 3. File changes and state transitions
- Every change the agent makes to a file during the session is reported with the file's identity and with the content added and the content removed shown so that the two are distinguishable.
- Every task state transition the session causes — a task created, advanced, reaching review, accepted, reworked or failed — is reported as it happens, and a transition that did not happen is never reported.
- Every release state transition the session causes is reported as it happens; a session that causes none reports none.
- A file the agent writes or edits is observed with the file's identity and with added and removed content that can be told apart.
- A session that creates, advances, reviews, accepts, reworks or fails a task is observed reporting exactly those transitions, each as it happens, and no transition that did not happen.
- A session that causes a release state transition is observed reporting it; a session that causes none is observed reporting no release transition.

### 4. Ordering, attribution and isolation
- Reports of one session arrive in the order the underlying activity happened, a consumer can establish that the order carries no omission and no repetition, every report is attributable to the session that produced it, and reports of two sessions running at the same time are never mixed into each other.
- Reports of one session are observed in the order the activity happened with no omission and no repetition, each attributable to its session, and two sessions running at the same time are observed without their reports being mixed.

### 5. Terminal outcome and interruption
- Each live session ends with exactly one terminal report stating one of finished, failed or interrupted, and no report of that session arrives after it.
- A running live session can be interrupted by the consumer while the agent is still working; afterwards the agent performs no further work for that session, the session ends with the interrupted outcome, and no further report of it arrives.
- Every session is observed ending with exactly one terminal report naming one of the three outcomes, and nothing of that session is observed after it.
- A session interrupted while the agent is working is observed ending with the interrupted outcome, and the agent is observed performing no further work for that session afterwards.

### 6. Failure reported inside the session
- A failure inside the session — the model cannot be reached, the model reply cannot be used, an action failure ends the session, or the engine refuses the work — is reported within the session with its reason, and the session ends with the failed outcome rather than closing silently, leaving the consumer waiting, or losing the reason.
- A session in which the model cannot be reached is observed ending with the failed outcome carrying the reason, within the session, without the consumer waiting indefinitely and without the session closing silently.

### 7. Existing engine behaviour preserved
- The engine's operations that are not live sessions keep their current behaviour and their current output, including the single final answer, so an existing consumer is unaffected by the added live session.
- For the same request the agent performs the same actions and reaches the same final answer as before live sessions existed, and that final answer remains obtainable.
- The engine's non-live operations return the same results as before the change, and the checks that existed before it still pass unchanged.
- For the same request the session reports the same sequence of actions as the behaviour before the change and the same final answer, and that final answer is still obtainable.

### 8. Long answers and action-heavy sessions
- A session whose answer is very long and whose run contains many actions completes with the whole answer text and with every action, file change and state transition reported, with no truncation of answer text, action arguments, action results or file change content.
- A session with a very long answer and many actions completes with the whole answer and with every action, file change and state transition reported, none truncated.

## Scope Boundaries

- Serving one live agent session whose progress another program can follow while it happens
- Incremental assistant output: answer text observed as produced, with the assembled text matching the final answer
- Reporting every action the agent performs with the capability used, the arguments supplied and the result received, including failing actions
- Reporting file changes made by the agent with added and removed content distinguishable
- Reporting task state transitions caused by the session, in the order they happen
- Reporting release state transitions caused by the session
- Ordering and attribution guarantees for the reported progress, and independence between sessions running at the same time
- Exactly one terminal outcome per session: finished, failed or interrupted
- Interruption of a running session by the consumer
- Reporting in-session failures — the model unreachable, the model reply unusable, a session-ending action failure, an engine refusal — with a reason and the failed outcome
- Keeping the engine's existing non-live behaviour, output and agent work unchanged
- Coverage of long answers and action-heavy sessions without truncation
- Building the terminal client itself — its keyboard input layer, screen composition, marked-up reply rendering, diff presentation and session history — which belongs to the client repository and is not part of this task
- Changing what the agent decides, which actions it chooses, its prompts, its isolation, independent QA, review or acceptance policy
- Changing which completion service is used, how work is routed to it, cost accounting, budgets or limits policy
- Removing, replacing or modifying the engine's existing interactive modes or any other existing entry point
- Adding new agent capabilities, capabilities the agent can invoke, endpoints or user-facing operations
- Changing task, release or deploy policy, version assignment, tagging or publication
- Turning live progress into a user-facing feature of the engine's own interactive interfaces; only the progress a separate program observes is in scope
- Adding any automated check that reads a documentation file

## Risks

- The reference interactive agent client named in the milestone goal has no authoritative description available here: its capabilities are known only from the owner's enumeration in the recorded request — live non-serial dialog, terminal input with cursor movement and history, unlimited multiline paste, separate screen regions, inline action display, diffs confirmed inside the session, marked-up replies, saved context. Any capability outside that enumeration is a research gap; a smaller engine-side progress report must never be presented as parity with the reference product.
- Making each action observable as it happens may require the engine to change how it observes the agent's steps; reporting only after the fact would satisfy the letter of the requirement and destroy the live experience.
- Reporting the answer incrementally may change how the agent is asked, so it could reach a different answer than before; the requirement that actions and final answer stay identical is the guard and is the most likely to fail silently.
- The existing interactive modes and other entry points depend on the single-reply contract; touching that path can regress them, and such regressions are easy to miss if only the new path is exercised.
- Long answers and action-heavy runs accumulate unbounded report volume; a naive implementation can stall the agent on a slow consumer, which looks like a hang rather than a truncation.
- Interruption can race with work and with task and release transitions already in flight, producing either a report after the terminal outcome or a state change that never gets reported.
- Failure reporting is uneven today, with some failures surfacing as an unreadable model reply or a silent stop; if the live session inherits that, the client cannot tell the owner what to do next.
- File change content can contain sensitive values or be very large; reporting it in full may conflict with the engine's existing handling of sensitive data, and the resolution must not silently truncate what the client has to display.
- The engine's existing end-to-end scenario drives the current client; a change in the answer or in the flow can break that gate for reasons unrelated to the live session.
- Concurrent sessions invite cross-session leakage of reports; the isolation requirement is easy to state and easy to violate under retries or background work.
- The reference product's own confirmation and approval behaviour may differ from the engine's; the session must report the engine's real decision point rather than invent a parallel one.

## Open Questions

- The capabilities of the reference interactive agent client named in the milestone goal are not described by any authoritative source available here; the parity target is exactly the behaviour the owner enumerated — live non-serial dialog, terminal input with cursor movement and history, unlimited multiline paste, separate screen regions, inline action display, diffs confirmed inside the session, marked-up replies, saved context. A capability the owner expects beyond that enumeration remains an unresolved research gap for the release audit rather than a choice this task can settle.

## Assumptions

- One live session corresponds to one agent run on one request; a session is not a long-lived channel carrying several independent runs.
- Serving several sessions at the same time is acceptable but optional; where it happens, isolation between them is mandatory and the reporting guarantees are stated per session.
- Making the answer observable incrementally does not otherwise change how the agent reaches it, so cost and behaviour stay comparable.
- Interruption stops further work for the session; work already applied stays applied, because the interrupted outcome expresses the end state and an automatic rollback is not implied.
- A failure the agent recovers from is reported as progress, not as the terminal outcome; only the failure that ends the session sets the failed outcome.
- The final answer of a session remains obtainable after the session has ended, preserving what the engine offered before.
- Answer text, action arguments, action results and file change content are reported in full rather than shortened, because any size limit would conflict with the requirement that nothing is truncated.
- Where the engine already requires a human decision for a change, the session reports that a decision is awaited instead of deciding it.
- No new completion service, capability the agent can invoke, or agent behaviour is introduced; existing capabilities are reported, not extended.
- The progress is consumed by another program; how that program renders it is out of scope here.

## Related Documents

- PLAN.md
- AGENTS.md
- FORGEL.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification of the engine-side live session progress report.
- 1.1.0 — 2026-11-30 — Respec: removed implementation detail from every behavioural field and grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each.
- 1.2.0 — 2026-11-30 — Respec: every work package now carries an explicit title, so no package is left unnamed.
