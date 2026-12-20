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
