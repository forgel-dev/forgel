# Agent Run: Carry user questions, answers and request interruption over the daemon API

- Task: `20261220111927_carry-user-questions-answers-and-request`
- Status: `done`
- Repository: `main`
- Steps: 107
- Finished: 2026-12-21T13:29:40+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Each request forwarded by the engine's client chooses a fresh uuid-based identifier so concurrent forwarded requests never collide and any caller that observed the frame can name it in an interrupt.
- The daemon's existing request registry and terminal-frame echo are reused unchanged; only the client-side request frame gained the identifier.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 107
- Estimated input tokens (all calls): 16934351
- Provider input/output tokens: 19186208 / 101964
- Provider cache hit/miss tokens: 18596224 / 589984
- Estimated prompt at the end: 277559 tokens
- State: not needed

## Specification (`docs/program/specs/20261220111927_carry-user-questions-answers-and-request.md`)

# Task Spec: Carry user questions, answers and request interruption over the daemon API

## Document Information

| Field | Value |
|-------|-------|
| Feature | Carry user questions, answers and request interruption over the daemon API |
| Project | — |
| Task | `20261220111927_carry-user-questions-answers-and-request` |
| Plan | `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-20T12:28:57+00:00 |
| Source | Plan `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Questions an agent puts to the owner, the owner's answers (single choice, multi-select and free text), declines and the stopping of a running request are today reached through the engine's own interface rather than through the single documented surface every client talks to. A client built on that documented surface alone cannot list pending questions, answer or decline them, or stop a request it started, and the standalone contract says nothing about these capabilities. Answering and declining also need an unambiguous rule: an answer that does not fit the question, an answer to a question already settled, and a decline must each produce a clear outcome without breaking the existing behaviour that a declined planning question can still be answered later.

**Outcome:** The daemon exposes the owner's pending questions, the answering of them (one option, several options, free text), declining, and the stopping of a running request as first-class capabilities of its documented surface, with a consistent success-or-failure outcome and a clear reason whenever something is refused. A client working from the standalone document alone can list the pending questions of its scope, answer or decline them, and stop a request it started, and can never mistake a refusal for a success. The standalone document describes these capabilities, and the existing question behaviour — who may ask, unique option labels, an ordered list of several questions, one hand-over once the whole waiting set is settled, and a declined question that can still be answered later — is preserved.

## Product Intent

Every client of Forgel — the interactive terminal client, the SDK and the future stand-alone Telegram bot — must reach questions, answers and interruption through one documented daemon surface instead of the engine's own interface and text output, so that the daemon stays the single surface a client builds on and a third party can build a client from the documented contract alone.

## User Experience

While a release or a planning step runs, the owner sees an agent's pending questions as a list, each with ready-made options and an always-available free-text answer, picks one option, picks several on a multi-select question, types an answer of their own, or declines; the answer reaches the asking agent and the work continues, and a question declined in one place can still be answered later. From the same client the owner can stop a request they started and gets a clear result saying whether it was stopped and, if not, why. Owners of different projects never see or affect each other's questions or requests.

## Roadmap

—

## Goals

- An agent's pending questions are reachable by a client, scoped to its project or, with no project set, to every project as one labelled ordered list.
- Answers — one option, several options, free text, or options with free text — and declines are accepted, validated and recorded for a client, each with a clear outcome.
- A declined question stays answerable later, while an answered question is closed and refuses further answers and declines.
- A running request can be stopped by the identifier its client gave it, with an outcome saying whether it was stopped and, if not, why, confined to the caller's project when a project is set.
- The standalone daemon API document allows a third party to implement these capabilities without reading engine source, and it is judged by reading its text.

## Non-Goals

