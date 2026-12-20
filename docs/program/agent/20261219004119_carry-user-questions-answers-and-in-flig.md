# Agent Run: Carry user questions, answers and in-flight interruption over the daemon API

- Task: `20261219004119_carry-user-questions-answers-and-in-flig`
- Status: `done`
- Repository: `main`
- Steps: 178
- Finished: 2026-12-20T06:01:05+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A client names an in-flight request with a client-chosen request_id in its request frame; the identifier is echoed in the result frame and required only for interruption.
- Interruption targets the message-answering (say) request, whose work is stepped and whose partial answer and session context are preserved; other long non-message operations report not_interruptible.
- The engine's existing question rules are preserved unchanged: a single-select answer takes one option or own text (never both), while a multi-select answer takes any offered options optionally with own text; the existing surface behavior and tests are not weakened.
- Question announcements on the daemon event stream reuse the interactive session's question and question_settled event kinds and payload fields.
- With an explicit project scope, a running request of another project is reported as unknown so one project never exposes another project's running request.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 178
- Estimated input tokens (all calls): 35034247
- Provider input/output tokens: 47613489 / 180758
- Provider cache hit/miss tokens: 47352576 / 260913
- Estimated prompt at the end: 292181 tokens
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

Implemented the daemon API operations for agent questions, answers and in-flight request interruption and documented them in the daemon API contract.

What changed:
- Question listing (`questions`): the operation now lists only the caller's scope (explicit `project` parameter or the session's selected project), and with no project set it lists every project's pending questions as one oldest-first ordered list. Each listed question carries `project` (`id`, `name`), asking agent, prompt, ordered option labels and descriptions, `multi_select` and `free_text`. Listing remains read-only; unknown projects and questions yield structured errors; approval gates are never questions; capability rules are unchanged.
- Answering/declining (`answer`) keeps and documents the engine's existing validation and single-settlement/delivery rules (one option, several options for multi-select, own text, options with text for multi-select, decline; empty/unknown/multi-option-on-single/unknown/already-settled are refused with structured `operation_failed` errors and no state change; group delivery waits for every question; simultaneous answers settle once; answers recorded through the API let the waiting product agent resume without the engine command surface).
- Live event stream (`subscribe`): the daemon stream now also announces pending questions (`question`) when following starts and when a new question is asked, and settled questions (`question_settled`) on answer or decline, in the subscription's project scope and on the same stream as progress/activity events without displacing them. The shared question watcher was moved from the live session into the question store so both surfaces use one implementation.
- Interruption (`interrupt` operation, new): a request frame may carry a client-chosen `request_id`, echoed in its result frame; an identifier already in flight is refused with `invalid_params`. A running `say` request is registered as an interruptible in-flight request, its answer text streams as `text` progress events while written, and an `interrupt` request naming it is taken up at the next step boundary (not queued behind it), stops the request before any later step or answer piece, keeps the delivered partial answer, records it as interrupted in the conversation, keeps the session usable and contextful, defers messages accepted while a message is handled until the outcome is known, and leaves pending questions untouched (a later answer settles once and never resumes the interrupted request). Unknown, finished, non-interruptible, already-interrupted and other-project-scoped requests return a structured result stating nothing was interrupted (`unknown`/`finished`/`not_interruptible`/`already_interrupted`); interrupted requests end with result kind `interrupted` and error code `interrupted`.
- Contract docs (`docs/daemon-api.md`): documents `request_id`, the `interrupt` operation and its result/error conditions, the `interrupted` error code, question listing scope and per-question project label, answer validation/settlement rules, `say` text progress and interrupted outcome, question/question_settled event kinds and interruption/concurrency ordering. `docs/engine-behaviour.md` updated for the no-project question listing.
- Tests: added `tests/test_daemon_questions_interrupt.py` (16 tests over a real running daemon covering listing/scope/read-only, answer forms/validation/group delivery/simultaneous answers/waiting-agent resume, stream announcements, interruption with held and streaming model clients, partial-answer recording, ordering of post-interruption messages, unknown/finished/repeated/other-project interruption, conflicting request ids, structured/version errors) and extended `tests/test_daemon_api.py` for the new `interrupt` operation.

