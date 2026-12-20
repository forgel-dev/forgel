# Agent Run: Carry user questions, answers and in-flight interruption over the daemon API

- Task: `20261219004119_carry-user-questions-answers-and-in-flig`
- Status: `done`
- Repository: `main`
- Steps: 245
- Finished: 2026-12-20T06:22:32+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The daemon API `questions` operation applies the two-mode scope rule (explicit project narrows, no project lists all projects), while the existing parameterized `forgel questions` command preserves its original project-only behaviour by serving through the daemon command pass-through.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 245
- Estimated input tokens (all calls): 40988732
- Provider input/output tokens: 54830803 / 224625
- Provider cache hit/miss tokens: 54425600 / 405203
- Estimated prompt at the end: 50087 tokens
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

Completed the task and addressed both review defects. Question listing, answering, declining and in-flight interruption are carried over the versioned daemon API, with project-scoped queries, stream announcements, structured errors, and the standalone contract in docs/daemon-api.md. The parameterized `forgel questions` command keeps its original project-scoped behaviour (including its no-project error) through the daemon's command pass-through, while the daemon API `questions` operation serves the documented scope in the API layer. docs/engine-behaviour.md no longer contradicts itself about question scoping, and a regression test covers the preserved command surface. Verified with tests.test_daemon_questions_interrupt and tests.test_daemon_api (38 tests, OK) and the earlier related suites.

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
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_daemon_api"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_daemon_api"]` → exit 0

## Final Test Output

```
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it (0.788s)
FORGEL_TEST_EVENT {"duration": 0.787646, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted (0.361s)
FORGEL_TEST_EVENT {"duration": 0.360962, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused (0.344s)
FORGEL_TEST_EVENT {"duration": 0.344207, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session (20.414s)
FORGEL_TEST_EVENT {"duration": 20.413793, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing (1.020s)
FORGEL_TEST_EVENT {"duration": 1.02011, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes (0.651s)
FORGEL_TEST_EVENT {"duration": 0.651097, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing (0.089s)
FORGEL_TEST_EVENT {"duration": 0.088655, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103628, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once (0.141s)
FORGEL_TEST_EVENT {"duration": 0.140753, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue (0.108s)
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open
FORGEL_TEST_EVENT {"duration": 0.108464, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.173925, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open (0.174s)
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once (0.102s)
FORGEL_TEST_EVENT {"duration": 0.102157, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope
passed tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085661, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions (0.101s)
FORGEL_TEST_EVENT {"duration": 0.10089, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content (0.072s)
FORGEL_TEST_EVENT {"duration": 0.072196, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors (0.111s)
FORGEL_TEST_EVENT {"duration": 0.110628, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionStreamTest.test_the_event_stream_announces_questions_and_settlements", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionStreamTest.test_the_event_stream_announces_questions_and_settlements
passed tests.test_daemon_questions_interrupt.QuestionStreamTest.test_the_event_stream_announces_questions_and_settlements (1.720s)
FORGEL_TEST_EVENT {"duration": 1.719788, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionStreamTest.test_the_event_stream_announces_questions_and_settlements", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.463s)
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.463336, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.456s)
FORGEL_TEST_EVENT {"duration": 0.455503, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.605s)
FORGEL_TEST_EVENT {"duration": 0.605444, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.139s)
FORGEL_TEST_EVENT {"duration": 0.138717, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.120s)
FORGEL_TEST_EVENT {"duration": 0.120103, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053411, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.570s)
FORGEL_TEST_EVENT {"duration": 0.570277, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.124s)
FORGEL_TEST_EVENT {"duration": 0.123816, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.085s)
FORGEL_TEST_EVENT {"duration": 0.085405, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024316, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.119s)
FORGEL_TEST_EVENT {"duration": 0.118766, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.124s)
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
FORGEL_TEST_EVENT {"duration": 0.124152, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055891, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.018s)
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
FORGEL_TEST_EVENT {"duration": 0.018351, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.7e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (8.986s)
FORGEL_TEST_EVENT {"duration": 8.986033, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.026s)
FORGEL_TEST_EVENT {"duration": 0.026063, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint (4.260s)
FORGEL_TEST_EVENT {"duration": 4.260117, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable (0.120s)
FORGEL_TEST_EVENT {"duration": 0.120133, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable
passed tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable (0.116s)
FORGEL_TEST_EVENT {"duration": 0.115745, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable", "type": "test_finish"}

----------------------------------------------------------------------
Ran 38 tests in 42.856s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 38, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: questions @ docs/engine-behaviour.md — Check repaired documentation consistency
- read_file: src/forgel/api_questions.py — Inspect API layer question operation
- search_files: def questions @ src/forgel/client_cli.py — Inspect restored CLI questions command
- search_files: questions @ src/forgel/forwarding.py — Inspect forwarding of the questions command
- read_file: docs/engine-behaviour.md — Verify released-behaviour doc consistency
- read_file: src/forgel/client_cli.py — Verify restored CLI questions behavior
- read_file: src/forgel/forwarding.py — Verify questions command passthrough in daemon
- search_files: class QuestionCommandSurfaceTest @ tests/test_daemon_questions_interrupt.py — Verify regression test for the restored command surface
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt', 'tests.test_daemon_api'] — Run the task test command to confirm the current tree passes
- search_files: daemon API|interrupt|questions` operation|no project @ docs/engine-behaviour.md — Confirm no conflicting scope statements remain in the behaviour doc
- search_files: `questions`|no project|scope @ docs/daemon-api.md — Confirm API contract documents the no-project listing scope