- Changing the interactive terminal client, the SDK, the stand-alone Telegram bot or any other part of the product beyond the engine's daemon surface and its standalone document.
- Removing the built-in Telegram bot, introducing the single test-progress reporting layer and its adapter rule, and correcting the handling of a model answer that carries no verdict — these belong to other tasks of the release.
- Alternative delivery modes to the messaging service besides the polling one the replacement bot uses, a web interface, or any further client surface.
- Replacing the connection mechanism the daemon surface already uses.
- Introducing a counter or hard limit for a model answer that carries no verdict.
- Changing which agents hold the ability to ask, the option rules, or the hand-over-once rule beyond what the decline and settlement rules require.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A separate documented daemon API layer is created from the current client–engine interaction, covering operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning. | D-111 / D-124 (owner request, item 2) |
| — | The daemon's own life cycle (start, stop, status) stays a direct operation of the engine; all client operations work through the daemon API. | D-112 |
| — | The machine-readable parameterised client entry point is no longer the client's path: client operations go through the daemon API and the SDK; the engine keeps the daemon's life-cycle operations. | D-118 / D-127 |
| — | A universal agent question mechanism: options plus a free-text answer, several questions as a list, access granted only to agents that need it. | D-044 |
| — | Questions are rendered as options with choose-or-type-your-own. | D-045 |
| — | A separate multi-select variant with a checkbox presentation and a free-text form is required. | D-046 |
| — | Exactly two project modes: an explicitly set project, where only its messages are shown and everything is attributed to it, or no project, where every daemon message is shown unfiltered. | D-047 / D-052 |
| — | e2e rules are binding: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 |

## Functional Requirements

- **FR-1**: R1 — A caller can read the pending questions an agent has put to the owner: each question presents the prompt, the agent that asked it, its ready-made options in the asked order with a short description, whether more than one option may be chosen, that a free-text answer is always available, and the project it belongs to.
- **FR-2**: R2 — When a project is set — named for the request or selected for the session — only that project's pending questions are shown, oldest first, each labelled with that project; the project the daemon itself is working on is never substituted for it.
- **FR-3**: R3 — When no project is set, the pending questions of every project are shown as one ordered list, and each question names the project it belongs to.
- **FR-4**: R4 — A project in the scope of the reading that cannot be resolved is reported as a failure of the reading, never as an empty list; a scope that holds no pending question succeeds and says in plain words that there are none.
- **FR-5**: R5 — A pending question can be answered by choosing one offered option, by choosing several options when the question allows more than one, by free text, or by chosen options together with free text.
- **FR-6**: R6 — An answer that does not fit the question — an option the question does not offer, several options for a question that allows one, or a multi-select answer with nothing chosen and no free text — is refused with a clear reason and leaves the question pending and unanswered.
- **FR-7**: R7 — Every answer is attached to the question it answers and to the agent that asked it and is never applied to another question; the answers to questions an agent waits on together are handed to that agent only once all of them are settled, and an answer handed over once is never handed over again.
- **FR-8**: R8 — A pending question can be declined; a decline records no decision, so the question leaves the pending list and can still be answered later, and a declined planning question resumes the plan when it is answered later.
- **FR-9**: R9 — A question that already carries an answer is closed: any further answer or decline against it is refused with a clear reason and the recorded answer stays unchanged, and a settled question cannot be declined again.
- **FR-10**: R10 — Answering or declining a question that does not exist, or that belongs to a project outside the caller's scope, fails with a clear reason and never changes another project's question.
- **FR-11**: R11 — A request a client started can be stopped by the identifier the client gave it; the request ends at its next step boundary with the interrupted outcome, which carries the answer text already delivered.
- **FR-12**: R12 — Every request to stop reports whether it stopped the request and, when it did not, why — distinguishing that no running request carries that identifier, that the request already ended, that the request cannot be stopped, and that it is already being stopped.
- **FR-13**: R13 — A request to stop that names no identifier is refused with a clear reason before anything is stopped; the same identifier cannot be in flight twice at the same time and may be used again once the earlier request has ended.
- **FR-14**: R14 — With a project set on the request to stop, a running request of another project is out of reach and reads as unknown, so one project never stops or affects another project's work.
- **FR-15**: R15 — Every outcome of reading, answering, declining and stopping states clearly whether it succeeded and, when it failed, carries a stable reason and a human-readable message; failure is never reported as success or as partial success, and a caller never has to read free-form text to tell success from failure.
- **FR-16**: R16 — A client and a daemon whose versions do not match are told so clearly, naming the version the client speaks and the versions the daemon supports, instead of failing obscurely; a version the daemon supports is always served.
- **FR-17**: R17 — A refused request to read, answer, decline or stop leaves the daemon running and serving the next request with its normal outcome.
- **FR-18**: R18 — The standalone daemon API document describes how a client reads pending questions, answers them by one option, several options and free text, declines them and stops a running request, including the outcomes and reasons it will receive, the rule that a decline records no decision and leaves the question answerable later, and the rule that an answered question is closed, so a client author can implement these capabilities without reading engine source.

## User Stories

