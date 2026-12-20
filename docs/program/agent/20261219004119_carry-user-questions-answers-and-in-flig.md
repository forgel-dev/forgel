# Agent Run: Carry user questions, answers and in-flight interruption over the daemon API

- Task: `20261219004119_carry-user-questions-answers-and-in-flig`
- Status: `done`
- Repository: `main`
- Steps: 240
- Finished: 2026-12-20T06:19:25+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The parameterized `forgel questions` command remains a project-scoped engine command and is forwarded through the daemon's command passthrough so its client-visible behavior is unchanged; the new no-project unfiltered listing and per-question project label apply only to the documented daemon API `questions` operation served by the running daemon.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 240
- Estimated input tokens (all calls): 40772639
- Provider input/output tokens: 54594684 / 221612
- Provider cache hit/miss tokens: 54224000 / 370684
- Estimated prompt at the end: 124191 tokens
- State: not needed

## Specification (`docs/program/specs/20261219004119_carry-user-questions-answers-and-in-flig.md`)

# Task Spec: Carry user questions, answers and in-flight interruption over the daemon API

## Document Information

| Field | Value |
|-------|-------|
| Feature | Carry user questions, answers and in-flight interruption over the daemon API |
| Project | — |
| Task | `20261219004119_carry-user-questions-answers-and-in-flig` |
| Plan | `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-19T00:41:19+00:00 |
| Source | Plan `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine already records the decision questions agents put to the owner, the owner's answers, and the ability to stop a running request. Clients can reach those only by calling the engine's own command surface and reading its text output, so a client cannot present a pending question, answer or decline it, or cancel running work as part of the documented daemon API. Without that, no client — the existing interactive client, a future development kit, or a future messaging bot — can offer questions and interruption without depending on the engine's command surface.

**Outcome:** The daemon API carries the full agent question life-cycle and in-flight interruption of a request: every pending question is listed with its text, offered options and descriptions, single- or multi-select nature, project and always-available own-text answer; the owner can answer with one option, several options, own text, or a combination, or decline; the answer is validated, recorded once and delivered to the asking agent, which continues while the daemon keeps running; a running request can be interrupted at the next step boundary with its partial answer kept and its session preserved; questions, settlements and interruptions are announced on the real-time event stream and are confined to the caller's project scope; malformed, unknown or already settled operations return clear structured errors instead of failing obscurely; the operations carry the API's version and are described by the standalone API contract. Starting, stopping and checking the daemon remain engine operations outside the API, and existing client-visible behavior is preserved.

## Product Intent

Forgel should expose one stable, documented daemon API as the single surface every client builds on. An owner using any client must be able to see the agents' pending questions, answer them with options, several selections or own text, decline them, and stop running work without using the engine's command surface. The same contract must let a third-party client implement that behavior. The development kit, the client rewrite and the replacement messaging bot come later and build on this contract.

## User Experience

An owner using a client built on the daemon API sees the agents' pending questions as one ordered list: each question's text, the agent that asked it, its project, every offered option with its label and description, whether one or several answers are accepted, and the always-available own-text answer. The owner picks an option, several options, types an answer, combines choices with text, or declines; the question settles, the waiting agent continues, and the client is told the question stopped waiting. While work runs, the owner can interrupt the request in flight; it finishes at most the step already in progress, keeps the partial answer already shown, is marked interrupted in the conversation, and the session continues with the next message. The owner never types engine commands for any of this, and a third-party client author can build the same experience from the documented contract alone.

## Roadmap

—

## Goals

- Expose pending agent questions with complete content over the daemon API.
- Carry valid answers and declines to the asking agent exactly once and let the waiting work continue while the daemon keeps running.
- Expose interruption of an in-flight request while preserving partial output and session context.
- Keep question and interruption operations correctly scoped in explicit-project and no-project modes.
- Announce pending questions, settlements and interrupted outcomes on the real-time event stream.
- Return clear structured results and errors for malformed, unknown, stale and conflicting operations.
- Document these operations in the standalone daemon API contract.
- Preserve existing client-visible behavior and the engine's own start, stop and status operations.

## Non-Goals