Verification: `python3 -m unittest tests.test_daemon_questions_interrupt tests.test_daemon_api` passes (16 + 55 tests), and the related existing suites (`tests.test_questions`, `tests.test_live`, `tests.test_daemon_event_stream`, `tests.test_owner_message_interruption`, `tests.test_command_forwarding`, `tests.test_daemon`, `tests.test_client`, `tests.test_daemon_lifecycle`, `tests.test_daemon_command_surface_gate`, `tests.test_progress`, `tests.test_activity_stream`, `tests.test_chat_runtime`, `tests.test_agent`, `tests.test_pending_messages`) pass unchanged; `python3 -m compileall` is clean.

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

## Final Test Output

```
.....................................
----------------------------------------------------------------------
Ran 37 tests in 41.146s

OK

```

## Actions

- recall — See what the previous attempt already did on this task
- list_files — Locate the task spec and related files
- bash: ls -la docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig* 2>/dev/null; wc -l docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl — Check the transcript of the previous attempt
- bash: ls docs/program/specs/ | head -50 — List spec files to locate this task's spec
- run: ['sh', '-c', 'wc -l docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl; tail -5 docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl'] — Inspect the previous attempt's transcript tail
- run: ['sh', '-c', 'ls docs/program/specs/ | grep 20261219004119'] — Locate the task spec file
- search_files: daemon_api|daemon-api @ src — Find the daemon API implementation
- search_files: daemon_api|daemon-api @ tests — Find daemon API tests
- read_file: docs/program/agent/20261219004119_carry-user-questions-answers-and-in-flig.transcript.jsonl — Inspect the transcript structure
- read_file: src/forgel/daemon_api.py — Read the daemon API module header and operation list
- search_files: interrupt @ src/forgel — Find existing interruption implementation
- search_files: questions|answer @ src/forgel/daemon_api.py — See question/answer handling in the daemon API
- search_files: interrupt @ tests/test_daemon_api.py — Check if interruption API tests already exist
- search_files: question_asked|question_settled|questions @ src/forgel/event_stream.py — Check event stream question announcements
- search_files: def .*question|class .*Question|QUESTIONS|pending_question @ src/forgel — Locate the question store and logic
- read_file: docs/daemon-api.md — Read the documented daemon API contract
- read_file: docs/daemon-api.md — Read the rest of the daemon API contract
- read_file: src/forgel/daemon_api.py — Read daemon_api validation and mapping logic
- search_files: "questions"|"answer"|questions\(|def answer @ src/forgel/client_cli.py — Find the CLI handlers for questions and answer
- read_file: src/forgel/questions.py — Read question store, validation and settlement logic
- read_file: src/forgel/client_cli.py — Read questions and answer CLI handlers
- list_files — List test files to find question/interruption API tests
- read_file: src/forgel/questions.py — Read remaining question settlement and decision code
- search_files: not both|one thing|own text|own_text @ tests — Check existing tests on single-select plus text behavior
- search_files: def target|def project_ref|questions|answer @ src/forgel/client_cli.py — Find project target resolution and CLI wiring
- search_files: questions|answer @ tests/test_daemon_api.py — See daemon API question tests already present
- read_file: src/forgel/client_cli.py — Read project target resolution in client CLI
- read_file: src/forgel/forwarding.py — Read daemon request handling and operation dispatch
- read_file: src/forgel/event_stream.py — Read event stream implementation
- read_file: src/forgel/event_stream.py — Read event stream subscribe and event publishing
- read_file: src/forgel/forwarding.py — Read operation execution and client request handling
- read_file: src/forgel/live.py — Read live session request lifecycle and interruption
- search_files: take_pending_request|serve_pending|live\.|Session\(|sessions|interrupt @ src/forgel/daemon.py — See how the daemon runs requests and live sessions
- search_files: LiveSession|QuestionWatch|live\. @ src/forgel — Find where live sessions and question watch are used
- read_file: src/forgel/live.py — Read QuestionWatch implementation
- read_file: src/forgel/client_cli.py — Read say command and live session CLI wiring
- search_files: ^def say|^def _say\b|def _send|handle_outcome|ProjectAgent @ src/forgel/client_cli.py — Locate the say handler
- search_files: live|interrupt @ tests/test_daemon_event_stream.py — See event stream tests for interruption/live
- read_file: src/forgel/client_cli.py — Read the say handler
- read_file: src/forgel/daemon.py — Read daemon main loop and request servicing
- read_file: src/forgel/preemption.py — Read step-level preemption and interruption mechanism
- search_files: checkpoint|RequestInterrupted|_stop|stop_event|interrupt @ src/forgel/agent.py — See how the agent steps and interruption are implemented
- search_files: checkpoint\( @ src/forgel — Find all step boundary checkpoints
- search_files: should_stop|stop @ src/forgel/live.py — See how interruption is wired into the agent in live sessions
- search_files: should_stop|RequestInterrupted|interrupt @ src/forgel/outcome.py — Check how outcome handling deals with interrupted requests
- run: ['ls', 'tests'] — List the test files
- search_files: question @ tests — Find tests covering questions
- read_file: tests/test_daemon_api.py — Read daemon API test harness and operation list
- read_file: tests/test_daemon_api.py — Read daemon API test fixtures and daemon exchange
- read_file: src/forgel/daemon_api.py — Read argv mapping and operation extraction
- search_files: questions|answer|interrupt|live @ src/forgel/client.py — See CLI parser commands for questions, answer, live
- run: ['ls', 'docs/program/specs'] — Find all specs in the current release
- run: ['ls', 'docs/program'] — Locate plan and state artifacts
- read_file: docs/program/specs/20261218200154_support-interrupting-an-in-flight-reques.md — Read the earlier interruption spec
- run: ['ls', 'docs/program/plans'] — List plan artifacts
- run: ['ls', 'docs/program/tasks'] — List task artifacts and statuses
- read_file: docs/program/plans/20261218232316_daemon-api-contract-in-the-engine-and-re.md — Read the plan of the active release
- read_file: docs/program/tasks/20261219004119_carry-user-questions-answers-and-in-flig.json — Read this task's record
- run: ['grep', '-H', '"status"', 'docs/program/tasks/20261219004119_deliver-the-documented-versioned-daemon-.json', 'docs/program/tasks/20261219004119_stream-real-time-work-events-over-the-da.json', 'docs/program/tasks/20261219004119_carry-user-questions-answers-and-in-flig.json'] — Check status of the neighbouring daemon API tasks
- read_file: docs/program/specs/20261219004119_deliver-the-documented-versioned-daemon-.md — Read the previous task spec to know the base operations contract
- run: ['grep', '-n', '"request"', 'src/forgel/outcome.py', 'src/forgel/chat.py'] — Find request identity in say outcome
- read_file: src/forgel/outcome.py — Read outcome handling
- run: ['grep', '-rn', 'request_id', 'src/forgel', 'tests/test_daemon_api.py', 'tests/test_daemon_event_stream.py', 'docs/daemon-api.md'] — Find any request identifier in the daemon API
- run: ['grep', '-n', '"request"', 'tests/test_owner_message_interruption.py'] — See how existing interruption tests identify requests
- read_file: tests/test_owner_message_interruption.py — Read owner message interruption test to understand nested request execution
- read_file: tests/test_owner_message_interruption.py — Read owner message test flow
- run: ['grep', '-n', 'class StepEvents', '-A', '60', 'src/forgel/client_cli.py'] — Read StepEvents progress streaming
- read_file: docs/program/specs/20261219004119_stream-real-time-work-events-over-the-da.md — Read the event stream task spec to see what surface exists
- read_file: tests/test_questions.py — Read existing question tests for validation expectations
- read_file: docs/program/specs/20261219004119_verify-the-daemon-api-contract-and-test-.md — Read the verification task spec to align the interruption contract
- run: ['grep', '-n', 'on_text\\|_text_taken\\|stream\\|should_stop', 'src/forgel/agent.py'] — Check streaming text and stop hooks in ProjectAgent
- run: ["grep", "-n", "on_step\\|on_text\\|text_delta\\|delta", "src/forgel/client_cli.py"] — Check how the CLI streams answer text
- search_files: on_text|on_step|delta|text_taken @ src/forgel/client_cli.py — Check how the CLI streams answer text
- read_file: src/forgel/agent.py — Read ProjectAgent streaming text and interruption handling
- read_file: src/forgel/live.py — Read live session request execution and interruption recording
- search_files: RequestInterrupted|interrupted|record_answer|append_history @ src/forgel/agent.py — See how interrupted answers are recorded
- read_file: src/forgel/agent.py — Read ProjectAgent.handle conversation recording
- search_files: append_history @ src/forgel — Find where the conversation records the assistant answer
- read_file: src/forgel/chat.py — Read where the router records the answer in conversation
- read_file: src/forgel/chat.py — Read other conversation recording in router
- search_files: agent\.handle|agent\.inspect|Assistant|assistant @ src/forgel/chat.py — Find the router call into the project agent
- read_file: src/forgel/chat.py — Read the plain message path through the agent
- run: ['grep', '-n', '"assistant"', 'src/forgel/agent.py'] — Find where ProjectAgent records its answer in conversation
- read_file: src/forgel/agent.py — Read ProjectAgent answer recording and interruption path
- read_file: tests/test_daemon_api.py — Read say operation tests in the daemon API suite
- search_files: question_settled @ docs — Find existing documentation of question events
- search_files: question_settled|QUESTION_SETTLED|QUESTION\b @ tests — Find tests for question events in live sessions
- read_file: tests/test_questions.py — Read live-session question announcement tests
- search_files: kind.*tool|kind.*text|StepEvents|progress event @ docs — Find documented say progress event shapes
- search_files: "kind": "text"|'kind': 'text'|kind.*"text" @ src/forgel — Find existing text progress event emission
- search_files: tool_result|say\.\d|"kind": "tool" @ tests — Find existing tests on say progress output
- run: ['grep', '-n', 'kind.*tool\\|tool_result\\|progress\\|interrupt\\|question', 'docs/engine-behaviour.md'] — Inspect engine behaviour documentation on progress and interruption
- read_file: docs/engine-behaviour.md — Read documented live session and interruption behavior
- run: ["grep", "-n", "text\\|say\\|question\\|interrupt", "tests/test_daemon_event_stream.py"] — Inspect event stream tests for text and interruption coverage
- search_files: text|say|question|interrupt @ tests/test_daemon_event_stream.py — Inspect event stream tests for text and interruption coverage
- read_file: src/forgel/client_cli.py — Read envelope and emit helpers
- read_file: src/forgel/forwarding.py — Read forwarding module header and frame reader
- search_files: client_no_project|select a project|no project @ tests — Check tests expecting no-project errors for questions
- search_files: questions @ tests/test_command_forwarding.py — Check forwarded questions/answer tests
- read_file: tests/test_daemon_command_surface_gate.py — Read the command surface baseline gate test
- search_files: daemon_command_baseline @ tests — Find what compares the command baseline fixture
- run: ['grep', '-n', 'questions', 'tests/fixtures/daemon_command_baseline.json'] — Inspect questions entries in the command baseline
- read_file: docs/engine-behaviour.md — Read documented question answering rules
- search_files: questions\.deliver|deliveries\( @ src/forgel — See where asking agents receive their answers
- run: ["grep", "-n", "^from \\|^import ", "src/forgel/progress.py"] — Check progress module imports for cycles
- run: ["grep", "-n", "event_stream\\|daemon_api", "src/forgel/live.py"] — Check whether live imports event_stream
- search_files: ^from \.|^import |event_stream|daemon_api @ src/forgel/progress.py — Check progress module imports for cycles
- search_files: event_stream|daemon_api @ src/forgel/live.py — Check whether live imports event_stream
- read_file: src/forgel/live.py — Read live outcome event shape including interrupted
- search_files: def _finish|OUTCOME @ src/forgel/live.py — Find live outcome event emission
- read_file: src/forgel/live.py — Read live outcome event fields
- read_file: tests/test_command_forwarding.py — Read forwarded command probes including say
- read_file: src/forgel/client_cli.py — Read _answer_stream definition
- search_files: owner_message_guard|handling_owner_message|handling @ tests — Find tests on the owner-message guard
- search_files: handling @ src/forgel — Find all uses of Controller.handling
- search_files: handling_owner_message @ src/forgel — Find uses of handling_owner_message
- read_file: src/forgel/planner.py — Read planner question wait and delivery handling
- search_files: client_questions|client_question|client_answer|client_no_project @ src/forgel/i18n.py — Find i18n keys for question text
- search_files: client_questions_header @ src/forgel — Locate localization strings
- run: ['grep', '-n', 'client_question\\|client_answer\\|client_no_project', 'src/forgel/locales/en.json'] — Find locale keys for question rendering
- search_files: ^INTERVAL|INTERVAL = @ src/forgel/progress.py — Find progress polling interval value
- search_files: from \.questions|import questions|from \. import questions @ src/forgel — Check importers of questions module for cycles
- search_files: def answers_supplied_locally|answers_local @ src/forgel/model.py — Read answers_supplied_locally helper
- read_file: src/forgel/model.py — Read ScriptedModelClient implementation
- search_files: supports_tools|supports_stream @ src/forgel/agent.py — See how the agent chooses native tools and streaming
- read_file: src/forgel/session.py — Read session conversation view for interrupted answers
- read_file: tests/test_daemon_api.py — Read argv round-trip tests
- read_file: src/forgel/client.py — Read client command definitions and parser
- read_file: tests/test_daemon_event_stream.py — Read event stream test harness for reuse
- read_file: src/forgel/model.py — Read build_model_client
- search_files: set_current_client|current_client|preemption\. @ src/forgel/daemon.py — See how the daemon supplies wrapped clients to work
- read_file: src/forgel/daemon.py — Read daemon project client wrapping
- read_file: src/forgel/daemon.py — Read daemon client setup for project work
- search_files: ^from \.|^import |native_tools|preemption @ src/forgel/agent.py — Check agent module imports for cycle with preemption
- search_files: RequestInterrupted @ src/forgel — Find all users of RequestInterrupted
- read_file: src/forgel/native_tools.py — Read native tool execution checkpoints
- read_file: src/forgel/session.py — Read session helpers
- read_file: src/forgel/forwarding.py — Read forwarding client side for completeness
- search_files: validate_request @ tests — Find tests asserting normalized request shape
- read_file: tests/test_daemon_api.py — Read request validation tests
- search_files: CLIENT_OPERATIONS|daemon_api\.OPERATIONS|BASE_CLIENT_OPERATIONS @ tests — Find tests constraining the operation set
- read_file: src/forgel/ledger.py — Check Ledger construction behavior
- read_file: src/forgel/client.py — Re-read common parser options
- read_file: src/forgel/client_cli.py — Re-read target helper
- search_files: project_flag @ src/forgel — Find how project_flag is normalized
- read_file: src/forgel/client.py — Read project_flag normalization in dispatch
- write_file: src/forgel/api_requests.py — Add the daemon request registry used for interruption
- search_files: ^def t\(|^def has\( @ src/forgel/i18n.py — Check i18n function signature
- write_file: src/forgel/api_questions.py — Add the API question listing and interruption operations
- edit_file: src/forgel/questions.py — Add threading and Callable imports for the shared question watcher
- edit_file: src/forgel/questions.py — Define the question event names and follower cadence
- edit_file: src/forgel/questions.py — Move the shared question watcher into the question store module
- edit_file: src/forgel/live.py — Import the shared question watcher from the question store
- edit_file: src/forgel/live.py — Use the shared event names from the question store
- edit_file: src/forgel/live.py — Pass the session cadence to the shared watcher
- read_file: src/forgel/live.py — Locate the duplicated QuestionWatch class in live.py
- read_file: src/forgel/live.py — Read tail of QuestionWatch class
- edit_file: src/forgel/live.py — Remove the duplicated watcher now shared from the question store
- search_files: Reader|Iterable @ src/forgel/live.py — Check for now-unused imports in live.py
- search_files: QUESTION\b|QUESTION_SETTLED @ src/forgel — Check remaining references to the moved question event constants
- search_files: Question\b @ src/forgel/live.py — Check Question usage in live.py
- edit_file: src/forgel/live.py — Keep only the imports live.py uses
- read_file: src/forgel/questions.py — Verify insertion point of QuestionWatch in questions.py
- edit_file: src/forgel/event_stream.py — Let one subscriber own the watches whose events share its stream
- edit_file: src/forgel/event_stream.py — Start every watch of the subscriber
- edit_file: src/forgel/event_stream.py — Stop every watch when the subscriber closes
- edit_file: src/forgel/event_stream.py — Announce pending questions and settlements on the live event stream
- edit_file: src/forgel/event_stream.py — Import the question watcher for the event stream
- edit_file: src/forgel/preemption.py — Define the shared interruption exception and import the request registry
- edit_file: src/forgel/preemption.py — Accept non-message requests at step boundaries and defer messages while a message is handled
- edit_file: src/forgel/preemption.py — Drain non-message requests at step boundaries and expose interruption checks
- edit_file: src/forgel/preemption.py — Check interruption around every model step
- edit_file: src/forgel/preemption.py — Check interruption around every model step
- read_file: src/forgel/agent.py — Read the RequestInterrupted definition
- edit_file: src/forgel/agent.py — Use the shared interruption exception defined by the preemption layer
- read_file: src/forgel/agent.py — Read agent imports to place the preemption import properly
- edit_file: src/forgel/agent.py — Place the interruption exception import with the other imports
- edit_file: src/forgel/agent.py — Remove the duplicate mid-file import
- edit_file: src/forgel/daemon_api.py — Add the interrupted error code to the contract
- edit_file: src/forgel/daemon_api.py — Make interruption a base client operation of the contract
- edit_file: src/forgel/daemon_api.py — Declare the interruption operation parameters
- edit_file: src/forgel/daemon_api.py — Accept and validate the optional client-chosen request identifier
- edit_file: src/forgel/daemon_api.py — Echo the request identifier on the result frame of a named request
- edit_file: src/forgel/daemon_api.py — Carry the request identifier on a rejected named request
- edit_file: src/forgel/daemon_api.py — Report an interrupted request as its own outcome and error code
- edit_file: src/forgel/daemon_api.py — Pass the request identifier through both terminal frame shapes
- edit_file: src/forgel/forwarding.py — Import the API request registry and question/interruption operations
- edit_file: src/forgel/forwarding.py — Give each daemon its own request registry and deferred request queue
- edit_file: src/forgel/forwarding.py — Carry the request identifier on rejected named requests
- edit_file: src/forgel/forwarding.py — Serve deferred requests in order and factor connection handling
- read_file: src/forgel/forwarding.py — Read the current _execute_request exact text before rewriting it
- edit_file: src/forgel/forwarding.py — Register named requests, serve question and interruption operations, and finish requests atomically
- read_file: src/forgel/client_cli.py — Read client_cli imports
- edit_file: src/forgel/client_cli.py — Import the API question helpers and interruption types
- edit_file: src/forgel/client_cli.py — Wire interruption and partial-answer streaming to a named API request
- read_file: src/forgel/client_cli.py — Read the say outcome handling after the edit
- read_file: src/forgel/agent.py — Read append_history signature
- edit_file: src/forgel/client_cli.py — Report an interrupted request and keep the partial answer it delivered
- edit_file: src/forgel/client_cli.py — List pending questions with project labels and support the no-project scope
- run: ['python3', '-c', "import forgel.forwarding, forgel.api_questions, forgel.api_requests, forgel.preemption, forgel.agent, forgel.client_cli, forgel.event_stream; print('ok')"] — Verify the changed modules import without cycles
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_daemon_api'] — Run existing question and daemon API tests against the changes
- edit_file: tests/test_daemon_api.py — Include interruption in the contract operations test list
- edit_file: tests/test_daemon_api.py — Exercise the interruption operation in the contract operations test
- edit_file: tests/test_daemon_api.py — Account for the API-only interruption operation in the schema invariant
- read_file: tests/test_questions.py — Read planner question flow test helpers
- read_file: tests/test_questions.py — Read planner test setup helpers
- read_file: tests/test_questions.py — Read planner plan and spec fixture JSON
- read_file: tests/test_questions.py — Read product-agent question test helpers
- read_file: tests/__init__.py — See shared test helpers
- edit_file: src/forgel/preemption.py — Allow interruption of an answer while its pieces are still arriving
- search_files: You classify the owner's message|def _classify|classification = @ src/forgel/agent.py — Check the classification model call path
- read_file: src/forgel/agent.py — Read the classification call
- search_files: def append|def history|def load_history|session @ src/forgel/conversation.py — Check session normalization in conversation storage
- search_files: class _ReplyStream @ src/forgel/agent.py — Read _ReplyStream feeding logic
- read_file: src/forgel/agent.py — Read _ReplyStream logic for streamed plain text
- write_file: tests/test_daemon_questions_interrupt.py — Add tests covering question listing, answers, events and interruption over the daemon API
- edit_file: tests/test_daemon_questions_interrupt.py — Assert the approval gate keeps its own record untouched
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt'] — Run the new daemon API question and interruption tests
- edit_file: src/forgel/preemption.py — Do not deliver the next streamed piece after an accepted interruption
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt'] — Re-run the new daemon API question and interruption tests
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_daemon_api', 'tests.test_live'] — Run existing question, daemon API and live session tests
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_event_stream', 'tests.test_owner_message_interruption', 'tests.test_pending_messages'] — Run event stream and preemption tests
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding'] — Verify forwarded client commands still match the recorded baseline
- run: ['python3', '-m', 'unittest', 'tests.test_progress', 'tests.test_activity_stream', 'tests.test_chat_runtime', 'tests.test_agent'] — Run related progress, activity, chat and agent tests
- read_file: tests/test_command_forwarding.py — Read the daemon loop forwarding test
- edit_file: src/forgel/api_questions.py — Serve question listing through the engine operation and keep only interruption in the API handler
- edit_file: src/forgel/api_questions.py — Remove the duplicate question listing implementation
- edit_file: src/forgel/api_questions.py — Keep the API handler limited to interruption
- edit_file: src/forgel/forwarding.py — Render the interruption outcome for a text-surface caller
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding'] — Re-run the command forwarding suite
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt', 'tests.test_daemon_api', 'tests.test_questions'] — Verify the API question listing still passes through the engine path
- search_files: ^def create_proposals|^def save_proposals|^def load_proposals|^def describe @ src/forgel/file_changes.py — Check proposal persistence API
- read_file: src/forgel/file_changes.py — Read create_proposals signature
- read_file: src/forgel/file_changes.py — Read save/load proposal helpers
- edit_file: docs/daemon-api.md — Document the client-chosen request identifier in the request frame
- edit_file: docs/daemon-api.md — Document the echoed request identifier on the result frame
- edit_file: docs/daemon-api.md — Add the interrupted error code to the contract errors
- edit_file: docs/daemon-api.md — Document text progress and the interrupted outcome of a named say request
- edit_file: docs/daemon-api.md — Document question listing, answering and the interruption operation
- edit_file: docs/daemon-api.md — Document interruption timing and shared state in the concurrency rules
- edit_file: docs/daemon-api.md — Add the question and settlement event kinds to the stream contract
- edit_file: docs/daemon-api.md — Document shared question announcements in the stream section
- edit_file: docs/daemon-api.md — Document question event scoping and ordering in the stream section
- edit_file: docs/engine-behaviour.md — Keep the engine behavior document accurate for question listing
- read_file: docs/daemon-api.md — Review the edited contract sections for consistency
- edit_file: src/forgel/forwarding.py — Close connections still waiting when the daemon stops
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt', 'tests.test_questions', 'tests.test_live', 'tests.test_daemon_event_stream'] — Run the changed and related tests after the final edits
- search_files: kind.*questions|\"questions\"\]|questions.*--json @ tests — Find other tests relying on the questions command output shape
- search_files: question @ tests/test_client.py — Check client tests involving questions
- search_files: terminal_frame|error_frame\(|result_frame\( @ src/forgel — Check all frame builder call sites
- search_files: terminal_frame|error_frame\(|result_frame\( @ tests — Check tests calling frame builders
- search_files: preemption @ tests — Find tests using the preemption module directly
- run: ['python3', '-m', 'unittest', 'tests.test_client', 'tests.test_daemon_lifecycle', 'tests.test_daemon_command_surface_gate'] — Run client and daemon surface tests that read question and daemon behavior
- run: ['python3', '-m', 'unittest', 'tests.test_daemon'] — Run the daemon suite
- read_file: src/forgel/api_questions.py — Review the final API question and interruption module
- read_file: src/forgel/preemption.py — Review the updated preemption controller
- read_file: src/forgel/daemon_api.py — Review the contract validation and frame builders
- edit_file: tests/test_daemon_questions_interrupt.py — Cover the conflicting in-flight request identifier case
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt'] — Run the new tests including the conflict case
- edit_file: docs/daemon-api.md — Clarify the request identifier named in the interrupt result
- edit_file: tests/test_daemon_questions_interrupt.py — Cover messages accepted after an interrupted request
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt'] — Run the tests including the post-interruption ordering case
- read_file: Makefile — Check the repository lint and test targets
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src/forgel', 'tests/test_daemon_questions_interrupt.py', 'tests/test_daemon_api.py'] — Compile the changed sources as the project lint target does
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt', 'tests.test_daemon_api', 'tests.test_questions', 'tests.test_live', 'tests.test_daemon_event_stream', 'tests.test_owner_message_interruption'] — Run all tests touched by or directly related to this change
- edit_file: docs/daemon-api.md — Keep the result envelope description consistent with the interrupted outcome