- As the owner, I want to see an agent's pending questions as a list of ready-made options with a free-text alternative so that I can decide from the client I am using.
- As the owner, I want to choose several options and add my own words on a multi-select question so that one answer can settle several decisions at once.
- As the owner, I want to decline a question and still answer it later so that a declined planning question resumes the plan when I finally decide.
- As the owner, I want to stop a request I started and see clearly whether it stopped or why it did not, so that I never mistake a refusal for a success.
- As a client author, I want the pending questions, answers, declines and stopping of a running request described in the standalone API document so that I can build a client without reading engine source.
- As the owner of one project, I want another project's questions and requests to stay out of reach so that no project can answer for or stop another.

## Acceptance Criteria

- **AC-1**: A1 — Reading with a project set returns exactly that project's pending questions, oldest first, each showing the prompt, asking agent, ordered options with label and description, whether several may be chosen, that free text is available, and its project label; a project named for the request and a project selected for the session each scope the reading, and the daemon's own project is never substituted when neither is set.
- **AC-2**: A2 — Reading with no project set returns the pending questions of all projects as one ordered list, each entry naming its project, and a project without pending questions contributes no entry.
- **AC-3**: A3 — Reading for a project that cannot be resolved is reported as a failure, not as an empty list, and the daemon keeps serving later requests.
- **AC-4**: A4 — Reading that finds no pending question in scope succeeds and states in plain words that there are none.
- **AC-5**: A5 — An answer choosing one option, an answer choosing several options on a multi-select question, an answer given as free text, and an answer combining options with free text are each accepted, recorded on that question and asking agent, and handed to the asking agent; the answers of questions an agent waits on together are handed over only once the last of them is settled, and a handed-over answer is never handed over again.
- **AC-6**: A6 — An answer naming an option the question does not offer, offering several options for a one-option question, or giving an empty multi-select answer with no free text is refused with a clear reason, and the question stays pending with no answer recorded.
- **AC-7**: A7 — Declining a pending question removes it from the pending list without recording a decision, and a declined planning question that is answered later resumes the plan with that answer; a question that already carries an answer refuses any further answer or decline and keeps its recorded answer unchanged.
- **AC-8**: A8 — Answering or declining a question that does not exist, or one of another project outside the caller's scope, fails with a clear reason and leaves the other project's question unchanged.
- **AC-9**: A9 — Stopping a running request by the identifier it was started with ends it at its next step boundary, and its outcome is the interrupted one carrying the answer text delivered so far; the daemon keeps running and serves the next request normally.
- **AC-10**: A10 — Stopping a request that cannot be stopped, one that already ended, one already being stopped, or one whose identifier no running request carries each reports that nothing was stopped together with the matching reason; stopping the same running request twice reports the second attempt as already being stopped and affects nothing else.
- **AC-11**: A11 — A request to stop naming no identifier, and a new request reusing an identifier still in flight, are refused with a clear reason before any work starts; the same identifier is accepted once the earlier request has ended.
- **AC-12**: A12 — A request to stop made with a project set never reaches a running request of another project: that request reads as unknown and keeps running, and the outcome names no request of the other project.
- **AC-13**: A13 — Every successful and every failed reading, answer, decline and request to stop states whether it succeeded and, on failure, gives a stable reason and a readable message; a failure is never reported as success.
- **AC-14**: A14 — A client and a daemon whose versions do not match are told so clearly, naming the version the client speaks and the versions the daemon supports, while a supported version is always served.
- **AC-15**: A15 — After any refused reading, answer, decline or request to stop the daemon still runs and serves the next request normally, shown by a run that interleaves a refused and an accepted request.
- **AC-16**: A16 — The standalone daemon API document, judged by review of its text, describes reading pending questions, answering them by one option, several options and free text, declining them and stopping a running request with the outcomes and reasons a client receives, and states that a decline records no decision and leaves the question answerable later while an answered question is closed; a reader without access to engine source can implement these capabilities from it.

## Work Packages