- Changing the interactive client's screens, its question lists, its checkbox presentation or its move onto a development kit; that client is rewritten later.
- Delivering a development kit or a replacement messaging bot in this task.
- Removing the legacy built-in chat bot of the engine; that is separate work in the same release.
- Adding a web interface, unsolicited outbound notifications, a hook-based delivery mode or any further client surface.
- Adding question kinds beyond options, multi-select, free text and decline, or letting a client create an agent question on an agent's behalf.
- Turning staging, production or compliance approvals into agent questions.
- Changing which agents are allowed to ask the owner questions.
- Making pending file-change confirmations part of question answering, or interrupting them together with a request.
- Changing release planning, roadmap behavior, task scheduling, or the engine's own start, stop and status operations.
- Removing the existing parameterized engine operations while current clients still use them.
- Verifying the whole daemon API contract through a real client experience; the full release verification covers that separately.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-044: A universal agent question mechanism with options plus a free-text answer, several questions as a list, and access granted only to agents that need it. | User decision log, D-044 |
| — | D-045: Questions are rendered as options with choose-or-type-your-own, like the reference terminal agent. | User decision log, D-045 |
| — | D-046: A separate multi-select variant with a checkbox presentation and a free-text form is required. | User decision log, D-046 |
| — | D-047: Exactly two project modes — an explicitly set project where only its messages are shown and everything is attributed to it, or no project where every daemon message is shown unfiltered. | User decision log, D-047 |
| — | D-052: Project inheritance from the daemon is dropped; when no project is set by folder or command, every daemon message is shown unfiltered. | User decision log, D-052 |
| — | D-107: A user message interrupts background work after one completed step for any agent, not the whole task. | User decision log, D-107 |
| — | D-109: All client operations are processed inside the daemon; the command interface only forwards the call. | User decision log, D-109 |
| — | D-111: A separate documented daemon API layer covers operations, results, errors, the real-time event stream, user questions and answers, request interruption and protocol versioning. | User decision log, D-111 |
| — | D-112: The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | User decision log, D-112 |
| — | D-117: The daemon API layer covers user questions and answers, request interruption and protocol versioning. | User decision log, D-117 |
| — | D-118: Client operations go through the daemon API and its development kit, and the engine's command surface is left with the daemon's life-cycle operations. | User decision log, D-118 |
| — | D-120: All client operations are processed inside the daemon's single loop; a user message preempts background work after one completed step for any agent. | User decision log, D-120 |
| — | D-122: End-to-end rules are binding: every scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups. | User decision log, D-122 |
| — | D-123: Automated checks that read documentation text are forbidden; documentation correctness is established by review. | User decision log, D-123 |

## Functional Requirements

- **FR-1**: The daemon API lists every pending agent question in the caller's scope, oldest first, and presents several pending questions as one ordered list.
- **FR-2**: Each listed question carries its text, the agent that asked it, its project, every offered option with its label and description in the order offered, whether it takes one answer or several, and the fact that the owner's own text is always available.
- **FR-3**: When a project is set explicitly, question listing, answering, declining and interruption are confined to that project and never expose or affect another project's questions or requests; when no project is set, listing returns every project's pending questions, each labelled with the project it belongs to.
- **FR-4**: Listing questions is read-only: it never answers, declines, withdraws or advances a question, and approval or staging gates are never presented as agent questions.
- **FR-5**: Only agents allowed to ask the owner can put a question; an agent without that allowance is refused before a question becomes pending, and the existing allowance rules are unchanged.
- **FR-6**: While a live event stream follows the caller's scope, a pending question is announced when the caller starts following and when an agent asks a new one, and a settled question is announced when an answer or decline is recorded; these announcements share one stream with progress reports without displacing them, and merely listing questions announces nothing.
- **FR-7**: An owner answers a pending question by choosing exactly one offered option for a single-choice question, or any number of offered options for a multi-select question, optionally together with the owner's own text; own text alone is accepted, and declining is accepted as a separate settled decision.
- **FR-8**: An answer with no chosen option and no text, an unknown option, more than one option for a single-choice question, or an operation on an unknown or already settled question is rejected with a clear structured error and changes no question state.
- **FR-9**: A settled question leaves the pending list and cannot be answered or declined again; its answer or decline is attached to that question and to the agent that asked it, reaches that agent exactly once, is never applied to another question, and a group of questions asked together delivers only once every question of the group is settled.
- **FR-10**: An answer or decline recorded through the daemon API is the same settled question every client sees; the waiting agent continues while the daemon keeps running and without using the engine's command surface, and simultaneous answers to one question settle it exactly once.
- **FR-11**: A client that has sent a request can interrupt that request through the daemon API while it is in flight; the daemon accepts the interruption during running work, completes at most the step already in progress, starts no later step of that request, and leaves other requests and other projects unaffected.
- **FR-12**: An interrupted request ends with an interrupted outcome, produces no further text or steps, keeps the partial answer already delivered, is recorded in the conversation as interrupted, leaves the session usable with its dialogue context, and lets messages already accepted after it start in their order once the interrupted outcome is known.
- **FR-13**: Interruption does not answer, decline, withdraw or remove any pending agent question and does not accept or reject any pending file-change confirmation; an answer recorded after an interruption settles its question normally but never restarts or resumes the interrupted request.
- **FR-14**: Interrupting an unknown request, a request whose work is not running, or a request that already ended returns a clear structured result stating that nothing was interrupted and changes no work; a request that completed naturally before the interruption arrived keeps its natural outcome, and repeating an interruption has no further effect.
- **FR-15**: Question listing, answering, declining and interruption are operations of the versioned daemon API and return structured success or error results; a malformed request or an incompatible API version is refused with a clear indication before any question, answer, request or work changes, and starting, stopping and checking the daemon stay engine operations outside the API.
- **FR-16**: The running daemon serves question and interruption operations itself alongside every other client operation, and shares one question state and one set of running requests among concurrent clients, so an answer or interruption from one client is observed and acted on consistently by the others while the daemon keeps running.
- **FR-17**: The standalone daemon API contract documents pending-question listing, answering, declining, interruption, project scoping, the related real-time events, result and error conditions, and API versioning, so a third-party client can implement the behavior from the contract alone.
- **FR-18**: The existing question and interruption behavior of the surfaces current clients already use remains unchanged, and no existing behavior or rule of those surfaces is weakened.

## User Stories