### 1. Pending questions of the caller's scope
- R1 — A caller can read the pending questions an agent has put to the owner: each question presents the prompt, the agent that asked it, its ready-made options in the asked order with a short description, whether more than one option may be chosen, that a free-text answer is always available, and the project it belongs to.
- R2 — When a project is set — named for the request or selected for the session — only that project's pending questions are shown, oldest first, each labelled with that project; the project the daemon itself is working on is never substituted for it.
- R3 — When no project is set, the pending questions of every project are shown as one ordered list, and each question names the project it belongs to.
- R4 — A project in the scope of the reading that cannot be resolved is reported as a failure of the reading, never as an empty list; a scope that holds no pending question succeeds and says in plain words that there are none.
- A1 — Reading with a project set returns exactly that project's pending questions, oldest first, each showing the prompt, asking agent, ordered options with label and description, whether several may be chosen, that free text is available, and its project label; a project named for the request and a project selected for the session each scope the reading, and the daemon's own project is never substituted when neither is set.
- A2 — Reading with no project set returns the pending questions of all projects as one ordered list, each entry naming its project, and a project without pending questions contributes no entry.
- A3 — Reading for a project that cannot be resolved is reported as a failure, not as an empty list, and the daemon keeps serving later requests.
- A4 — Reading that finds no pending question in scope succeeds and states in plain words that there are none.

### 2. Answers, multi-select, free text, declines and their refusals
- R5 — A pending question can be answered by choosing one offered option, by choosing several options when the question allows more than one, by free text, or by chosen options together with free text.
- R6 — An answer that does not fit the question — an option the question does not offer, several options for a question that allows one, or a multi-select answer with nothing chosen and no free text — is refused with a clear reason and leaves the question pending and unanswered.
- R7 — Every answer is attached to the question it answers and to the agent that asked it and is never applied to another question; the answers to questions an agent waits on together are handed to that agent only once all of them are settled, and an answer handed over once is never handed over again.
- R8 — A pending question can be declined; a decline records no decision, so the question leaves the pending list and can still be answered later, and a declined planning question resumes the plan when it is answered later.
- R9 — A question that already carries an answer is closed: any further answer or decline against it is refused with a clear reason and the recorded answer stays unchanged, and a settled question cannot be declined again.
- R10 — Answering or declining a question that does not exist, or that belongs to a project outside the caller's scope, fails with a clear reason and never changes another project's question.
- A5 — An answer choosing one option, an answer choosing several options on a multi-select question, an answer given as free text, and an answer combining options with free text are each accepted, recorded on that question and asking agent, and handed to the asking agent; the answers of questions an agent waits on together are handed over only once the last of them is settled, and a handed-over answer is never handed over again.
- A6 — An answer naming an option the question does not offer, offering several options for a one-option question, or giving an empty multi-select answer with no free text is refused with a clear reason, and the question stays pending with no answer recorded.
- A7 — Declining a pending question removes it from the pending list without recording a decision, and a declined planning question that is answered later resumes the plan with that answer; a question that already carries an answer refuses any further answer or decline and keeps its recorded answer unchanged.
- A8 — Answering or declining a question that does not exist, or one of another project outside the caller's scope, fails with a clear reason and leaves the other project's question unchanged.

### 3. Stopping a running request and its outcomes
- R11 — A request a client started can be stopped by the identifier the client gave it; the request ends at its next step boundary with the interrupted outcome, which carries the answer text already delivered.
- R12 — Every request to stop reports whether it stopped the request and, when it did not, why — distinguishing that no running request carries that identifier, that the request already ended, that the request cannot be stopped, and that it is already being stopped.
- R13 — A request to stop that names no identifier is refused with a clear reason before anything is stopped; the same identifier cannot be in flight twice at the same time and may be used again once the earlier request has ended.
- R14 — With a project set on the request to stop, a running request of another project is out of reach and reads as unknown, so one project never stops or affects another project's work.
- A9 — Stopping a running request by the identifier it was started with ends it at its next step boundary, and its outcome is the interrupted one carrying the answer text delivered so far; the daemon keeps running and serves the next request normally.
- A10 — Stopping a request that cannot be stopped, one that already ended, one already being stopped, or one whose identifier no running request carries each reports that nothing was stopped together with the matching reason; stopping the same running request twice reports the second attempt as already being stopped and affects nothing else.
- A11 — A request to stop naming no identifier, and a new request reusing an identifier still in flight, are refused with a clear reason before any work starts; the same identifier is accepted once the earlier request has ended.
- A12 — A request to stop made with a project set never reaches a running request of another project: that request reads as unknown and keeps running, and the outcome names no request of the other project.