- As an owner, I want to see every pending agent question through the daemon API with its options and answer type, so I can answer without using the engine's command surface.
- As an owner, I want to choose one option, several options, type my own answer, combine choices with text, or decline, so the waiting agent continues from my decision.
- As an owner, I want to interrupt a running request and keep the partial answer already shown, so I can redirect work immediately and keep going in the same session.
- As a client developer, I want question listing, answering, declining and interruption to be documented, versioned operations of the daemon API, so I can implement them from the contract alone.
- As an agent allowed to ask the owner, I want the owner's answer to reach me once for the question I asked, so I continue from the right decision.

## Acceptance Criteria

- **AC-1**: Listing returns only pending questions of the caller's scope, oldest first, each with its text, asking agent, project, ordered option labels and descriptions, single- or multi-select indication and own-text availability; several pending questions appear as one ordered list.
- **AC-2**: Explicit-project mode never returns or affects another project's questions or requests, the no-project mode returns every project's pending questions each labelled with its project, and an unknown project or an unknown question yields a clear structured error.
- **AC-3**: Listing leaves every question unchanged and answers nothing, an agent without the question allowance cannot create a pending question, and approval or staging gates never appear as questions.
- **AC-4**: Answers are accepted in every required form — one option, several options for a multi-select question, own text alone, options together with own text, and decline — and each is attached to the right question and asking agent.
- **AC-5**: An empty answer, an unknown option, several options for a single-choice question, and an operation on an unknown or already settled question are each rejected with a clear structured error while question state stays unchanged.
- **AC-6**: A settled question leaves the pending list and cannot be settled again, its answer or decline reaches the asking agent exactly once and never another question, and a group of questions delivers only after every question of the group is settled.
- **AC-7**: Answering through the daemon API lets a waiting agent continue while the daemon keeps running and without the engine's command surface, and two simultaneous answers to one question settle it exactly once.
- **AC-8**: A following event stream announces a question when it is asked and whenever following starts, announces settlement after an answer or decline, announces nothing merely because questions were listed, and keeps these announcements in one stream with progress reports without displacing them.
- **AC-9**: Interrupting the named in-flight request ends it at the next step boundary, starts no later step for it, leaves other requests and other projects unaffected, and needs no engine command surface.
- **AC-10**: An interrupted request carries an interrupted outcome, emits no further text or steps, keeps its already-delivered partial answer recorded as interrupted, leaves the session usable, and lets messages queued after it start in order.
- **AC-11**: Interruption leaves pending agent questions and pending file-change confirmations untouched, and a later answer settles its question once without restarting or resuming the interrupted request.
- **AC-12**: Interrupting an unknown, finished or not-running request yields a clear result stating nothing was interrupted, a naturally completed request keeps its natural outcome, and repeating an interruption has no further effect.
- **AC-13**: These operations return structured success and error results, a malformed request or an incompatible API version is refused before any state or work changes, and starting, stopping and checking the daemon stay engine operations outside the API.
- **AC-14**: Several clients acting at once on the running daemon see one shared settled question state and one shared view of running requests, an answer or interruption from one is acted on for the others, and the daemon keeps running throughout.
- **AC-15**: Review of the daemon API contract confirms a third-party client author can implement question listing, answering, declining, interruption, project scoping, the related events and error handling from the documented text alone.
- **AC-16**: The existing question and interruption behavior of the surfaces current clients use is unchanged, and no existing behavior or rule of those surfaces is weakened.

## Work Packages

### 1. Pending question listing and project scope
- The daemon API lists every pending agent question in the caller's scope, oldest first, and presents several pending questions as one ordered list.
- Each listed question carries its text, the agent that asked it, its project, every offered option with its label and description in the order offered, whether it takes one answer or several, and the fact that the owner's own text is always available.
- When a project is set explicitly, question listing, answering, declining and interruption are confined to that project and never expose or affect another project's questions or requests; when no project is set, listing returns every project's pending questions, each labelled with the project it belongs to.
- Listing questions is read-only: it never answers, declines, withdraws or advances a question, and approval or staging gates are never presented as agent questions.
- Only agents allowed to ask the owner can put a question; an agent without that allowance is refused before a question becomes pending, and the existing allowance rules are unchanged.
- Listing returns only pending questions of the caller's scope, oldest first, each with its text, asking agent, project, ordered option labels and descriptions, single- or multi-select indication and own-text availability; several pending questions appear as one ordered list.
- Explicit-project mode never returns or affects another project's questions or requests, the no-project mode returns every project's pending questions each labelled with its project, and an unknown project or an unknown question yields a clear structured error.
- Listing leaves every question unchanged and answers nothing, an agent without the question allowance cannot create a pending question, and approval or staging gates never appear as questions.

### 2. Answering, declining and validating a question
- An owner answers a pending question by choosing exactly one offered option for a single-choice question, or any number of offered options for a multi-select question, optionally together with the owner's own text; own text alone is accepted, and declining is accepted as a separate settled decision.
- An answer with no chosen option and no text, an unknown option, more than one option for a single-choice question, or an operation on an unknown or already settled question is rejected with a clear structured error and changes no question state.
- Answers are accepted in every required form — one option, several options for a multi-select question, own text alone, options together with own text, and decline — and each is attached to the right question and asking agent.
- An empty answer, an unknown option, several options for a single-choice question, and an operation on an unknown or already settled question are each rejected with a clear structured error while question state stays unchanged.

### 3. Single settlement and delivery to the asking agent
- A settled question leaves the pending list and cannot be answered or declined again; its answer or decline is attached to that question and to the agent that asked it, reaches that agent exactly once, is never applied to another question, and a group of questions asked together delivers only once every question of the group is settled.
- An answer or decline recorded through the daemon API is the same settled question every client sees; the waiting agent continues while the daemon keeps running and without using the engine's command surface, and simultaneous answers to one question settle it exactly once.
- A settled question leaves the pending list and cannot be settled again, its answer or decline reaches the asking agent exactly once and never another question, and a group of questions delivers only after every question of the group is settled.
- Answering through the daemon API lets a waiting agent continue while the daemon keeps running and without the engine's command surface, and two simultaneous answers to one question settle it exactly once.

### 4. Live announcements of pending questions and settlements
- While a live event stream follows the caller's scope, a pending question is announced when the caller starts following and when an agent asks a new one, and a settled question is announced when an answer or decline is recorded; these announcements share one stream with progress reports without displacing them, and merely listing questions announces nothing.
- A following event stream announces a question when it is asked and whenever following starts, announces settlement after an answer or decline, announces nothing merely because questions were listed, and keeps these announcements in one stream with progress reports without displacing them.

### 5. Interrupting a request in flight
- A client that has sent a request can interrupt that request through the daemon API while it is in flight; the daemon accepts the interruption during running work, completes at most the step already in progress, starts no later step of that request, and leaves other requests and other projects unaffected.
- An interrupted request ends with an interrupted outcome, produces no further text or steps, keeps the partial answer already delivered, is recorded in the conversation as interrupted, leaves the session usable with its dialogue context, and lets messages already accepted after it start in their order once the interrupted outcome is known.
- Interrupting the named in-flight request ends it at the next step boundary, starts no later step for it, leaves other requests and other projects unaffected, and needs no engine command surface.
- An interrupted request carries an interrupted outcome, emits no further text or steps, keeps its already-delivered partial answer recorded as interrupted, leaves the session usable, and lets messages queued after it start in order.

### 6. Interruption safety and no-effect cases
- Interruption does not answer, decline, withdraw or remove any pending agent question and does not accept or reject any pending file-change confirmation; an answer recorded after an interruption settles its question normally but never restarts or resumes the interrupted request.
- Interrupting an unknown request, a request whose work is not running, or a request that already ended returns a clear structured result stating that nothing was interrupted and changes no work; a request that completed naturally before the interruption arrived keeps its natural outcome, and repeating an interruption has no further effect.
- Interruption leaves pending agent questions and pending file-change confirmations untouched, and a later answer settles its question once without restarting or resuming the interrupted request.
- Interrupting an unknown, finished or not-running request yields a clear result stating nothing was interrupted, a naturally completed request keeps its natural outcome, and repeating an interruption has no further effect.

### 7. Versioned contract, structured errors and documented operations
- Question listing, answering, declining and interruption are operations of the versioned daemon API and return structured success or error results; a malformed request or an incompatible API version is refused with a clear indication before any question, answer, request or work changes, and starting, stopping and checking the daemon stay engine operations outside the API.
- The standalone daemon API contract documents pending-question listing, answering, declining, interruption, project scoping, the related real-time events, result and error conditions, and API versioning, so a third-party client can implement the behavior from the contract alone.
- These operations return structured success and error results, a malformed request or an incompatible API version is refused before any state or work changes, and starting, stopping and checking the daemon stay engine operations outside the API.
- Review of the daemon API contract confirms a third-party client author can implement question listing, answering, declining, interruption, project scoping, the related events and error handling from the documented text alone.

### 8. Shared processing inside the running daemon and preserved existing behavior
- The running daemon serves question and interruption operations itself alongside every other client operation, and shares one question state and one set of running requests among concurrent clients, so an answer or interruption from one client is observed and acted on consistently by the others while the daemon keeps running.
- The existing question and interruption behavior of the surfaces current clients already use remains unchanged, and no existing behavior or rule of those surfaces is weakened.
- Several clients acting at once on the running daemon see one shared settled question state and one shared view of running requests, an answer or interruption from one is acted on for the others, and the daemon keeps running throughout.
- The existing question and interruption behavior of the surfaces current clients use is unchanged, and no existing behavior or rule of those surfaces is weakened.

## End-to-end Scope

—

## Scope Boundaries