### 4. Uniform outcomes, version clarity and the standalone contract
- R15 — Every outcome of reading, answering, declining and stopping states clearly whether it succeeded and, when it failed, carries a stable reason and a human-readable message; failure is never reported as success or as partial success, and a caller never has to read free-form text to tell success from failure.
- R16 — A client and a daemon whose versions do not match are told so clearly, naming the version the client speaks and the versions the daemon supports, instead of failing obscurely; a version the daemon supports is always served.
- R17 — A refused request to read, answer, decline or stop leaves the daemon running and serving the next request with its normal outcome.
- R18 — The standalone daemon API document describes how a client reads pending questions, answers them by one option, several options and free text, declines them and stops a running request, including the outcomes and reasons it will receive, the rule that a decline records no decision and leaves the question answerable later, and the rule that an answered question is closed, so a client author can implement these capabilities without reading engine source.
- A13 — Every successful and every failed reading, answer, decline and request to stop states whether it succeeded and, on failure, gives a stable reason and a readable message; a failure is never reported as success.
- A14 — A client and a daemon whose versions do not match are told so clearly, naming the version the client speaks and the versions the daemon supports, while a supported version is always served.
- A15 — After any refused reading, answer, decline or request to stop the daemon still runs and serves the next request normally, shown by a run that interleaves a refused and an accepted request.
- A16 — The standalone daemon API document, judged by review of its text, describes reading pending questions, answering them by one option, several options and free text, declining them and stopping a running request with the outcomes and reasons a client receives, and states that a decline records no decision and leaves the question answerable later while an answered question is closed; a reader without access to engine source can implement these capabilities from it.

## End-to-end Scope

—

## Scope Boundaries

- Reading the pending agent questions of the caller's scope, each question presenting its prompt, the asking agent, its ready-made options in order with a short description, whether several options may be chosen, that a free-text answer is always available, and the project it belongs to.
- Project scoping of that reading: the project named for the request or selected for the session, never the project the daemon itself is working on; with no project set, every project's pending questions as one ordered list labelled with their project.
- Answering a question by one offered option, by several options on a multi-select question, by free text, or by options together with free text.
- Declining a question as an act that records no decision, so the question leaves the pending list but can still be answered later.
- Refusing an answer or decline that does not fit the question or targets a question that is already settled, with a clear reason and no change to the question.
- Stopping a running request by the identifier the client started it with, with an outcome that says whether it was stopped and why not, confined to the caller's project when a project is set.
- A uniform success-or-failure outcome, a clear incompatible-version report, and the guarantee that a refused request leaves the daemon serving normally.
- Revising the standalone daemon API document so these capabilities, their outcomes and the decline rule are described for a client author working without engine source.
- Changing the interactive terminal client, the SDK, the stand-alone Telegram bot or any other part of the product beyond the engine's daemon surface and its standalone document.
- Removing the built-in Telegram bot, introducing the single test-progress reporting layer and its adapter rule, and correcting the handling of a model answer that carries no verdict — these belong to other tasks of the release.
- Alternative delivery modes to the messaging service besides the polling one the replacement bot uses, a web interface, or any further client surface.
- Replacing the connection mechanism the daemon surface already uses.
- Introducing a counter or hard limit for a model answer that carries no verdict.
- Changing which agents hold the ability to ask, the option rules, or the hand-over-once rule beyond what the decline and settlement rules require.

## Risks

- Treating a decline as a closed answer would break the established behaviour that a declined planning question can still be answered later; a change that refuses every later answer to a declined question will be returned.
- A request to stop that reaches across projects would let one project halt another's work; the confined scope of stopping must hold in every case.
- A stop that is not observed at a step boundary can leave a request running after the client believes it ended; the interrupted outcome must be the terminal outcome of the affected request.
- Reusing an identifier that is still in flight could silently stop the wrong work; such a request must be refused before any work starts.
- A caller that has to read free-form text to know whether an answer was accepted will misread refusals as successes; the explicit success indication and stable reasons must hold for every outcome.
- The real end-to-end scenarios for questions and stopping can become order-dependent; the binding deterministic-outcome and state-reset rules require them to stay deterministic and isolated.
- Concurrent work in this release changes the daemon's single command surface, the live event stream, test-progress reporting and the handling of a model answer that carries no verdict; the question and stop capabilities must not contradict those changes or the contract versioning.

## Open Questions

- None.

## Assumptions