- Listing every pending agent question over the daemon API, in the caller's project scope.
- Presenting the complete content of a pending question: text, asking agent, project, ordered options with labels and descriptions, single-select or multi-select, and availability of own text.
- Answering a pending question with one option, several options, own text, or options plus own text, and declining it.
- Validating answers and settling each question exactly once, delivering the settled decision to the asking agent exactly once.
- Confining question listing, answering, declining and interruption to the caller's project scope, including the no-project mode.
- Announcing pending questions and their settlement on the real-time event stream of the caller's scope.
- Interrupting a named in-flight request at a step boundary while preserving the partial answer and the session.
- Clear structured results and errors for malformed, unknown, already settled and conflicting operations.
- Participation of these operations in the versioned daemon API contract and its standalone documentation.
- Serving these operations from the running daemon alongside every other client operation, shared by concurrent clients.
- Preserving the existing question and interruption behavior of the surfaces current clients already use.
- Changing the interactive client's screens, its question lists, its checkbox presentation or its move onto a development kit; that client is rewritten later.
- Delivering a development kit or a replacement messaging bot in this task.
- Removing the legacy built-in chat bot of the engine; that is separate work in the same release.
- Adding a web interface, unsolicited outbound notifications, a hook-based delivery mode or any further client surface.
- Adding question kinds beyond options, multi-select, free text and decline, or letting a client create an agent question on an agent's behalf.
- Turning staging, production or compliance approvals into agent questions.
- Changing which agents are allowed to ask the owner questions.
- Making pending file-change confirmations part of question answering, or interrupting them together with a request.
- Changing release planning, roadmap behavior, task scheduling, or the engine's own start, stop and status operations.
- Removing the existing parameterized engine operations while current clients still use them.
- Verifying the whole daemon API contract through a real client experience; the full release verification covers that separately.

## Risks

- If the earlier daemon API work does not settle how a request is identified and how its events are shaped, interruption and question announcements may need rework or leave a client unable to name the request it cancels.
- Because an interruption takes effect at the next step boundary, it is not instantaneous during a long model or tool step; an owner may read that delay as a failed interruption.
- Keeping questions pending after an interruption lets an owner answer a question whose request already ended; the answer settles the question but the request does not resume, which may surprise the owner.
- Cross-project filtering is security-relevant: a defect could expose another project's question text or let an interruption reach another project's running request.
- A race between a natural completion and an interruption, or two simultaneous answers, can produce a duplicate delivery or a wrong final outcome if settlement is not atomic.
- Current clients still use the engine's command surface during this work, so the old path and the new API can diverge in behavior until those clients move onto the API.
- The documented contract has no automated check, so drift between the documentation and the actual behavior is caught only by review.
- Clear reporting of an incompatible API version depends on the versioning rules defined earlier; if those are incomplete, these operations may fail obscurely.

## Open Questions

- None.

## Assumptions

- The versioned daemon API operation surface and real-time event stream defined earlier in this work are in place; this task adds the question, answer, decline and interruption operations on that surface.
- A client can identify the running request it asks to interrupt, and can name the question it answers.
- Clients reach the daemon locally from the same machine; no new authentication model for the local owner is introduced.
- The engine's existing record of questions remains the single source of truth for pending, answered and declined questions.
- An interruption takes effect at the next safe step boundary rather than aborting an in-progress model call, consistent with the recorded step-level interruption rule.
- Pending agent questions and pending file-change confirmations are independent of the interrupted request; there is no withdrawn question state in this task.
- Explicit-project and no-project modes follow the recorded two-mode rule, and question scope is never inherited from the daemon's active project.
- Several clients may be active at once and share one question state and one set of running requests.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification for carrying user questions, answers and in-flight interruption over the daemon API.
- 1.1.0 — Requirements and acceptance grouped into work packages of at most four acceptance criteria each; implementation wording removed from requirements, acceptance, constraints, goals, risks and assumptions.
- 1.2.0 — Work packages given explicit titles; residual implementation wording removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.3.0 — Remaining implementation wording removed from constraints and non-goals.


## Summary

Addressed both review defects from the previous attempt.

- Restored the parameterized `forgel questions` command (`src/forgel/client_cli.py`) to its original project-scoped behavior: it resolves the explicit project or the session's project, fails with the existing no-project error when none is set, and returns the original question entry shape. The daemon API `questions` operation is now served by the API layer (`src/forgel/api_questions.py`, added to `HANDLED_OPERATIONS`) with the documented scope: explicit project or session project confines the listing, no project lists every project's pending questions oldest first with the per-question project label, and structured errors are returned without changing state. Forwarding (`src/forgel/forwarding.py`) sends the CLI `questions` command through the daemon's command passthrough so the existing client-visible command behavior and recorded direct baseline stay byte-for-byte identical through the daemon.
- Restored the released-behaviour description of `forgel questions` in `docs/engine-behaviour.md` so it no longer contradicts the adjacent no-project rule stated for `forgel session`.
- Added a regression test (`QuestionCommandSurfaceTest` in `tests/test_daemon_questions_interrupt.py`) proving the parameterized `questions` command through the daemon still reports the no-project error, lists only the selected project's questions, and keeps its original entry shape.