- The daemon already offers one documented surface over a local connection with a uniform success-or-failure outcome and a version it speaks; these capabilities are added to that same surface rather than through a new channel.
- A client can give a request its own identifier when it starts it, and the daemon keeps track of what it is running, so a later request to stop can name the running request.
- The existing question facility already grants the ability to ask only to agents that hold it, treats a declined question as no longer pending while keeping it answerable, and hands an answer over once for the whole set of questions an agent waits on together; this task exposes that behaviour to clients rather than redefining it.
- An answered question is treated as closed while a declined question is settled for listing purposes but still answerable; this follows the plan's own rework decision and preserves the established behaviour.
- Questions belong to a project, so a reading with no project set covers every project; a question that belongs to no project is not part of this work.
- The list of outcomes a caller sees, and the reasons a request to stop was refused, are stable product behaviour and belong in the standalone document, which is prose verified by reading it.

## Related Documents

- docs/daemon-api.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial request recorded for the release.
- 2.0.0 — Resolved the contradiction between rejecting answers to a question no longer waiting and preserving the established behaviour that a declined planning question can still be answered later: a decline records no decision, so a declined question leaves the pending list but remains answerable, while an answered question is closed to further answers and declines and a settled question cannot be declined again.
- 3.0.0 — Restated requirements, acceptance, constraints, goals, stories, risks and assumptions as observable behaviour only, removed any suggestion of an automated check on documentation, and grouped requirements and acceptance into four work packages of at most four acceptance criteria each.
- 3.1.0 — Work packages carry explicit titles; no other change.
- 3.2.0 — Removed implementation detail from the excluded-scope list and restated the remaining exclusions in product terms.


## Summary

Addressed the reviewer defect: a request forwarded by the engine's client now carries a client-chosen request identifier in its request frame, so the daemon registers it in its request registry, echoes that same identifier in the terminal result frame, and reports it as the running request when an interrupt names it. `daemon_api.request_from_argv` accepts an optional `request_id` and includes it in the frame; `forwarding.forward` generates a unique client identifier (`cli-<uuid>`) for every forwarded request. This makes a client-issued request interruptible at its next step boundary, yielding the interrupted outcome with the answer text already delivered. Added a real-daemon test in the task module that forwards a streamed `say` through the engine's client, captures the frame to confirm its non-empty `request_id`, interrupts that request, and verifies the daemon's terminal frame echoes the same id with error `interrupted` and the partial answer, the interrupt result reports that same request id and operation, the CLI receives the interrupted outcome, no further text is delivered, and the daemon keeps serving. Ran the task module (22 tests) and the related daemon API, command-forwarding, questions and client suites (127 tests total); all passed.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/daemon-api.md`
- `src/forgel/api_questions.py`
- `src/forgel/api_requests.py`
- `src/forgel/daemon_api.py`
- `src/forgel/forwarding.py`
- `tests/test_daemon_questions_interrupt.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "-v"]` → exit 0
- `["tail", "-n", "30", "docs/program/agent/20261220111927_carry-user-questions-answers-and-request.transcript.jsonl"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_daemon_api"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_daemon_api", "tests.test_questions", "tests.test_command_forwarding"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt"]` → exit 0
- `["tail", "-n", "15", "docs/program/agent/20261220111927_carry-user-questions-answers-and-request.transcript.jsonl"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_questions", "tests.test_client"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt"]` → exit 0

## Final Test Output