Verification: `tests.test_daemon_questions_interrupt`, `tests.test_daemon_api`, `tests.test_questions`, `tests.test_client`, `tests.test_live`, `tests.test_daemon_event_stream`, `tests.test_daemon_command_surface_gate`, `tests.test_owner_message_interruption`, `tests.test_pending_messages`, `tests.test_command_forwarding`, `tests.test_daemon`, `tests.test_progress`, `tests.test_activity_stream` all pass; compileall is clean.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/daemon-api.md`
- `docs/engine-behaviour.md`
- `src/forgel/agent.py`
- `src/forgel/api_questions.py`
- `src/forgel/api_requests.py`
- `src/forgel/client_cli.py`
- `src/forgel/daemon_api.py`
- `src/forgel/event_stream.py`
- `src/forgel/forwarding.py`
- `src/forgel/live.py`
- `src/forgel/preemption.py`
- `src/forgel/questions.py`
- `tests/test_daemon_api.py`
- `tests/test_daemon_questions_interrupt.py`

## Commands

- `["ls", "tests"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["ls", "docs/program/plans"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["grep", "-H", "\"status\"", "docs/program/tasks/20261219004119_deliver-the-documented-versioned-daemon-.json", "docs/program/tasks/20261219004119_stream-real-time-work-events-over-the-da.json", "docs/program/tasks/20261219004119_carry-user-questions-answers-and-in-flig.json"]` → exit 0
- `["grep", "-n", "\"request\"", "src/forgel/outcome.py", "src/forgel/chat.py"]` → exit 0
- `["grep", "-rn", "request_id", "src/forgel", "tests/test_daemon_api.py", "tests/test_daemon_event_stream.py", "docs/daemon-api.md"]` → exit 0
- `["grep", "-n", "\"request\"", "tests/test_owner_message_interruption.py"]` → exit 1
- `["grep", "-n", "class StepEvents", "-A", "60", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-n", "on_text\\|_text_taken\\|stream\\|should_stop", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "\"assistant\"", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "kind.*tool\\|tool_result\\|progress\\|interrupt\\|question", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-n", "questions", "tests/fixtures/daemon_command_baseline.json"]` → exit 0
- `["grep", "-n", "client_question\\|client_answer\\|client_no_project", "src/forgel/locales/en.json"]` → exit 0
- `["python3", "-c", "import forgel.forwarding, forgel.api_questions, forgel.api_requests, forgel.preemption, forgel.agent, forgel.client_cli, forgel.event_stream; print('ok')"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_daemon_api"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_daemon_api", "tests.test_live"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream", "tests.test_owner_message_interruption", "tests.test_pending_messages"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_progress", "tests.test_activity_stream", "tests.test_chat_runtime", "tests.test_agent"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_daemon_api", "tests.test_questions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_questions", "tests.test_live", "tests.test_daemon_event_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "tests.test_daemon_lifecycle", "tests.test_daemon_command_surface_gate"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src/forgel", "tests/test_daemon_questions_interrupt.py", "tests/test_daemon_api.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_daemon_api", "tests.test_questions", "tests.test_live", "tests.test_daemon_event_stream", "tests.test_owner_message_interruption"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_daemon_api"]` → exit 0
- `["grep", "-c", "def questions(settings", "docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl"]` → exit 0
- `["grep", "-o", "def questions(settings.\\{0,1200\\}", "docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl"]` → exit 2
- `["grep", "-oE", "def questions\\(settings.{0,1500}", "docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl"]` → exit 2
- `["grep", "-oE", "def questions\\(settings.{0,100}", "docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl"]` → exit 0
- `["grep", "-oE", "096[0-9]\\|.{0,140}", "docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl"]` → exit 0
- `["grep", "-oE", "0966\\|.{0,250}", "docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl"]` → exit 0
- `["grep", "-oE", "def questions\\(settings.*client_questions_none.{0,250}", "docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl"]` → exit 0
- `["grep", "-oE", "`forgel questions`.{0,250}", "docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl"]` → exit 0
- `["grep", "-oE", "1171\\|   `forgel questions`.{0,250}", "docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl"]` → exit 1
- `["grep", "-oE", "the open questions of a project in the order they were.{0,250}", "docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl"]` → exit 0
- `["grep", "-n", "client_question", "src/forgel/locales/en.json"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_questions", "tests.test_client"]` → exit 1
- `["grep", "-n", "-A", "8", "\"answer-failure-json\"", "tests/fixtures/daemon_command_baseline.json"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_daemon_api", "tests.test_questions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline"]` → exit 0
- `["grep", "-n", "client_no_project", "src/forgel/locales/en.json"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_daemon_api", "tests.test_questions", "tests.test_client"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live", "tests.test_daemon_event_stream", "tests.test_daemon_command_surface_gate", "tests.test_owner_message_interruption", "tests.test_pending_messages"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src/forgel", "tests/test_daemon_questions_interrupt.py", "tests/test_daemon_api.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "tests.test_progress", "tests.test_activity_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_daemon_api"]` → exit 0

## Final Test Output

```
......................................
----------------------------------------------------------------------
Ran 38 tests in 43.123s

OK

```

## Actions

- read_file: src/forgel/api_questions.py — Inspect how question listing scope is resolved for the daemon API.
- read_file: src/forgel/questions.py — Inspect shared question listing path and its scope handling.
- search_files: questions|no_project|scope_project|pending_questions @ src/forgel/client_cli.py — Locate the parameterized questions command implementation.
- search_files: questions|no_project|scope_project|pending_questions @ src/forgel/forwarding.py — Locate how the forwarded questions operation is served.
- search_files: no project|questions @ docs/engine-behaviour.md — Inspect the contradictory question-scoping sentences.
- read_file: src/forgel/client_cli.py — Read the questions command implementation in the client CLI.
- read_file: docs/engine-behaviour.md — Read the question-scoping rules in the released-behaviour document.
- read_file: src/forgel/forwarding.py — Read how the forwarding layer serves the questions operation.
- read_file: src/forgel/client_cli.py — Read the target/project resolution helper used by CLI commands.
- search_files: questions @ tests — Find tests that pin the existing parameterized questions command behavior.
- recall — See what the original questions command looked like before the previous attempt changed it.
- read_file: tests/test_client.py — Check existing tests for the parameterized questions command and session questions.
- bash: grep -o "def questions(settings[^\"]*" docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl | head -5 — Recover the original questions command implementation from the recorded transcript.
- run: ['grep', '-c', 'def questions(settings', 'docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl'] — Check whether the original questions command body is recorded in the transcript.
- read_file: tests/test_daemon_questions_interrupt.py — Review the tests added for question listing scope before restoring the CLI behavior.
- run: ['python3', '-c', "import json,re\np='docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl'\nfor line in open(p):\n    if 'def questions(settings' not in line: continue\n    d=json.loads(line)\n    s=json.dumps(d)\n    for m in re.finditer('def questions\\\\(settings', s):\n        seg=s[m.start():m.start()+2200].encode().decode('unicode_escape')\n        if '_question_text' in seg:\n            print(seg[:1800]); print('======'); break\n"] — Extract the pre-change questions command body from the transcript.
- run: ['grep', '-o', 'def questions(settings.\\{0,1200\\}', 'docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl'] — Recover the original questions command body recorded in the transcript.
- run: ['grep', '-oE', 'def questions\\(settings.{0,1500}', 'docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl'] — Recover the original questions command body recorded in the transcript.
- recall — See the pre-change questions command from the earlier read of client_cli.py.
- run: ['grep', '-oE', 'def questions\\(settings.{0,100}', 'docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl'] — Try a smaller extraction window for the original questions command.
- run: ['grep', '-oE', '096[0-9]\\|.{0,140}', 'docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl'] — Extract the original questions command lines from the recorded read.
- run: ['grep', '-oE', '0966\\|.{0,250}', 'docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl'] — Extract original questions command body from the transcript with a wider window.
- run: ['grep', '-oE', 'def questions\\(settings.*client_questions_none.{0,250}', 'docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl'] — Locate the original questions function text in the transcript.
- search_files: questions|answer|interrupt @ docs/daemon-api.md — Read the documented daemon API contract for questions, answers and interruption.
- read_file: src/forgel/daemon_api.py — Inspect operation definitions, params and result envelopes of the daemon API.
- read_file: docs/daemon-api.md — Read the documented questions, answer and interrupt operations in full.
- search_files: "questions"|operation.*questions|list_questions|pending_questions @ tests/test_daemon_questions_interrupt.py — Check the daemon API tests for the questions operation result expectations.
- search_files: "questions"|questions @ tests/test_daemon_api.py — Check the daemon API contract tests for the questions operation.
- read_file: tests/test_daemon_questions_interrupt.py — Read the question listing scope tests over the daemon API.
- read_file: tests/test_daemon_questions_interrupt.py — Read the API version and malformed request tests for the questions operation.
- run: ['grep', '-oE', '`forgel questions`.{0,250}', 'docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl'] — Recover the original engine-behaviour wording for the questions command.
- search_files: "questions"|'questions'|questions\s+--|client_no_project @ tests/test_client.py — Check client tests for no-project behavior of the questions command.
- run: ['grep', '-oE', '1171\\|   `forgel questions`.{0,250}', 'docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl'] — Extract the original questions bullet wording from the transcript.
- run: ['grep', '-oE', 'the open questions of a project in the order they were.{0,250}', 'docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl'] — Extract the original questions bullet wording from the transcript.
- search_files: request_from_argv|forward|daemon_connect|socket|surface|COMMAND_OPERATION @ src/forgel/client.py — Inspect how the CLI forwards client commands to the daemon API.
- search_files: forwarding|send_request|daemon|socket @ src/forgel/client.py — Find how CLI commands are sent to the daemon.
- search_files: request_from_argv|def forward|surface|COMMAND_OPERATION @ src/forgel — Locate the client forwarding entry points.
- read_file: src/forgel/client.py — Read how CLI commands and forwarding are classified.
- read_file: src/forgel/forwarding.py — Read forwarding request construction and result handling for CLI commands.
- read_file: src/forgel/client.py — Read CLI dispatch to understand when commands are forwarded to the daemon.
- search_files: forwarding\.forward|forward\(|should_forward|forwardable|maybe_forward @ src/forgel — Find where CLI commands are routed through the forwarding layer.
- read_file: src/forgel/forwarding.py — Read the forwarding eligibility rules for CLI commands.
- search_files: no project|no-project|questions.*no project|client_no_project @ tests/e2e/run_client_terminal_e2e.py — Check whether the real client exercises question listing without a project.
- search_files: questions @ docs/engine-behaviour.md — Review all question scoping statements in engine-behaviour.md.
- read_file: tests/test_daemon_questions_interrupt.py — See what context the daemon API tests send for questions requests.
- search_files: def _say|def emit|def envelope|client_questions_header|client_questions_none|_question_text @ src/forgel/client_cli.py — Read the CLI text envelope helpers to render API questions consistently.
- read_file: src/forgel/client_cli.py — Read envelope and localisation helpers used by client CLI commands.
- run: ['grep', '-n', 'client_question', 'src/forgel/locales/en.json'] — Read the locale strings used for question rendering.
- read_file: src/forgel/i18n.py — Check the i18n translate helper signature before using it in the API layer.
- read_file: src/forgel/forwarding.py — Read how forwarding completes a handled operation and its result frame.
- read_file: src/forgel/event_stream.py — Check how the event stream labels the questions operation.
- search_files: api_questions @ src/forgel/client_cli.py — Check all uses of the api_questions import in the client CLI before restoring it.
- edit_file: src/forgel/api_questions.py — Serve the questions API operation in the API layer with its documented scope.
- edit_file: src/forgel/api_questions.py — Add the API questions listing handler with structured envelope and readable text.
- edit_file: src/forgel/api_questions.py — Dispatch the questions operation to the API layer handler.
- read_file: src/forgel/client_cli.py — Read the import block of the client CLI before removing the API import.
- edit_file: src/forgel/client_cli.py — Remove the client CLI's dependency on the daemon API question listing.
- edit_file: src/forgel/client_cli.py — Restore the existing parameterized questions command to its original project-scoped behavior.
- edit_file: docs/engine-behaviour.md — Restore the released-behaviour description of the questions command so the document is consistent.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt', 'tests.test_daemon_api', 'tests.test_command_forwarding', 'tests.test_questions', 'tests.test_client'] — Verify the API questions handler and the restored command surface against existing tests.
- run: ['grep', '-n', '-A', '8', '"answer-failure-json"', 'tests/fixtures/daemon_command_baseline.json'] — Check the expected stdout and stderr shape of a failed client command.
- read_file: tests/test_command_forwarding.py — Read the forwarding protocol test expecting a daemon-side exit code for the questions operation.
- search_files: request_from_argv|client_operation\( @ tests — Check tests pinning the structured mapping of CLI questions invocations.
- search_files: request_from_argv|client_operation\( @ src/forgel — Find all callers of request_from_argv.
- read_file: tests/test_daemon_api.py — Check how tests pin the CLI-to-contract operation mapping.
- read_file: tests/test_command_forwarding.py — Check the forwarding comparison helpers and recorded baseline usage.
- search_files: command|passthrough|CLI|command line|parameterized|base client @ docs/daemon-api.md — Review how the contract documents the CLI command passthrough and base operations.
- search_files: CLIENT_OPERATIONS|OPERATIONS|argv_for_operation|client_operation @ tests — Check for tests that require the CLI questions command to map to the structured questions operation.
- read_file: tests/test_command_forwarding.py — Read how forwarded probes are compared with the recorded direct baseline.
- read_file: tests/test_daemon_api.py — Read the base client operations list used by the contract tests.
- read_file: docs/daemon-api.md — Read the contract's description of base client operations and command mapping.
- read_file: tests/test_daemon_api.py — Read contract parameter tests to see how the questions operation is exercised.
- search_files: serve the client operation|run the command @ tests — Check tests pinning the activity label of forwarded CLI commands.
- search_files: request_from_argv @ tests/test_daemon_api.py — Check contract tests around request_from_argv beyond the task example.
- read_file: src/forgel/forwarding.py — Read the forwarding request construction site before routing the command path.
- edit_file: src/forgel/forwarding.py — Keep the CLI questions command executed by the daemon's command surface while the API operation serves its documented scope.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt', 'tests.test_daemon_api', 'tests.test_questions'] — Verify API questions, answers and interruption tests after routing the CLI command path.
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop', 'tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline'] — Verify the forwarded CLI baseline and in-daemon execution tests now pass.
- read_file: tests/test_client.py — See how existing client tests invoke the parameterized CLI command directly.
- read_file: src/forgel/entry.py — Check the direct and forwarded entry points used to invoke the CLI command.
- run: ['grep', '-n', 'client_no_project', 'src/forgel/locales/en.json'] — Check the exact no-project error text asserted by the test.
- read_file: tests/test_daemon_questions_interrupt.py — Read the end of the new test file to place the preserved-command test.
- edit_file: tests/test_daemon_questions_interrupt.py — Import io for capturing the forwarded command output in the new test.
- edit_file: tests/test_daemon_questions_interrupt.py — Add a regression test proving the parameterized questions command keeps its existing behavior through the daemon.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest'] — Run the new regression test for the preserved questions command.
- search_files: daemon API|question @ docs/engine-behaviour.md — Check for remaining inconsistencies about question scoping in the released-behaviour document.
- search_files: questions` command|forgel questions|parameterized command|command surface @ docs/daemon-api.md — Check the API contract for references to the CLI questions command.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt', 'tests.test_daemon_api', 'tests.test_questions', 'tests.test_client'] — Verify the API, question and client command suites after the final changes.
- run: ['python3', '-m', 'unittest', 'tests.test_live', 'tests.test_daemon_event_stream', 'tests.test_daemon_command_surface_gate', 'tests.test_owner_message_interruption', 'tests.test_pending_messages'] — Verify live, event stream, command gate and interruption suites still pass.
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding'] — Verify the complete forwarding suite after routing the CLI questions command.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src/forgel', 'tests/test_daemon_questions_interrupt.py', 'tests/test_daemon_api.py'] — Confirm the changed modules compile cleanly.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon', 'tests.test_progress', 'tests.test_activity_stream'] — Check daemon and progress suites after the forwarding change.