```
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted (0.336s)
FORGEL_TEST_EVENT {"duration": 0.335838, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it (0.774s)
FORGEL_TEST_EVENT {"duration": 0.774185, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted (0.331s)
FORGEL_TEST_EVENT {"duration": 0.330961, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused (0.338s)
FORGEL_TEST_EVENT {"duration": 0.338011, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session (0.391s)
FORGEL_TEST_EVENT {"duration": 0.390807, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing (1.012s)
FORGEL_TEST_EVENT {"duration": 1.01154, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes (0.656s)
FORGEL_TEST_EVENT {"duration": 0.65553, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops (0.020s)
running tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing
FORGEL_TEST_EVENT {"duration": 0.019772, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053684, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered (0.130s)
FORGEL_TEST_EVENT {"duration": 0.129944, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles (0.101s)
FORGEL_TEST_EVENT {"duration": 0.101374, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once (0.134s)
FORGEL_TEST_EVENT {"duration": 0.134435, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue (0.103s)
FORGEL_TEST_EVENT {"duration": 0.103317, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open (0.161s)
FORGEL_TEST_EVENT {"duration": 0.161442, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics (0.129s)
FORGEL_TEST_EVENT {"duration": 0.129217, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once (0.102s)
FORGEL_TEST_EVENT {"duration": 0.101532, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope (0.085s)
FORGEL_TEST_EVENT {"duration": 0.085386, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions (0.088s)
FORGEL_TEST_EVENT {"duration": 0.087569, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content (0.095s)
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none
FORGEL_TEST_EVENT {"duration": 0.095406, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none (0.078s)
FORGEL_TEST_EVENT {"duration": 0.078199, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope (0.086s)
FORGEL_TEST_EVENT {"duration": 0.086479, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors (0.119s)
FORGEL_TEST_EVENT {"duration": 0.119233, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_finish"}

----------------------------------------------------------------------
Ran 22 tests in 5.327s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 22, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: src/forgel/forwarding.py — Review the client-to-daemon request frame to add a client-chosen request identifier.
- read_file: src/forgel/client_cli.py — Inspect how the client builds and sends request frames and reads results.
- read_file: src/forgel/api_requests.py — Inspect request registry and interrupt implementation.
- read_file: src/forgel/daemon_api.py — Read the daemon API request/result frames and versioning.
- read_file: tests/test_daemon_questions_interrupt.py — Read the task's daemon API tests to see current coverage and conventions.
- read_file: docs/daemon-api.md — Read the standalone daemon API documentation that describes request ids and interrupt.
- search_files: request_id @ tests — Find existing tests that exercise request identifiers and interrupts.
- search_files: client-chosen request identifier|client-issued request|forwarded by the engine @ docs/program/agent/20261220111927_carry-user-questions-answers-and-request.transcript.jsonl — Locate the reviewer feedback details in the task transcript.
- read_file: src/forgel/api_questions.py — Review the question operations and interrupt implementation.
- read_file: tests/e2e/run_daemon_api_e2e.py — Inspect the e2e scenario for request interruption and request ids.
- read_file: tests/e2e/run_daemon_api_e2e.py — Inspect the e2e scenario for live say requests and request ids.
- bash: ls -la docs/program/agent/ | grep 20261220111927; ls -la docs/program/ | head -50; find docs/program -maxdepth 3 -name '*20261220111927*' -print — Find control artifacts and review report for this task.
- bash: grep -n "client-chosen\|request identifier\|forwarded by the engine\|client-issued" -r docs/program | head -40 — Locate any review report text with the reviewer feedback.
- search_files: client-chosen|client-issued|forwarded by the engine @ docs/program — Locate review report text containing the reviewer feedback.
- search_files: 20261220111927 @ docs/program *.md — Find control artifacts for this task.
- run: ['tail', '-n', '15', 'docs/program/agent/20261220111927_carry-user-questions-answers-and-request.transcript.jsonl'] — Check latest transcript entries for the reviewer feedback context.
- search_files: client-chosen|request_from_argv|client_issued|cli_request_id @ src/forgel — Look for any existing client-chosen request identifier logic.
- search_files: request_id @ src/forgel — Find every place a request identifier is created, stored, or reported.
- search_files: current_request\(|\.running\(\)|request_id @ src/forgel/live.py — Check whether live sessions report running request identifiers.
- search_files: request_id @ tests/test_command_forwarding.py — Check forwarding tests expectations about request frames.
- read_file: src/forgel/live.py — Review live session handling of interrupts and request identifiers.
- search_files: request_id|request id|requestId @ docs — Find documentation statements about request identifiers and interruption.
- read_file: src/forgel/client.py — Inspect the client command-line parser for request/interrupt options.
- search_files: interrupt @ src/forgel — Find interrupt references across the engine.
- search_files: request_from_argv|forwarding\.forward|request_id @ tests/test_daemon_api.py — Inspect existing daemon API tests for forwarded request frames and request ids.
- search_files: forwarding\.forward\( @ tests — Find tests that exercise the forwarded client path.
- read_file: tests/test_daemon_api.py — Read forwarding tests to see frame expectations.
- read_file: tests/test_daemon_api.py — Read request_from_argv and forwarded request tests.
- search_files: interrupt|request_id|request id|running request @ docs/program *.md — Check control state/decision records about request interruption and identifiers.
- search_files: request_id|interrupt|client-chosen|request id @ docs/program/state.md — Read task state notes for the daemon API contract release.
- list_files — List control artifacts for the release.
- search_files: request-id|request_id|FORGEL_REQUEST @ src/forgel — Check for an existing caller-supplied request identifier on the command surface.
- search_files: request-id|request_id|FORGEL_REQUEST @ docs — Check documentation for a client-supplied request identifier in commands.
- search_files: request-id|request_id|requestId @ tests/test_command_forwarding.py — Check forwarding tests for request identifier expectations.
- search_files: \.running\( @ src — Find any use of the request registry's running listing.
- search_files: Registry\(\)|api_requests @ tests — Find tests using the request registry.
- search_files: running request|in flight|client-chosen @ docs/daemon-api.md — Review the documented interrupt contract for identifiers.
- search_files: DaemonRequestServer|request_server|request_server|\.serve_pending|\._requests @ src/forgel/daemon.py — See how the daemon owns the request server and registry.
- search_files: request_id|request id|interrupt|in flight @ tests/test_daemon_questions_interrupt.py — Check current test coverage for forwarded requests.
- read_file: src/forgel/daemon.py — Read how the daemon creates and drives the request server.
- read_file: src/forgel/preemption.py — Inspect the daemon scope and request service hooks.
- search_files: "say".*"--json"|\bforward\(\["say"|forward\(\s*\[\s*"say" @ tests — Find tests that run the say command through forwarding and check its output.
- search_files: kind.*text.*live|"live": true|"kind": "text" @ tests — Find tests asserting on the streamed JSON lines of a say request.
- search_files: interrupt @ tests/e2e — Check e2e scenarios for interrupting client-issued requests.
- search_files: request_id @ tests/test_command_forwarding.py — Check forwarding test expectations around frames.
- read_file: tests/test_command_forwarding.py — Read the forwarding command test harness to see frame assertions.
- read_file: tests/test_client.py — Review client tests for output shape expectations.
- search_files: "say"|say-failure-json|questions-json|answer-failure-json @ tests/fixtures/daemon_command_baseline.json — Check the recorded command baseline for exact payload shapes.
- search_files: daemon_command_baseline @ tests — Find the baseline comparison test to see what output is compared.
- read_file: tests/fixtures/daemon_command_baseline.json — Inspect recorded baseline outcomes for forwarded commands.
- read_file: tests/test_command_forwarding.py — Review forwarding test helpers and any frame-shape assertions.
- search_files: "operation"|"params"|"context"|frame == @ tests/test_command_forwarding.py — Check whether forwarding tests compare the entire request frame.
- read_file: tests/test_command_forwarding.py — Review server request tests for request frame assumptions.
- read_file: tests/test_client.py — Check whether client tests go through the daemon forwarding path.
- search_files: should_forward|forwarding|def execute @ src/forgel/entry.py — Check whether the client tests exercise the forwarding path.
- read_file: src/forgel/entry.py — Read the entry dispatch path.
- search_files: on_text|supports_stream|should_stop|RequestInterrupted @ src/forgel/agent.py — Understand how streaming and interruption behave in the agent under a forwarded say request.
- search_files: on_text|should_stop @ src/forgel — Check all uses of agent text streaming and stop checks.
- read_file: src/forgel/agent.py — Read the agent's stop and streaming hooks.
- edit_file: src/forgel/daemon_api.py — Let the client name its forwarded request in the request frame.
- edit_file: src/forgel/forwarding.py — Generate a unique client-chosen request identifier for each forwarded request.
- edit_file: src/forgel/forwarding.py — Name a helper that gives each forwarded request its own identifier.
- edit_file: src/forgel/forwarding.py — Carry the client-chosen identifier in the forwarded request frame so the daemon registers it.
- edit_file: tests/test_daemon_questions_interrupt.py — Prove a request forwarded by the engine's client registers its identifier and is interrupted at the next step boundary.
- read_file: tests/test_daemon_questions_interrupt.py — Review the inserted test for structure and correctness.
- edit_file: tests/test_daemon_questions_interrupt.py — Keep the frame spy active for the terminal result and check daemon health inside the same run.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt', '-v'] — Run the task's test module to verify the client-issued request interruption.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', 'tests.test_command_forwarding', 'tests.test_questions', 'tests.test_client'] — Verify no regression in daemon API, forwarding, questions and client suites.
- run: ['ruff', 'check', 'src/forgel/daemon_api.py', 'src/forgel/forwarding.py', 'tests/test_daemon_questions_interrupt.py'] — Check the changed files for lint problems.
